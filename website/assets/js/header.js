// Shared header (with dropdown menus) and footer for every page.
// Each page loads this with: <script src="<root>assets/js/header.js" data-root="<root>" data-page="<id>"></script>
// Links are relative to data-root, so the site works on GitHub Pages under any repo name and from local files.
(function () {
  var script = document.currentScript;
  var root = (script && script.getAttribute('data-root')) || './';
  var page = (script && script.getAttribute('data-page')) || '';
  var R = function (p) { return root + p; };
  var IDX = location.protocol === 'file:' ? 'index.html' : '';
  var P = function (dir) { return root + (dir ? dir + '/' : '') + IDX; };
  var CODE = 'https://github.com/OwenSchillaci/Conweave-Symphony';
  var SITE = 'https://github.com/JayaSinghRathore/CSE589-Final-Project-Website';

  // Fonts (graceful fallback to system fonts when offline)
  if (!document.querySelector('link[data-fonts]')) {
    var l = document.createElement('link');
    l.rel = 'stylesheet'; l.setAttribute('data-fonts', '1');
    l.href = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@400;600&display=swap';
    document.head.appendChild(l);
  }

  var chev = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
  var menus = [
    { id: 'home', label: 'Home', href: P('') },
    { id: 'research', label: 'Research', color: 'violet', items: [
      ['blog', P('blog'), 'Project blog post', 'The story of the project in plain language', '✎', 'violet'],
      ['experiments', P('experiments'), 'Experiment design', 'Profile F topology, workload and treatments', '⚙', 'pink'],
      ['experiments', P('experiments') + '#treatments', 'Treatments', 'All ten routing and feedback designs', '☰', 'amber']
    ] },
    { id: 'results', label: 'Results', color: 'indigo', items: [
      ['results', P('results') + '#findings', 'Key findings', 'What the 1,600 ns-3 runs show', '★', 'indigo'],
      ['results', P('results') + '#explorer', 'CCT explorer', 'Median completion time by chunk and scenario', '▤', 'sky'],
      ['results', P('results') + '#paired', 'Paired comparisons', 'Seed-matched gains and win counts', '⇄', 'pink'],
      ['results', P('results') + '#mechanisms', 'Mechanism counters', 'Marks, NOTIFYs, reroutes and VOQ use', '◎', 'amber'],
      ['results', P('results') + '#figures', 'Figures', 'Charts drawn from the saved ns-3 results', '◧', 'teal']
    ] },
    { id: 'simulators', label: 'Simulators', color: 'green', items: [
      ['simulator', P('simulator'), 'Game simulator', 'Play the Profile F fabric with live switch logs', '▶', 'green'],
      ['network', P('interactive-network-simulator'), 'Network simulator', 'Step-by-step mechanism explorer', '⌘', 'teal']
    ] },
    { id: 'documentation', label: 'Docs', color: 'amber', items: [
      ['documentation', P('documentation') + '#code', 'Code and repositories', 'ns-3 codebase and website source', '{}', 'indigo'],
      ['documentation', P('documentation') + '#config', 'Configuration', 'Flags that select each treatment', '⚑', 'violet'],
      ['documentation', P('documentation') + '#reproduce', 'Reproduce the results', 'Build, run and plot commands', '↻', 'green'],
      ['documentation', P('documentation') + '#papers', 'Papers and references', 'Symphony, ConWeave, DCQCN', '❝', 'amber']
    ] }
  ];
  var groupOf = { blog: 'research', experiments: 'research', results: 'results', simulator: 'simulators', network: 'simulators', documentation: 'documentation', home: 'home' };

  var nav = menus.map(function (m) {
    var current = groupOf[page] === m.id;
    if (!m.items) {
      return '<div class="nav-item' + (current ? ' current' : '') + '"><a class="nav-link" href="' + m.href + '"' + (current ? ' aria-current="page"' : '') + '>' + m.label + '</a></div>';
    }
    var items = m.items.map(function (it) {
      return '<a class="dd-' + it[5] + '" href="' + it[1] + '" role="menuitem"><i class="dd-ic" aria-hidden="true">' + it[4] + '</i><b class="dd-txt"><strong>' + it[2] + '</strong><span>' + it[3] + '</span></b></a>';
    }).join('');
    return '<div class="nav-item' + (current ? ' current' : '') + '"><button class="nav-link" type="button" aria-haspopup="true" aria-expanded="false">' + m.label + chev + '</button><div class="dropdown dd-group-' + m.color + '" role="menu">' + items + '</div></div>';
  }).join('');

  var header =
    '<a class="skip-link" href="#main">Skip to content</a>' +
    '<header class="site-header"><div class="header-inner">' +
      '<a class="brand" href="' + P('') + '"><span class="brand-mark">S×C</span><span>Symphony × ConWeave<small>CSE 589 · University of Michigan</small></span></a>' +
      '<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>' +
      '<nav class="main-nav" id="main-nav" aria-label="Main">' + nav +
        '<a class="nav-link nav-cta" href="' + CODE + '" target="_blank" rel="noopener">ns-3 code ↗</a>' +
      '</nav>' +
    '</div></header>';
  script.insertAdjacentHTML('beforebegin', header);

  var footer =
    '<footer class="site-footer"><div class="container">' +
      '<div class="footer-grid footer-simple">' +
        '<div><h4>Symphony × ConWeave</h4><p>Separating synchronization and congestion feedback in datacenter networks. CSE 589 final project, University of Michigan. Website by Jaya Singh.</p></div>' +
        '<div><h4>Project contributors</h4><p>Owen Schillaci<br>Sayee Naresh Kumar</p></div>' +
        '<div><h4>Code &amp; data</h4><p><a href="' + CODE + '" target="_blank" rel="noopener">ns-3 codebase ↗</a><br><a href="' + SITE + '" target="_blank" rel="noopener">Project repository ↗</a></p></div>' +
      '</div>' +
      '<div class="footer-bottom"><span>© 2026 Jaya Singh</span><span>Measured numbers come from the ns-3 results; the browser simulators are teaching tools.</span></div>' +
    '</div></footer>';
  document.addEventListener('DOMContentLoaded', function () {
    if (!document.querySelector('.site-footer')) document.body.insertAdjacentHTML('beforeend', footer);
  });
})();
