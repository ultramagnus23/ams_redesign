import json, os
OUT = '/home/claude/ams-dash/project'

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%(title)s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>
body{margin:0}
.root{--red:#C4122F;--red-deep:#9E0E26;--blue:#0D3862;--blue-deep:#092847;--beige:#F7EBD3;--beige-2:#FBF3DF;--cool:#6D7F89;--bluegrey:#7F93A0;--misty:#C9D4DB;--ground:#F4F6F8;--surface:#FFFFFF;--sunk:#EEF2F5;--line:#DDE4E9;--ctl:#7F93A0;--ink:#1A2530;--mut:#56656E;--ok:#2F6B3A;--warn:#8A5A00;--warn-bg:#FBF3DF;--todo-bg:#E6EDF4;font-family:'Open Sans',system-ui,sans-serif;font-variant-numeric:tabular-nums;background:var(--ground);color:var(--ink);font-size:14px;line-height:1.5}
.serif{font-family:Georgia,'Times New Roman',serif}
a{color:var(--blue);text-decoration:none}
a:hover{text-decoration:underline;text-underline-offset:3px}
.nav{display:flex;align-items:center;gap:12px;height:40px;padding:0 12px;border-radius:6px;color:rgba(255,255,255,.86);font-size:14px;font-weight:500;text-decoration:none}
.nav:hover{background:rgba(0,0,0,.14);color:#fff;text-decoration:none}
.nav-on{background:#fff;color:var(--red);font-weight:700}
.nav-on:hover{background:#fff;color:var(--red)}
.btn{font:inherit;font-size:13.5px;font-weight:600;border-radius:6px;padding:0 14px;height:36px;display:inline-flex;align-items:center;justify-content:center;gap:8px;cursor:pointer;border:1px solid var(--ctl);background:var(--surface);color:var(--blue);text-decoration:none;white-space:nowrap;box-sizing:border-box}
.btn:hover{background:var(--sunk);text-decoration:none}
.btn:active{transform:translateY(1px)}
.btn-p{background:var(--blue);border-color:var(--blue);color:#fff}
.btn-p:hover{background:var(--blue-deep)}
.btn-sm{height:30px;font-size:12.5px;padding:0 10px}
.btn:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.side a:focus-visible,.side input:focus-visible,.side button:focus-visible{outline-color:#fff}
.seg{font:inherit;font-size:13px;font-weight:600;height:32px;padding:0 12px;border:0;border-radius:5px;background:transparent;color:var(--mut);cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.seg-on{background:var(--surface);color:var(--blue);box-shadow:0 0 0 1px var(--line)}
.trow:hover{background:var(--sunk)}
.card{background:var(--surface);border:1px solid var(--line);border-radius:8px}
.h2{margin:0;font-size:15px;font-weight:700;color:var(--ink)}
.g12{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px}
.s4{grid-column:span 4}.s5{grid-column:span 5}.s7{grid-column:span 7}.s8{grid-column:span 8}.s12{grid-column:span 12}
.chk{display:flex;align-items:center;gap:10px;font-size:13.5px;padding:5px 0;cursor:pointer}
.chk input{width:16px;height:16px;accent-color:var(--blue);margin:0}
@media (max-width:1100px){.s4,.s5,.s7,.s8{grid-column:span 12}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</helmet>
<div class="root" style="min-height: 100vh; display: flex; flex-wrap: wrap">
'''

JALI_DEFS = '''<pattern id="%(id)s" width="%(s)s" height="%(s)s" patternUnits="userSpaceOnUse" viewBox="0 0 80 80">
          <g id="%(id)sT" fill="none" stroke="%(c)s" stroke-width="%(w)s" stroke-linecap="square">
            <path d="M0 0H40V40H0Z"></path>
            <path d="M40 40L0 4M40 40L0 14M40 40L0 26M40 40L6 0M40 40L18 0M40 40L30 0M0 26L14 40M6 0L0 4"></path>
            <path d="M40 40L0 40M40 40L40 0"></path>
          </g>
          <use href="#%(id)sT" transform="translate(80 0) scale(-1 1)"></use>
          <use href="#%(id)sT" transform="translate(0 80) scale(1 -1)"></use>
          <use href="#%(id)sT" transform="translate(80 80) scale(-1 -1)"></use>
        </pattern>'''

def jali(pid, size, color, width):
    return JALI_DEFS % {'id': pid, 's': size, 'c': color, 'w': width}

ROSETTE = '<g fill="none" stroke="#fff" stroke-width="2.6"><circle cx="22" cy="0" r="22"></circle><circle cx="19.05" cy="11" r="22"></circle><circle cx="11" cy="19.05" r="22"></circle><circle cx="0" cy="22" r="22"></circle><circle cx="-11" cy="19.05" r="22"></circle><circle cx="-19.05" cy="11" r="22"></circle><circle cx="-22" cy="0" r="22"></circle><circle cx="-19.05" cy="-11" r="22"></circle><circle cx="-11" cy="-19.05" r="22"></circle><circle cx="0" cy="-22" r="22"></circle><circle cx="11" cy="-19.05" r="22"></circle><circle cx="19.05" cy="-11" r="22"></circle></g>'

SIDEBAR = '''<aside class="side" aria-label="Main menu" style="flex: 0 0 240px; background: var(--red); color: #fff; display: flex; flex-direction: column; height: 100vh; max-height: 920px; min-height: 660px; position: relative; overflow: hidden">
  <div style="display: flex; align-items: center; gap: 10px; padding: 20px 20px 16px">
    <svg width="32" height="32" viewBox="-50 -50 100 100" role="img" aria-label="Ashoka University logo (stand-in, use the official reversed file)">''' + ROSETTE + '''</svg>
    <div style="display: flex; flex-direction: column; line-height: 1">
      <span style="font-size: 20px; font-weight: 700; letter-spacing: -0.01em">ashoka</span>
      <span style="font-size: 8.5px; font-weight: 600; letter-spacing: 0.32em; margin-top: 3px; opacity: 0.9">UNIVERSITY</span>
    </div>
  </div>
  <div style="padding: 0 12px 12px">
    <label style="display: flex; align-items: center; gap: 8px; height: 38px; padding: 0 10px; border-radius: 6px; background: rgba(0,0,0,.16); color: rgba(255,255,255,.85)">
      <svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>
      <span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Find a page</span>
      <input type="search" placeholder="Find a page" style="flex: 1; min-width: 0; border: 0; background: transparent; font: inherit; font-size: 13.5px; color: #fff; outline: none">
      <kbd style="font: inherit; font-size: 11px; font-weight: 600; padding: 0 5px; border: 1px solid rgba(255,255,255,.35); border-radius: 4px">/</kbd>
    </label>
  </div>
  <nav style="padding: 0 12px; display: flex; flex-direction: column; gap: 2px">
    <sc-for list="{{nav}}" as="n" hint-placeholder-count="9">
      <a class="{{n.cls}}" href="{{n.href}}" aria-current="{{n.current}}">
        <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{{n.icon}}"></path></svg>
        <span style="flex: 1">{{n.label}}</span>
        <sc-if value="{{n.badge}}" hint-placeholder-val="{{ false }}"><span style="font-size: 11.5px; font-weight: 700; min-width: 20px; height: 20px; padding: 0 6px; box-sizing: border-box; border-radius: 10px; background: {{n.badgeBg}}; color: {{n.badgeFg}}; display: inline-flex; align-items: center; justify-content: center">{{n.badge}}</span></sc-if>
      </a>
    </sc-for>
  </nav>
  <div aria-hidden="true" style="flex: 1 1 0; min-height: 0; margin-top: 16px; position: relative; overflow: hidden">
    <svg width="100%" height="100%" style="position: absolute; inset: 0">
      <defs>
        ''' + jali('sideJali', 44, 'rgba(255,255,255,0.2)', 1.4) + '''
        <linearGradient id="sideFade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"></stop><stop offset="0.5" stop-color="#fff" stop-opacity="1"></stop></linearGradient>
        <mask id="sideMask"><rect width="100%" height="100%" fill="url(#sideFade)"></rect></mask>
      </defs>
      <rect width="100%" height="100%" fill="url(#sideJali)" mask="url(#sideMask)"></rect>
    </svg>
  </div>
  <div style="padding: 8px 12px 12px; background: var(--red); position: relative">
    <sc-if value="{{menuOpen}}" hint-placeholder-val="{{ false }}">
      <div role="menu" aria-label="Switch profile" style="position: absolute; left: 12px; right: 12px; bottom: 64px; background: #fff; color: var(--ink); border-radius: 8px; box-shadow: 0 8px 24px rgba(26,37,48,.22); padding: 6px; z-index: 2">
        <div style="font-size: 12px; color: var(--mut); padding: 6px 10px 4px">View AMS as</div>
        <sc-for list="{{profiles}}" as="p" hint-placeholder-count="2">
          <button role="menuitemradio" aria-checked="{{p.checked}}" onClick="{{p.pick}}" style="width: 100%; display: flex; align-items: center; gap: 10px; border: 0; background: {{p.bg}}; border-radius: 6px; padding: 8px 10px; font: inherit; text-align: left; cursor: pointer; color: var(--ink)">
            <span style="flex: 1; line-height: 1.3"><span style="display: block; font-size: 13.5px; font-weight: 600">{{p.label}}</span><span style="display: block; font-size: 12px; color: var(--mut)">{{p.sub}}</span></span>
            <sc-if value="{{p.on}}" hint-placeholder-val="{{ false }}"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--blue)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg></sc-if>
          </button>
        </sc-for>
        <div style="border-top: 1px solid var(--line); margin: 6px 0 0; padding: 6px 4px 2px"><a href="#" style="display: block; padding: 6px; font-size: 13px">Profile</a><a href="#" style="display: block; padding: 6px; font-size: 13px">Sign out</a></div>
      </div>
    </sc-if>
    <button onClick="{{toggleMenu}}" aria-haspopup="menu" aria-expanded="{{menuOpen}}" style="width: 100%; display: flex; align-items: center; gap: 10px; padding: 10px; border: 0; border-top: 1px solid rgba(255,255,255,.22); background: transparent; color: #fff; font: inherit; text-align: left; cursor: pointer; border-radius: 0">
      <span aria-hidden="true" style="width: 32px; height: 32px; border-radius: 6px; background: #fff; color: var(--red); display: grid; place-items: center; font-weight: 700; font-size: 12px; flex: 0 0 auto">{{initials}}</span>
      <span style="flex: 1; min-width: 0; line-height: 1.25">
        <span style="display: block; font-size: 13px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{student.name}}</span>
        <span style="display: block; font-size: 12px; opacity: 0.88">{{roleLabel}}</span>
      </span>
      <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 9l4-4 4 4M8 15l4 4 4-4"></path></svg>
    </button>
  </div>
</aside>
'''

SHELL_JS = r'''
    var self = this;
    var st = this.state || {};
    var ICON = {
      today: 'M3 10.5L12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z',
      schedule: 'M4 5h16v15H4zM4 9h16M8 3v4M16 3v4M8 13h3M13 13h3M8 16.5h3',
      attendance: 'M4 6h4v4H4zM10 6h4v4h-4zM16 6h4v4h-4zM4 14h4v4H4zM10 14h4v4h-4zM16 14l4 4M20 14l-4 4',
      courses: 'M4 4.5A1.5 1.5 0 0 1 5.5 3H20v15H5.5A1.5 1.5 0 0 0 4 19.5zM4 19.5A1.5 1.5 0 0 0 5.5 21H20v-3',
      registration: 'M12 8v8M8 12h8M4 4h16v16H4z',
      grades: 'M4 20V10M10 20V4M16 20v-7M22 20H2',
      requests: 'M4 4h16v12H8l-4 4zM8 9h8M8 12h5',
      spaces: 'M3 21h18M5 21V9l7-5 7 5v12M9 21v-6h6v6',
      profile: 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0'
    };
    var NAV = [['today', 'Today', 'Main.dc.html'], ['schedule', 'Schedule', 'Timetable.dc.html'], ['attendance', 'Attendance', '#'], ['courses', 'Courses', '#'], ['registration', 'Registration', 'Catalogue.dc.html'], ['grades', 'Grades & degree', '#'], ['requests', 'Requests & help', '#'], ['spaces', 'Space Booking', 'Spaces.dc.html'], ['profile', 'Profile', '#']];
    var role = st.role || 'student';
    var nav = NAV.map(function (n) {
      var on = n[0] === ACTIVE;
      var badge = (n[0] === 'today' && BADGE) ? BADGE : false;
      return { label: n[1], href: n[2], icon: ICON[n[0]], cls: on ? 'nav nav-on' : 'nav', current: on ? 'page' : 'false', badge: badge, badgeBg: on ? 'var(--red)' : '#fff', badgeFg: on ? '#fff' : 'var(--red)' };
    });
    var profiles = [
      { id: 'student', label: 'Student', sub: 'UG 2025 · Computer Science' },
      { id: 'ta', label: 'Teaching staff', sub: 'UGTA · CS-1101, Monsoon 2026' }
    ].map(function (p) {
      var on = p.id === role;
      return Object.assign({}, p, { on: on, checked: on ? 'true' : 'false', bg: on ? 'var(--sunk)' : 'transparent', pick: function () { self.setState({ role: p.id, menuOpen: false }); } });
    });
    var shell = {
      nav: nav, profiles: profiles,
      menuOpen: !!st.menuOpen,
      toggleMenu: function () { self.setState({ menuOpen: !st.menuOpen }); },
      roleLabel: role === 'ta' ? 'Teaching staff view' : 'Student view',
      student: STUDENT,
      initials: STUDENT.name.split(' ').map(function (s) { return s.charAt(0); }).join('').slice(0, 2).toUpperCase()
    };
'''

TAIL_OPEN = '''</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='%(props)s'>
class Component extends DCLogic {
  renderVals() {
'''
TAIL_CLOSE = '''  }
}
</script>
</body>
</html>
'''

def page(fname, title, main_html, js_body, props, active, badge, student_expr):
    js = ('    var ACTIVE = %r; var BADGE = %s; var STUDENT = %s;\n' % (active, badge, student_expr)) + SHELL_JS + js_body
    html = HEAD % {'title': title} + SIDEBAR + main_html + TAIL_OPEN % {'props': json.dumps(props)} + js + TAIL_CLOSE
    assert '—' not in html and '–' not in html, fname
    open(os.path.join(OUT, fname), 'w').write(html)

SAMPLE_STUDENT = "{ name: 'Aanya Sharma', id: '1020250417' }"
