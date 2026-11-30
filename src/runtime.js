/* Tiny runtime for the page templates: hash routing, {{holes}}, sc-for, sc-if, onClick. No dependencies. */
(function () {
  var APP = document.getElementById('app');
  var TOAST = document.getElementById('toast');
  // state shared by every page (profile switch, menu, sidebar search, catalogue search)
  var G = { role: 'student', menuOpen: false, q: '', cq: '' };
  var handlers = [];

  function DCLogic(name) { this._n = name; this.props = {}; this._s = {}; }
  DCLogic.prototype = {
    get state() { return Object.assign({}, this._s, { role: G.role, menuOpen: G.menuOpen, cq: G.cq }); },
    setState: function (patch) {
      for (var k in patch) { if (k in G) G[k] = patch[k]; else this._s[k] = patch[k]; }
      draw(true);
    }
  };

  var instances = {};
  function instance(route) {
    if (!instances[route]) {
      var Cls = new Function('DCLogic', PAGES[route].src + '\nreturn Component;')(DCLogic);
      instances[route] = new Cls(route);
    }
    return instances[route];
  }

  // ---- template engine ----
  function esc(v) {
    return String(v).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function look(ctx, path) {
    var parts = path.trim().split('.');
    var v = ctx[parts[0]];
    for (var i = 1; i < parts.length && v != null; i++) v = v[parts[i]];
    return v;
  }
  function interp(text, ctx) {
    text = text.replace(/onClick="\{\{\s*([\w.]+)\s*\}\}"/g, function (m, path) {
      var fn = look(ctx, path);
      if (typeof fn !== 'function') return '';
      handlers.push(fn);
      return 'data-click="' + (handlers.length - 1) + '"';
    });
    return text.replace(/\{\{\s*([\w.]+)\s*\}\}/g, function (m, path) {
      var v = look(ctx, path);
      return v == null ? '' : esc(v);
    });
  }
  function child(ctx, name, val) {
    var c = Object.create(ctx); c[name] = val; return c;
  }
  var TAG = /<(\/?)sc-(for|if)\b([^>]*)>/g;
  function tmpl(tpl, ctx) {
    var out = '', pos = 0;
    var open = /<sc-(for|if)\b([^>]*)>/g;
    var m;
    while ((m = open.exec(tpl))) {
      out += interp(tpl.slice(pos, m.index), ctx);
      // find the matching close tag
      TAG.lastIndex = open.lastIndex;
      var depth = 1, t, end = -1, bodyStart = open.lastIndex;
      while ((t = TAG.exec(tpl))) {
        if (t[1] === '/') { depth--; if (depth === 0) { end = t.index; break; } } else depth++;
      }
      var body = tpl.slice(bodyStart, end);
      var attrs = m[2];
      if (m[1] === 'for') {
        var list = look(ctx, /list="\{\{([^}]+)\}\}"/.exec(attrs)[1]) || [];
        var as = /as="([^"]+)"/.exec(attrs)[1];
        for (var i = 0; i < list.length; i++) out += tmpl(body, child(ctx, as, list[i]));
      } else {
        var val = look(ctx, /value="\{\{([^}]+)\}\}"/.exec(attrs)[1]);
        if (val) out += tmpl(body, ctx);
      }
      pos = tpl.indexOf('>', end) + 1;
      open.lastIndex = pos;
    }
    return out + interp(tpl.slice(pos), ctx);
  }

  // ---- routing ----
  function current() {
    var r = (location.hash.replace(/^#\/?/, '') || 'today').split('?')[0];
    return PAGES[r] ? r : 'today';
  }

  function domPath(el) {
    var path = [];
    while (el && el !== APP) {
      var p = el.parentNode; if (!p) return null;
      path.unshift(Array.prototype.indexOf.call(p.childNodes, el));
      el = p;
    }
    return el === APP ? path : null;
  }
  function byPath(path) {
    var el = APP;
    for (var i = 0; i < path.length; i++) { el = el && el.childNodes[path[i]]; }
    return el;
  }

  function draw(keepScroll) {
    var route = current();
    var comp = instance(route);
    var ae = document.activeElement, saved = null;
    if (ae && ae !== document.body && APP.contains(ae)) {
      saved = { path: domPath(ae), s: ae.selectionStart, e: ae.selectionEnd };
    }
    var y = window.scrollY;
    handlers = [];
    var vals = comp.renderVals();
    APP.innerHTML = tmpl(PAGES[route].tpl, vals);
    document.title = PAGES[route].title;
    afterDraw(route);
    if (saved && saved.path) {
      var el = byPath(saved.path);
      if (el && el.focus) {
        el.focus({ preventScroll: true });
        try { if (saved.s != null) el.setSelectionRange(saved.s, saved.e); } catch (x) {}
      }
    }
    window.scrollTo(0, keepScroll ? y : 0);
  }

  // behaviour that is not part of the page templates
  function afterDraw(route) {
    // sidebar "Find a page"
    var q = APP.querySelector('.side input[type="search"]');
    if (q) {
      q.value = G.q;
      q.setAttribute('data-role', 'pagesearch');
      if (G.q) {
        var needle = G.q.toLowerCase();
        Array.prototype.forEach.call(APP.querySelectorAll('.side nav a'), function (a) {
          a.style.display = a.textContent.toLowerCase().indexOf(needle) > -1 ? '' : 'none';
        });
      }
    }
    // catalogue search box
    var cs = APP.querySelector('input[placeholder^="Course title"]');
    if (cs) { cs.value = G.cq; cs.setAttribute('data-role', 'coursesearch'); }
    // names the first heading for screen readers on route change
  }

  APP.addEventListener('click', function (e) {
    var h = e.target.closest('[data-click]');
    if (h) { e.preventDefault(); var fn = handlers[+h.getAttribute('data-click')]; if (fn) fn(); return; }
    var a = e.target.closest('a');
    if (a && a.getAttribute('href') === '#') {
      e.preventDefault();
      var label = a.textContent.trim();
      if (/sign out/i.test(label)) toast('Signed out is not part of this prototype.');
      else toast('This opens in the official AMS, outside this prototype.');
    }
    // close the profile menu when clicking elsewhere
    if (G.menuOpen && !e.target.closest('.side')) { G.menuOpen = false; draw(true); }
  });

  APP.addEventListener('input', function (e) {
    var role = e.target.getAttribute && e.target.getAttribute('data-role');
    if (role === 'pagesearch') { G.q = e.target.value; draw(true); }
    if (role === 'coursesearch') { G.cq = e.target.value; draw(true); }
  });
  APP.addEventListener('keydown', function (e) {
    if (e.target.getAttribute && e.target.getAttribute('data-role') === 'pagesearch' && e.key === 'Enter') {
      var first = Array.prototype.filter.call(APP.querySelectorAll('.side nav a'), function (a) { return a.style.display !== 'none'; })[0];
      if (first) { G.q = ''; location.hash = first.getAttribute('href'); }
    }
    if (e.key === 'Escape' && G.menuOpen) { G.menuOpen = false; draw(true); }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && !/^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement.tagName)) {
      var q = APP.querySelector('.side input[type="search"]');
      if (q) { e.preventDefault(); q.focus(); }
    }
  });

  var tt;
  function toast(msg) {
    TOAST.textContent = msg; TOAST.classList.add('on');
    clearTimeout(tt); tt = setTimeout(function () { TOAST.classList.remove('on'); }, 2600);
  }

  window.addEventListener('hashchange', function () {
    G.menuOpen = false; G.q = '';
    draw(false);
    var m = document.getElementById('main-content');
    if (m) m.focus({ preventScroll: true });
  });
  if (!location.hash) history.replaceState(null, '', '#/today');
  draw(false);
})();
