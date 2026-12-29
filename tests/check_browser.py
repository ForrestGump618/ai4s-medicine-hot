"""Run with optional Playwright: python tests/check_browser.py dist [--channel msedge]."""
from __future__ import annotations

import argparse
import contextlib
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import expect, sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextlib.contextmanager
def host(target):
    if target.startswith("https://"):
        yield target
        return
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=target)) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/"
        finally:
            server.shutdown()


def run(browser, url, width, options):
    page = browser.new_page(viewport={"width": width, "height": 880}, service_workers="block")
    page.set_default_timeout(15000)
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(url) else route.abort())
    page.goto(url)
    page.wait_for_selector(".hero-card")
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(750)
    resources = page.evaluate("""() => performance.getEntriesByType('resource')
        .filter(e => e.name.includes('/data/')).map(e => [new URL(e.name).pathname.split('/').pop(),e.decodedBodySize])""")
    print(width, "home resources", resources, "bytes", sum(x[1] for x in resources), flush=True)
    assert page.evaluate("document.body.scrollWidth <= innerWidth"), "home overflow"
    if options.preview:
        page.screenshot(path=f"{options.preview}-{width}.png")
    if options.baseline:
        page.close()
        return
    assert [x[0] for x in resources] == ["home.json"], resources
    page.locator(".network-toggle").click()
    assert page.locator(".network-link[href]").count() == 3
    page.keyboard.press("Escape")
    page.locator("#theme-toggle").click()
    assert page.locator("html").get_attribute("data-theme") == "dark"
    page.wait_for_timeout(550)
    if options.preview:
        page.screenshot(path=f"{options.preview}-dark-{width}.png")
    page.locator(".watch-link").click()
    page.wait_for_selector(".watch-grid")
    assert page.locator(".watch-topic").count() == 12
    for chip in page.locator(".watch-topic").all():
        chip.click()
        if page.locator(".feed-card").count():
            break
    assert page.locator(".feed-card").count()
    page.locator('[data-action="show-unread"]').click()
    assert page.locator(".feed-card").count() == 0
    page.reload()
    page.wait_for_selector('.watch-topic[aria-pressed="true"]')
    assert page.locator(".feed-card").count()
    page.evaluate("""() => {
      const prefs = JSON.parse(localStorage.getItem('ai4s-topic-watch-v1'));
      for (let k in prefs) prefs[k]='2000-01-01T00:00:00Z';
      localStorage.setItem('ai4s-topic-watch-v1',JSON.stringify(prefs));
    }""")
    page.reload()
    page.wait_for_selector('.watch-new')
    page.locator('[data-action="show-unread"]').click()
    assert page.locator(".feed-card").count()
    page.locator('[data-action="watch-read"]').click()
    assert page.locator(".feed-card").count() == 0
    page.locator('[data-action="show-tracked"]').click()
    page.locator('.feed-card .bookmark-btn').first.click()
    page.locator(".feed-title").first.click()
    page.wait_for_selector(".quality-dimensions")
    page.locator('[data-action="go-back"]').click()
    page.wait_for_selector('.watch-grid')
    assert page.locator(".feed-card .bookmark-btn.active").count() > 0
    page.keyboard.press("Control+k")
    page.wait_for_selector('#search-input')
    page.locator('#search-input').fill("AI")
    page.wait_for_selector(".search-row")
    page.keyboard.press("Escape")
    for path, selector in (("all", ".filter-panel"), ("topics", ".track-card"), ("daily", ".daily-page"),
                           ("weekly", ".weekly-page"), ("hot", ".hot-page"), ("about", ".source-card")):
        page.goto(url + "#/" + path)
        page.wait_for_selector(selector)
        if path == "all" and width == 390:
            page.set_viewport_size({"width": 320, "height": 768})
            page.locator('[data-action="set-all-type"][data-value="paper"]').click()
            page.locator('[data-action="set-all-sort"][data-value="heat"]').click()
            assert page.evaluate("document.body.scrollWidth <= innerWidth"), "320px filter overflow"
            page.set_viewport_size({"width": width, "height": 880})
        if not page.evaluate("document.body.scrollWidth <= innerWidth"):
            print(page.evaluate("""() => [...document.querySelectorAll('body *')].filter(x=>x.getBoundingClientRect().right>innerWidth+1).slice(0,12).map(x=>[x.className,x.getBoundingClientRect().right])"""))
            raise AssertionError(path)
    for theme in ("dark", "light"):
        if page.locator("html").get_attribute("data-theme") != theme:
            page.locator("#theme-toggle").click()
        page.wait_for_timeout(550)
        contrast = page.locator(".about-hero").evaluate("""hero => {
          function luminance(rgb) {
            const [r,g,b] = rgb.match(/[0-9.]+/g).slice(0,3).map(component => {
              const x = Number(component) / 255;
              return x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4;
            });
            return .2126*r + .7152*g + .0722*b;
          }
          const bg = luminance(getComputedStyle(hero).backgroundColor);
          return Array.from(hero.querySelectorAll("h1, .about-stat, .about-stat b"), el => {
            const fg = luminance(getComputedStyle(el).color);
            return (Math.max(fg,bg) + .05) / (Math.min(fg,bg) + .05);
          });
        }""")
        assert contrast and min(contrast) >= 4.5, (theme, contrast)
        if options.preview:
            page.screenshot(path=f"{options.preview}-sources-{theme}-{width}.png")
    first = page.locator(".source-card-count").first
    first.scroll_into_view_if_needed()
    expect(first).to_be_in_viewport()
    page.wait_for_function("() => document.querySelector('.source-card-count').innerText.trim().length > 0")
    page.locator(".source-card a").last.scroll_into_view_if_needed()
    last = page.locator(".source-card-name").last
    expect(last).to_be_in_viewport()
    page.wait_for_function("() => document.querySelector('.source-card:last-child .source-card-name').innerText.trim().length > 0")
    assert not errors, errors
    print(width, "network/theme/tracking/persistence/unread/detail/search/routes passed", flush=True)
    page.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("target")
    parser.add_argument("--channel")
    parser.add_argument("--preview")
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    with host(args.target) as base, sync_playwright() as pw:
        browser = pw.chromium.launch(channel=args.channel, headless=True)
        try:
            for viewport in (1360, 390):
                run(browser, base, viewport, args)
        finally:
            browser.close()
