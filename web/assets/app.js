(function () {
  'use strict';

  /* ============================================================
     Icons — hand-drawn minimal line set, no icon font / CDN.
     ============================================================ */
  const ICONS = {
    compass: '<circle cx="12" cy="12" r="9"/><path d="m15.6 8.4-2.2 5-5 2.2 2.2-5z"/>',
    all: '<path d="M4 7h16M4 12h16M4 17h10"/>',
    topics: '<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
    hot: '<path d="M5.5 19v-5.5M12 19V5.5M18.5 19V9.8"/>',
    daily: '<path d="M6 3.8h9a2.4 2.4 0 0 1 2.4 2.4v14H8.4A2.4 2.4 0 0 1 6 17.8V3.8Z"/><path d="M6 17.8a2.4 2.4 0 0 1 2.4-2.4h9"/><path d="M9 7.5h5.4M9 11h4"/>',
    bookmark: '<path d="M7 4.5h10a1 1 0 0 1 1 1V20l-6-4-6 4V5.5a1 1 0 0 1 1-1Z"/>',
    comment: '<path d="M4.5 6.2A2.2 2.2 0 0 1 6.7 4h10.6a2.2 2.2 0 0 1 2.2 2.2v7.6a2.2 2.2 0 0 1-2.2 2.2H10l-4.3 3.4V16H6.7a2.2 2.2 0 0 1-2.2-2.2V6.2Z"/><path d="M8 8.6h8M8 11.8h5.4"/>',
    about: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.8v.2"/>',
    search: '<circle cx="10.8" cy="10.8" r="6.8"/><path d="m16 16 4.6 4.6"/>',
    refresh: '<path d="M20 11a8 8 0 0 0-14.7-4.5L4 8M4 4v4h4M4 13a8 8 0 0 0 14.7 4.5L20 16M20 20v-4h-4"/>',
    sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2.8v2M12 19.2v2M4.9 4.9 6.3 6.3M17.7 17.7l1.4 1.4M2.8 12h2M19.2 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    moon: '<path d="M20.4 14.3A8.7 8.7 0 0 1 9.7 3.6a8.7 8.7 0 1 0 10.7 10.7Z"/>',
    arrowRight: '<path d="M5 12h14M13 6l6 6-6 6"/>',
    arrowLeft: '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    arrowUpRight: '<path d="M7 17 17 7M8 7h9v9"/>',
    chevronRight: '<path d="m9 5 7 7-7 7"/>',
    chevronDown: '<path d="m6 9 6 6 6-6"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
    calendar: '<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M7.5 3v4M16.5 3v4M3.5 10h17"/>',
    external: '<path d="M14 4h6v6M20 4l-9 9M10 5H5a1 1 0 0 0-1 1v13a1 1 0 0 0 1 1h13a1 1 0 0 0 1-1v-5"/>',
    building: '<path d="M4 21h16M6 21V7l6-3 6 3v14M9 10h1M14 10h1M9 14h1M14 14h1M10 21v-3h4v3"/>',
    sparkles: '<path d="m12 3 1.6 4.7L18 9.3l-4.4 1.6L12 15.6l-1.6-4.7L6 9.3l4.4-1.6L12 3ZM19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8L19 15ZM5 3l.7 1.8L7.5 5.5 5.7 6.2 5 8l-.7-1.8L2.5 5.5l1.8-.7L5 3Z"/>',
    quote: '<path d="M9.5 11H5.8C6 8.5 7.4 7 10 6v2.3c-1.4.5-2.1 1.3-2.2 2.7h1.7v5h-4v-5ZM19.5 11h-3.7c.2-2.5 1.6-4 4.2-5v2.3c-1.4.5-2.1 1.3-2.2 2.7h1.7v5h-4v-5Z"/>',
    copy: '<rect x="8" y="8" width="11" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h2"/>',
    link: '<path d="M10 13.5a4 4 0 0 0 5.6.2l2.3-2.3a4 4 0 0 0-5.6-5.6l-1.3 1.3M14 10.5a4 4 0 0 0-5.6-.2l-2.3 2.3a4 4 0 1 0 5.6 5.6l1.3-1.3"/>',
    check: '<path d="m5 12.5 4.3 4.3L19 7"/>',
    close: '<path d="M6 6l12 12M18 6 6 18"/>',
    filter: '<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/>',
    shield: '<path d="M12 3 4.5 6v5.3c0 4.3 3 7.9 7.5 9.7 4.5-1.8 7.5-5.4 7.5-9.7V6L12 3Z"/><path d="m8.8 12 2.2 2.2 4.2-4.4"/>',
    book: '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5v-15ZM4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5M8 7.5h8M8 11h5"/>',
    flask: '<path d="M9 3h6M10 3v6.2L4.8 18a2 2 0 0 0 1.7 3h11a2 2 0 0 0 1.7-3L14 9.2V3M7.5 15h9"/>',
    code: '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
    github: '<path d="M9 19c-4 1.2-4-2-6-2.5M15 21v-3.4c0-1 .1-1.4-.5-2 2.8-.3 5.7-1.3 5.7-6a4.7 4.7 0 0 0-1.3-3.3c.1-1 .2-2.3-.2-3.3 0 0-1.3-.4-4.4 1.6a12 12 0 0 0-6.1 0C4.1 2.5 2.8 3 2.8 3c-.4 1-.3 2.3-.2 3.3A4.7 4.7 0 0 0 1.3 9.6c0 4.7 2.9 5.7 5.7 6-.6.6-.6 1.2-.5 2V21"/>',
    layers: '<path d="m12 3 9 5-9 5-9-5 9-5ZM3 12l9 5 9-5M3 16l9 5 9-5"/>',
    flame: '<path d="M5.5 19v-5.5M12 19V5.5M18.5 19V9.8"/>',
    protein: '<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="17" r="2.2"/><circle cx="19" cy="17" r="2.2"/><path d="m10.7 6.9-4.3 8.1M13.3 6.9l4.3 8.1M7.3 17h9.4"/>',
    dna: '<path d="M7 3c9 4.5 9 13.5 0 18M17 3c-9 4.5-9 13.5 0 18M8.5 7H15M7 11h10M8.5 15H15"/>',
    cell: '<circle cx="12" cy="12" r="8.2"/><circle cx="12.5" cy="11.5" r="2.6"/><path d="M5.8 8.5c1.8-.5 3.2.2 4 1M14.5 17.5c.2-1.7 1-2.5 3-2.8"/>',
    pill: '<path d="M10.2 4.8a4.2 4.2 0 0 1 6 6l-5.4 5.4a4.2 4.2 0 1 1-6-6l5.4-5.4ZM7.6 13.4l3.4 3.4"/>',
    drop: '<path d="M12 3.2c3.4 4 6.7 7.2 6.7 11a6.7 6.7 0 0 1-13.4 0c0-3.8 3.3-7 6.7-11Z"/><path d="M8.5 14.3c0 2 1.3 3.2 3.2 3.5"/>',
    scan: '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16M7 12h10M12 7v10"/>',
    pathology: '<rect x="4" y="5" width="16" height="14" rx="3"/><circle cx="9.5" cy="10" r="1.5"/><circle cx="14.5" cy="10" r="1.5"/><circle cx="11.5" cy="14.5" r="1.6"/><path d="M11.5 14.5c1-.2 1.8-.9 2.5-2"/>',
    pulse: '<path d="M2.5 12h4l2.2-6 3.7 12 2.6-8 1.7 2h4.8"/>',
    target: '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.8"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
    twin: '<path d="M12 3 4.5 7.2v9.6L12 21l7.5-4.2V7.2L12 3ZM4.5 7.2 12 11.5l7.5-4.3M12 11.5V21"/><path d="M8 10v3.2M10 15.5v2" opacity=".65"/>',
    spark: '<path d="M12 2.8c.5 5.2 3.6 8.2 8.5 9.2-4.9 1-8 4-8.5 9.2-.5-5.2-3.6-8.2-8.5-9.2 4.9-1 8-4 8.5-9.2Z"/><path d="M19 3v3M17.5 4.5h3" opacity=".8"/>',
    trial: '<rect x="5" y="4.5" width="14" height="16.5" rx="3"/><path d="M9 4.5V3.3c0-.5.4-.8.8-.8h4.4c.4 0 .8.3.8.8v1.2M8.5 11l2 2 4-4M8.5 16h7"/>'
    , globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.5 3.9 5.5 3.9 9s-1.3 6.5-3.9 9c-2.6-2.5-3.9-5.5-3.9-9s1.3-6.5 3.9-9Z"/>'
    , info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.8v.2"/>'
  };

  function icon(name, size = 18) {
    const body = ICONS[name] || ICONS.sparkles;
    return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${body}</svg>`;
  }

  /* ============================================================
     Small utilities
     ============================================================ */
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const ESC_MAP = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
  const esc = (value) => String(value ?? '').replace(/[&<>"']/g, (c) => ESC_MAP[c]);
  const num = (value) => new Intl.NumberFormat('zh-CN').format(Number(value) || 0);
  const pad2 = (n) => String(n).padStart(2, '0');
  const safeColor = (value) => /^#[0-9a-f]{6}$/i.test(String(value || '')) ? value : '#0a7cff';
  function safeUrl(value) {
    try {
      const u = new URL(String(value || ''));
      return (u.protocol === 'https:' || u.protocol === 'http:') ? u.href : '#';
    } catch (_) { return '#'; }
  }
  function hashForItem(id) { return `#/item/${encodeURIComponent(id)}`; }
  function formatDate(value, long = false) {
    const d = new Date(value);
    if (Number.isNaN(d.getTime())) return '';
    return new Intl.DateTimeFormat('zh-CN', long
      ? { timeZone: 'Asia/Shanghai', year: 'numeric', month: 'long', day: 'numeric' }
      : { timeZone: 'Asia/Shanghai', month: 'short', day: 'numeric' }).format(d);
  }
  function formatDateTime(value) {
    const d = new Date(value);
    if (Number.isNaN(d.getTime())) return '';
    return new Intl.DateTimeFormat('zh-CN', { timeZone: 'Asia/Shanghai', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit', hour12: false }).format(d);
  }
  function timeAgo(value) {
    const d = new Date(value);
    if (Number.isNaN(d.getTime())) return '';
    const diff = Date.now() - d.getTime();
    if (diff < -120000) return formatDate(value);
    const mins = Math.max(0, Math.floor(diff / 60000));
    if (mins < 1) return '刚刚';
    if (mins < 60) return `${mins} 分钟前`;
    const hrs = Math.floor(mins / 60);
    if (hrs < 24) return `${hrs} 小时前`;
    const days = Math.floor(hrs / 24);
    if (days < 7) return `${days} 天前`;
    return formatDate(value);
  }
  function shortSourceName(name) {
    const map = {
      'PubMed 期刊论文': 'PubMed', 'medRxiv 预印本': 'medRxiv', 'bioRxiv 预印本': 'bioRxiv',
      'arXiv 预印本': 'arXiv', 'ClinicalTrials.gov 在研试验': 'ClinicalTrials', 'Nature Medicine': 'Nature Medicine',
      'Nature Biotechnology': 'Nature Biotech', 'npj Digital Medicine': 'npj Digital Med',
      'Nature Biomedical Engineering': 'Nature Biomed Eng', 'Nature Machine Intelligence': 'Nature Mach Intell',
      'OpenAlex 学术索引': 'OpenAlex', 'Europe PMC 文献索引': 'Europe PMC', '世界卫生组织 · 新闻': 'WHO',
      '美国 FDA · 新闻稿': 'FDA', 'Medical Xpress': 'Medical Xpress', 'STAT News': 'STAT',
      'GitHub 精选生物医学 AI 项目': 'GitHub', 'Microsoft Research · 研究博客': 'Microsoft Research',
      'Hugging Face · 博客': 'Hugging Face', 'OpenAI · 新闻': 'OpenAI',
      '高水平会议论文（OpenAlex）': '高水平会议', 'Google DeepMind · 研究博客': 'DeepMind',
      'Google Research · 研究博客': 'Google Research', '量子位 · QbitAI': '量子位',
      'Berkeley AI Research · 博客': 'BAIR', 'Ars Technica · AI': 'Ars Technica',
      'The Verge · AI': 'The Verge', 'TechCrunch · AI': 'TechCrunch', 'The Decoder · AI': 'The Decoder', 'Science · News': 'Science News'
      , 'NVIDIA Blog': 'NVIDIA', 'AWS Machine Learning Blog': 'AWS ML', 'GitHub Blog · AI & ML': 'GitHub Blog',
      'Mistral AI · News': 'Mistral AI', 'MIT Technology Review · AI': 'MIT Tech Review',
      'Simon Willison · 博客': 'Simon Willison', 'Import AI · 通讯': 'Import AI', 'Latent Space': 'Latent Space'
      , 'Nature Methods': 'Nature Methods', 'Nature Genetics': 'Nature Genetics', 'Nature Neuroscience': 'Nature Neuroscience',
      'Nature Chemical Biology': 'Nat Chem Biol', 'New England Journal of Medicine': 'NEJM', 'Lancet Digital Health': 'Lancet Digital',
      'Nature Communications': 'Nat Commun', 'Nature Computational Science': 'Nat Comput Sci', 'Communications Biology': 'Commun Biol',
      'PLOS Computational Biology': 'PLOS Comp Bio', 'PLOS Biology': 'PLOS Biology',
      'bioRxiv · Bioinformatics': 'bioRxiv Bioinformatics', 'bioRxiv · Synthetic Biology': 'bioRxiv SynBio',
      'bioRxiv · Neuroscience': 'bioRxiv Neuro', 'bioRxiv · Genomics': 'bioRxiv Genomics',
      'bioRxiv · Systems Biology': 'bioRxiv Systems', 'bioRxiv · Cell Biology': 'bioRxiv Cell',
      'bioRxiv · Immunology': 'bioRxiv Immunology', 'bioRxiv · Cancer Biology': 'bioRxiv Cancer',
      'medRxiv · Health Informatics': 'medRxiv Health', 'ScienceDaily · Biochemistry': 'ScienceDaily',
      'Endpoints News': 'Endpoints', 'GEN · Genetic Engineering & Biotechnology News': 'GEN', 'BioPharma Dive': 'BioPharma Dive',
      'The Scientist': 'The Scientist', 'MIT Technology Review · Biotechnology': 'MIT Tech Biotech'
      , '微信公众号 · 机器之心': '机器之心（公众号）', '微信公众号 · 量子位': '量子位（公众号）', '微信公众号 · 新智元': '新智元（公众号）',
      '微信公众号 · PaperWeekly': 'PaperWeekly（公众号）', '微信公众号 · 集智俱乐部': '集智俱乐部（公众号）',
      '微信公众号 · 我爱计算机视觉': '我爱计算机视觉（公众号）', '微信公众号 · 夕小瑶科技说': '夕小瑶科技说（公众号）',
      '微信公众号 · 腾讯技术工程': '腾讯技术工程', '微信公众号 · 字节跳动技术团队': '字节跳动技术',
      '微信公众号 · 阿里技术': '阿里技术', '微信公众号 · 小米技术': '小米技术', '微信公众号 · Datawhale': 'Datawhale',
      '微信公众号 · 上海器审': '上海器审', '微信公众号 · 阿司匹林42195米': '阿司匹林42195米', '微信公众号 · 胡大一大夫': '胡大一大夫'
    };
    return map[name] || String(name || '').replace(/ 预印本$| 期刊论文$| 在研试验$/, '');
  }
  function sourceKindLabel(kind) {
    return {
      literature_index: '同行评议文献索引', preprint_server: '预印本服务器', trial_registry: '在研临床试验登记',
      journal_feed: '期刊官方 RSS', journal: '期刊', news_feed: '机构 / 媒体新闻源',
      code_repository: 'GitHub 开源代码', institution_blog: '机构研究博客', conference_index: '会议论文索引'
      , tech_media: 'AI / 科技媒体', health_media: '医疗健康资讯', science_news: '科学资讯', independent_blog: '独立博客'
      , wechat_mp: '微信公众号（公开 RSS 镜像）'
    }[kind] || '公开信源';
  }
  function typeLabel(item) {
    return { paper: '期刊论文', preprint: '预印本', trial: '在研试验', news: '新闻动态', repository: '开源项目' }[item.item_type] || '研究记录';
  }
  function typeIcon(item) {
    return { paper: 'book', preprint: 'flask', trial: 'trial', news: 'daily', repository: 'code' }[item.item_type] || 'book';
  }
  function trendBadge(item) {
    if (item.trend === 'new') return '<span class="trend-badge new">NEW</span>';
    if (item.trend === 'up') return '<span class="trend-badge up">↑ 上升</span>';
    if (item.trend === 'down') return '<span class="trend-badge down">↓ 回落</span>';
    return '';
  }
  function shortAuthors(authors, max = 2) {
    const list = Array.isArray(authors) ? authors.filter(Boolean) : [];
    if (!list.length) return '';
    return list.slice(0, max).join(' · ') + (list.length > max ? ' 等' : '');
  }
  function localLikeName(value) { return String(value || '').replace(/\s+/g, ' ').trim(); }

  /* ============================================================
     Application state
     ============================================================ */
  const state = {
    meta: null, items: [], itemMap: new Map(), digests: [], digest: null,
    trackMap: {}, archiveCache: new Map(),
    route: { name: 'loading' }, currentHash: '#/', previousHash: null, returnState: null,
    loading: true, error: null, reloading: false, polling: false, pollTimer: null,
    digestData: null, digestTarget: null, digestLoading: false, digestError: null, digestReq: 0,
    bookmarks: new Set(), bookmarkOrder: [], watch: {}, unreadOnly: false, watchLimit: 12,
    filters: {
      homeMode: 'featured', allType: 'all', allSort: 'latest', allTopic: 'all', allLimit: 12,
      topicType: 'all', topicSort: 'latest', topicLimit: 10, layer: 'all'
    },
    searchOpen: false, searchQuery: '', lastFocus: null,
    details: new Map(), detailBuckets: new Map(), abstracts: new Map(), abstractBuckets: new Map(),
    searchExtras: null, searchExtrasLoading: false, searchExtrasError: '',
    hot: null, hotLoading: false, hotError: '',
    dailyView: 'timeline', calendarMonth: '',
    weeklyIndex: null, weeklyData: null, weeklyLoading: false, weeklyError: '', weeklyReq: 0
  };
  const memCache = new Map();
  let idbPromise = null;
  const IDB_NAME = 'ai4s-radar-v2', IDB_STORE = 'kv';
  function openCacheDB() {
    if (!('indexedDB' in window)) return Promise.resolve(null);
    if (!idbPromise) idbPromise = new Promise((resolve) => {
      try {
        const request = indexedDB.open(IDB_NAME, 1);
        request.onupgradeneeded = () => { const db = request.result; if (!db.objectStoreNames.contains(IDB_STORE)) db.createObjectStore(IDB_STORE); };
        request.onsuccess = () => resolve(request.result); request.onerror = () => resolve(null);
      } catch (_) { resolve(null); }
    });
    return idbPromise;
  }
  async function idbGet(key) {
    try {
      const db = await openCacheDB(); if (!db) return null;
      return await new Promise((resolve) => { const req = db.transaction(IDB_STORE, 'readonly').objectStore(IDB_STORE).get(key); req.onsuccess = () => resolve(req.result ?? null); req.onerror = () => resolve(null); });
    } catch (_) { return null; }
  }
  async function idbSet(key, value) {
    try {
      const db = await openCacheDB(); if (!db) return;
      await new Promise((resolve) => { const tx = db.transaction(IDB_STORE, 'readwrite'); tx.objectStore(IDB_STORE).put(value, key); tx.oncomplete = () => resolve(); tx.onerror = () => resolve(); tx.onabort = () => resolve(); });
    } catch (_) {}
  }
  async function cleanupOldCache(version) {
    try {
      const db = await openCacheDB(); if (!db) return;
      const req = db.transaction(IDB_STORE, 'readwrite').objectStore(IDB_STORE).openCursor();
      req.onsuccess = () => { const cursor = req.result; if (!cursor) return; const key = String(cursor.key); if (key.startsWith('ai4s:v2:') && key.includes('?v=') && !key.includes('?v=' + encodeURIComponent(version))) cursor.delete(); cursor.continue(); };
    } catch (_) {}
  }

  // 收藏只保存稳定 ID。写入失败时保留上一次成功的状态，避免误报。
  const BOOKMARK_KEY = 'ai4s-bookmarks-v1';
  function readBookmarks() {
    const raw = localStorage.getItem(BOOKMARK_KEY);
    if (!raw) return [];
    let rows;
    try { rows = JSON.parse(raw); } catch (_) { return []; }
    return Array.isArray(rows) ? [...new Set(rows.filter(id => typeof id === 'string' && id.trim()))] : [];
  }
  function applyBookmarks(rows) {
    state.bookmarkOrder = rows;
    state.bookmarks = new Set(rows);
  }
  function loadBookmarks() {
    try { applyBookmarks(readBookmarks()); } catch (_) { /* 禁用存储时仍可浏览 */ }
  }
  function updateBookmarkCount() {
    const count = $('#bookmark-count');
    if (!count) return;
    count.textContent = String(state.bookmarks.size);
    count.hidden = state.bookmarks.size === 0;
  }
  function syncBookmarkButtons() {
    updateBookmarkCount();
    for (const button of $$('[data-action="bookmark"]')) {
      const active = state.bookmarks.has(button.dataset.id);
      if (button.getAttribute('aria-pressed') === String(active)) continue;
      const action = active ? '取消收藏' : '收藏';
      const label = button.getAttribute('aria-label') || '';
      const title = label.includes('：') ? label.substring(label.indexOf('：') + 1) : '';
      button.classList.toggle('active', active);
      button.setAttribute('aria-pressed', String(active));
      button.setAttribute('aria-label', title ? action + '：' + title : action);
      button.title = action;
      const text = $('.bookmark-label', button);
      if (text) text.textContent = active ? '已收藏' : '收藏';
    }
  }
  function bookmarkItem(id) {
    return state.details.get(id) || state.itemMap.get(id);
  }
  async function ensureBookmarks() {
    const missing = state.bookmarkOrder.filter(id => !bookmarkItem(id));
    if (!missing.length) return;
    // 少量收藏按分片读取，大清单用单个索引，避免并发成百上千个请求。
    if (missing.length > 8) {
      await ensureLibrary();
      return;
    }
    await Promise.allSettled(missing.map(ensureDetail));
  }
  function bookmarkRows(card) {
    return state.bookmarkOrder.map(id => {
      const item = bookmarkItem(id);
      if (item) return card(item);
      return `<div class="missing-bookmark"><span>当前快照暂未载入这条收藏 · ${esc(id)}</span>
        <button type="button" class="btn btn-sm" data-action="retry-bookmarks">重试</button>
        <button type="button" class="btn btn-sm" data-action="bookmark" aria-pressed="true" data-id="${esc(id)}">取消收藏</button></div>`;
    }).join('');
  }
  async function refreshBookmarks(focusIndex = -1) {
    syncBookmarkButtons();
    if (!state.meta || state.route.name !== 'bookmarks') return;
    const route = state.route;
    try { await ensureBookmarks(); } catch (_) { toast('收藏读取失败，已保留本机记录'); }
    if (state.route !== route || parseHash().name !== 'bookmarks') return;
    render({ silent: true });
    if (focusIndex >= 0) {
      const buttons = $$('#view [data-action="bookmark"]');
      (buttons[Math.min(focusIndex, buttons.length - 1)] || $('#view a'))?.focus({ preventScroll: true });
    }
  }
  function toggleBookmark(button) {
    const id = button.dataset.id;
    if (!id) return;
    const index = state.route.name === 'bookmarks' ? state.bookmarkOrder.indexOf(id) : -1;
    const add = button.getAttribute('aria-pressed') !== 'true';
    try {
      const next = readBookmarks().filter(key => key !== id);
      if (add) next.unshift(id);
      localStorage.setItem(BOOKMARK_KEY, JSON.stringify(next));
      applyBookmarks(next);
    } catch (_) {
      toast('本机存储不可用或空间不足，收藏未更改');
      return;
    }
    toast(add ? '已加入收藏' : '已取消收藏', 'bookmark');
    refreshBookmarks(index);
  }
  function reloadBookmarks() {
    const old = state.bookmarkOrder;
    loadBookmarks();
    if (old.length !== state.bookmarkOrder.length || old.some((id, i) => id !== state.bookmarkOrder[i])) refreshBookmarks();
  }
  window.addEventListener('storage', event => {
    if (event.key === BOOKMARK_KEY || event.key === null) reloadBookmarks();
  });
  window.addEventListener('pageshow', event => { if (event.persisted) reloadBookmarks(); });

  // 只在同一个详情目标上持续停留才预读。卡片内的书签、摘要、分类链接各自独立。
  function itemTarget(target) {
    if (!(target instanceof Element) || target.closest('button, input, summary, select, textarea, [contenteditable], [data-action]')) return '';
    const el = target.closest('a, [data-href]');
    const raw = el?.getAttribute('href') || el?.dataset.href || '';
    return raw.startsWith('#/item/') ? raw.slice(7) : '';
  }
  function bindIntent() {
    let timer, hovered = '';
    function cancel() { clearTimeout(timer); hovered = ''; }
    function request(id) {
      if (!id || !state.meta || document.hidden || navigator.connection?.saveData || navigator.connection?.effectiveType?.includes('2g')) return;
      try { ensureDetail(decodeURIComponent(id)).catch(() => {}); } catch (_) { /* 非法链接交由路由处理 */ }
    }
    function schedule(event) {
      const id = itemTarget(event.target);
      if (event.pointerType === 'touch' || id === hovered) return;
      cancel();
      if (!id) return;
      hovered = id;
      timer = setTimeout(() => {
        if (event.target.isConnected && hovered === id) request(id);
      }, 160);
    }
    document.addEventListener('pointerover', schedule, { passive: true });
    document.addEventListener('pointerout', e => {
      if (hovered && itemTarget(e.relatedTarget) !== hovered) cancel();
    }, { passive: true });
    document.addEventListener('pointerdown', e => {
      cancel();
      if (e.button === 0 && e.pointerType !== 'touch') request(itemTarget(e.target));
    }, { passive: true });
    document.addEventListener('focusin', e => { if (e.target.matches(':focus-visible') && !(e.target.closest('#view') && state.restoring)) schedule(e); });
    document.addEventListener('focusout', cancel);
    document.addEventListener('pointercancel', cancel);
    document.addEventListener('visibilitychange', cancel);
    window.addEventListener('hashchange', cancel);
    window.addEventListener('pagehide', cancel);
    // 鼠标中键在卡片空白区会被浏览器的自动滚动接管。真实链接保留原生行为。
    document.addEventListener('mousedown', e => {
      if (e.button === 1 && !e.target.closest('a, button, input, textarea, select, summary, [contenteditable], .feed-abstract, .card-abstract') &&
          e.target.closest('[data-href], [data-external]')) e.preventDefault();
    });
    document.addEventListener('auxclick', e => { if (e.button === 1) followCard(e); });
  }
  function followCard(event) {
    const target = event.target;
    if (event.defaultPrevented || event.altKey || target.closest('a, button, summary, input, textarea, select, [contenteditable], .feed-abstract, .card-abstract')) return;
    const card = target.closest('[data-href], [data-external]');
    const selection = window.getSelection();
    if (!card || (selection && !selection.isCollapsed && card.contains(selection.anchorNode))) return;
    const href = card.dataset.href || safeUrl(card.dataset.external);
    if (!href || href === '#') return;
    if (card.dataset.external || event.button === 1 || event.ctrlKey || event.metaKey || event.shiftKey) {
      window.open(href, '_blank', 'noopener,noreferrer');
    } else if (event.button === 0) {
      if (state.searchOpen) closeSearch(false);
      location.hash = href;
    }
  }

  // 返回信息与浏览器历史条目绑定。刷新详情仍可回到入口，直达链接不会借用别的列表。
  function rememberListPosition(event) {
    if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.shiftKey || event.altKey || event.metaKey || !itemTarget(event.target)) return;
    if (state.route.name === 'detail') {
      state.returnState = history.state?.radarOrigin || state.returnState;
      return;
    }
    const selection = window.getSelection();
    if (selection && !selection.isCollapsed && !event.target.closest('a')) return;
    const saved = {
      hash: location.hash || '#/', scrollY: Math.round(window.scrollY), filters: { ...state.filters },
      page: state.list?.page, unreadOnly: state.unreadOnly, watchLimit: state.watchLimit,
      target: itemTarget(event.target), rails: $$('[data-edge-scroll]').map(el => el.scrollLeft)
    };
    state.returnState = saved;
    try { history.replaceState({ ...history.state, radarList: saved }, ''); } catch (_) { /* 保留内存中的返回位置 */ }
  }
  function enterRoute(previous, next) {
    const entry = history.state;
    if (next.name === 'detail') {
      const saved = entry?.radarOrigin || state.returnState;
      if (saved && !entry?.radarOrigin) {
        const depth = previous.name === 'detail' ? (saved.depth || 1) + 1 : 1;
        state.returnState = { ...saved, depth };
        try { history.replaceState({ ...entry, radarOrigin: state.returnState }, ''); } catch (_) { /* 仍可通过列表地址返回 */ }
      } else state.returnState = saved;
      return null;
    }
    const saved = entry?.radarList || (previous.name === 'detail' && state.returnState);
    state.returnState = null;
    if (!saved || saved.hash !== (location.hash || '#/')) return null;
    Object.assign(state.filters, saved.filters);
    if (saved.watchLimit) { state.unreadOnly = saved.unreadOnly; state.watchLimit = saved.watchLimit; }
    return saved;
  }
  function backToList() {
    const saved = history.state?.radarOrigin;
    if (saved?.depth && saved.depth < history.length) history.go(-saved.depth);
    else location.hash = state.returnState?.hash || '#/';
  }
  function restorePosition(saved) {
    const route = state.route;
    function place() {
      if (state.route !== route || saved.hash !== (location.hash || '#/')) return;
      scrollInstant(saved.scrollY);
      $$('[data-edge-scroll]').forEach((el, i) => { if (saved.rails?.[i]) el.scrollLeft = saved.rails[i]; });
    }
    place();
    requestAnimationFrame(() => {
      place();
      if (state.route !== route || document.activeElement !== document.body) return;
      const link = $$('#view a[href^="#/item/"]').find(el => itemTarget(el) === saved.target && el.getBoundingClientRect().bottom > 0 && el.getBoundingClientRect().top < innerHeight);
      state.restoring = true;
      link?.focus({ preventScroll: true });
      state.restoring = false;
    });
  }

  function currentTheme() { return document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light'; }
  function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
    const meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', theme === 'dark' ? '#101620' : '#ffffff');
    syncCommentTheme();
  }
  function toggleTheme() {
    const next = currentTheme() === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('ai4s-theme', next); localStorage.setItem('shokax-color-scheme', next); } catch (_) {}
    applyTheme(next);
    if (state.meta) updateChrome();
    toast(next === 'dark' ? '已切换至深色外观' : '已切换至浅色外观', next === 'dark' ? 'moon' : 'sun');
  }
  function trackOf(id) {
    return state.trackMap[id] || { id: id || 'unknown', num: '–', short: '其他方向', name: '其他方向', layer: 'care', icon: 'sparkles', accent: '#0a7cff', accent2: '#55b8ff', description: '' };
  }
  function trackVars(track) {
    return `--tc:${safeColor(track && track.accent)};--tc2:${safeColor(track && track.accent2)}`;
  }
  function layerOf(id) {
    return (state.meta && state.meta.layers || []).find((l) => l.id === id) || { name: '', num: '' };
  }
  function bookmarked(id) { return state.bookmarks.has(id); }
  function bookmarkBtn(item) {
    const active = bookmarked(item.id);
    const title = esc(String(item.title || '').slice(0, 90));
    const label = `${active ? '取消收藏' : '收藏'}：${title}`;
    return `<button type="button" class="bookmark-btn${active ? ' active' : ''}" data-action="bookmark" data-id="${esc(item.id)}" aria-label="${label}" aria-pressed="${active}" title="${active ? '取消收藏' : '收藏'}">${icon('bookmark', 17)}</button>`;
  }
  function detailBookmarkBtn(item) {
    const active = bookmarked(item.id);
    return `<button type="button" class="btn btn-secondary detail-bookmark${active ? ' active' : ''}" data-action="bookmark" data-id="${esc(item.id)}" aria-pressed="${active}">${icon('bookmark', 15)}<span class="bookmark-label">${active ? '已收藏' : '收藏'}</span></button>`;
  }
  function heatOrb(item, cls = '') {
    const track = trackOf(item.topic_id);
    const h = Math.max(0, Math.min(100, Number(item.heat) || 0));
    const c = 2 * Math.PI * 18.5;
    const dash = (c * (1 - h / 100)).toFixed(2);
    return `<div class="heat-orb ${cls}" style="${trackVars(track)}" title="站内热度 ${Math.round(h)} / 100：证据、主题相关性与时效性" aria-label="热度指数 ${Math.round(h)}"><span class="heat-orb-visual"><svg viewBox="0 0 46 46" aria-hidden="true"><circle class="ring-bg" cx="23" cy="23" r="18.5" stroke-width="3.6" fill="none"/><circle class="ring-fg" cx="23" cy="23" r="18.5" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-dasharray="${c.toFixed(2)}" stroke-dashoffset="${dash}"/></svg><strong>${Math.round(h)}</strong></span><small>热度</small></div>`;
  }
  function topicTag(track) {
    return `<span class="topic-tag" style="${trackVars(track)}"><span class="dot"></span>${esc(track.num)} · ${esc(track.short || track.name)}</span>`;
  }
  function byLatest(a, b) { return String(b.published_at || '').localeCompare(String(a.published_at || '')); }
  function byHeat(a, b) { return (Number(b.heat) || 0) - (Number(a.heat) || 0) || (Number(b.editorial_score) || 0) - (Number(a.editorial_score) || 0); }
  function byScore(a, b) { return (Number(b.editorial_score) || 0) - (Number(a.editorial_score) || 0) || byLatest(a, b); }
  function hotPool() {
    // Only AI-centric records that cleared an editorial gate compete for the
    // heat board. A passing mention of machine learning in a review should not
    // outrank a paper whose main contribution is an AI method.
    const eligible = state.items.filter((i) => i.item_type !== 'news' && i.item_type !== 'repository' && (i.featured || (Number(i.ai_relevance) >= 68 && Number(i.editorial_score) >= 68)));
    return eligible.sort(byHeat);
  }
  function pickDiverse(items, n, sorter = byScore) {
    const sorted = items.slice().sort(sorter);
    const out = [], used = new Set(), topics = new Set();
    for (const item of sorted) {
      if (out.length >= n) break;
      if (!topics.has(item.topic_id)) { out.push(item); used.add(item.id); topics.add(item.topic_id); }
    }
    for (const item of sorted) {
      if (out.length >= n) break;
      if (!used.has(item.id)) { out.push(item); used.add(item.id); }
    }
    return out;
  }

  /* ============================================================
     Data loading
     ============================================================ */
  async function firstSnapshot() {
    const early = window.radarBoot;
    delete window.radarBoot;
    const data = (early && await early) || await fetchJSON('./data/home.json');
    try { sessionStorage.setItem('ai4s-boot', '1'); } catch (_) {}
    return data;
  }
  async function fetchJSON(path, { cacheMode = 'no-store' } = {}) {
    const response = await fetch(path, { cache: cacheMode, signal: AbortSignal.timeout?.(15000) });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return response.json();
  }
  const pendingFetches = new Map();
  async function fetchVersioned(path, version) {
    const key = version + ':' + path;
    if (pendingFetches.has(key)) return pendingFetches.get(key);
    const pending = readVersioned(path, version);
    pendingFetches.set(key, pending);
    try { return await pending; } finally { pendingFetches.delete(key); }
  }
  async function readVersioned(path, version) {
    const url = path + (path.includes('?') ? '&' : '?') + 'v=' + encodeURIComponent(version || '');
    const key = 'ai4s:v2:' + url;
    if (memCache.has(key)) return memCache.get(key);
    const cached = await idbGet(key);
    if (cached !== null && cached !== undefined) { memCache.set(key, cached); return cached; }
    const response = await fetch(url, { cache: 'default', signal: AbortSignal.timeout?.(15000) });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    if (data?.version && typeof data.version === 'string' && data.version.startsWith('v2-') && data.version !== version) {
      throw new Error('目录正在更新，请稍后重试');
    }
    memCache.set(key, data); idbSet(key, data);
    return data;
  }
  async function ensureDetail(id) {
    if (!/^[a-z0-9_-]{2,128}$/i.test(id)) return null;
    const epoch = state.details;
    if (state.details.has(id)) return state.details.get(id);
    state.detailPromises = state.detailPromises || new Map();
    if (state.detailPromises.has(id)) return state.detailPromises.get(id);
    const bucket = (String(id).slice(-2) || '00').toLowerCase();
    const promise = (async () => {
      const base = state.meta?.storage?.details_base || './data/details';
      const version = state.meta?.site?.data_version || '';
      if (!state.detailBuckets.has(bucket)) {
        const data = await fetchVersioned(`${base}/${bucket}.json`, version);
        if (epoch !== state.details) return null;
        state.detailBuckets.set(bucket, data);
        for (const [key, value] of Object.entries(data || {})) state.details.set(key, value);
      }
      return state.details.get(id) || null;
    })();
    state.detailPromises.set(id, promise);
    try { return await promise; } finally { if (state.detailPromises.get(id) === promise) state.detailPromises.delete(id); }
  }
  async function ensureAbstract(id) {
    if (state.abstracts.has(id)) return state.abstracts.get(id);
    const bucket = (String(id).slice(-2) || '00').toLowerCase();
    const base = state.meta?.storage?.abstracts_base || './data/abstracts';
    const version = state.meta?.site?.data_version || '';
    if (!state.abstractBuckets.has(bucket)) {
      const data = await fetchVersioned(`${base}/${bucket}.json`, version); state.abstractBuckets.set(bucket, data);
      for (const [key, value] of Object.entries(data || {})) state.abstracts.set(key, value);
    }
    return state.abstracts.get(id) || '';
  }
  function decodeEntities(text) {
    const value = String(text || '');
    if (!/&(?:#x?[0-9a-f]+|[a-z]+);/i.test(value)) return value;
    const box = document.createElement('textarea'); box.innerHTML = value; return box.value;
  }
  async function loadHotData() {
    if (state.hot || state.hotLoading) return;
    state.hotLoading = true; state.hotError = '';
    try { state.hot = await fetchVersioned(state.meta?.storage?.hot || './data/hot.json', state.meta?.site?.data_version || ''); }
    catch (err) { state.hotError = err.message || '热点数据加载失败'; }
    finally { state.hotLoading = false; if (state.route.name === 'hot') render({ silent: true }); }
  }

  async function hydrateCurrentDetail() {
    const route = state.route;
    if (route.name === 'bookmarks') { try { await ensureBookmarks(); } catch (_) { toast('收藏索引暂不可用，已保留本机记录'); } return; }
    if (route.name !== 'detail') return;
    const id = route.id;
    state.detailError = '';
    try {
      const full = await ensureDetail(id);
      if (full) state.itemMap.set(id, full);
      else if (state.route === route) state.detailError = '当前快照暂未收录这条记录';
    } catch (_) {
      if (state.route === route) state.detailError = '详情加载失败，请检查网络后重试';
    }
  }
  async function fetchSnapshot(meta) {
    const version = String((meta.site && meta.site.data_version) || '');
    const indexUrl = meta.storage?.library || meta.storage?.index || './data/index.json';
    const [indexData, digests, digest] = await Promise.all([
      fetchVersioned(indexUrl, version), fetchVersioned('./data/digests.json', version), fetchVersioned('./data/digest.json', version)
    ]);
    const items = Array.isArray(indexData) ? indexData : (indexData && Array.isArray(indexData.items) ? indexData.items : null);
    if (!Array.isArray(items)) throw new Error('数据格式异常');
    return { items, digests: Array.isArray(digests) ? digests : [], digest };
  }
  function applySnapshot(meta, payload) {
    const previousVersion = state.meta && state.meta.site && state.meta.site.data_version;
    const nextVersion = meta && meta.site && meta.site.data_version;
    if (previousVersion && previousVersion !== nextVersion) {
      for (const key of memCache.keys()) {
        if (!key.endsWith('v=' + encodeURIComponent(nextVersion))) memCache.delete(key);
      }
      state.detailPromises = new Map(); state.details = new Map(); state.detailBuckets = new Map(); state.abstracts = new Map(); state.abstractBuckets = new Map();
      state.searchExtras = null; state.searchExtrasLoading = false; state.searchExtrasError = '';
      state.hot = null; state.hotLoading = false; state.hotError = '';
    }
    state.preview = Boolean(payload.preview);
    state.recent = payload.recent || null;
    state.meta = meta;
    state.items = payload.items;
    state.itemMap = new Map(payload.items.map((item) => [item.id, item]));
    state.trackMap = {};
    for (const track of meta.tracks || []) state.trackMap[track.id] = track;
    state.digests = payload.digests;
    state.digest = payload.digest;
    state.archiveCache = new Map();
    if (payload.digest && payload.digest.date) state.archiveCache.set(payload.digest.date, payload.digest);
    state.loading = false;
    state.error = null;
    state.digestData = null;
    state.digestError = null;
  }
  const lightRoute = () => ['discover', 'detail', 'bookmarks'].includes(parseHash().name);
  async function loadCachedSnapshot() {
    if (lightRoute()) {
      const cached = await idbGet('ai4s:home');
      if (cached?.meta?.site && cached.items?.length) {
        applySnapshot(cached.meta, cached);
        return true;
      }
    }
    const meta = await idbGet('ai4s:meta');
    if (!meta || !meta.site || !meta.site.data_version) return false;
    try { const payload = await fetchSnapshot(meta); applySnapshot(meta, payload); return true; } catch (_) { return false; }
  }
  let libraryRequest;
  async function ensureLibrary() {
    if (!state.preview) return;
    if (!libraryRequest) {
      libraryRequest = loadData(false, true).finally(() => { libraryRequest = null; });
    }
    return libraryRequest;
  }
  async function loadData(bust = false, full = false) {
    if (!state.meta) state.loading = true;
    try {
      if (!full && lightRoute() && !state.searchOpen) {
        try {
          const home = bust ? await fetchJSON('./data/home.json') : await firstSnapshot();
          if (home?.preview && home.meta?.site && Array.isArray(home.items) &&
              lightRoute() && !state.searchOpen) {
            applySnapshot(home.meta, home);
            idbSet('ai4s:home', home);
            cleanupOldCache(home.meta.site.data_version);
            return;
          }
        } catch (_) { /* Older snapshots may lack home.json. */ }
      }
      const meta = await fetchJSON(bust ? `./data/meta.json?t=${Date.now()}` : './data/meta.json');
      const payload = await fetchSnapshot(meta);
      applySnapshot(meta, payload);
      idbSet('ai4s:meta', meta);
      cleanupOldCache(meta.site?.data_version || '');
    } catch (err) {
      state.loading = false;
      if (!state.meta) state.error = err && err.message ? err.message : String(err);
      throw err;
    }
  }
  function cachedDigest(target) {
    if (state.digest && state.digest.date === target) return state.digest;
    return state.archiveCache.get(target) || null;
  }
  function routeDigestTarget(route) {
    return (route && route.date) || (state.digests[0] && state.digests[0].date) || (state.digest && state.digest.date) || '';
  }
  function prepareDigestForRoute() {
    if (state.route.name !== 'daily') return;
    const target = routeDigestTarget(state.route);
    state.digestTarget = target;
    const cached = cachedDigest(target);
    state.digestData = cached || null;
    state.digestLoading = !cached;
    state.digestError = null;
  }
  async function loadDigestForRoute() {
    if (state.route.name !== 'daily') return;
    const target = state.digestTarget;
    if (!target) { state.digestLoading = false; state.digestError = '暂无日报数据。'; render(); return; }
    const token = ++state.digestReq;
    state.digestLoading = true;
    state.digestError = null;
    try {
      const data = await fetchJSON(`./data/digests/${encodeURIComponent(target)}.json`);
      state.archiveCache.set(target, data);
      if (token !== state.digestReq || state.route.name !== 'daily' || state.digestTarget !== target) return;
      state.digestData = data;
      state.digestLoading = false;
      render();
    } catch (_) {
      if (token !== state.digestReq) return;
      state.digestLoading = false;
      state.digestError = '未能读取这一期日报，可能尚未发布。';
      render();
    }
  }
  async function checkForUpdate() {
    if (!state.meta || state.polling || state.reloading || document.hidden) return false;
    state.polling = true;
    try {
      if (state.route.name === 'detail' || state.searchOpen || window.scrollY > 160 ||
          document.querySelector('[data-action="card-abstract"][aria-expanded="true"]')) return false;
      const stamp = await fetchJSON('./data/version.json').catch(() => null);
      if (stamp?.version && stamp.version === state.meta.site.data_version) return false;
      const meta = await fetchJSON('./data/meta.json');
      const fresh = meta && meta.site && meta.site.data_version;
      const current = state.meta.site && state.meta.site.data_version;
      if (!fresh || fresh === current) return false;
      const payload = await fetchSnapshot(meta);
      if (state.route.name === 'detail' || state.searchOpen || window.scrollY > 160 || document.hidden ||
          document.querySelector('[data-action="card-abstract"][aria-expanded="true"]')) return false;
      applySnapshot(meta, payload);
      idbSet('ai4s:meta', meta);
      cleanupOldCache(fresh);
      if (state.route.name === 'daily') prepareDigestForRoute();
      const typing = document.activeElement && (document.activeElement.matches('input, textarea') || document.activeElement.isContentEditable);
      // Never repaint beneath a reader, an open search sheet, or active typing.
      // The new snapshot is kept in memory and used on the next navigation.
      const defer = state.searchOpen || state.route.name === 'detail' || window.scrollY > 160 || typing;
      if (!defer) render({ silent: true });
      return true;
    } catch (_) {
      return false;
    } finally {
      state.polling = false;
    }
  }
  async function reloadData(manual = true) {
    if (state.reloading) return;
    state.reloading = true;
    const btn = $('#refresh-btn');
    if (btn) btn.classList.add('is-spinning');
    const before = state.meta && state.meta.site && state.meta.site.data_version;
    try {
      await loadData(true);
      await hydrateCurrentDetail();
      prepareDigestForRoute();
      render({ silent: true });
      const after = state.meta && state.meta.site && state.meta.site.data_version;
      if (manual) toast(after && after !== before ? '已获取最新内容' : '当前已是最新内容', 'check');
      if (state.route.name === 'daily' && state.digestLoading) loadDigestForRoute();
    } catch (_) {
      if (manual) toast(state.meta ? '刷新失败，继续显示已加载的数据' : '读取失败，请检查网络后重试', 'info');
      if (!state.meta) render();
    } finally {
      state.reloading = false;
      if (btn) btn.classList.remove('is-spinning');
    }
  }

  /* ============================================================
     Routing
     ============================================================ */
  function parseHash() {
    let raw = location.hash.replace(/^#/, '') || '/';
    const parts = raw.split('?')[0].split('/').filter(Boolean).map(part => { try { return decodeURIComponent(part); } catch (_) { return part; } });
    if (!parts.length) return { name: 'discover' };
    const first = parts[0];
    if (['discover', 'all', 'topics', 'hot', 'watch', 'bookmarks', 'about'].includes(first) && parts.length === 1) return { name: first === 'discover' ? 'discover' : first };
    if (first === 'daily') return { name: 'daily', date: /^\d{4}-\d{2}-\d{2}$/.test(parts[1] || '') ? parts[1] : null };
    if (first === 'weekly') return { name: 'weekly', week: /^\d{4}-W\d{2}$/.test(parts[1] || '') ? parts[1] : null };
    if (first === 'topic' && parts[1]) return { name: 'topic', id: parts[1] };
    if (first === 'item' && parts[1]) return { name: 'detail', id: parts[1] };
    return { name: 'notfound' };
  }
  function scrollInstant(y) {
    const top = Math.max(0, Number(y) || 0);
    try { window.scrollTo({ top, left: 0, behavior: 'instant' }); } catch (_) { window.scrollTo(0, top); }
  }
  async function handleHashChange() {
    if (!state.meta) return;
    const previous = state.route;
    const nextHash = location.hash || '#/';
    const next = parseHash();
    if (state.preview && !lightRoute()) {
      $('#view').setAttribute('aria-busy', 'true');
      try { await ensureLibrary(); }
      catch (_) {
        if ((location.hash || '#/') === nextHash) {
          $('#view').setAttribute('aria-busy', 'false');
          $('#view').innerHTML = errorPage('完整目录加载失败');
          state.route = next;
        }
        return;
      }
      if ((location.hash || '#/') !== nextHash) return;
    }
    const restore = enterRoute(previous, next);
    state.route = next;
    state.currentHash = nextHash;
    if (state.searchOpen) closeSearch(false);
    state.digestReq++;
    if (next.name === 'daily') prepareDigestForRoute(); else { state.digestData = null; state.digestLoading = false; }
    if (next.name === 'weekly') { const target = next.week || ''; if (!state.weeklyData || (target && state.weeklyData.week_id !== target)) state.weeklyData = null; state.weeklyLoading = true; state.weeklyError = ''; } else { state.weeklyReq++; state.weeklyLoading = false; }
    if (next.name === 'bookmarks') {
      try { await ensureBookmarks(); } catch (_) { toast('收藏索引暂不可用，已保留本机记录'); }
      if (state.route !== next || (location.hash || '#/') !== nextHash) return;
    }
    if (next.name === 'detail') {
      state.detailError = '';
      const ready = state.details.get(next.id);
      if (ready) state.itemMap.set(next.id, ready);
      const current = state.itemMap.get(next.id);
      if (!ready) {
        if (!current) {
          $('#view').innerHTML = skeletonPage();
          scrollInstant(0);
        }
        const load = hydrateCurrentDetail();
        if (!current) {
          await load;
          if (state.route !== next || (location.hash || '#/') !== nextHash) return;
        } else {
          load.then(() => {
            if (state.route === next && (location.hash || '#/') === nextHash) render({ silent: true });
          });
        }
      }
    }
    if (restore) {
      render({ silent: true });
      restorePosition(restore);
    } else {
      scrollInstant(0);
      render();
    }
    if (next.name === 'daily' && state.digestLoading) loadDigestForRoute();
    if (next.name === 'weekly') loadWeeklyForRoute();
  }
  function titleForRoute(route) {
    return {
      discover: '首页', all: '全部动态', topics: '研究方向', topic: '方向详情', hot: '热度参考', daily: '每日简报', weekly: '每周周报',
      watch: '研究追踪', bookmarks: '我的收藏', about: '方法与信源', detail: '研究详情', notfound: '未找到页面'
    }[route.name] || 'AI4S Medicine';
  }
  function navKeyForRoute(route) {
    return { discover: 'discover', all: 'all', topics: 'topics', topic: 'topics', hot: 'hot', daily: 'daily', weekly: 'weekly', watch: 'watch', bookmarks: 'bookmarks', about: 'about', detail: '', notfound: '' }[route.name] || '';
  }
  function updateChrome() {
    if (!state.meta) return;
    const route = state.route;
    const title = titleForRoute(route);
    $('#topbar-title').textContent = title;
    const gen = state.meta.site && state.meta.site.generated_at_local || '';
    const dateBits = gen.split(' ');
    $('#topbar-date').textContent = dateBits.length > 1 ? `更新于 ${dateBits[0]} ${dateBits[1]}` : '医学研究雷达';
    const navKey = navKeyForRoute(route);
    $$('.side-link[data-nav]').forEach((el) => {
      const active = el.dataset.nav === navKey;
      el.classList.toggle('active', active);
      if (active) el.setAttribute('aria-current', 'page'); else el.removeAttribute('aria-current');
    });
    const tabKey = route.name === 'all' ? 'discover' : navKey;
    $$('.tab-link[data-nav]').forEach((el) => {
      const active = el.dataset.nav === tabKey;
      el.classList.toggle('active', active);
      if (active) el.setAttribute('aria-current', 'page'); else el.removeAttribute('aria-current');
    });
    const themeBtn = $('#theme-toggle');
    if (themeBtn) {
      const label = currentTheme() === 'dark' ? '切换到浅色外观' : '切换到深色外观';
      themeBtn.setAttribute('aria-label', label);
      themeBtn.setAttribute('title', label);
    }
    const alerts = $('#watch-count');
    if (alerts) {
      const pending = countUnread();
      alerts.hidden = !pending;
      alerts.textContent = String(pending);
    }
    updateBookmarkCount();
    const updated = $('#side-updated');
    if (updated) {
      const st = state.meta.latest_run && state.meta.latest_run.status;
      updated.textContent = st === 'partial' ? `部分信源待恢复 · ${gen || '最近更新'}`
        : st === 'failed' ? `上游短暂异常 · 显示 ${gen || '最近快照'}`
        : `最近更新 · ${gen || '刚刚'} · ${num(state.meta.stats.total)} 条记录`;
    }
    let pageTitle = `${title} · AI4S Medicine`;
    if (route.name === 'detail') {
      const item = state.details.get(route.id) || state.itemMap.get(route.id);
      if (item) pageTitle = `${item.title} · AI4S Medicine`;
    } else if (route.name === 'topic') {
      const tr = state.trackMap[route.id];
      if (tr) pageTitle = `${tr.num} ${tr.name} · AI4S Medicine`;
    } else if (route.name === 'discover') pageTitle = 'AI4S Medicine · 医学 AI 研究索引';
    document.title = pageTitle;
  }

  /* ============================================================
     Shared render fragments
     ============================================================ */
  function skeletonPage() {
    return '<div class="skeleton-page"><div class="skeleton skeleton-hero"></div><div class="skeleton-row"><div class="skeleton skeleton-line w-30"></div><div class="skeleton skeleton-line w-20"></div></div><div class="skeleton-cards"><div class="skeleton skeleton-card"></div><div class="skeleton skeleton-card"></div><div class="skeleton skeleton-card"></div></div></div>';
  }
  function errorPage(message) {
    return `<div class="error-state view-enter"><div class="empty-icon">${icon('search', 28)}</div><h2>数据暂时没有抵达</h2><p>读取公开数据快照失败（${esc(message || '网络异常')}）。检查网络后重试；页面本身已随 GitHub Pages 发布。</p><button class="btn btn-primary" type="button" data-action="reload-data">${icon('refresh', 16)}重新加载</button></div>`;
  }
  function emptyState(iconName, title, desc, actionHtml = '') {
    return `<div class="empty-state"><div class="empty-icon">${icon(iconName, 28)}</div><p class="empty-title">${esc(title)}</p><p class="empty-desc">${esc(desc)}</p>${actionHtml}</div>`;
  }
  function sectionHead(title, linkHtml) {
    return `<div class="section-head"><h2 class="section-title">${esc(title)}</h2>${linkHtml}</div>`;
  }
  function localizedInfo(item) {
    const live = item && item.id && state.itemMap ? state.itemMap.get(item.id) : null;
    const source = live || item || {};
    const titleZh = (item && item.title_zh) || source.title_zh || '';
    const summaryZh = (item && item.summary_zh) || source.summary_zh || '';
    return {
      title: titleZh || (item && item.title) || source.title || '',
      summary: summaryZh,
      translated: Boolean(titleZh),
    };
  }
  function feedCard(item) {
    const track = trackOf(item.topic_id);
    const href = hashForItem(item.id);
    const authors = item.item_type === 'trial' ? '' : shortAuthors(item.authors);
    const finding = ['paper', 'preprint'].includes(item.item_type) ? item.key_finding : '';
    const translated = Boolean(item.title_zh && (item.summary_zh || item.key_finding));
    const title = item.title_zh || item.title;
    const cue = translated ? item.summary_zh : finding;
    return `<article class="feed-card" data-href="${href}" style="${trackVars(track)}">
      <div class="feed-main">
        <div class="feed-top">${topicTag(track)}<span class="type-badge">${icon(typeIcon(item), 12)}${typeLabel(item)}</span>${trendBadge(item)}${isUnread(item) ? '<span class="watch-new">追踪新增</span>' : ''}${item.featured ? '<span class="type-badge" style="color:var(--accent-ink)">精选</span>' : ''}</div>
        <a class="feed-title" href="${href}" data-item-link="1"${translated ? ` title="${esc(item.title)}"` : ''} lang="${translated ? 'zh-CN' : 'en'}">${esc(title)}</a>
        ${cue ? `<div class="feed-finding"><span class="finding-label">${translated ? '中文速读' : '结论摘录'}</span><span lang="${translated ? 'zh-CN' : 'en'}">${esc(cue)}</span></div>` : ''}
        <div class="feed-abstract-wrap"><button class="feed-abstract-toggle" type="button" data-action="card-abstract" data-id="${esc(item.id)}" aria-expanded="false">${icon('book', 12)}原文摘要</button><div class="feed-abstract" hidden></div></div>
        <div class="feed-foot">
          <span class="meta-item venue" title="${esc(item.venue || '')}">${icon('building', 12)}${esc(item.venue || item.source_name || '')}</span>
          <span class="meta-item">${icon('clock', 12)}${timeAgo(item.published_at)}</span>
          ${authors ? `<span class="meta-item authors">${esc(authors)}</span>` : ''}
          ${item.source_count > 1 ? `<span class="meta-item">${icon('layers', 12)}${item.source_count} 个收录平台</span>` : ''}
          <span class="meta-item">${esc(item.study_type || typeLabel(item))}</span>
        </div>
      </div>
      <div class="feed-side">${bookmarkBtn(item)}${heatOrb(item)}</div>
    </article>`;
  }
  function spotlightCard(item, index = 0) {
    const track = trackOf(item.topic_id);
    const href = hashForItem(item.id);
    const variant = index === 0 ? ' lead' : ' compact';
    const translated = Boolean(item.title_zh && item.summary_zh);
    const cue = translated ? `<span class="cue-label">中文速读</span><span lang="zh-CN">${esc(item.summary_zh)}</span>` : (['paper', 'preprint'].includes(item.item_type) && item.key_finding ? `<span class="cue-label">结论摘录</span><span lang="en">${esc(item.key_finding)}</span>` : '');
    return `<article class="spotlight-card${variant}" data-href="${href}" style="${trackVars(track)}">
      <div class="spotlight-top"><div class="left">${topicTag(track)}${trendBadge(item)}</div>${bookmarkBtn(item)}</div>
      <h3 class="spotlight-title"><a href="${href}" data-item-link="1"${translated ? ` title="${esc(item.title)}"` : ''} lang="${translated ? 'zh-CN' : 'en'}">${esc(item.title_zh || item.title)}</a></h3>
      ${cue ? `<p class="spotlight-cue">${cue}</p>` : ''}
      <div class="spotlight-foot">
        <div class="meta-line"><span class="venue" title="${esc(item.venue || '')}">${esc(item.venue || item.source_name || '')}</span><span class="date">${icon('clock', 11)}${timeAgo(item.published_at)} · ${esc(item.study_type || typeLabel(item))}</span></div>
        ${heatOrb(item)}
      </div>
    </article>`;
  }
  function topicMiniCard(track) {
    return `<a class="topic-mini-card" href="#/topic/${encodeURIComponent(track.id)}" style="${trackVars(track)}">
      <span class="topic-mini-icon">${icon(track.icon, 17)}</span>
      <span class="topic-mini-name">${esc(track.short || track.name)}</span>
      <span class="topic-mini-count">${num(track.count)} 条${track.today_count ? ` · 新 ${track.today_count}` : ''}</span>
    </a>`;
  }

  /* ============================================================
     Views
     ============================================================ */
  function renderDiscover() {
    const meta = state.meta, stats = meta.stats, items = state.items, dp = state.digest || {};
    const allTracks = meta.tracks || [];
    const featured = items.filter((i) => i.featured);
    const unread = countUnread();
    const recentBuzz = (a, b) => ((Number(b.heat) || 0) + (Number(b.editorial_score) || 0) * 0.15) - ((Number(a.heat) || 0) + (Number(a.editorial_score) || 0) * 0.15) || byScore(a, b);
    const spotlights = pickDiverse(featured, 5, recentBuzz);
    const mode = !featured.length ? 'all' : state.filters.homeMode;
    const feedPool = mode === 'featured' ? featured : items;
    const feed = feedPool.slice().sort(mode === 'featured' ? byScore : byLatest).slice(0, 6);

    const hot = hotPool().slice(0, 5);
    const sources = (meta.source_health || []).slice().sort((a, b) => (Number(b.count) || 0) - (Number(a.count) || 0));
    const hero = `<section class="hero-card hero-compact" aria-label="站内概览">
      <h1 class="sr-only">医学 AI 研究索引</h1>
      <div class="hero-compact-main">
        <div class="hero-metrics">
          <div class="metric"><span class="metric-value num">${num(stats.total)}</span><span class="metric-label">在库记录</span></div>
          <div class="metric"><span class="metric-value num">${num(stats.featured)}</span><span class="metric-label">本期精选</span></div>
          <div class="metric"><span class="metric-value num">${num(stats.topics_covered)}<small>/12</small></span><span class="metric-label">活跃研究方向</span></div>
        </div>
        <svg class="echo-wave" viewBox="0 0 180 64" fill="none" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true" focusable="false">
          <path d="M2 32C26 32 34 57 60 57S95 7 120 7 155 32 178 32" stroke="var(--green)" opacity=".6"/>
          <path d="M2 32C26 32 34 7 60 7S95 57 120 57 155 32 178 32" stroke="var(--signal)"/>
          <circle cx="178" cy="32" r="2.6" fill="var(--signal)"/>
        </svg>
        <div class="hero-actions">
          <a class="btn btn-light" href="#/daily">${icon('daily', 16)}今日简报</a>
          <a class="btn btn-ghost watch-link" href="#/watch">研究追踪${unread ? ' · ' + num(unread) + ' 新' : icon('arrowRight', 16)}</a>
        </div>
      </div>
      <div class="hero-footer">
        <span class="footer-update">${icon('clock', 13)}更新于 ${esc(meta.site.generated_at_local || '')} · 北京时间</span>
      </div>
    </section>`;
    const spotlightSection = `<section class="section">
      ${sectionHead('精选研究', `<a class="section-link" href="#/all">全部动态${icon('arrowRight', 15)}</a>`)}
      ${spotlights.length ? `<div class="spotlight-grid">${spotlights.map(spotlightCard).join('')}</div>` : emptyState('sparkles', '等待本期精选', '采集器正在等待第一批同时满足相关性与证据门槛的记录。', `<button class="btn btn-primary btn-sm" data-action="reload-data" type="button">${icon('refresh', 14)}刷新数据</button>`)}
    </section>`;
    const topicsSection = `<section class="section">
      ${sectionHead('研究方向', `<a class="section-link" href="#/topics">全部方向${icon('arrowRight', 15)}</a>`)}
      <div class="rail-shell topic-rail-shell">
        <button class="rail-control rail-prev" data-action="rail-scroll" data-value="-1" type="button" aria-controls="home-topic-rail" aria-label="向左查看更多研究方向" title="向左查看更多" disabled>${icon('chevronRight', 16)}</button>
        <div class="topic-rail" id="home-topic-rail" data-edge-scroll aria-label="研究方向横向列表">${allTracks.map(topicMiniCard).join('')}</div>
        <button class="rail-control rail-next" data-action="rail-scroll" data-value="1" type="button" aria-controls="home-topic-rail" aria-label="向右查看更多研究方向" title="向右查看更多" disabled>${icon('chevronRight', 16)}</button>
      </div>
    </section>`;
    const feedTitle = mode === 'featured' ? '最新精选' : '最新动态';
    const homeFeed = `<section class="section">
      <div class="home-feed-head">
        <h2 class="section-title">${feedTitle}</h2>
        <div class="segmented" role="group" aria-label="首页动态筛选">
          <button class="seg-btn${mode === 'featured' ? ' active' : ''}" data-action="set-home-mode" data-value="featured" type="button" aria-pressed="${mode === 'featured'}">精选</button>
          <button class="seg-btn${mode === 'all' ? ' active' : ''}" data-action="set-home-mode" data-value="all" type="button" aria-pressed="${mode === 'all'}">全部</button>
        </div>
      </div>
      <div class="feed-list">${feed.length ? feed.map(feedCard).join('') : ''}</div>
      <div class="load-more"><a class="btn btn-secondary btn-sm" href="#/all">查看全部 ${num(stats.total)} 条动态${icon('arrowRight', 14)}</a></div>
    </section>`;
    const hotRows = hot.map((item, i) => {
      const tr = trackOf(item.topic_id);
      return `<a class="hot-mini-row" href="${hashForItem(item.id)}" style="${trackVars(tr)}"><span class="rank">${pad2(i + 1)}</span><span class="hot-mini-body"><span class="hot-mini-title" lang="${item.title_zh ? 'zh-CN' : 'en'}">${esc(item.title_zh || item.title)}</span><span class="hot-mini-meta"><span>${esc(tr.short)}</span><span class="dot"></span><span class="venue" title="${esc(item.venue || item.source_name || '')}">${esc(item.venue || item.source_name || '')}</span><span class="dot"></span><span class="heat-pill">热度 ${Math.round(Number(item.heat) || 0)}</span></span></span></a>`;
    }).join('');
    const sourceRows = sources.slice(0, 6).map((s) => `<div class="source-pulse-row"><span class="source-dot${s.status !== 'ok' ? ' err' : ''}"></span><span class="source-pulse-name">${esc(shortSourceName(s.name))}</span><span class="source-pulse-count">${s.status === 'ok' ? `${num(s.count)} 条` : sourceState(s).label}</span></div>`).join('');
    const rightRail = `<aside class="right-rail" aria-label="今日速览">
      <section class="rail-card">
        <div class="rail-head"><div class="rail-title"><span class="flame">${icon('hot', 16)}</span>实时热榜</div><a class="rail-link" href="#/hot">完整榜单${icon('chevronRight', 12)}</a></div>
        <div class="hot-mini-list">${hotRows || '<p class="muted">暂无热度数据</p>'}</div>
      </section>
      <section class="rail-card digest-promo">
        <div class="promo-eyebrow"><span>AI4S MEDICINE · DAILY</span><span class="promo-mark">${icon('daily', 15)}</span></div>
        <h3>${esc(dp.headline || '今日简报生成中')}</h3>
        <a href="#/daily"><span>${esc(dp.date_label || '阅读日报')} · 打开简报</span>${icon('arrowRight', 15)}</a>
      </section>
      <section class="rail-card">
        <div class="rail-head"><div class="rail-title">${icon('pulse', 16)}信源状态</div><a class="rail-link" href="#/about">全部信源${icon('chevronRight', 12)}</a></div>
        <div class="source-pulse-list">${sourceRows}</div>
      </section>
      <a class="agent-promo" href="./llms.txt" target="_blank" rel="noopener noreferrer"><span class="agent-icon">${icon('code', 18)}</span><span><strong>Agent 可读</strong><span>JSON · RSS · llms.txt</span></span><span class="go">${icon('arrowUpRight', 15)}</span></a>
    </aside>`;
    return `<div class="view-enter">${hero}<div class="discover-layout"><div class="discover-main">${spotlightSection}${topicsSection}${homeFeed}</div>${rightRail}</div></div>`;
  }

  function renderAll() {
    const f = state.filters;
    let pool = state.items.slice();
    if (f.allTopic !== 'all') pool = pool.filter((i) => i.topic_id === f.allTopic);
    if (f.allType !== 'all') pool = pool.filter((i) => i.item_type === f.allType);
    pool.sort(f.allSort === 'heat' ? byHeat : byLatest);
    const total = pool.length;
    const visible = pool.slice(0, f.allLimit);
    const segType = [['all', '全部'], ['paper', '论文'], ['preprint', '预印本'], ['trial', '试验'], ['news', '动态'], ['repository', '项目']].map(([v, l]) => `<button class="seg-btn${f.allType === v ? ' active' : ''}" data-action="set-all-type" data-value="${v}" type="button" aria-pressed="${f.allType === v}">${l}</button>`).join('');
    const segSort = [['latest', '最新'], ['heat', '热度']].map(([v, l]) => `<button class="seg-btn${f.allSort === v ? ' active' : ''}" data-action="set-all-sort" data-value="${v}" type="button" aria-pressed="${f.allSort === v}">${l}</button>`).join('');
    const topicChips = [`<button class="chip${f.allTopic === 'all' ? ' active' : ''}" data-action="set-all-topic" data-value="all" type="button" aria-pressed="${f.allTopic === 'all'}">全部方向<span class="chip-count">${state.items.length}</span></button>`]
      .concat((state.meta.tracks || []).map((t) => `<button class="chip${f.allTopic === t.id ? ' active' : ''}" data-action="set-all-topic" data-value="${esc(t.id)}" type="button" aria-pressed="${f.allTopic === t.id}">${esc(t.short)}<span class="chip-count">${t.count}</span></button>`)).join('');
    const filters = `<div class="filter-panel">
      <div class="filter-row"><div class="toolbar-group" role="group" aria-label="按内容类型筛选"><span class="toolbar-label">类型</span><div class="segmented">${segType}</div></div><div class="toolbar-group" role="group" aria-label="排序方式"><span class="toolbar-label">排序</span><div class="segmented">${segSort}</div></div></div>
      <div class="filter-row filter-row-topics"><div class="chip-scroll" role="group" aria-label="按研究方向筛选">${topicChips}</div></div>
    </div>`;
    const list = visible.length ? `<div class="feed-list">${visible.map(feedCard).join('')}</div>` : emptyState('filter', '当前筛选下没有记录', '换个类型或方向。', '<button class="btn btn-secondary btn-sm" type="button" data-action="reset-all-filters">清除筛选</button>');
    const more = visible.length < total ? `<div class="load-more"><button class="btn btn-secondary btn-sm" type="button" data-action="load-more-all">再看 ${Math.min(12, total - visible.length)} 条${icon('chevronDown', 14)}</button></div>` : '';
    return `<div class="all-layout view-enter">
      <header class="page-header"><h1 class="page-title">全部动态</h1></header>
      ${filters}
      <div class="feed-summary-line"><span>显示 ${Math.min(visible.length, total)} / ${num(total)} 条${f.allTopic !== 'all' ? ` · ${esc(trackOf(f.allTopic).name)}` : ''}</span></div>
      ${list}${more}
    </div>`;
  }

  function renderTopics() {
    const layers = state.meta.layers || [];
    const tracks = state.meta.tracks || [];
    const selectedLayer = state.filters.layer;
    const layerChips = [`<button class="chip${selectedLayer === 'all' ? ' active' : ''}" data-action="set-layer" data-value="all" type="button" aria-pressed="${selectedLayer === 'all'}">全部方向<span class="chip-count">12</span></button>`]
      .concat(layers.map((l) => `<button class="chip${selectedLayer === l.id ? ' active' : ''}" data-action="set-layer" data-value="${esc(l.id)}" type="button" aria-pressed="${selectedLayer === l.id}">${esc(l.name)}<span class="chip-count">4</span></button>`)).join('');
    const blocks = layers.filter((l) => selectedLayer === 'all' || l.id === selectedLayer).map((layer) => {
      const layerTracks = tracks.filter((t) => t.layer === layer.id).sort((a, b) => a.num.localeCompare(b.num));
      const cards = layerTracks.map((t) => `<a class="track-card" href="#/topic/${encodeURIComponent(t.id)}" style="${trackVars(t)}">
        <span class="track-watermark" aria-hidden="true">${icon(t.icon)}</span>
        <div class="track-top"><span class="track-icon">${icon(t.icon, 22)}</span><span class="track-num">${esc(t.num)}</span></div>
        <h3 class="track-name">${esc(t.name)}</h3>
        <p class="track-subtitle">${esc(t.subtitle)}</p>
        <div class="track-bottom"><div class="track-stats"><span><b>${num(t.count)}</b> 条记录</span><span><b>${num(t.featured_count)}</b> 篇精选</span>${t.today_count ? `<span>本次 +${num(t.today_count)}</span>` : ''}</div><span class="track-arrow">${icon('arrowRight', 14)}</span></div>
        <div class="track-latest"><span>${(() => { const live = state.items.find((i) => i.topic_id === t.id && i.title === t.latest_title); const lt = live && live.title_zh || t.latest_title; return lt ? `最新 · ${esc(lt)}` : '等待第一批研究记录'; })()}</span></div>
      </a>`).join('');
      return `<section class="layer-block"><div class="layer-heading"><span class="layer-index">${esc(layer.num)}</span><div><h2 class="layer-title">${esc(layer.name)}</h2><p class="layer-desc">${esc(layer.subtitle)}</p></div></div><div class="track-grid">${cards}</div></section>`;
    }).join('');
    return `<div class="topics-page view-enter">
      <header class="page-header"><h1 class="page-title">研究方向</h1><p class="page-subtitle">3 个板块 · 12 个研究方向</p></header>
      <div class="chip-scroll layer-chips" role="group" aria-label="按板块筛选">${layerChips}</div>${blocks}
    </div>`;
  }

  function renderTopic(route) {
    const track = state.trackMap[route.id];
    if (!track) return renderNotFound('没有找到这个研究方向。');
    const layer = layerOf(track.layer);
    const f = state.filters;
    let pool = state.items.filter((i) => i.topic_id === track.id);
    const total = pool.length;
    if (f.topicType !== 'all') pool = pool.filter((i) => i.item_type === f.topicType);
    pool.sort(f.topicSort === 'heat' ? byHeat : byLatest);
    const filteredTotal = pool.length;
    const visible = pool.slice(0, f.topicLimit);
    const segType = [['all', '全部'], ['paper', '论文'], ['preprint', '预印本'], ['trial', '试验'], ['news', '动态'], ['repository', '项目']].map(([v, l]) => `<button class="seg-btn${f.topicType === v ? ' active' : ''}" data-action="set-topic-type" data-value="${v}" type="button" aria-pressed="${f.topicType === v}">${l}</button>`).join('');
    const segSort = [['latest', '最新'], ['heat', '热度']].map(([v, l]) => `<button class="seg-btn${f.topicSort === v ? ' active' : ''}" data-action="set-topic-sort" data-value="${v}" type="button" aria-pressed="${f.topicSort === v}">${l}</button>`).join('');
    const list = visible.length ? `<div class="feed-list">${visible.map(feedCard).join('')}</div>` : emptyState('filter', '这个类型下暂时没有记录', '切换类型查看该方向的其他研究。', '<button class="btn btn-secondary btn-sm" type="button" data-action="reset-topic-filter">显示全部类型</button>');
    const more = visible.length < filteredTotal ? `<div class="load-more"><button class="btn btn-secondary btn-sm" type="button" data-action="load-more-topic">再看 ${Math.min(10, filteredTotal - visible.length)} 条${icon('chevronDown', 14)}</button></div>` : '';
    return `<div class="topic-page view-enter" style="${trackVars(track)}">
      <section class="topic-hero"><span class="topic-hero-watermark" aria-hidden="true">${icon(track.icon)}</span>
        <div class="topic-hero-top"><span class="topic-hero-icon">${icon(track.icon, 25)}</span><span class="topic-hero-num">方向 ${esc(track.num)} · ${esc(layer.name)}</span></div>
        <h1 class="topic-hero-title">${esc(track.name)}</h1><p class="topic-hero-sub">${esc(track.subtitle)}</p><p class="topic-hero-desc">${esc(track.description)}</p>
        <div class="track-actions">${watchButton(track)} <a href="#/watch">查看追踪列表 →</a></div>
        <div class="topic-hero-stats"><span class="topic-stat"><b>${num(track.count)}</b> 条记录</span><span class="topic-stat"><b>${num(track.featured_count)}</b> 条精选</span><span class="topic-stat">本次新收录 <b>${num(track.today_count)}</b> 条</span>${track.top_ai_method ? `<span class="topic-stat">常见方法 <b>${esc(track.top_ai_method)}</b></span>` : ''}</div>
      </section>
      <h2 class="sr-only">该方向的研究记录</h2>
      <div class="topic-toolbar"><div class="toolbar-group" role="group" aria-label="按内容类型筛选"><div class="segmented">${segType}</div></div><div class="toolbar-group" role="group" aria-label="排序方式"><div class="segmented">${segSort}</div></div></div>
      <div class="feed-summary-line"><span>当前显示 ${Math.min(visible.length, filteredTotal)} / ${num(filteredTotal)} 条</span></div>
      ${list}${more}
    </div>`;
  }

  function qualityDimensionsHtml(item) {
    const dims = item && item.quality_dimensions; if (!dims || typeof dims !== 'object') return '';
    const labels = { biomedical_relevance: '生物医学相关性', evidence_signal: '证据强度信号', novelty_recency_signal: '新近度信号', reproducibility_signal: '开放与可复现信号', technical_innovation: '技术创新性', performance_gain: '性能增益', deployment_cost: '部署成本' };
    const rows = Object.entries(labels).map(([k, label]) => {
      const v = dims[k]; if (!v || typeof v !== 'object') return '';
      const score = v.score == null ? null : Number(v.score); if (score !== null && !Number.isFinite(score)) return '';
      const basis = String(v.basis || v.reason || '').trim(); if (score === null && !basis) return '';
      return `<div class="quality-dim-row"><div class="quality-dim-head"><span>${esc(label)}</span><b>${score === null ? '未评估' : Math.round(score)}</b></div><div class="quality-dim-track"><i style="width:${score === null ? 0 : Math.max(3, Math.min(100, score))}%"></i></div>${basis ? `<p>${esc(basis)}</p>` : ''}</div>`;
    }).filter(Boolean);
    return rows.length ? `<div class="quality-dimensions"><div class="quality-dim-title">分项质量评估<span>规则信号 · 未评估项保留为空</span></div><div class="quality-dim-grid">${rows.join('')}</div></div>` : '';
  }

  function renderHot() {
    const h = state.hot;
    if (!h) {
      if (!state.hotLoading && !state.hotError) loadHotData();
      return `<div class="hot-page view-enter"><header class="page-header"><h1 class="page-title">热点聚合</h1></header>${state.hotError ? `<div class="error-state"><h2>热点数据暂时没有抵达</h2><p>${esc(state.hotError)}</p><button class="btn btn-primary btn-sm" type="button" data-action="retry-hot">重试</button></div>` : emptyState('hot', '正在聚合多渠道事件…', '按需加载跨来源故事热度。')}</div>`;
    }
    const stats = h.stats || {}; const clusters = h.clusters || [];
    const mix = Object.entries(h.channel_mix || {}).map(([k, v]) => `<span class="story-channel">${esc(k)} · ${num(v)}</span>`).join('');
    const pulse = (h.top_items || []).map((it) => `<div class="story-pulse-row"><span class="story-pulse-score">${esc(it.heat)}</span><div class="story-pulse-main"><a href="${hashForItem(it.id)}" data-item-link="1"${it.title !== it.original_title ? ` title="${esc(it.original_title)}" lang="zh-CN"` : ' lang="en"'}>${esc(it.title)}</a><span class="story-item-meta">${esc(it.source_name || '')} · ${esc(it.channel || '')} · ${timeAgo(it.published_at)}</span></div></div>`).join('');
    const badgeNames = { new: '新事件', surge: '快速升温', rising: '升温中' };
    const cards = clusters.map((c) => {
      const badges = (c.badges || []).map((b) => `<span class="story-badge story-badge-${esc(b)}">${esc(badgeNames[b] || b)}</span>`).join('');
      const imp = c.importance != null && Number.isFinite(Number(c.importance)) ? `<span class="story-importance" title="技术/科学重要性来自上游规则信号，与传播热度分开"><b>${Math.round(Number(c.importance))}</b><small> /100 科学重要性</small></span>` : '';
      const upd = Number(c.update_count) > 0 ? `<span class="story-badge story-badge-update">更新 ${num(c.update_count)} 次 · ${num(c.version_count)} 个版本</span>` : '';
      const versions = Array.isArray(c.version_history) && c.version_history.length > 1 ? `<div class="story-versions"><span class="story-versions-label">版本</span>${c.version_history.slice(-4).map((v) => `<span class="story-version" title="${esc(v.title || '')}">${esc(v.title_zh || v.title || '')}${v.published_at ? ' · ' + timeAgo(v.published_at) : ''}</span>`).join('')}</div>` : '';
      const channels = Object.entries(c.channels || {}).map(([k, v]) => `<span class="story-channel">${esc(k)} · ${num(v)}</span>`).join('');
      const items = (c.items || []).slice(0, 5).map((it) => `<div class="story-item"><a href="${hashForItem(it.id)}" data-item-link="1"${it.title_zh ? ` title="${esc(it.title)}" lang="zh-CN"` : ` lang="en"`}>${esc(it.title_zh || it.title)}</a><span class="story-item-meta">${esc(it.source_name || '')} · ${esc(it.channel || '')} · ${timeAgo(it.published_at)}</span></div>`).join('');
      const pct = c.trend_pct == null ? '' : `<span class="story-trend ${c.trend_pct >= 0 ? 'up' : 'down'}">${c.trend_pct >= 0 ? '+' : ''}${esc(c.trend_pct)}% / 6h</span>`;
      return `<article class="story-hot-card">
        <div class="story-hot-head"><div class="story-heat" title="传播热度：48 小时窗口，每个独立来源只计一次，24 小时半衰期"><strong>${esc(c.heat)}</strong><small>传播热度</small></div><div class="story-hot-body"><div class="story-top">${badges}${imp}${upd}<span class="story-stat">${num(c.participant_count)} 个独立来源</span><span class="story-stat">${num(c.recent_6h_count)} 个近 6 小时新参与</span>${pct}</div><h2 class="story-title">${esc(c.title)}</h2>${c.summary ? `<p class="story-summary">${esc(c.summary)}</p>` : ''}${versions}<div class="story-channels">${channels}</div><div class="story-items">${items}</div><div class="story-actions"><a class="btn btn-secondary btn-sm" href="${esc(safeUrl(c.representative_url))}" target="_blank" rel="noopener noreferrer">${icon('external', 12)}打开来源</a></div></div></div>
      </article>`;
    }).join('');
    return `<div class="hot-page view-enter"><header class="page-header"><h1 class="page-title">热点聚合</h1></header>
      <div class="story-meta-line"><span>48 小时证据窗口 · 24 小时半衰期 · 至少 2 个独立来源</span><span>候选 ${num(stats.candidate_items)} 条 · 聚合事件 ${num(stats.clusters)} 个 · 多渠道事件 ${num(stats.multi_channel_clusters)} 个</span></div>
      ${mix ? `<div class="story-channel-mix"><span class="story-mix-label">本窗口渠道构成</span>${mix}</div>` : ''}
      ${clusters.length ? `<div class="story-hot-list">${cards}</div>` : emptyState('hot', '当前窗口没有多来源重复事件', '下方列出单条记录。', '<a class="btn btn-primary btn-sm" href="#/all">查看全部动态</a>')}
      ${pulse ? `<section class="story-pulse"><div class="section-head"><div><h2 class="section-title">近 48 小时单条热度速递</h2></div></div><div class="story-pulse-list">${pulse}</div></section>` : ''}
      <div class="hot-method-row"><button class="hot-method-trigger" type="button" popovertarget="hot-method-pop" aria-haspopup="dialog">${icon('sparkles', 14)}<span>热度怎么算</span></button></div><div id="hot-method-pop" class="hot-method-pop" popover="auto" aria-label="热度说明"><div class="hot-method-card"><div class="hot-method-head"><b>热度说明</b><button class="hot-method-close" type="button" popovertarget="hot-method-pop" popovertargetaction="hide" aria-label="关闭">×</button></div><p>48 小时窗口 · 24 小时半衰期 · 每个独立来源计一次。</p><p>传播热度与科学重要性分开；版本更新不重复计热。</p></div></div></div>`;
  }

  function digestTargetAttrs(item) {
    if (state.itemMap.has(item.id)) return `data-href="${hashForItem(item.id)}"`;
    return `data-external="${esc(safeUrl(item.url))}"`;
  }
  function digestLinkAttrs(item, cls = '') {
    if (state.itemMap.has(item.id)) return `class="${cls}" href="${hashForItem(item.id)}" data-item-link="1"`;
    return `class="${cls}" href="${esc(safeUrl(item.url))}" target="_blank" rel="noopener noreferrer"`;
  }
  function calendarHtml(target) {
    const all = state.digests.slice().sort((a, b) => String(b.date).localeCompare(String(a.date)));
    const byDate = new Map(all.map((d) => [String(d.date), d]));
    const months = Array.from(new Set(all.map((d) => String(d.date).slice(0, 7)).filter((m) => /^\d{4}-\d{2}$/.test(m))));
    if (!months.length) return '';
    if (!months.includes(state.calendarMonth)) state.calendarMonth = months.includes(String(target).slice(0, 7)) ? String(target).slice(0, 7) : months[0];
    const month = state.calendarMonth; const [year, mon] = month.split('-').map(Number);
    const idx = months.indexOf(month); const older = months[idx + 1] || ''; const newer = months[idx - 1] || '';
    const firstDow = (new Date(Date.UTC(year, mon - 1, 1)).getUTCDay() + 6) % 7; // Monday-first
    const days = new Date(Date.UTC(year, mon, 0)).getUTCDate(); const cells = [];
    for (let i = 0; i < firstDow; i++) cells.push('<span class="cal-cell is-empty" aria-hidden="true"></span>');
    for (let day = 1; day <= days; day++) {
      const date = `${year}-${String(mon).padStart(2, '0')}-${String(day).padStart(2, '0')}`; const rec = byDate.get(date);
      if (rec) cells.push(`<a class="cal-cell has-brief${date === target ? ' active' : ''}" href="#/daily/${esc(date)}" aria-label="${esc(rec.date_label || date)}，查看简报"><b>${day}</b><i></i></a>`);
      else cells.push(`<span class="cal-cell" aria-disabled="true"><b>${day}</b></span>`);
    }
    const count = all.filter((d) => String(d.date).startsWith(month + '-')).length;
    return `<div class="archive-calendar"><div class="cal-head"><button class="cal-nav" type="button" data-action="calendar-month" data-month="${esc(older)}" ${older ? '' : 'disabled'} aria-label="上一个月">${icon('arrowLeft', 14)}</button><div class="cal-title"><b>${year}年${mon}月</b><small>${count} 期简报</small></div><button class="cal-nav" type="button" data-action="calendar-month" data-month="${esc(newer)}" ${newer ? '' : 'disabled'} aria-label="下一个月">${icon('arrowRight', 14)}</button></div><div class="cal-weekdays" aria-hidden="true">${['一','二','三','四','五','六','日'].map((x) => `<span>${x}</span>`).join('')}</div><div class="cal-grid">${cells.join('')}</div></div>`;
  }
  function positionCalendarPopover(pop) {
    if (!pop) return; const trigger = document.querySelector('[popovertarget="daily-calendar-pop"]'); const area = document.querySelector('.daily-archive');
    if (!trigger || !area) return;
    const width = Math.min(356, window.innerWidth - 24); pop.style.width = width + 'px';
    const t = trigger.getBoundingClientRect();
    let left = t.right - width; left = Math.max(12, Math.min(window.innerWidth - width - 12, left));
    let top = t.bottom + 8; const popHeight = pop.offsetHeight || 260;
    if (top + popHeight > window.innerHeight - 12) top = Math.max(12, t.top - popHeight - 8);
    pop.style.left = Math.round(left) + 'px'; pop.style.top = Math.round(top) + 'px';
  }
  document.addEventListener('toggle', (e) => {
    if (e.target && e.target.id === 'daily-calendar-pop' && e.target.matches && e.target.matches(':popover-open')) positionCalendarPopover(e.target);
  }, true);
  window.addEventListener('resize', () => { const p = document.querySelector('#daily-calendar-pop:popover-open'); if (p) positionCalendarPopover(p); }, { passive: true });
  window.addEventListener('scroll', () => { const p = document.querySelector('#daily-calendar-pop:popover-open'); if (p) positionCalendarPopover(p); }, { passive: true });
  async function loadWeeklyForRoute() {
    if (state.route.name !== 'weekly') return;
    const req = ++state.weeklyReq; const version = state.meta?.site?.data_version || '';
    state.weeklyLoading = true; state.weeklyError = '';
    try {
      let weeks = state.weeklyIndex;
      if (!Array.isArray(weeks)) {
        try { const idx = await fetchVersioned('./data/weekly/index.json', version); weeks = Array.isArray(idx?.weeks) ? idx.weeks : []; } catch (_) { weeks = []; }
        if (req !== state.weeklyReq) return; state.weeklyIndex = weeks;
      }
      const target = state.route.week || (weeks[0] && weeks[0].week_id) || state.weeklyData?.week_id || '';
      let report = null;
      if (target) { try { report = await fetchVersioned(`./data/weekly/${encodeURIComponent(target)}.json`, version); } catch (_) {} }
      if (!report) { try { const latest = await fetchVersioned('./data/weekly.json', version); report = latest?.report || null; } catch (_) {} }
      if (req !== state.weeklyReq) return;
      state.weeklyData = report;
      if (report && (!Array.isArray(state.weeklyIndex) || !state.weeklyIndex.length)) state.weeklyIndex = [{ week_id: report.week_id, title: report.title, date_range: report.date_range, latest: true }];
      if (!report) state.weeklyError = '暂无周报数据。';
    } catch (_) { if (req === state.weeklyReq) state.weeklyError = '周报数据暂时无法读取。'; }
    finally { if (req === state.weeklyReq) { state.weeklyLoading = false; if (state.route.name === 'weekly') render({ silent: true }); } }
  }
  function weeklyCardHtml(it) {
    const href = `#/item/${encodeURIComponent(it.id || '')}`; const original = safeUrl(it.url || '');
    return `<article class="weekly-card"><div class="weekly-card-meta"><span class="weekly-pill">${esc(it.group || '')}</span><span class="weekly-pill muted">${esc(it.score_label || '')}</span><span>${esc(it.source_name || '')}</span></div><h3><a href="${href}" data-item-link="1">${esc(it.title || '')}</a></h3><p>${esc(it.summary || '')}</p><div class="weekly-card-foot"><span>${esc((it.published_at || '').slice(0, 10))}</span><span class="weekly-card-links"><a href="${href}">阅读</a>${original ? ` · <a href="${esc(original)}" target="_blank" rel="noopener noreferrer">原文 ↗</a>` : ''}</span></div></article>`;
  }
  function renderWeekly() {
    const header = `<header class="page-header"><h1 class="page-title">每周周报</h1><p class="page-subtitle">按北京时间归档</p></header>`;
    if (state.weeklyLoading && !state.weeklyData) return `<div class="weekly-page view-enter">${header}<div class="weekly-stats-row">${Array.from({ length: 4 }, () => '<div class="weekly-stat weekly-skeleton"></div>').join('')}</div><div class="weekly-grid">${Array.from({ length: 3 }, () => '<div class="weekly-card weekly-skeleton"></div>').join('')}</div></div>`;
    if (!state.weeklyData) return `<div class="weekly-page view-enter">${header}<div class="error-state"><div class="empty-icon">${icon('daily', 28)}</div><h2>${esc(state.weeklyError || '暂无周报数据')}</h2><button class="btn btn-primary btn-sm" type="button" data-action="retry-weekly">重试</button></div></div>`;
    const r = state.weeklyData; const weeks = Array.isArray(state.weeklyIndex) && state.weeklyIndex.length ? state.weeklyIndex : [{ week_id: r.week_id, date_range: r.date_range }];
    const st = r.stats || {}; const opts = weeks.map((w) => `<option value="${esc(w.week_id)}"${w.week_id === r.week_id ? ' selected' : ''}>${esc(w.week_id)} · ${esc(w.date_range || '')}</option>`).join('');
    const stats = [['本周新增', st.new_items], ['周报精选', st.selected_items], ['研究方向', st.groups], ['多来源事件', st.events]].map(([label, value]) => `<div class="weekly-stat"><b>${num(value || 0)}</b><small>${label}</small></div>`).join('');
    const sections = (r.sections || []).map((sec) => `<section class="weekly-section"><div class="weekly-section-head"><h2 class="weekly-section-title">${esc(sec.name)}</h2><span>${(sec.items || []).length} 条精选</span></div><div class="weekly-grid">${(sec.items || []).map(weeklyCardHtml).join('')}</div></section>`).join('');
    const events = (r.events || []).map((ev) => `<article class="weekly-event"><div class="weekly-event-heat"><b>${Number(ev.heat || 0).toFixed(1)}</b><small>热度</small></div><div class="weekly-event-body"><h3>${esc(ev.title || '')}</h3><p>${esc(ev.summary || '')}</p><span class="weekly-event-meta">${num(ev.participant_count || 0)} 个独立来源 · 重要性 ${ev.importance == null ? '—' : Math.round(Number(ev.importance))}${ev.update_count ? ` · 更新 ${num(ev.update_count)} 次` : ''}</span></div></article>`).join('');
    return `<div class="weekly-page view-enter">${header}<section class="weekly-hero"><div class="weekly-hero-top"><div><span class="weekly-week-id">${esc(r.week_id)}</span><h2>${esc(r.title || '每周周报')}</h2><p class="weekly-range">${esc(r.date_range || '')} · 生成于 ${esc((r.generated_at || '').slice(0, 16).replace('T', ' '))} UTC</p></div><label class="weekly-archive-select"><span>历史查询</span><select id="weekly-archive-select" aria-label="选择历史周报">${opts}</select></label></div><div class="weekly-stats-row">${stats}</div><p class="weekly-overview">${esc(r.overview || '')}</p></section>${sections}${events ? `<section class="weekly-section"><div class="weekly-section-head"><h2 class="weekly-section-title">本周多来源事件</h2><span>${(r.events || []).length} 个事件</span></div>${events}</section>` : ''}<div style="height:24px"></div></div>`;
  }

  function renderDaily() {
    const target = state.digestTarget || (state.digest && state.digest.date) || '';
    const RECENT_DAYS = 5; const dates = state.digests.slice(0, RECENT_DAYS);
    const dateChips = dates.map((d) => `<a class="date-chip${d.date === target ? ' active' : ''}" href="#/daily/${esc(d.date)}"${d.date === target ? ' aria-current="date"' : ''}>${esc(d.date_label || d.date)}</a>`).join('');
    const archive = state.digests.length ? `<section class="daily-archive" aria-label="简报存档"><div class="archive-row"><div class="date-scroller date-scroller-recent" aria-label="最近简报日期">${dateChips}</div><button class="calendar-trigger" type="button" popovertarget="daily-calendar-pop" aria-haspopup="dialog" aria-label="查看往日简报日历">${icon('calendar', 14)}<span>往日</span></button><div id="daily-calendar-pop" class="calendar-pop" popover="auto" aria-label="往日简报日历">${calendarHtml(target)}</div></div></section>` : '';
    let body = '';
    if (state.digestLoading) {
      body = '<div class="digest-paper"><div class="skeleton skeleton-line w-30"></div><div class="skeleton skeleton-line" style="height:38px;margin-top:22px;width:86%"></div><div class="skeleton skeleton-line" style="height:38px;margin-top:9px;width:58%"></div><div class="skeleton skeleton-line" style="margin-top:22px;width:75%"></div><div class="skeleton skeleton-card" style="height:130px;margin-top:26px"></div><div class="skeleton skeleton-card" style="height:130px;margin-top:11px"></div></div>';
    } else if (state.digestError) {
      body = `<div class="error-state"><div class="empty-icon">${icon('daily', 28)}</div><h2>${esc(state.digestError)}</h2><p>期刊日报按日期存档，选择另一天看看，或回到最新一期。</p><a class="btn btn-primary btn-sm" href="#/daily">${icon('arrowRight', 15)}阅读最新一期</a></div>`;
    } else if (!state.digestData) {
      body = emptyState('daily', '本期日报尚未生成', '采集器完成下一轮更新后会自动发布。');
    } else {
      const d = state.digestData;
      const topics = (d.top_topics || []).slice(0, 3).map((t) => `<span class="digest-topic-pill"><b>${esc(t.num)} ${esc(t.short || t.name)}</b> · ${t.count} 条</span>`).join('');
      const lead = (d.lead || []).map((item, idx) => {
        const tr = trackOf(item.topic_id);
        const ti = localizedInfo(item);
        const cue = ti.translated && ti.summary
          ? `<p class="digest-item-cue"><span class="cue-label">中文速读</span><span lang="zh-CN">${esc(ti.summary)}</span></p>`
          : (item.key_finding ? `<p class="digest-item-cue"><span class="cue-label">结论摘录</span><span lang="en">${esc(item.key_finding)}</span></p>` : '');
        return `<article class="digest-lead-item" ${digestTargetAttrs(item)} style="${trackVars(tr)}">
          <span class="digest-index">${pad2(idx + 1)}</span>
          <div class="digest-lead-main">
            <div class="digest-item-meta">${topicTag(tr)}<span>${typeLabel(item)} · ${esc(item.study_type || '')}</span></div>
            <h3><a class="digest-item-title" ${digestLinkAttrs(item)}${ti.translated ? ` title="${esc(item.title)}"` : ''} lang="${ti.translated ? 'zh-CN' : 'en'}">${esc(ti.title)}</a></h3>
            ${cue}
          </div>
        </article>`;
      }).join('');
      const sections = (d.sections || []).map((section) => {
        const rows = (section.items || []).map((item) => {
          const tr = trackOf(item.topic_id);
          const ti = localizedInfo(item);
          return `<div class="digest-row" ${digestTargetAttrs(item)} style="${trackVars(tr)}">
            <span class="row-icon">${icon(tr.icon, 15)}</span>
            <div><a class="digest-row-title" ${digestLinkAttrs(item)}${ti.translated ? ` title="${esc(item.title)}"` : ''} lang="${ti.translated ? 'zh-CN' : 'en'}">${esc(ti.title)}</a><div class="digest-row-meta">${esc(tr.name)} · ${esc(item.venue || '')} · ${esc(item.study_type || '')} · ${timeAgo(item.published_at)}</div></div>
          </div>`;
        }).join('');
        return `<section class="digest-section"><h3 class="digest-section-title"><span class="mark">${esc(section.layer_num || '·')}</span>方向延展 · ${esc(section.layer_name)}<small>${(section.items || []).length} 条</small></h3><div class="digest-row-list">${rows}</div></section>`;
      }).join('');
      const hasItems = (d.items && d.items.length) || lead;
      const caveats = (d.caveats || []).map((c) => `<li>${esc(c)}</li>`).join('');
      body = `<article class="digest-paper">
        <header class="digest-masthead">
          <div class="digest-brandline"><span class="digest-brand"><span>${icon('sparkles', 13)}</span>AI4S Medicine · 每日简报</span><span class="digest-date">${esc(d.date_label || d.date)} · 更新于 ${esc((d.generated_at_local || '').split(' ').pop())}</span></div>
          <h2 class="digest-headline">${esc(d.headline || '')}</h2>
          <p class="digest-overview">${esc(d.overview || '')}</p>
          ${topics ? `<div class="digest-topics">${topics}</div>` : ''}
        </header>
        <div class="digest-divider"></div>
        ${hasItems ? `<section class="digest-section"><h3 class="digest-section-title"><span class="mark">01</span>领读<small>${(d.lead || []).length} 条</small></h3><div class="digest-lead">${lead || ''}</div></section>${sections}` : emptyState('daily', '这一期暂无记录', '今日没有新收录，也没有可回看的近期记录。下一次采集后会补齐。')}
        <div class="digest-analysis"><strong>本期观察</strong><p>${esc(d.analysis || '')}</p></div>
        ${caveats ? `<div class="digest-caveats"><strong>阅读边界</strong><ul>${caveats}</ul></div>` : ''}
        <div class="digest-footmark"><span>${icon('refresh', 12)}生成于 ${esc(d.generated_at_local || '')}（北京时间）</span></div>
      </article>`;
    }
    return `<div class="daily-page view-enter"><header class="page-header"><h1 class="page-title">每日简报</h1></header>${archive}${body}</div>`;
  }

  // A checkpoint is a snapshot timestamp, not the device clock. Only
  // research records first seen after that point are considered unread.
  const WATCH_KEY = 'ai4s-topic-watch-v1';
  const isResearch = i => ['paper', 'preprint', 'trial'].includes(i.item_type);
  const isTracked = i => isResearch(i) && Object.hasOwn(state.watch, i.topic_id);
  const isUnread = i => isTracked(i) && i.first_seen_at > state.watch[i.topic_id];
  function countUnread() {
    if (!Object.keys(state.watch).length) return 0;
    if (!state.preview) return state.items.reduce((n, item) => n + Number(isUnread(item)), 0);
    return Object.entries(state.watch).reduce((sum, [id, since]) =>
      sum + (state.recent?.[id] || []).filter(t => t > since).length, 0);
  }
  function loadWatch() {
    try {
      const prefs = JSON.parse(localStorage.getItem(WATCH_KEY) || '{}');
      state.watch = Object.fromEntries(Object.entries(prefs)
        .filter(([id, value]) => /^[a-z-]+$/.test(id) && typeof value === 'string' && Number.isFinite(Date.parse(value))));
    } catch (_) { state.watch = {}; }
  }
  function watchButton(track) {
    const active = Object.hasOwn(state.watch, track.id);
    return `<button class="watch-topic" type="button" data-action="toggle-watch" data-value="${esc(track.id)}" aria-pressed="${active}" title="${active ? '取消追踪' : '开始追踪'}${esc(track.name)}"><span>${active ? '✓' : '+'}</span> ${esc(track.short || track.name)}</button>`;
  }
  function renderWatch() {
    const pool = state.items.filter(isTracked);
    const unread = pool.filter(isUnread);
    const matches = (state.unreadOnly ? unread : pool).sort((a, b) => String(b.first_seen_at).localeCompare(String(a.first_seen_at)) || byScore(a, b));
    const selected = Object.keys(state.watch).length;
    return `<div class="all-layout view-enter watch-page">
      <header class="page-header"><h1 class="page-title">研究追踪</h1><p class="page-subtitle">论文、预印本、试验登记 · 仅本机</p></header>
      <div class="watch-grid" role="group" aria-label="选择追踪方向">${state.meta.tracks.map(watchButton).join('')}</div>
      <div class="watch-toolbar">
        <div class="segmented"><button type="button" data-action="show-tracked" aria-pressed="${!state.unreadOnly}" class="seg-btn${state.unreadOnly ? '' : ' active'}">全部 ${pool.length}</button><button type="button" data-action="show-unread" aria-pressed="${state.unreadOnly}" class="seg-btn${state.unreadOnly ? ' active' : ''}">新增 ${unread.length}</button></div>
        ${unread.length ? '<button class="btn btn-secondary btn-sm" type="button" data-action="watch-read">全部标为已读</button>' : ''}
      </div>
      <p class="watch-note" role="status">${selected ? '已追踪 ' + selected + ' 个方向 · 按收录时间排序' : '点击 ＋ 追踪方向'}</p>
      <div class="feed-list">${matches.slice(0, state.watchLimit).map(feedCard).join('')}</div>
      ${matches.length > state.watchLimit ? '<div class="load-more"><button class="btn btn-secondary" type="button" data-action="watch-more">查看更多</button></div>' : ''}
      ${selected && !matches.length ? '<p class="watch-note">当前暂无符合条件的记录。</p>' : ''}
    </div>`;
  }
  function watchAction(action, value) {
    const stamp = state.meta.site.generated_at;
    if (action === 'watch-more') {
      state.watchLimit += 12;
      return renderMore(action);
    }
    if (action === 'show-tracked' || action === 'show-unread') {
      state.unreadOnly = action === 'show-unread';
    } else {
      if (action === 'toggle-watch' && state.trackMap[value]) {
        if (Object.hasOwn(state.watch, value)) delete state.watch[value];
        else state.watch[value] = stamp;
        state.unreadOnly = false;
      } else if (action === 'watch-read') {
        for (const key of Object.keys(state.watch)) state.watch[key] = stamp;
      }
      try { localStorage.setItem(WATCH_KEY, JSON.stringify(state.watch)); }
      catch (_) { toast('浏览器存储已关闭，追踪仅在本页有效', 'info'); }
    }
    state.watchLimit = 12;
    render({ silent: true });
    const selector = `[data-action="${action}"]` + (value ? `[data-value="${value}"]` : '');
    ($(selector) || $('[data-action="show-unread"]'))?.focus({preventScroll: true});
  }

  function renderBookmarks() {
    const saved = state.bookmarkOrder;
    const header = `<header class="page-header"><h1 class="page-title">我的收藏</h1><p class="page-subtitle">已收藏 ${saved.length} 条 · 仅本机</p></header>`;
    if (!saved.length) return `<div class="all-layout view-enter">${header}${emptyState('bookmark', '还没有收藏', '点击书签会保存在当前浏览器。', '<a class="btn btn-primary btn-sm" href="#/">查看全部动态</a>')}</div>`;
    return `<div class="all-layout view-enter">${header}<div class="feed-list">${bookmarkRows(feedCard)}</div></div>`;
  }

  function sourceState(source) {
    if (source.status === 'ok') {
      const count = source.last_result_count;
      return {label: '主源正常', text: count == null ? '主源正常' : count ? `${num(count)} 条候选` : '窗口内零命中'};
    }
    if (source.status === 'pending') return {label: '待首采', text: '等待首次采集'};
    const back = source.fallback;
    if (!back) return {label: '待恢复', text: '主源异常，历史记录仍保留'};
    const provider = `${back.provider} · ISSN ${back.issn}`;
    const count = num(back.fetched || 0);
    const label = {ok: '后备可用', empty: '后备零命中', partial: '部分结果', error: '均待恢复'}[back.status] || '待恢复';
    const result = {ok: `后备检索 ${count} 条候选`, empty: '后备检索成功，窗口内零命中',
      partial: `后备达到查询上限，已取 ${count} 条候选`, error: '后备检索失败'}[back.status] || '待重试';
    return {label, text: `主源异常，${result} · ${provider} · ${formatDateTime(back.checked_at)}`};
  }

  function renderAbout() {
    const meta = state.meta, stats = meta.stats, tracks = meta.tracks || [];
    const health = meta.source_health || [];
    const sourcesHtml = health.map((s) => {
      const ok = s.status === 'ok';
      const degraded = s.status === 'degraded'; const pending = s.status === 'pending';
      const check = sourceState(s);
      const metaLine = `${s.level ? esc(s.level) + ' · ' : ''}${sourceKindLabel(s.kind)} · ${esc(check.text)}${s.last_success_at ? ' · 最近成功 ' + esc(formatDateTime(s.last_success_at)) : ''}`;
      return `<div class="source-card${ok || pending ? '' : degraded ? ' has-warning' : ' has-error'}">
        <span class="source-dot${ok || pending ? '' : degraded ? ' warn' : ' err'}"></span>
        <div class="source-card-main"><div class="source-card-name">${esc(s.name)}<a href="${esc(safeUrl(s.homepage))}" target="_blank" rel="noopener noreferrer" aria-label="打开 ${esc(s.name)} 官网">${icon('arrowUpRight', 12)}</a></div>
        <p>${metaLine}</p></div><div class="source-card-count"><b>${esc(check.label)}</b>在库 ${num(s.count)} 条</div></div>`;
    }).join('');
    const layersHtml = (meta.layers || []).map((l) => `<div class="factor-card"><div class="f-head"><span>${icon('layers', 13)}</span>${esc(l.num)} ${esc(l.name)}</div><p>${tracks.filter((t) => t.layer === l.id).sort((a, b) => a.num.localeCompare(b.num)).map((t) => esc(t.name)).join(' · ')}</p></div>`).join('');
    const apiCards = [
      ['全部条目 JSON', './data/items.json', 'data/items.json'], ['站点元数据', './data/meta.json', 'data/meta.json'],
      ['最新简报', './data/digest.json', 'data/digest.json'], ['简报索引', './data/digests.json', 'data/digests.json'],
      ['RSS 订阅', './feed.xml', 'feed.xml'], ['纯文本索引', './llms.txt', 'llms.txt'],
      ['长期研究目录', './data/research-history.json', 'data/research-history.json'],
    ].map(([title, href, path]) => `<a class="api-link-card" href="${href}" target="_blank" rel="noopener noreferrer"><strong>${title}</strong><code>${path}</code></a>`).join('');
    return `<div class="view-enter">
      <section class="about-hero"><h1>方法与信源</h1><div class="about-stats"><span class="about-stat"><b>${num(stats.total)}</b>条记录</span><span class="about-stat"><b>${num(stats.topics_covered)}/12</b>方向活跃</span><span class="about-stat"><b>${num(stats.sources_ok)}/${num(stats.sources)}</b>主源正常</span></div></section>
      <div class="about-grid">
        <div>
          <section class="prose-card"><h2>${icon('compass', 18)}内容组织</h2><p>每条记录归入一个主方向，方法标签可跨方向。</p><div class="factor-grid">${layersHtml}</div></section>
          <section class="prose-card" style="margin-top:16px"><h2>${icon('target', 18)}筛选与排序</h2><div class="factor-grid"><div class="factor-card"><div class="f-head"><span>${icon('sparkles', 13)}</span>主题相关性</div><p>AI 方法词、医学语境与方向领域词加权匹配；标题命中权重更高。</p></div><div class="factor-card"><div class="f-head"><span>${icon('shield', 13)}</span>证据线索</div><p>区分期刊论文、预印本、在研试验与新闻动态，并参考研究设计。评论、更正与低信号综述不进入精选。</p></div><div class="factor-card"><div class="f-head"><span>${icon('clock', 13)}</span>时效</div><p>精选候选为近 10 天的论文与近 5 天的预印本。站内热度每 24 小时折半。</p></div><div class="factor-card"><div class="f-head"><span>${icon('layers', 13)}</span>研究身份</div><p>优先核对 DOI、PMID、arXiv 与 NCT。冲突标识分开保留，版本关系按来源登记展示。多个索引收录同一论文只计一次。</p></div></div><p style="font-size:11.5px;color:var(--text-3)">编辑评分 = 0.60 × 主题相关性 + 0.40 × 证据线索；只用于站内排序。</p></section>
          <section class="prose-card" style="margin-top:16px"><h2>${icon('refresh', 18)}更新机制</h2><ul><li>GitHub Actions 约每 5 分钟拉取公开来源；部分来源异常时合并线上已有记录。</li><li>浏览器每分钟检查数据版本。仅内容变化时静默更新；详情阅读、输入或已滚动时不重绘当前页面。</li><li>每日简报只收录达到门槛的记录，数量不足时不补齐；无新收录时回看近 72 小时并明确标注。</li></ul></section>
        </div>
        <div>
          <section class="prose-card"><h2>${icon('pulse', 18)}数据来源 <small style="font:500 11px/1.6 var(--font-sans);color:var(--text-3);margin-left:auto">${num(stats.sources_ok)} 主源正常 · ${num(stats.sources_fallback || 0)} 后备可用 · ${num(stats.sources_fallback_partial || 0)} 部分结果 · ${num(stats.sources_pending || 0)} 待采集 · ${num(stats.sources_unavailable ?? stats.sources_degraded)} 待恢复</small></h2><p>Europe PMC 按 ISSN 补查近 21 天，${num(stats.sources_fallback_empty || 0)} 个后备入口零命中。候选经筛选去重后入库。</p><div class="source-list" tabindex="0" aria-label="全部数据来源，可在列表内滚动">${sourcesHtml}</div></section>
          <section class="prose-card" style="margin-top:16px"><h2>${icon('code', 18)}开放数据</h2><p>只读静态 JSON、XML 与 Markdown，无需 API Key。</p><div class="api-grid">${apiCards}</div><div class="endpoint-list"><div class="endpoint"><code>feed.xml</code><span>综合 RSS。</span></div><div class="endpoint"><code>feeds/&lt;方向&gt;.xml</code><span>12 个方向 RSS。</span></div><div class="endpoint"><code>data/digests/YYYY-MM-DD.json</code><span>按日归档的简报。</span></div><div class="endpoint"><code>data/research-history.json</code><span>长期研究目录（紧凑元数据）。</span></div></div></section>
          <section class="prose-card" style="margin-top:16px"><h2>${icon('shield', 18)}使用边界</h2><ul><li>科研信息工具，不构成医疗建议。</li><li>预印本未经同行评议；在研登记不代表疗效；新闻动态以原始发布为准。</li><li>方向标签由规则生成，可能有误判；结论摘录直接取自摘要。</li><li>标题、摘要与元数据版权属于原作者与出版方；本站不转载全文。</li></ul></section>
        </div>
      </div>
      <footer class="about-footer"><span>AI4S Medicine · 数据生成于 ${esc(meta.site.generated_at_local || '')}（北京时间）</span><span><a href="https://forrestgump618.github.io/BioLib/" target="_blank" rel="noopener noreferrer">BioLib</a> · <a href="https://github.com/ForrestGump618/ai4s-medicine-hot" target="_blank" rel="noopener noreferrer">GitHub 仓库</a></span></footer>
    </div>`;
  }

  function renderDetail(route) {
    const item = state.details.get(route.id) || state.itemMap.get(route.id);
    if (state.detailError && !item) return errorPage(state.detailError);
    if (!item) return renderNotFound('这条记录可能已被新的快照替换，或链接有误。');
    const track = trackOf(item.topic_id);
    const authors = Array.isArray(item.authors) ? item.authors : [];
    const meta = item.meta || {};
    const ids = [];
    if (item.doi) ids.push(['DOI', item.doi, `https://doi.org/${item.doi}`]);
    if (item.pmid) ids.push(['PMID', item.pmid, `https://pubmed.ncbi.nlm.nih.gov/${item.pmid}/`]);
    if (item.nct_id) ids.push(['NCT 编号', item.nct_id, `https://clinicaltrials.gov/study/${item.nct_id}`]);
    if (item.arxiv_id) ids.push(['arXiv', item.arxiv_id, `https://arxiv.org/abs/${item.arxiv_id}`]);
    const metaCells = [
      `<div class="meta-cell"><small>研究设计</small><p>${esc(item.study_type || typeLabel(item))}</p></div>`,
      `<div class="meta-cell"><small>来源期刊 / 机构</small><p>${esc(item.venue || item.source_name || '—')}</p></div>`,
      `<div class="meta-cell"><small>${item.item_type === 'trial' ? '登记更新' : '发表 / 收录日期'}</small><p>${esc(formatDate(item.published_at, true))}</p></div>`,
      `<div class="meta-cell"><small>首次被本站收录</small><p>${esc(formatDateTime(item.first_seen_at))}</p></div>`,
      ...(item.data_scale ? [`<div class="meta-cell"><small>数据规模（摘要提及）</small><p>${esc(item.data_scale)}</p></div>`] : []),
      ...(item.openness && item.openness.length ? [`<div class="meta-cell"><small>开放资源（摘要 / 元数据）</small><p>${item.openness.map((x) => esc(x)).join('；')}</p></div>`] : []),
      ...(item.diseases && item.diseases.length ? [`<div class="meta-cell"><small>疾病 / 条件</small><p>${item.diseases.map((x) => esc(x)).join('、')}</p></div>`] : []),
    ].concat(ids.map(([label, value, href]) => `<div class="meta-cell"><small>${esc(label)}</small><a href="${esc(safeUrl(href))}" target="_blank" rel="noopener noreferrer">${esc(value)}</a></div>`));
    if (item.retrieved_via === 'europepmc') {
      metaCells.push(`<div class="meta-cell"><small>收录渠道</small><p>Europe PMC 期刊后备索引</p></div>`);
    }
    if (item.source_count > 1) {
      const sources = (item.sources || []).map((s) => `<a href="${esc(safeUrl(s.url))}" target="_blank" rel="noopener noreferrer">${esc(s.source_name || s.source)}</a>`).join(' · ');
      metaCells.push(`<div class="meta-cell"><small>收录平台（${item.source_count} 个，仅用于溯源）</small><p>${sources}</p></div>`);
    }
    for (const link of item.related_versions || []) {
      const record = state.items.find(other => other.id !== item.id && other.doi === link.doi);
      const label = link.type === 'paper' ? '期刊版本' : '预印本';
      const url = record ? hashForItem(record.id) : 'https://doi.org/' + link.doi;
      metaCells.push(`<div class="meta-cell"><small>关联${label} · ${esc(link.source || '来源元数据')}</small><a href="${esc(url)}">${esc(record?.title_zh || record?.title || link.doi)}</a></div>`);
    }
    const tri = (label, value) => {
      const v = Math.max(0, Math.min(100, Number(value) || 0));
      return `<div class="score-box"><small>${label}</small><strong>${Math.round(v)}</strong><div class="bar-track"><span class="bar-fill" style="width:${v}%"></span></div></div>`;
    };
      const tags = Array.from(new Set([...(item.topics || []), ...(item.tags || [])].filter((t) => t && t !== track.name))).slice(0, 12).map((t) => `<span class="tag">${esc(t)}</span>`).join('');
    const tagsInCommon = new Set([...(item.tags || []), ...(item.diseases || [])]);
    const relatedScore = row => (row.topic_id === item.topic_id ? 4 : 0)
      + (row.diseases || []).filter(t => tagsInCommon.has(t)).length * 3
      + (row.tags || []).slice(2).filter(t => tagsInCommon.has(t)).length;
    const related = state.items.filter(i => i.id !== item.id && isResearch(i))
      .map(row => ({ row, score: relatedScore(row) })).filter(x => x.score >= 4)
      .sort((a, b) => b.score - a.score || byScore(a.row, b.row)).slice(0, 3).map(x => x.row);
    const abstractText = localLikeName(item.abstract || '');
    const hasZh = Boolean(item.title_zh || item.summary_zh);
    const showZh = hasZh && state.detailLang !== 'en';
    const showTitle = showZh ? (item.title_zh || item.title) : item.title;
    const original = safeUrl(item.url);
    const source = original !== '#' ? `<a class="btn btn-primary" href="${esc(original)}" target="_blank" rel="noopener noreferrer">${icon('external', 16)}阅读原文${icon('arrowUpRight', 15)}</a>`
      : state.detailError ? '<button class="btn btn-secondary" data-action="reload-data">重试加载原文</button>'
      : state.details.has(item.id) ? '<span class="source-unavailable">原始链接暂不可用</span>' : '<span class="source-unavailable">原文链接加载中…</span>';
    return `<div class="detail-page view-enter" style="${trackVars(track)}">
      <div class="detail-toolbar"><button class="back-btn" type="button" data-action="go-back">${icon('arrowLeft', 16)}返回</button><div class="toolbar-actions">${detailBookmarkBtn(item)}<button class="btn btn-secondary btn-sm btn-copy" type="button" data-action="copy-link" data-id="${esc(item.id)}" aria-label="复制本条链接">${icon('link', 14)}复制链接</button></div></div>
      <article class="detail-card">
        <header class="detail-header">
          <div class="detail-badges">${topicTag(track)}<span class="detail-type">${icon(typeIcon(item), 12)}${typeLabel(item)}</span>${item.featured ? '<span class="detail-type" style="color:var(--accent-ink);background:var(--accent-soft)">本期精选</span>' : ''}${trendBadge(item)}</div>
          ${hasZh ? `<div class="segmented translation-switch" role="group" aria-label="摘要语言"><button class="seg-btn${showZh ? ' active' : ''}" type="button" data-action="set-detail-lang" data-value="zh" aria-pressed="${showZh}">中文速读</button><button class="seg-btn${!showZh ? ' active' : ''}" type="button" data-action="set-detail-lang" data-value="en" aria-pressed="${!showZh}">English original</button></div>` : ''}
          <h1 class="detail-title" lang="${showZh ? 'zh-CN' : 'en'}">${esc(showTitle)}</h1>
          <div class="detail-meta"><span class="venue">${icon('building', 13)}${esc(item.venue || item.source_name || '')}</span><span>${icon('calendar', 13)}${esc(formatDate(item.published_at, true))}</span><span>${icon('clock', 13)}${timeAgo(item.published_at)}</span><span>${icon('layers', 13)}${esc(item.study_type || typeLabel(item))}</span></div>
          ${authors.length ? `<p class="detail-authors">${esc(authors.join(', '))}</p>` : ''}
        </header>
        ${!showZh && item.key_finding && ['paper', 'preprint'].includes(item.item_type) ? `<div class="finding-quote"><div class="label">结论摘录</div><blockquote lang="en">${esc(item.key_finding)}</blockquote></div>` : ''}
        <section class="detail-section"><h2 class="detail-section-title">${showZh ? '中文速读' : '摘要'}<small>${showZh ? '中文速读' : (item.abstract ? `${abstractText.length} 字符` : '暂无摘要')}</small></h2><div class="abstract-text${(showZh ? (item.summary_zh || '') : abstractText) ? '' : ' empty'}"${(showZh ? (item.summary_zh || '') : abstractText) ? ` lang="${showZh ? 'zh-CN' : 'en'}"` : ''}>${esc(showZh ? (item.summary_zh || '') : (abstractText || '源记录未提供摘要。'))}</div>${showZh && item.summary_zh ? `` : ''}${tags ? `<div class="tag-row">${tags}</div>` : ''}</section>
        <section class="detail-section"><h2 class="detail-section-title">研究信息</h2><div class="meta-grid">${metaCells.join('')}</div></section>
        <section class="detail-section"><h2 class="detail-section-title">排序指标<small>站内规则评分</small></h2><div class="score-grid">${tri('编辑评分', item.editorial_score)}${tri('主题相关性', item.ai_relevance)}${tri('证据线索', item.evidence_score)}</div>${qualityDimensionsHtml(item)}</section>
        <details class="heat-explainer"><summary>${icon('hot', 14)}热度 ${Math.round(Number(item.heat) || 0)} 分</summary><p>${esc(item.heat_reason || '')}</p><p>热度只由证据、主题相关性与时效性计算；数据库或索引重复收录不计入热度或独立证据。</p></details>
        <div class="detail-actions">${source}</div>
      </article>
      <section class="comments-card" id="comments" aria-labelledby="comments-title">
        <div class="comments-head">
          <div><span class="comments-eyebrow">READER COMMENTS</span><h2 id="comments-title">读者评论</h2><p>GitHub Issues 托管</p></div>
          <a class="btn btn-secondary btn-sm" href="https://github.com/ForrestGump618/ai4s-medicine-hot/issues" target="_blank" rel="noopener noreferrer">在 GitHub 查看讨论${icon('arrowUpRight', 14)}</a>
        </div>
        <div class="comments-slot" id="comments-slot" data-issue-term="${esc(hashForItem(item.id))}"><div class="comments-skeleton">${icon('comment', 16)}评论区将在滚动到附近时加载…</div></div>
        <noscript><p class="comments-note">启用 JavaScript 后可直接评论，或前往 GitHub Issues 参与讨论。</p></noscript>
      </section>
      ${related.length ? `<section class="related-block"><h2 class="related-title">同方向的更多记录</h2><div class="feed-list">${related.map(feedCard).join('')}</div></section>` : ''}
    </div>
    <div class="detail-dock glass" aria-label="文章快捷操作">${source}${detailBookmarkBtn(item)}</div>`;
  }

  function renderNotFound(message) {
    return `<div class="error-state view-enter"><div class="empty-icon">${icon('compass', 28)}</div><h2>页面不存在</h2><p>${esc(message || '链接可能已经失效，或记录不在当前快照中。')}</p><a class="btn btn-primary btn-sm" href="#/">${icon('compass', 15)}回到首页</a></div>`;
  }

  function render(options = {}) {
    const view = $('#view');
    if (!view) return;
    document.body.dataset.route = state.route.name;
    if (!state.meta && state.loading) { view.innerHTML = skeletonPage(); return; }
    if (!state.meta && state.error) { view.innerHTML = errorPage(state.error); return; }
    let html;
    switch (state.route.name) {
      case 'discover': html = renderDiscover(); break;
      case 'all': html = renderAll(); break;
      case 'topics': html = renderTopics(); break;
      case 'topic': html = renderTopic(state.route); break;
      case 'hot': html = renderHot(); break;
      case 'daily': html = renderDaily(); break;
      case 'weekly': html = renderWeekly(); break;
      case 'watch': html = renderWatch(); break;
      case 'bookmarks': html = renderBookmarks(); break;
      case 'about': html = renderAbout(); break;
      case 'detail': html = renderDetail(state.route); break;
      default: html = renderNotFound();
    }
    const silent = Boolean(options.silent);
    const scrollY = window.scrollY;
    if (silent) document.documentElement.classList.add('silent-render');
    view.innerHTML = html;
    for (const link of view.querySelectorAll('a[target="_blank"][href="#"]')) {
      const note = document.createElement('span');
      note.className = 'source-unavailable';
      note.textContent = '原始链接暂不可用';
      link.replaceWith(note);
    }
    if (silent) {
      // A silent update should never replay the page entrance animation or
      // shift the reader's viewport (especially when appending list pages).
      view.querySelectorAll('.view-enter').forEach((node) => node.classList.remove('view-enter'));
      window.scrollTo(0, scrollY);
      requestAnimationFrame(() => document.documentElement.classList.remove('silent-render'));
    }
    view.setAttribute('aria-busy', 'false');
    updateChrome();
    initRails(view);
    revealCards(view, silent);
    setupComments(view);
  }

  /* ============================================================
     Reader comments — GitHub Issues via Utterances, loaded lazily
     ============================================================ */
  let commentsObserver = null;
  function commentTheme() { return currentTheme() === 'dark' ? 'github-dark' : 'github-light'; }
  function syncCommentTheme() {
    document.querySelectorAll('iframe.utterances-frame').forEach((frame) => {
      try { frame.contentWindow.postMessage({ type: 'set-theme', theme: commentTheme() }, 'https://utteranc.es'); } catch (_) {}
    });
  }
  function setupComments(root) {
    if (commentsObserver) { commentsObserver.disconnect(); commentsObserver = null; }
    const slot = root.querySelector('#comments-slot');
    if (!slot) return;
    const load = () => {
      if (!slot.isConnected || slot.dataset.loaded === '1') return;
      slot.dataset.loaded = '1';
      const script = document.createElement('script');
      script.src = 'https://utteranc.es/client.js';
      script.async = true;
      script.crossOrigin = 'anonymous';
      script.setAttribute('repo', 'ForrestGump618/ai4s-medicine-hot');
      // Utterances strips the hash from URL mapping, so use the per-article
      // document title (which is built from the immutable original title).
      script.setAttribute('issue-term', 'title');
      script.setAttribute('theme', commentTheme());
      script.onerror = () => {
        slot.innerHTML = `<p class="comments-note">评论组件暂时没有加载成功，可以直接前往 <a href="https://github.com/ForrestGump618/ai4s-medicine-hot/issues" target="_blank" rel="noopener noreferrer">GitHub Issues</a> 参与讨论。</p>`;
      };
      slot.replaceChildren(script);
    };
    if ('IntersectionObserver' in window) {
      commentsObserver = new IntersectionObserver((entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) { if (slot.isConnected) { commentsObserver?.disconnect(); commentsObserver = null; load(); } break; }
        }
      }, { rootMargin: '240px 0px' });
      commentsObserver.observe(slot);
    } else {
      load();
    }
  }

  /* ============================================================
     Direction rail: edge hover auto-pan + accessible controls
     ============================================================ */
  let revealObserver;
  function revealCards(root, silent) {
    revealObserver?.disconnect();
    if (silent || !window.IntersectionObserver || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    revealObserver = new IntersectionObserver(entries => {
      let order = 0;
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        const card = entry.target;
        revealObserver.unobserve(card);
        card.animate([{ opacity: 0, transform: 'translateY(12px)' }, { opacity: 1, transform: 'translateY(0)' }],
          { duration: 480, delay: Math.min(order++, 4) * 55, easing: 'cubic-bezier(.22,1,.36,1)', fill: 'backwards' });
      }
    }, {rootMargin: '45px 0px'});
    root.querySelectorAll('.spotlight-card, .rail-card, .track-card, .feed-card, .story-hot-card, .digest-row, .weekly-card').forEach(el => revealObserver.observe(el));
  }
  const railUpdaters = [];
  let railResizeTimer = 0;
  function initRails(root) {
    railUpdaters.length = 0;
    const reduced = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    root.querySelectorAll('[data-edge-scroll]').forEach((rail) => {
      const shell = rail.closest('.rail-shell');
      if (!shell) return;
      const controls = Array.from(shell.querySelectorAll('[data-action="rail-scroll"]'));
      let dir = 0, strength = 0, raf = 0, lastTs = 0, dwellUntil = 0, hover = false;
      const maxScroll = () => Math.max(0, rail.scrollWidth - rail.clientWidth);
      const update = () => {
        const max = maxScroll();
        const overflow = max > 4;
        const canPrev = overflow && rail.scrollLeft > 2;
        const canNext = overflow && rail.scrollLeft < max - 2;
        shell.classList.toggle('has-overflow', overflow);
        shell.classList.toggle('can-prev', canPrev);
        shell.classList.toggle('can-next', canNext);
        shell.classList.toggle('is-pan-prev', hover && dir < 0);
        shell.classList.toggle('is-pan-next', hover && dir > 0);
        controls.forEach((btn) => {
          const on = Number(btn.dataset.value) < 0 ? canPrev : canNext;
          btn.disabled = !on;
          btn.tabIndex = on ? 0 : -1;
          btn.setAttribute('aria-hidden', on ? 'false' : 'true');
        });
      };
      const stop = () => {
        dir = 0; strength = 0; lastTs = 0;
        if (raf) { cancelAnimationFrame(raf); raf = 0; }
        shell.classList.remove('is-pan-prev', 'is-pan-next');
      };
      const step = (ts) => {
        raf = 0;
        if (!dir || !hover || document.hidden) return;
        if (ts < dwellUntil) { raf = requestAnimationFrame(step); return; }
        if (!lastTs) lastTs = ts;
        const dt = Math.min(40, ts - lastTs); lastTs = ts;
        const max = maxScroll();
        if ((dir < 0 && rail.scrollLeft <= 0.5) || (dir > 0 && rail.scrollLeft >= max - 0.5)) {
          stop(); update(); return;
        }
        const speed = 70 + 620 * Math.pow(strength, 1.35);
        rail.scrollLeft = Math.max(0, Math.min(max, rail.scrollLeft + dir * speed * dt / 1000));
        update();
        if (dir) raf = requestAnimationFrame(step);
      };
      const onMove = (event) => {
        if (reduced || event.pointerType === 'touch') return;
        const rect = rail.getBoundingClientRect();
        if (!rect.width) return;
        hover = true;
        const x = event.clientX - rect.left;
        const zone = Math.min(76, Math.max(46, rect.width * 0.11));
        let nextDir = 0, nextStrength = 0;
        if (x <= zone) { nextDir = -1; nextStrength = (zone - Math.max(0, x)) / zone; }
        else if (x >= rect.width - zone) { nextDir = 1; nextStrength = (Math.min(rect.width, x) - (rect.width - zone)) / zone; }
        if (nextDir && nextDir !== dir) { dwellUntil = performance.now() + 120; lastTs = 0; }
        dir = nextDir;
        strength = Math.max(0, Math.min(1, nextStrength));
        if (dir) { if (!raf) raf = requestAnimationFrame(step); }
        else if (raf) { cancelAnimationFrame(raf); raf = 0; }
        update();
      };
      const onLeave = () => { hover = false; stop(); update(); };
      shell.addEventListener('pointermove', onMove);
      shell.addEventListener('pointerenter', (event) => { if (event.pointerType !== 'touch') hover = true; });
      shell.addEventListener('pointerleave', onLeave);
      rail.addEventListener('pointerdown', stop);
      rail.addEventListener('wheel', stop, { passive: true });
      controls.forEach((btn) => btn.addEventListener('click', () => {
        const card = rail.querySelector('.topic-mini-card');
        const stepBy = Math.max(160, rail.clientWidth * 0.55, card ? card.getBoundingClientRect().width + 9 : 140);
        const target = Number(btn.dataset.value) > 0 ? Math.min(maxScroll(), rail.scrollLeft + stepBy) : Math.max(0, rail.scrollLeft - stepBy);
        if (reduced) { rail.scrollLeft = target; update(); }
        else rail.scrollTo({ left: target, behavior: 'smooth' });
      }));
      rail.addEventListener('scroll', () => requestAnimationFrame(update), { passive: true });
      railUpdaters.push(update);
      requestAnimationFrame(update);
    });
  }
  window.addEventListener('resize', () => {
    clearTimeout(railResizeTimer);
    railResizeTimer = setTimeout(() => railUpdaters.forEach((update) => update()), 120);
  });

  /* ============================================================
     Search
     ============================================================ */
  const SEARCH_SUGGESTIONS = ['大语言模型', '液体活检', '单细胞', '计算病理', '医学影像', '临床研究', '科研智能体', '算法公平'];
  let searchCache = new WeakMap();
  async function loadSearchExtras() {
    if (state.searchExtras || state.searchExtrasLoading) return;
    state.searchExtrasLoading = true; state.searchExtrasError = '';
    try {
      await ensureLibrary();
      const url = state.meta?.storage?.search || './data/search.json';
      const data = await fetchVersioned(url, state.meta?.site?.data_version || '');
      state.searchExtras = data.extras || {}; searchCache = new WeakMap();
    } catch (err) { state.searchExtrasError = err.message || '搜索索引加载失败'; }
    finally { state.searchExtrasLoading = false; if (state.searchOpen) renderSearchResults(); }
  }
  function searchIndexFor(item) {
    const cached = searchCache.get(item);
    if (cached) return cached;
    const tr = trackOf(item.topic_id);
    const extras = (state.searchExtras && state.searchExtras[item.id]) || {};
    const idx = {
      title: `${String(item.title || '')} ${String(item.title_zh || '')} ${String(item.summary_zh || '')}`.toLowerCase(),
      venue: String(item.venue || '').toLowerCase(),
      authors: (item.authors || []).join(' ').toLowerCase(),
      track: `${tr.name} ${tr.short || ''} ${tr.description || ''}`.toLowerCase(),
      tags: `${(item.tags || []).join(' ')} ${(extras.ai_methods || item.ai_methods || []).join(' ')} ${item.study_type || ''} ${(item.diseases || []).join(' ')}`.toLowerCase(),
      abstract: `${extras.abstract || item.abstract || ''} ${extras.summary_cn || item.summary_cn || ''} ${item.key_finding || ''} ${item.doi || ''} ${item.pmid || ''} ${item.nct_id || ''}`.toLowerCase()
    };
    searchCache.set(item, idx);
    return idx;
  }
  function renderSearchResults() {
    const input = $('#search-input');
    const results = $('#search-results');
    const meta = $('#search-meta');
    const clear = $('.search-clear');
    if (!input || !results || !meta) return;
    const query = state.searchQuery.trim();
    if (clear) clear.hidden = !query;
    if (query && !state.searchExtras) {
      if (state.searchExtrasError) {
        meta.textContent = '搜索索引暂时没有加载成功';
        results.innerHTML = `<div class="search-empty"><div class="empty-icon">${icon('search', 22)}</div><strong>搜索索引加载失败</strong><p>${esc(state.searchExtrasError)}</p><button class="btn btn-secondary btn-sm" type="button" data-action="retry-search-extras">重试</button></div>`;
      } else {
        meta.textContent = '正在加载搜索索引（含原始摘要全文）…';
        results.innerHTML = `<div class="search-empty"><div class="empty-icon">${icon('search', 22)}</div><strong>准备全文搜索</strong><p>搜索索引按需加载，不影响列表首屏。</p></div>`;
        if (!state.searchExtrasLoading) loadSearchExtras();
      }
      return;
    }
    if (!query) {
      meta.textContent = `在 ${num(state.meta.stats.total)} 条记录中搜索`;
      results.innerHTML = `<div class="search-empty"><div class="empty-icon">${icon('search', 22)}</div><strong>搜索</strong><p>题名、摘要、期刊、作者或方向。</p><div class="search-suggestions">${SEARCH_SUGGESTIONS.map((s) => `<button type="button" class="search-suggestion" data-search-suggestion="${esc(s)}">${esc(s)}</button>`).join('')}</div></div>`;
      return;
    }
    const term = query.toLowerCase().replace(/^(?:(?:https?:\/\/(?:dx\.)?doi\.org\/)|(?:doi|pmid|arxiv)\s*:\s*)/i, '');
    const tokens = term.split(/\s+/).filter(Boolean);
    if (!tokens.length) { results.textContent = '请补充标识符'; return; }
    const matches = [];
    for (const item of state.items) {
      const idx = searchIndexFor(item);
      const ids = [item.doi, item.pmid, item.nct_id, item.arxiv_id];
      if (ids.some(id => id && String(id).toLowerCase() === term)) { matches.push([1000, item]); continue; }
      let ok = true, score = String(item.title).toLowerCase() === term ? 60 : 0;
      for (const token of tokens) {
        let tokenHit = false;
        if (idx.title.includes(token)) { tokenHit = true; score += 12; }
        if (idx.venue.includes(token)) { tokenHit = true; score += 5; }
        if (idx.track.includes(token)) { tokenHit = true; score += 7; }
        if (idx.tags.includes(token)) { tokenHit = true; score += 4; }
        if (idx.authors.includes(token)) { tokenHit = true; score += 3; }
        if (idx.abstract.includes(token)) { tokenHit = true; score += 1; }
        if (!tokenHit) { ok = false; break; }
      }
      if (ok) matches.push([score + (item.featured ? 1 : 0), item]);
    }
    matches.sort((a, b) => b[0] - a[0] || byLatest(a[1], b[1]));
    meta.textContent = matches.length ? `找到 ${matches.length} 条相关记录${matches.length > 18 ? ' · 展示最相关的 18 条' : ''}` : `没有找到与“${query}”匹配的记录`;
    if (!matches.length) {
      results.innerHTML = `<div class="search-empty"><div class="empty-icon">${icon('search', 22)}</div><strong>换一个关键词试试</strong><p>可以缩短查询，或换用英文术语。</p><div class="search-suggestions">${SEARCH_SUGGESTIONS.map((s) => `<button type="button" class="search-suggestion" data-search-suggestion="${esc(s)}">${esc(s)}</button>`).join('')}</div></div>`;
      return;
    }
    results.innerHTML = matches.slice(0, 18).map(([, item]) => {
      const tr = trackOf(item.topic_id);
      const ti = localizedInfo(item);
      return `<a class="search-row" href="${hashForItem(item.id)}" data-item-link="1" style="${trackVars(tr)}"><span class="search-row-icon">${icon(tr.icon, 17)}</span><span class="search-row-main"><span class="search-row-title"${ti.translated ? ` title="${esc(item.title)}"` : ''} lang="${ti.translated ? 'zh-CN' : 'en'}">${esc(ti.title)}</span><span class="search-row-meta"><span class="topic-name">${esc(tr.short)}</span><span>${esc(item.venue || '')}</span><span>${typeLabel(item)}</span><span>${timeAgo(item.published_at)}</span></span></span></a>`;
    }).join('');
  }
  function openSearch() {
    if (!state.meta) return;
    state.searchOpen = true;
    state.lastFocus = document.activeElement;
    const overlay = $('#search-overlay');
    const input = $('#search-input');
    if (!overlay || !input) return;
    overlay.hidden = false;
    document.body.classList.add('search-open');
    const frame = $('.app-frame');
    if (frame) frame.inert = true;
    input.value = state.searchQuery || '';
    renderSearchResults();

    setTimeout(() => { input.focus(); input.select(); }, 40);
  }
  function closeSearch(restoreFocus = true) {
    if (!state.searchOpen) return;
    state.searchOpen = false;
    const overlay = $('#search-overlay');
    if (overlay) overlay.hidden = true;
    document.body.classList.remove('search-open');
    const frame = $('.app-frame');
    if (frame) frame.inert = false;
    if (restoreFocus && state.lastFocus && typeof state.lastFocus.focus === 'function') state.lastFocus.focus();
  }
  function clearSearch() {
    const input = $('#search-input');
    state.searchQuery = '';
    if (input) { input.value = ''; input.focus(); }
    renderSearchResults();
  }

  /* ============================================================
     Bookmarks, copy, toast, actions
     ============================================================ */
  function toast(message, iconName = 'check') {
    const region = $('#toast-region');
    if (!region) return;
    const el = document.createElement('div');
    el.className = 'toast';
    el.innerHTML = `${icon(iconName, 14)}<span></span>`;
    $('span', el).textContent = message;
    region.appendChild(el);
    setTimeout(() => { el.classList.add('out'); setTimeout(() => el.remove(), 280); }, 2400);
  }
  async function copyLink() {
    const url = location.href;
    let ok = false;
    try {
      if (navigator.clipboard && window.isSecureContext) { await navigator.clipboard.writeText(url); ok = true; }
    } catch (_) {}
    if (!ok) {
      const input = document.createElement('textarea');
      input.value = url; input.setAttribute('readonly', ''); input.style.position = 'fixed'; input.style.opacity = '0';
      document.body.appendChild(input); input.select();
      try { ok = document.execCommand('copy'); } catch (_) {}
      input.remove();
    }
    toast(ok ? '本条链接已复制' : '复制未成功，请从地址栏复制', ok ? 'link' : 'info');
  }
  function renderMore(actionName) {
    // Preserve the scroll position and keyboard focus when appending a page.
    // The old render() replayed the entrance animation and dropped the focused
    // button, which made the browser jump back to the top of the list.
    const scrollY = window.scrollY;
    render({ silent: true });
    window.scrollTo(0, scrollY);
    requestAnimationFrame(() => {
      const next = document.querySelector(`[data-action="${actionName}"]`);
      if (next) {
        next.focus({ preventScroll: true });
      } else {
        const cards = document.querySelectorAll('.feed-card');
        const last = cards[cards.length - 1];
        if (last) { last.tabIndex = -1; last.focus({ preventScroll: true }); }
      }
      // Restore once more after focus/layout settles so browser scroll
      // anchoring cannot pull the reader away from newly appended cards.
      window.scrollTo(0, scrollY);
      requestAnimationFrame(() => window.scrollTo(0, scrollY));
    });
  }
  function handleAction(action, el) {
    const f = state.filters, value = el.dataset.value;
    if (['watch-more', 'show-unread', 'show-tracked', 'watch-read', 'toggle-watch'].includes(action)) return watchAction(action, value);
    if (action === 'rail-scroll') return;
    if (action === 'calendar-month' && /^\d{4}-\d{2}$/.test(el.dataset.month || '')) {
      state.calendarMonth = el.dataset.month;
      const pop = document.querySelector('#daily-calendar-pop');
      if (pop) { const target = state.digestTarget || (state.digest && state.digest.date) || ''; pop.innerHTML = calendarHtml(target); positionCalendarPopover(pop); }
      return;
    }
    if (action === 'retry-hot') { state.hot = null; state.hotError = ''; loadHotData(); return; }
    if (action === 'retry-weekly') { state.weeklyError = ''; state.weeklyLoading = true; render({ silent: true }); loadWeeklyForRoute(); return; }
    if (action === 'card-abstract') {
      const id = el.dataset.id; const wrap = el.closest('.feed-abstract-wrap'); const box = wrap ? wrap.querySelector('.feed-abstract') : null;
      if (box) {
        if (!box.hidden) { box.hidden = true; el.setAttribute('aria-expanded', 'false'); el.innerHTML = icon('book', 12) + '原文摘要'; }
        else {
          el.disabled = true;
          (async () => {
            try {
              const text = decodeEntities(await ensureAbstract(id)); box.textContent = text || '原始记录未提供摘要。'; box.hidden = false;
              el.setAttribute('aria-expanded', 'true'); el.innerHTML = icon('book', 12) + '收起摘要';
            } catch (err) { toast('原文摘要加载失败，请稍后重试', 'info'); }
            finally { el.disabled = false; }
          })();
        }
      }
      return;
    }
    if (action === 'retry-search-extras') { state.searchExtrasError = ''; loadSearchExtras(); return; }
    if (action === 'set-detail-lang' && ['zh', 'en'].includes(value)) { state.detailLang = value; render({ silent: true }); return; }
    if (action === 'open-search') return openSearch();
    if (action === 'close-search') return closeSearch();
    if (action === 'clear-search') return clearSearch();
    if (action === 'toggle-theme') return toggleTheme();
    if (action === 'reload-data') { reloadData(true); return; }
    if (action === 'focus-main') { $('#view').focus(); return; }
    if (action === 'bookmark') { toggleBookmark(el); return; }
    if (action === 'retry-bookmarks') { refreshBookmarks(); return; }
    if (action === 'copy-link') { copyLink(); return; }
    if (action === 'go-back') { backToList(); return; }
    if (action === 'set-home-mode' && ['featured', 'all'].includes(value)) { f.homeMode = value; render(); return; }
    if (action === 'set-all-type' && ['all', 'paper', 'preprint', 'trial', 'news', 'repository'].includes(value)) { f.allType = value; f.allLimit = 12; render(); return; }
    if (action === 'set-all-sort' && ['latest', 'heat'].includes(value)) { f.allSort = value; render(); return; }
    if (action === 'set-all-topic') { f.allTopic = value === 'all' || state.trackMap[value] ? value : 'all'; f.allLimit = 12; render(); return; }
    if (action === 'load-more-all') { f.allLimit += 12; renderMore('load-more-all'); return; }
    if (action === 'reset-all-filters') { f.allType = 'all'; f.allTopic = 'all'; f.allSort = 'latest'; f.allLimit = 12; render(); return; }
    if (action === 'set-topic-type' && ['all', 'paper', 'preprint', 'trial', 'news', 'repository'].includes(value)) { f.topicType = value; f.topicLimit = 10; render(); return; }
    if (action === 'set-topic-sort' && ['latest', 'heat'].includes(value)) { f.topicSort = value; render(); return; }
    if (action === 'load-more-topic') { f.topicLimit += 10; renderMore('load-more-topic'); return; }
    if (action === 'reset-topic-filter') { f.topicType = 'all'; f.topicLimit = 10; render(); return; }
    if (action === 'set-layer') { f.layer = value === 'all' || layerOf(value).id ? value : 'all'; render(); return; }
  }

  /* ============================================================
     Event wiring
     ============================================================ */
  function bindEvents() {
    document.addEventListener('click', (event) => {
      const suggestion = event.target.closest('[data-search-suggestion]');
      if (suggestion) {
        const input = $('#search-input');
        state.searchQuery = suggestion.dataset.searchSuggestion || '';
        if (input) { input.value = state.searchQuery; input.focus(); }
        renderSearchResults();
        return;
      }
      const actionEl = event.target.closest('[data-action]');
      if (actionEl) {
        const action = actionEl.dataset.action;
        handleAction(action, actionEl);
        if (action !== 'focus-main') event.preventDefault();
        return;
      }
      rememberListPosition(event);
      if (state.searchOpen && event.target.closest('a.search-row') && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) closeSearch(false);
      followCard(event);
    });
    bindIntent();
    document.addEventListener('change', (event) => { if (event.target && event.target.id === 'weekly-archive-select') { const w = event.target.value; if (/^\d{4}-W\d{2}$/.test(w)) location.hash = '#/weekly/' + w; } });
    document.addEventListener('keydown', (event) => {
      const target = event.target;
      const typing = target && (target.tagName === 'INPUT' || target.tagName === 'TEXTAREA' || target.tagName === 'SELECT' || target.isContentEditable);
      if ((event.key === 'k' || event.key === 'K') && (event.metaKey || event.ctrlKey)) {
        event.preventDefault();
        if (state.searchOpen) closeSearch(); else openSearch();
        return;
      }
      if (event.key === '/' && !typing && !state.searchOpen) { event.preventDefault(); openSearch(); return; }
      if (event.key === 'Escape' && state.searchOpen) { event.preventDefault(); closeSearch(); return; }
      if (event.key === 'Tab' && state.searchOpen) {
        const panel = $('.search-panel');
        const focusable = panel ? $$('button, a[href], input', panel).filter((el) => !el.disabled && !el.hidden && el.getClientRects().length) : [];
        if (!focusable.length) return;
        const first = focusable[0], last = focusable[focusable.length - 1];
        if (event.shiftKey && (target === first || !panel.contains(target))) { event.preventDefault(); last.focus(); }
        else if (!event.shiftKey && (target === last || !panel.contains(target))) { event.preventDefault(); first.focus(); }
        return;
      }
      if (event.key === 'Enter' && !event.isComposing && target && target.id === 'search-input') {
        const first = $('#search-results .search-row');
        if (first) { event.preventDefault(); first.click(); }
        return;
      }
    });
    const searchInput = $('#search-input');
    if (searchInput) searchInput.addEventListener('input', () => {
      state.searchQuery = searchInput.value;
      clearTimeout(state.searchTimer);
      state.searchTimer = setTimeout(renderSearchResults, 65);
    });
    window.addEventListener('hashchange', () => { handleHashChange(); });
    window.addEventListener('storage', (event) => {
      if (event.key === WATCH_KEY || event.key === null) {
        loadWatch();
        if (state.meta && state.route.name === 'watch') render({ silent: true });
        else if (state.meta) updateChrome();
      }
      if (event.key === 'shokax-color-scheme' && ['light', 'dark'].includes(event.newValue)) { applyTheme(event.newValue); syncCommentTheme(); }
    });
  }

  async function init() {
    loadBookmarks();
    loadWatch();
    applyTheme(currentTheme());
    bindEvents();
    let shownCached = false;
    try { shownCached = await loadCachedSnapshot(); } catch (_) {}
    if (shownCached) {
      try { sessionStorage.setItem('ai4s-boot', '1'); } catch (_) {}
      state.currentHash = location.hash || '#/';
      state.route = parseHash();
      prepareDigestForRoute();
      await hydrateCurrentDetail();
      render();
      if (state.route.name === 'weekly') loadWeeklyForRoute();
    }
    try {
      const previousVersion = state.meta && state.meta.site && state.meta.site.data_version;
      const stamp = !shownCached ? null : window.radarBoot
        ? { version: (await window.radarBoot)?.meta?.site?.data_version }
        : await fetchJSON('./data/version.json').catch(() => null);
      if (!shownCached || stamp?.version !== previousVersion) {
        if (!shownCached || (state.route.name !== 'detail' && !state.searchOpen && window.scrollY < 160)) await loadData();
      }
      delete window.radarBoot;
      const changed = !shownCached || previousVersion !== (state.meta.site && state.meta.site.data_version);
      if (changed) {
        state.currentHash = location.hash || '#/';
        state.route = parseHash();
        prepareDigestForRoute();
        await hydrateCurrentDetail();
        render({ silent: shownCached });
        if (state.route.name === 'weekly') loadWeeklyForRoute();
      }
    } catch (_) {
      if (!shownCached) { state.route = { name: 'error' }; render(); return; }
    }
    if (state.route.name === 'daily' && state.digestLoading) loadDigestForRoute();
    if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1')) {
      try { navigator.serviceWorker.register('./sw.js?v=22').catch(() => {}); } catch (_) {}
    }
    // Check once a minute in the background. When the data version changes we
    // swap the snapshot silently: no page reload, no fade-out, no toast, and
    // no repaint while a reader is scrolled into an article or typing.
    state.pollTimer = setInterval(checkForUpdate, 60000);
    document.addEventListener('visibilitychange', () => { if (!document.hidden) checkForUpdate(); });
  }

  // Pointer craft: a brief ring on primary click, matching the personal blog.
  document.addEventListener('pointerdown', (event) => {
    if (event.button !== 0 || event.pointerType === 'touch') return;
    if (!window.matchMedia || !window.matchMedia('(pointer: fine)').matches) return;
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const ring = document.createElement('span');
    ring.className = 'pointer-click-ring';
    ring.setAttribute('aria-hidden', 'true');
    ring.style.setProperty('--cx', `${event.clientX}px`);
    ring.style.setProperty('--cy', `${event.clientY}px`);
    document.body.append(ring);
    const cleanup = () => ring.remove();
    ring.addEventListener('animationend', cleanup, { once: true });
    setTimeout(cleanup, 420);
  }, { passive: true });

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();

/* Daily unique-browser visitors (Beijing day). Full-site UV/PV come from Busuanzi. */
function initDailyVisitorCounter() {
  const script = document.createElement('script');
  script.src = 'https://busuanzi.ibruce.info/busuanzi/2.3/busuanzi.pure.mini.js';
  script.async = true;
  document.head.append(script);
  const el = document.getElementById('abacus_daily_uv'); if (!el) return;
  const siteKey = 'ai4s';
  const ns = 'forrestgump618-ai4s-medicine-hot';
  let today = '';
  try {
    const parts = new Intl.DateTimeFormat('en-US', { timeZone: 'Asia/Shanghai', year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(new Date());
    const get = (t) => (parts.find((p) => p.type === t) || {}).value || '';
    today = `${get('year')}-${get('month')}-${get('day')}`;
  } catch (_) { today = new Date().toISOString().slice(0, 10); }
  const localKey = `mednote_daily_visit_${siteKey}`; let already = false;
  try { already = localStorage.getItem(localKey) === today; } catch (_) {}
  const key = `daily-${today}`;
  const url = `https://abacus.jasoncameron.dev/${already ? 'get' : 'hit'}/${ns}/${key}`;
  const controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
  const timer = controller ? setTimeout(() => controller.abort(), 9000) : null;
  fetch(url, { signal: controller ? controller.signal : undefined, cache: 'no-store' }).then((res) => {
    if (res.status === 404) return { value: 0 };
    if (!res.ok) throw new Error('counter');
    return res.json();
  }).then((data) => {
    const value = Number(data && data.value);
    if (Number.isFinite(value) && value >= 0) {
      el.textContent = String(value);
      try { localStorage.setItem(localKey, today); } catch (_) {}
    }
  }).catch(() => {}).finally(() => { if (timer) clearTimeout(timer); });
}
window.addEventListener('load', () => {
  if ('requestIdleCallback' in window) requestIdleCallback(initDailyVisitorCounter, {timeout: 3000});
  else setTimeout(initDailyVisitorCounter, 1000);
}, { once: true });

/* Keep large Busuanzi counts readable and hide the placeholder once values arrive. */
(function syncSiteCounterFormatting() {
  const uv = document.getElementById('busuanzi_value_site_uv');
  const pv = document.getElementById('busuanzi_value_site_pv');
  if (!uv && !pv) return;
  const sync = () => {
    for (const el of [uv, pv]) {
      if (!el) continue;
      const raw = (el.textContent || '').trim();
      if (/^\d+$/.test(raw) && raw.length > 3) el.textContent = Number(raw).toLocaleString('en-US');
    }
    const ready = (uv && (uv.textContent || '').trim()) || (pv && (pv.textContent || '').trim());
    if (ready) document.querySelectorAll('.site-visit-panel .visit-fallback').forEach((el) => { el.style.display = 'none'; });
  };
  for (const el of [uv, pv]) if (el) { new MutationObserver(sync).observe(el, { childList: true, characterData: true, subtree: true }); }
  [600, 1600, 3200, 6000].forEach((ms) => setTimeout(sync, ms));
})();
