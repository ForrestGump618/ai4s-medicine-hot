(function () {
  try {
    var saved = localStorage.getItem('ai4s-theme');
    var dark = saved === 'dark' || (!saved && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', dark ? '#070b14' : '#f2f4f8');
  } catch (e) {
    document.documentElement.dataset.theme = 'light';
  }
})();
