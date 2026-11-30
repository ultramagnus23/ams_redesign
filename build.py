# Ashoka AMS dashboard generator (current). Run: python3 build.py
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'project')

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


# ---------- TODAY ----------
main_today = open(os.path.join(HERE,'src','main4.html')).read()
js_today = open(os.path.join(HERE,'src','js4.js')).read()
page('Main.dc.html', 'Ashoka AMS, Today', main_today, js_today,
     {"data": {"editor": "enum", "options": ["Sample", "Placeholders"], "default": "Sample"}, "$preview": {"width": 1440, "height": 1460}},
     'today', "(((this.props.data ?? 'Sample') === 'Sample') ? '3' : false)",
     "(((this.props.data ?? 'Sample') === 'Sample') ? { name: 'Aanya Sharma', id: '1020250417' } : { name: 'Student Name', id: '0000000000' })")

# ---------- SEMESTER CALENDAR ----------
main_cal = '''<main style="flex: 999 1 560px; min-width: 0; padding: 28px 36px 56px; box-sizing: border-box; display: flex; flex-direction: column; gap: 22px; max-width: 1280px">
  <header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap">
    <div style="display: flex; flex-direction: column; gap: 6px">
      <h1 class="serif" style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 700; color: var(--blue)">Schedule</h1>
      <span style="font-size: 13.5px; color: var(--mut)">Ashoka Calendar: 2026-2027 · every date, event and deadline</span>
    </div>
    <div style="display: flex; gap: 12px; align-items: center; flex-wrap: wrap">
      <nav aria-label="Schedule views" style="display: inline-flex; gap: 2px; padding: 3px; background: var(--sunk); border-radius: 7px">
        <a class="seg" href="Timetable.dc.html">Weekly timetable</a>
        <a class="seg seg-on" href="Calendar.dc.html" aria-current="page">Academic calendar</a>
      </nav>
      <a class="btn" href="#"><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"></path></svg>Download iCal Class Schedule</a>
    </div>
  </header>

  <section aria-labelledby="h-term" class="card" style="padding: 18px 22px 20px">
    <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px; flex-wrap: wrap; margin-bottom: 14px">
      <h2 id="h-term" class="h2">Monsoon 2026 at a glance</h2>
      <span style="font-size: 12.5px; color: var(--mut)">Each brick is one teaching week</span>
    </div>
    <div style="display: grid; grid-template-columns: repeat(18, minmax(0,1fr)); gap: 3px" role="img" aria-label="{{termLabel}}">
      <sc-for list="{{termWeeks}}" as="w" hint-placeholder-count="18">
        <div style="display: flex; flex-direction: column; gap: 6px; min-width: 0">
          <span style="height: 14px; border-radius: 2px; background: {{w.bg}}; box-shadow: {{w.ring}}"></span>
          <span style="font-size: 11px; color: {{w.fg}}; font-weight: {{w.weight}}; text-align: center; white-space: nowrap">{{w.label}}</span>
        </div>
      </sc-for>
    </div>
    <ol style="list-style: none; margin: 16px 0 0; padding: 14px 0 0; border-top: 1px solid var(--line); display: grid; grid-template-columns: repeat(5, minmax(0,1fr)); gap: 12px">
      <sc-for list="{{milestones}}" as="k" hint-placeholder-count="5">
        <li style="display: flex; flex-direction: column; gap: 2px; padding-left: 12px; border-left: 2px solid {{k.edge}}">
          <span style="font-size: 12px; color: var(--mut)">{{k.when}}</span>
          <span style="font-size: 13.5px; font-weight: 600; color: {{k.fg}}">{{k.title}}</span>
        </li>
      </sc-for>
    </ol>
  </section>

  <div style="display: flex; gap: 20px; align-items: flex-start; flex-wrap: wrap">
    <aside aria-label="Filters" class="card" style="flex: 0 0 248px; padding: 16px 18px; display: flex; flex-direction: column; gap: 16px; box-sizing: border-box">
      <div>
        <div style="font-size: 12.5px; font-weight: 700; margin-bottom: 8px">Entries For</div>
        <div role="radiogroup" style="display: flex; flex-wrap: wrap; gap: 6px">
          <sc-for list="{{audience}}" as="a" hint-placeholder-count="4">
            <button role="radio" aria-checked="{{a.checked}}" onClick="{{a.pick}}" style="font: inherit; font-size: 12.5px; font-weight: 600; height: 28px; padding: 0 10px; border-radius: 5px; cursor: pointer; border: 1px solid {{a.border}}; background: {{a.bg}}; color: {{a.fg}}">{{a.label}}</button>
          </sc-for>
        </div>
      </div>
      <sc-for list="{{groups}}" as="g" hint-placeholder-count="2">
        <div role="group" aria-label="{{g.title}}" style="padding: 14px 0 0; border-top: 1px solid var(--line); min-width: 0">
          <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px">
            <span style="font-size: 12.5px; font-weight: 700">{{g.title}}</span>
            <button style="font: inherit; font-size: 12px; border: 0; background: none; color: var(--blue); cursor: pointer; padding: 0">Select/ Unselect</button>
          </div>
          <sc-for list="{{g.items}}" as="i" hint-placeholder-count="6">
            <label class="chk"><input type="checkbox" defaultChecked="{{i.on}}"><span style="flex: 1">{{i.label}}</span><span style="font-size: 12px; color: var(--mut)">{{i.n}}</span></label>
          </sc-for>
        </div>
      </sc-for>
    </aside>

    <section aria-label="Calendar entries" style="flex: 999 1 520px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
      <sc-for list="{{months}}" as="m" hint-placeholder-count="2">
        <div class="card" style="overflow: hidden">
          <h2 class="serif" style="margin: 0; padding: 14px 22px; font-size: 19px; font-weight: 700; color: var(--blue); background: var(--beige-2); border-bottom: 1px solid var(--line)">{{m.name}}</h2>
          <ul style="list-style: none; margin: 0; padding: 0">
            <sc-for list="{{m.items}}" as="e" hint-placeholder-count="5">
              <li style="position: relative">
                <sc-if value="{{e.todayLine}}" hint-placeholder-val="{{ false }}">
                  <div style="display: flex; align-items: center; gap: 10px; padding: 6px 22px 0"><span style="font-size: 11.5px; font-weight: 700; color: var(--red)">Today, Thu 19 Nov</span><span style="flex: 1; height: 2px; background: var(--red)"></span></div>
                </sc-if>
                <div class="trow" style="display: grid; grid-template-columns: 52px minmax(0,1fr) auto; gap: 16px; align-items: start; padding: 12px 22px; border-bottom: 1px solid var(--line); opacity: {{e.opacity}}">
                  <div style="display: flex; flex-direction: column; align-items: center; line-height: 1.1; padding: 6px 0; border-radius: 6px; background: {{e.dayBg}}; color: {{e.dayFg}}">
                    <span style="font-size: 19px; font-weight: 700">{{e.day}}</span>
                    <span style="font-size: 11px; font-weight: 600">{{e.wd}}</span>
                  </div>
                  <div style="min-width: 0">
                    <a href="#" style="font-size: 14.5px; font-weight: 600; color: var(--ink)">{{e.title}}</a>
                    <div style="font-size: 12.5px; color: var(--mut)">{{e.time}}</div>
                    <div style="display: flex; gap: 6px; margin-top: 6px; flex-wrap: wrap">
                      <span style="font-size: 11.5px; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: var(--sunk); color: var(--mut)">{{e.cal}}</span>
                      <span style="font-size: 11.5px; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: var(--sunk); color: var(--mut)">For: {{e.aud}}</span>
                    </div>
                  </div>
                  <sc-if value="{{e.action}}" hint-placeholder-val="{{ false }}"><a class="btn btn-sm" href="{{e.href}}">{{e.action}}</a></sc-if>
                </div>
              </li>
            </sc-for>
          </ul>
        </div>
      </sc-for>
      <p style="margin: 0; font-size: 12.5px; color: var(--mut)">Click on calendar entry title to view details. The iCal file does not auto-sync entries added later. <a href="#">Read here</a></p>
    </section>
  </div>
</main>
'''

js_cal = r'''
    var aud = st.aud || 'Students';
    var audience = ['All', 'Students', 'Staff/ Faculty', 'Departmental'].map(function (l) {
      var on = l === aud;
      return { label: l, checked: on ? 'true' : 'false', bg: on ? 'var(--blue)' : 'var(--surface)', fg: on ? '#fff' : 'var(--ink)', border: on ? 'var(--blue)' : 'var(--line)', pick: function () { self.setState({ aud: l }); } };
    });
    var groups = [
      { title: 'Calendars', items: [['Academics', 41, 1], ['Admissions', 12, 0], ['Ashoka', 38, 1], ['Careers', 16, 1], ['Finance', 6, 1], ['OGE', 9, 1], ['Holidays', 14, 1], ['Young India Fellowship', 22, 0]] },
      { title: 'Event Type', items: [['Academic Events', 52, 1], ['Admission Events', 10, 0], ['Conference', 7, 1], ['Guest Speakers/ Sessions', 33, 1], ['Sports', 18, 1], ['Student Activities', 46, 1]] }
    ].map(function (g) { return { title: g.title, items: g.items.map(function (i) { return { label: i[0], n: i[1], on: !!i[2] }; }) }; });

    var weekLabels = ['Aug 24', '', '', '', 'Sep 21', '', '', 'Break', 'Oct 19', '', '', '', 'Nov 16', '', '', 'Dec 7', 'Exams', 'Dec 21'];
    var termWeeks = weekLabels.map(function (lab, i) {
      var w = i + 1;
      var isBreak = w === 8, isExam = w === 16 || w === 17, now = w === 13, past = w < 13;
      var bg = now ? 'var(--blue)' : isBreak ? 'var(--beige)' : isExam ? 'var(--misty)' : past ? 'var(--red)' : 'var(--sunk)';
      return { bg: bg, ring: (isExam || isBreak) && !past ? 'inset 0 0 0 1px var(--ctl)' : 'none', label: now ? 'Now' : lab, fg: now ? 'var(--blue)' : 'var(--mut)', weight: now ? '700' : '400' };
    });
    var milestones = [
      { when: 'Mon 24 Aug', title: 'Classes begin', done: 1 },
      { when: '12 to 16 Oct', title: 'Mid-semester break', done: 1 },
      { when: 'Sat 28 Nov', title: 'Drop Course request closes' },
      { when: 'Fri 4 Dec', title: 'Last day of classes' },
      { when: '8 to 16 Dec', title: 'End-semester examinations' }
    ].map(function (k) { return Object.assign(k, { edge: k.done ? 'var(--misty)' : 'var(--red)', fg: k.done ? 'var(--mut)' : 'var(--ink)' }); });

    var E = function (day, wd, title, time, cal, fr, opts) {
      opts = opts || {};
      return { day: day, wd: wd, title: title, time: time, cal: cal, aud: fr, action: opts.action || false, href: opts.href || '#', todayLine: !!opts.today, opacity: opts.past ? '0.55' : '1', dayBg: opts.key ? 'var(--red)' : 'var(--sunk)', dayFg: opts.key ? '#fff' : 'var(--ink)' };
    };
    var months = [
      { name: 'November 2026', items: [
        E('17', 'Tue', 'Philosophy Colloquium: Attention and the moral life', '17-Nov-26 17:00 to 17-Nov-26 18:30', 'Academics', 'All', { past: 1 }),
        E('19', 'Thu', 'Economics Department Seminar: Monetary policy in emerging markets', '19-Nov-26 16:30 to 19-Nov-26 18:00', 'Academics', 'All', { today: 1 }),
        E('20', 'Fri', 'Semester abroad information session, Spring 2027', '20-Nov-26 13:30 to 20-Nov-26 14:30', 'OGE', 'Students'),
        E('24', 'Tue', 'Course Feedback Entry closes', '24-Nov-26', 'Academics', 'Students', { key: 1, action: 'Fill feedback', href: 'Main.dc.html' }),
        E('26', 'Thu', 'Fee demand window opens, Spring 2027', '26-Nov-26 to 10-Dec-26', 'Finance', 'Students'),
        E('28', 'Sat', 'Last day for Drop Course request', '28-Nov-26', 'Academics', 'Students', { key: 1, action: 'Open Registration', href: 'Catalogue.dc.html' })
      ] },
      { name: 'December 2026', items: [
        E('02', 'Wed', 'Course Preregistration opens, Spring 2027', '02-Dec-26 10:00 to 06-Dec-26 23:59', 'Academics', 'Students', { key: 1, action: 'Browse catalogue', href: 'Catalogue.dc.html' }),
        E('04', 'Fri', 'Last day of classes, Monsoon 2026', '04-Dec-26', 'Academics', 'All'),
        E('08', 'Tue', 'End-semester examinations begin', '08-Dec-26 to 16-Dec-26', 'Academics', 'Students', { key: 1 }),
        E('19', 'Sat', 'Winter break begins', '19-Dec-26 to 03-Jan-27', 'Holidays', 'All')
      ] }
    ];
    return Object.assign(shell, {
      audience: audience, groups: groups, termWeeks: termWeeks, milestones: milestones, months: months,
      termLabel: 'Monsoon 2026: 18 weeks, week 13 now; mid-semester break in week 8; examinations in weeks 16 and 17'
    });
'''
page('Calendar.dc.html', 'Ashoka AMS, Semester calendar', main_cal, js_cal,
     {"$preview": {"width": 1440, "height": 1500}}, 'schedule', "'3'", SAMPLE_STUDENT)

# ---------- COURSE CATALOGUE ----------
main_cat = '''<main style="flex: 999 1 560px; min-width: 0; padding: 28px 36px 56px; box-sizing: border-box; display: flex; flex-direction: column; gap: 20px; max-width: 1320px">
  <header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap">
    <div style="display: flex; flex-direction: column; gap: 6px">
      <h1 class="serif" style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 700; color: var(--blue)">Course Catalogue</h1>
      <span style="font-size: 13.5px; color: var(--mut)">Spring 2027 · Undergraduate Programme · select a course to read its details</span>
    </div>
    <div style="display: flex; gap: 10px; flex-wrap: wrap">
      <label style="display: flex; flex-direction: column; gap: 4px; font-size: 12px; color: var(--mut)">Semester/Term
        <select style="font: inherit; font-size: 13.5px; height: 36px; padding: 0 10px; border: 1px solid var(--ctl); border-radius: 6px; background: var(--surface); color: var(--ink)"><option>Spring 2027</option><option>Monsoon 2026</option></select>
      </label>
      <label style="display: flex; flex-direction: column; gap: 4px; font-size: 12px; color: var(--mut)">Academic Programme
        <select style="font: inherit; font-size: 13.5px; height: 36px; padding: 0 10px; border: 1px solid var(--ctl); border-radius: 6px; background: var(--surface); color: var(--ink)"><option>Undergraduate Programme</option><option>ASP</option><option>MA</option></select>
      </label>
    </div>
  </header>

  <div style="display: flex; gap: 20px; align-items: flex-start; flex-wrap: wrap">
    <section aria-label="Courses" style="flex: 1 1 100%; min-width: 0; display: flex; flex-direction: column; gap: 14px">
      <div style="display: flex; gap: 12px; align-items: center; flex-wrap: wrap">
        <label style="flex: 1 1 280px; display: flex; align-items: center; gap: 8px; height: 40px; padding: 0 12px; border: 1px solid var(--ctl); border-radius: 6px; background: var(--surface); color: var(--mut)">
          <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>
          <span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Search courses</span>
          <input type="search" placeholder="Course title, LS code or faculty" style="flex: 1; min-width: 0; border: 0; background: transparent; font: inherit; font-size: 14px; color: var(--ink); outline: none">
        </label>
        <div role="tablist" aria-label="Category" style="display: inline-flex; gap: 2px; padding: 3px; background: var(--sunk); border-radius: 7px; flex-wrap: wrap">
          <sc-for list="{{cats}}" as="c" hint-placeholder-count="4">
            <button class="{{c.cls}}" role="tab" aria-selected="{{c.sel}}" onClick="{{c.pick}}">{{c.label}}<span style="font-size: 11.5px; font-weight: 600; color: var(--mut)">{{c.n}}</span></button>
          </sc-for>
        </div>
      </div>

      <div class="card" style="overflow: hidden">
        <div style="overflow-x: auto">
          <table style="width: 100%; border-collapse: collapse; min-width: 780px">
            <thead>
              <tr style="text-align: left; font-size: 12.5px; color: var(--mut); background: var(--sunk)">
                <th scope="col" style="font-weight: 600; padding: 10px 20px; border-bottom: 1px solid var(--line)">Course Title</th>
                <th scope="col" style="font-weight: 600; padding: 10px 12px; border-bottom: 1px solid var(--line)">Category</th>
                <th scope="col" style="font-weight: 600; padding: 10px 12px; border-bottom: 1px solid var(--line); text-align: right">Course Credits</th>
                <th scope="col" style="font-weight: 600; padding: 10px 20px 10px 12px; border-bottom: 1px solid var(--line)">Faculty</th>
              </tr>
            </thead>
            <tbody>
              <sc-for list="{{rows}}" as="r" hint-placeholder-count="8">
                <tr class="trow" style="border-bottom: {{r.rule}}; background: {{r.rowBg}}">
                  <th scope="row" style="padding: 13px 20px; text-align: left; font-weight: 400; vertical-align: top">
                    <button onClick="{{r.toggle}}" aria-expanded="{{r.expanded}}" style="font: inherit; border: 0; background: none; padding: 0; text-align: left; cursor: pointer; display: flex; gap: 10px; align-items: flex-start; color: var(--ink)">
                      <svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="var(--mut)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-top: 4px; transform: {{r.rot}}"><path d="M9 6l6 6-6 6"></path></svg>
                      <span><span style="display: block; font-size: 14.5px; font-weight: 600">{{r.title}}</span><span style="display: block; font-size: 12.5px; color: var(--mut)">{{r.code}}</span></span>
                    </button>
                  </th>
                  <td style="padding: 13px 12px; vertical-align: top; font-size: 13px">{{r.cat}}</td>
                  <td style="padding: 13px 12px; vertical-align: top; font-size: 13.5px; font-weight: 600; text-align: right">{{r.credits}}</td>
                  <td style="padding: 13px 20px 13px 12px; vertical-align: top; font-size: 13px">{{r.faculty}}<div style="font-size: 12px; color: var(--mut)">TF: {{r.tf}} · UGTA/ GA: {{r.ta}}</div></td>
                </tr>
                <sc-if value="{{r.expanded}}" hint-placeholder-val="{{ false }}">
                  <tr style="border-bottom: 1px solid var(--line); background: var(--beige-2)">
                    <td colspan="4" style="padding: 8px 28px 28px 44px">
                      <div style="display: grid; grid-template-columns: minmax(0,3fr) minmax(260px,2fr); gap: 36px; align-items: start">
                        <div style="display: flex; flex-direction: column; gap: 14px">
                          <h3 class="serif" style="margin: 0; font-size: 24px; line-height: 1.25; font-weight: 700; color: var(--blue)">{{r.title}}</h3>
                          <p style="margin: 0; font-size: 15.5px; line-height: 1.7; max-width: 70ch">{{r.desc}}</p>
                          <a class="btn" href="#" style="align-self: flex-start"><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3h7v7M10 14L21 3M19 14v6H4V5h6"></path></svg>Open Course Doc</a>
                        </div>
                        <dl style="margin: 0; display: grid; grid-template-columns: auto 1fr; gap: 10px 18px; font-size: 14px; background: var(--surface); border: 1px solid var(--line); border-radius: 8px; padding: 18px 20px">
                          <dt style="color: var(--mut)">LS Code</dt><dd style="margin: 0; font-weight: 600">{{r.code}}</dd>
                          <dt style="color: var(--mut)">Category</dt><dd style="margin: 0; font-weight: 600">{{r.cat}}</dd>
                          <dt style="color: var(--mut)">Course Credits</dt><dd style="margin: 0; font-weight: 600">{{r.credits}}</dd>
                          <dt style="color: var(--mut)">Faculty</dt><dd style="margin: 0; font-weight: 600">{{r.faculty}}</dd>
                          <dt style="color: var(--mut)">TF</dt><dd style="margin: 0; font-weight: 600">{{r.tf}}</dd>
                          <dt style="color: var(--mut)">UGTA/ GA</dt><dd style="margin: 0; font-weight: 600">{{r.ta}}</dd>
                          <dt style="color: var(--mut)">Timing</dt><dd style="margin: 0; font-weight: 600">{{r.timing}}</dd>
                          <dt style="color: var(--mut)">Prerequisites</dt><dd style="margin: 0; font-weight: 600">{{r.prereq}}</dd>
                        </dl>
                      </div>
                    </td>
                  </tr>
                </sc-if>

              </sc-for>
            </tbody>
          </table>
        </div>
        <div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 10px 20px; border-top: 1px solid var(--line); font-size: 13px; color: var(--mut); flex-wrap: wrap">
          <span>1 - 8 / {{total}} ({{total}})</span>
          <div style="display: flex; gap: 6px; align-items: center">
            <span>Rows</span>
            <select style="font: inherit; font-size: 13px; height: 30px; border: 1px solid var(--ctl); border-radius: 6px; background: var(--surface); color: var(--ink)"><option>10</option><option>20</option><option>30</option><option>50</option><option>100</option><option>All</option></select>
            <button class="btn btn-sm" aria-label="Previous page">Prev</button><button class="btn btn-sm" aria-label="Next page">Next</button>
          </div>
        </div>
      </div>
    </section>

  </div>
</main>
'''

js_cat = r'''
    var COURSES = [
      { id: 1, code: 'CT-0145', title: 'Reading the City', cat: 'Critical Thinking', credits: 4, faculty: 'Prof. A. Bose', tf: 'R. Kumar', ta: 'S. Jain', timing: 'Mon, Wed 11:40-13:10', prereq: 'None', desc: 'How cities are read, argued over and written about, from Delhi’s colonies to Sonipat’s new towns. Weekly field notes and one long essay.' },
      { id: 2, code: 'FC-0301', title: 'Indian Civilizations', cat: 'Foundation', credits: 4, faculty: 'Prof. N. Rao', tf: 'T. Ali', ta: 'K. Mehra', timing: 'Tue, Thu 10:10-11:40', prereq: 'None', desc: 'A survey of ideas, institutions and material culture across the subcontinent, built around primary sources read in translation.' },
      { id: 3, code: 'CS-2304', title: 'Operating Systems', cat: 'Major', credits: 4, faculty: 'Prof. K. Menon', tf: 'P. Das', ta: 'A. Shah', timing: 'Mon, Wed 15:10-16:40 · DS Fri 10:10-11:40', prereq: 'CS-2201 Data Structures and Algorithms', desc: 'Processes, scheduling, memory, file systems and concurrency, with weekly programming assignments in C on a teaching kernel.' },
      { id: 4, code: 'ECO-2101', title: 'Intermediate Microeconomics', cat: 'Major', credits: 4, faculty: 'Prof. T. Banerjee', tf: 'M. Iyer', ta: 'R. Sen', timing: 'Tue, Thu 13:30-15:00 · DS Fri 13:30-15:00', prereq: 'ECO-1001 Introduction to Economics', desc: 'Consumer and producer theory, general equilibrium and welfare, taught with problem sets and two in-class tests.' },
      { id: 5, code: 'PHI-1201', title: 'Ethics', cat: 'Major', credits: 4, faculty: 'Prof. S. Kapoor', tf: 'V. Rao', ta: 'L. Paul', timing: 'Mon, Wed 11:40-13:10', prereq: 'None', desc: 'What we owe each other: consequentialist, deontological and virtue traditions, with Indian and Western texts read side by side.' },
      { id: 6, code: 'CC-0110', title: 'Theatre Lab', cat: 'Co Curricular', credits: 2, faculty: 'Ms. R. Dutta', tf: 'None', ta: 'None', timing: 'Fri 16:50-18:20', prereq: 'None', desc: 'A practice-based studio ending in a short public performance in the Amphitheatre.' },
      { id: 7, code: 'ENT-2210', title: 'Product Management', cat: 'Major', credits: 4, faculty: 'Prof. P. Narang', tf: 'H. Gill', ta: 'D. Roy', timing: 'Tue, Thu 15:10-16:40', prereq: 'None', desc: 'From problem discovery to launch: interviews, roadmaps and metrics, with a team project for a campus partner.' },
      { id: 8, code: 'MAT-1102', title: 'Linear Algebra', cat: 'Major', credits: 4, faculty: 'Prof. J. Thomas', tf: 'S. Bhat', ta: 'N. Arora', timing: 'Mon, Fri 08:30-10:00', prereq: 'None', desc: 'Vector spaces, linear maps, eigenvalues and inner products, with an eye to data and computation.' }
    ];
    var cat = st.cat || 'All Courses';
    var open = st.open === undefined ? 1 : st.open;
    var counts = { 'All Courses': 184, 'Foundation': 9, 'Critical Thinking': 14, 'Co Curricular': 22 };
    var cats = ['All Courses', 'Foundation', 'Critical Thinking', 'Co Curricular'].map(function (l) {
      var on = l === cat;
      return { label: l, n: counts[l], cls: on ? 'seg seg-on' : 'seg', sel: on ? 'true' : 'false', pick: function () { self.setState({ cat: l }); } };
    });
    var shown = COURSES.filter(function (c) { return cat === 'All Courses' || c.cat === cat; });
    var rows = shown.map(function (c, i) {
      var ex = open === c.id;
      return Object.assign({}, c, {
        expanded: ex, rot: ex ? 'rotate(90deg)' : 'none',
        rule: ex ? '0' : '1px solid var(--line)', rowBg: ex ? 'var(--beige-2)' : 'transparent',
        toggle: function () { self.setState({ open: ex ? 0 : c.id }); }
      });
    });
    return Object.assign(shell, {
      cats: cats, rows: rows, total: cat === 'All Courses' ? 184 : counts[cat]
    });
'''
page('Catalogue.dc.html', 'Ashoka AMS, Course Catalogue', main_cat, js_cat,
     {"$preview": {"width": 1440, "height": 1300}}, 'registration', "'3'", SAMPLE_STUDENT)


# ---------- WEEKLY TIMETABLE (full width, view only) ----------
main_tt = '''<main style="flex: 999 1 560px; min-width: 0; padding: 24px 28px 32px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px; min-height: 100vh">
  <header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; flex-wrap: wrap">
    <div style="display: flex; flex-direction: column; gap: 4px">
      <h1 class="serif" style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 700; color: var(--blue)">Schedule</h1>
      <span style="font-size: 13.5px; color: var(--mut)">Monsoon 2026 · week 13 of 16 · Mon 16 to Fri 20 Nov</span>
    </div>
    <div style="display: flex; gap: 14px; align-items: center; flex-wrap: wrap">
      <div style="display: flex; gap: 14px; font-size: 12.5px; color: var(--mut)">
        <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 14px; height: 10px; border-radius: 2px; background: var(--todo-bg); border: 1px solid rgba(13,56,98,.35)"></span>Lecture</span>
        <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 14px; height: 10px; border-radius: 2px; background: var(--beige-2); border: 1px dashed var(--ctl)"></span>Discussion section</span>
      </div>
      <nav aria-label="Schedule views" style="display: inline-flex; gap: 2px; padding: 3px; background: var(--sunk); border-radius: 7px">
        <a class="seg seg-on" href="Timetable.dc.html" aria-current="page">Weekly timetable</a>
        <a class="seg" href="Calendar.dc.html">Academic calendar</a>
      </nav>
    </div>
  </header>

  <section aria-label="Weekly timetable" class="card" style="flex: 1 1 auto; min-height: 0; display: flex; flex-direction: column; overflow: hidden">
    <div style="flex: 1 1 auto; overflow: auto">
      <div role="table" aria-label="Weekly timetable, Monsoon 2026" style="min-width: 760px; height: 100%; min-height: 640px; display: grid; grid-template-columns: 84px repeat(5, minmax(0,1fr)); grid-template-rows: auto repeat(6, minmax(96px, 1fr))">
        <div role="row" style="display: contents">
          <span role="columnheader" style="padding: 10px 12px; background: var(--sunk); border-bottom: 1px solid var(--line)"></span>
          <sc-for list="{{days}}" as="d" hint-placeholder-count="5">
            <span role="columnheader" style="padding: 10px 14px; font-size: 13px; font-weight: 700; background: {{d.bg}}; color: {{d.fg}}; border-bottom: {{d.rule}}; border-left: 1px solid var(--line)">{{d.label}}<span style="font-weight: 400"> {{d.date}}</span></span>
          </sc-for>
        </div>
        <sc-for list="{{grid}}" as="r" hint-placeholder-count="6">
          <div role="row" style="display: contents">
            <span role="rowheader" style="padding: 10px 12px; font-size: 12px; color: var(--mut); border-bottom: 1px solid var(--line); line-height: 1.3"><span style="display: block; font-weight: 700; color: var(--ink); font-size: 13px">{{r.start}}</span>{{r.end}}</span>
            <sc-for list="{{r.cells}}" as="c" hint-placeholder-count="5">
              <div role="cell" style="padding: 6px; border-bottom: 1px solid var(--line); border-left: 1px solid var(--line); display: flex; background: {{c.bg}}">
                <sc-for list="{{c.items}}" as="b" hint-placeholder-count="1">
                  <div style="flex: 1 1 0; min-width: 0; border-radius: 6px; padding: 10px 12px; background: {{b.bg}}; border: {{b.border}}; display: flex; flex-direction: column; gap: 3px">
                    <span style="font-size: 12px; font-weight: 700; color: var(--blue)">{{b.code}}<span style="font-weight: 600; color: var(--mut)">{{b.kind}}</span></span>
                    <span style="font-size: 14px; font-weight: 600; line-height: 1.3">{{b.title}}</span>
                    <span style="font-size: 12.5px; color: var(--mut); margin-top: auto">{{b.room}} · {{b.who}}</span>
                  </div>
                </sc-for>
              </div>
            </sc-for>
          </div>
        </sc-for>
      </div>
    </div>
  </section>
</main>
'''
js_tt = r'''
    var SLOTS = [['08:30', '10:00'], ['10:10', '11:40'], ['11:40', '13:10'], ['13:30', '15:00'], ['15:10', '16:40'], ['16:50', '18:20']];
    var DAYS = [['Mon', '16 Nov'], ['Tue', '17 Nov'], ['Wed', '18 Nov'], ['Thu', '19 Nov'], ['Fri', '20 Nov']];
    var TODAY = 3;
    var C = [
      { code: 'CS-2201', title: 'Data Structures and Algorithms', room: 'AC-04 · 105', who: 'Prof. R. Iyer', meets: [[0, 0], [3, 0]] },
      { code: 'FC-0306', title: 'Mind and Behaviour', room: 'AC-02 · 210', who: 'Prof. M. Das', meets: [[1, 2], [3, 2]] },
      { code: 'ECO-1001', title: 'Introduction to Economics', room: 'AC-01 · 004', who: 'Prof. T. Banerjee', meets: [[1, 4], [3, 4]], ds: [[2, 3, 'AC-01 · 112', 'TF: N. Rao']] },
      { code: 'CS-2203', title: 'Discrete Mathematics', room: 'AC-04 · 102', who: 'Prof. K. Menon', meets: [[2, 1], [4, 1]] },
      { code: 'ENT-2103', title: 'Venture Design Studio', room: 'AC-03 · 301', who: 'Prof. S. Kapoor', meets: [[1, 3], [4, 3]] }
    ];
    var cell = {};
    C.forEach(function (c) {
      c.meets.forEach(function (m) { cell[m[0] + '-' + m[1]] = { code: c.code, kind: '', title: c.title, room: c.room, who: c.who, bg: 'var(--todo-bg)', border: '1px solid rgba(13,56,98,.35)' }; });
      (c.ds || []).forEach(function (m) { cell[m[0] + '-' + m[1]] = { code: c.code, kind: ' · Discussion section', title: c.title, room: m[2], who: m[3], bg: 'var(--beige-2)', border: '1px dashed var(--ctl)' }; });
    });
    var days = DAYS.map(function (d, i) { var t = i === TODAY; return { label: d[0], date: d[1], bg: t ? 'var(--red)' : 'var(--sunk)', fg: t ? '#fff' : 'var(--ink)', rule: t ? '1px solid var(--red)' : '1px solid var(--line)' }; });
    var grid = SLOTS.map(function (s, si) {
      return { start: s[0], end: s[1], cells: DAYS.map(function (d, di) {
        var e = cell[di + '-' + si];
        return { bg: di === TODAY ? 'rgba(196,18,47,.035)' : 'transparent', items: e ? [e] : [] };
      }) };
    });
    return Object.assign(shell, { days: days, grid: grid });
'''
page('Timetable.dc.html', 'Ashoka AMS, Weekly timetable', main_tt, js_tt,
     {"$preview": {"width": 1440, "height": 900}}, 'schedule', "'3'", SAMPLE_STUDENT)

# ---------- SPACE BOOKING (view only) ----------
main_sp = '''<main style="flex: 999 1 560px; min-width: 0; padding: 28px 32px 48px; box-sizing: border-box; display: flex; flex-direction: column; gap: 18px; max-width: 1360px">
  <header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; flex-wrap: wrap">
    <div style="display: flex; flex-direction: column; gap: 4px">
      <h1 class="serif" style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 700; color: var(--blue)">Space Booking</h1>
      <span style="font-size: 13.5px; color: var(--mut)">Thursday, 19 November · now 11:15 · {{openCount}} open, {{bookedCount}} booked right now</span>
    </div>
    <div style="display: flex; gap: 10px; align-items: center; flex-wrap: wrap">
      <div role="tablist" aria-label="Show" style="display: inline-flex; gap: 2px; padding: 3px; background: var(--sunk); border-radius: 7px">
        <sc-for list="{{filters}}" as="f" hint-placeholder-count="3">
          <button class="{{f.cls}}" role="tab" aria-selected="{{f.sel}}" onClick="{{f.pick}}">{{f.label}}<span style="font-size: 11.5px; font-weight: 600; color: var(--mut)">{{f.n}}</span></button>
        </sc-for>
      </div>
      <div role="tablist" aria-label="Building" style="display: inline-flex; gap: 2px; padding: 3px; background: var(--sunk); border-radius: 7px">
        <sc-for list="{{blds}}" as="b" hint-placeholder-count="5">
          <button class="{{b.cls}}" role="tab" aria-selected="{{b.sel}}" onClick="{{b.pick}}">{{b.label}}</button>
        </sc-for>
      </div>
    </div>
  </header>

  <div role="note" style="display: flex; gap: 10px; align-items: center; padding: 10px 14px; border-radius: 8px; background: var(--beige-2); border: 1px solid #EADFC6; font-size: 13px">
    <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--blue)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v5M12 8h.01"></path></svg>
    <span>This view shows availability only. Bookings are made through the official AMS booking system.</span>
  </div>

  <section aria-label="Room availability today" class="card" style="overflow: hidden">
    <div style="overflow-x: auto">
      <div role="table" style="min-width: 980px">
        <div role="row" style="display: grid; grid-template-columns: 260px repeat(12, minmax(0,1fr)); background: var(--sunk); border-bottom: 1px solid var(--line); position: relative">
          <span role="columnheader" style="padding: 10px 16px; font-size: 12.5px; font-weight: 700">Room</span>
          <sc-for list="{{hours}}" as="h" hint-placeholder-count="12">
            <span role="columnheader" style="padding: 10px 0 10px 6px; font-size: 12px; color: {{h.fg}}; font-weight: {{h.weight}}; border-left: 1px solid var(--line)">{{h.label}}</span>
          </sc-for>
        </div>
        <sc-for list="{{rooms}}" as="r" hint-placeholder-count="10">
          <div role="row" class="trow" style="display: grid; grid-template-columns: 260px repeat(24, minmax(0,1fr)); border-bottom: 1px solid var(--line); min-height: 58px">
            <div role="rowheader" style="padding: 9px 16px; display: flex; flex-direction: column; justify-content: center; gap: 2px; grid-column: 1 / 2">
              <span style="display: flex; align-items: center; gap: 8px; font-size: 13.5px; font-weight: 600">{{r.name}}</span>
              <span style="font-size: 12px; color: var(--mut)">{{r.where}} · seats {{r.cap}}</span>
              <span style="display: inline-flex; align-self: flex-start; align-items: center; gap: 6px; height: 20px; padding: 0 7px; border-radius: 4px; font-size: 11.5px; font-weight: 700; background: {{r.nowBg}}; color: {{r.nowFg}}">{{r.now}}</span>
            </div>
            <sc-for list="{{r.blocks}}" as="b" hint-placeholder-count="3">
              <div role="cell" style="grid-column: {{b.col}}; padding: 6px 2px; display: flex; align-items: stretch; position: relative">
                <div style="flex: 1; border-radius: 5px; padding: 5px 8px; background: {{b.bg}}; border: {{b.border}}; color: {{b.fg}}; display: flex; flex-direction: column; justify-content: center; min-width: 0; overflow: hidden">
                  <span style="font-size: 11.5px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{b.label}}</span>
                  <span style="font-size: 11px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; opacity: 0.9">{{b.time}}</span>
                </div>
              </div>
            </sc-for>
          </div>
        </sc-for>
      </div>
    </div>
    <div style="display: flex; gap: 18px; padding: 12px 16px; font-size: 12.5px; color: var(--mut); border-top: 1px solid var(--line); flex-wrap: wrap; align-items: center">
      <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 14px; height: 10px; border-radius: 2px; background: var(--blue)"></span>Booked</span>
      <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 14px; height: 10px; border-radius: 2px; background: #E7F2EA; border: 1px solid #B9D8C1"></span>Open</span>
      <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="font-weight: 700; color: var(--red)">11:00</span>Current hour</span>
      <span style="margin-left: auto">Showing 08:00 to 20:00 · {{shown}} of 10 rooms</span>
    </div>
  </section>
</main>
'''
js_sp = r'''
    var NOW = 11.25;
    var ROOMS = [
      { name: 'AC-01 · 004', b: 'AC-01', where: 'Academic Block 1', cap: 60, bk: [[8.5, 10, 'Class'], [13.5, 15, 'Class'], [15.17, 16.67, 'Class']] },
      { name: 'AC-01 · 112', b: 'AC-01', where: 'Academic Block 1', cap: 30, bk: [[10.17, 11.67, 'Class'], [17, 19, 'Club meeting']] },
      { name: 'AC-02 · 210', b: 'AC-02', where: 'Academic Block 2', cap: 40, bk: [[11.67, 13.17, 'Class'], [14, 16, 'Workshop']] },
      { name: 'AC-02 · Seminar Room 1', b: 'AC-02', where: 'Academic Block 2', cap: 20, bk: [[9, 12, 'Departmental meeting']] },
      { name: 'AC-03 · 301', b: 'AC-03', where: 'Academic Block 3', cap: 50, bk: [[13.5, 15, 'Class']] },
      { name: 'AC-04 · 102', b: 'AC-04', where: 'Academic Block 4', cap: 45, bk: [[10.17, 11.67, 'Class'], [16, 18, 'Guest lecture']] },
      { name: 'AC-04 · Seminar Room 3', b: 'AC-04', where: 'Academic Block 4', cap: 24, bk: [[11, 14, 'Thesis defence']] },
      { name: 'Library Group Study 2', b: 'Library', where: 'Library, 1st floor', cap: 8, bk: [[18, 20, 'Study group']] },
      { name: 'Library Group Study 4', b: 'Library', where: 'Library, 1st floor', cap: 8, bk: [[9, 11, 'Study group'], [12, 13, 'Study group']] },
      { name: 'Amphitheatre', b: 'Outdoor', where: 'Central lawns', cap: 200, bk: [[17.5, 20, 'Society event']] }
    ];
    var fmt = function (h) { var hh = Math.floor(h), mm = Math.round((h - hh) * 60); return (hh < 10 ? '0' : '') + hh + ':' + (mm < 10 ? '0' : '') + mm; };
    var col = function (h) { return 2 + Math.round((h - 8) * 2); };
    var bookedNow = function (r) { return r.bk.some(function (k) { return k[0] <= NOW && NOW < k[1]; }); };
    var show = st.show || 'All';
    var bld = st.bld || 'All';
    var openCount = ROOMS.filter(function (r) { return !bookedNow(r); }).length;
    var bookedCount = ROOMS.length - openCount;
    var filters = [['All', ROOMS.length], ['Open now', openCount], ['Booked now', bookedCount]].map(function (f) {
      var on = f[0] === show;
      return { label: f[0], n: f[1], cls: on ? 'seg seg-on' : 'seg', sel: on ? 'true' : 'false', pick: function () { self.setState({ show: f[0] }); } };
    });
    var blds = ['All', 'AC-01', 'AC-02', 'AC-03', 'AC-04', 'Library'].map(function (b) {
      var on = b === bld;
      return { label: b === 'All' ? 'All buildings' : b, cls: on ? 'seg seg-on' : 'seg', sel: on ? 'true' : 'false', pick: function () { self.setState({ bld: b }); } };
    });
    var hours = []; for (var h = 8; h < 20; h++) hours.push({ label: fmt(h), fg: (h === 11) ? 'var(--red)' : 'var(--mut)', weight: (h === 11) ? '700' : '400' });
    var rooms = ROOMS.filter(function (r) {
      var b = bookedNow(r);
      return (bld === 'All' || r.b === bld) && (show === 'All' || (show === 'Open now' ? !b : b));
    }).map(function (r) {
      var now = bookedNow(r);
      var blocks = [];
      var sorted = r.bk.slice().sort(function (a, b) { return a[0] - b[0]; });
      var cur = 8;
      sorted.forEach(function (k) {
        if (k[0] - cur >= 0.5) blocks.push({ col: col(cur) + ' / ' + col(k[0]), label: 'Open', time: fmt(cur) + '-' + fmt(k[0]), bg: '#E7F2EA', border: '1px solid #B9D8C1', fg: 'var(--ok)' });
        blocks.push({ col: col(k[0]) + ' / ' + col(k[1]), label: 'Booked · ' + k[2], time: fmt(k[0]) + '-' + fmt(k[1]), bg: 'var(--blue)', border: '1px solid var(--blue)', fg: '#fff' });
        cur = k[1];
      });
      if (20 - cur >= 0.5) blocks.push({ col: col(cur) + ' / ' + col(20), label: 'Open', time: fmt(cur) + '-20:00', bg: '#E7F2EA', border: '1px solid #B9D8C1', fg: 'var(--ok)' });
      var until = now ? sorted.filter(function (k) { return k[0] <= NOW && NOW < k[1]; })[0][1] : (sorted.filter(function (k) { return k[0] > NOW; })[0] || [20])[0];
      return { name: r.name, where: r.where, cap: r.cap, blocks: blocks,
        now: (now ? 'Booked until ' : 'Open until ') + fmt(until),
        nowBg: now ? 'var(--sunk)' : '#E7F2EA', nowFg: now ? 'var(--mut)' : 'var(--ok)' };
    });
    return Object.assign(shell, { filters: filters, blds: blds, hours: hours, rooms: rooms, openCount: openCount, bookedCount: bookedCount, shown: rooms.length });
'''
page('Spaces.dc.html', 'Ashoka AMS, Space Booking', main_sp, js_sp,
     {"$preview": {"width": 1440, "height": 1100}}, 'spaces', "'3'", SAMPLE_STUDENT)

# ---------- canvas ----------
p = OUT + '/canvas.json'
d = json.load(open(p))
d['boards'] = {
  'Main.dc.html': {'x': 0, 'y': 0, 'w': 1440, 'h': 1460, 'title': '1 · Today', 'expand': 'fill', 'is_interactive': True},
  'Timetable.dc.html': {'x': 1520, 'y': 0, 'w': 1440, 'h': 900, 'title': '2 · Schedule: Weekly timetable', 'expand': 'fill', 'is_interactive': True},
  'Calendar.dc.html': {'x': 3040, 'y': 0, 'w': 1440, 'h': 1500, 'title': '3 · Schedule: Academic calendar', 'expand': 'fill', 'is_interactive': True},
  'Catalogue.dc.html': {'x': 4560, 'y': 0, 'w': 1440, 'h': 1300, 'title': '4 · Registration: Course Catalogue', 'expand': 'fill', 'is_interactive': True},
  'Spaces.dc.html': {'x': 6080, 'y': 0, 'w': 1440, 'h': 1100, 'title': '5 · Space Booking (view only)', 'expand': 'fill', 'is_interactive': True}
}
d['order'] = ['Main.dc.html', 'Timetable.dc.html', 'Calendar.dc.html', 'Catalogue.dc.html', 'Spaces.dc.html']
d['notes']['t1'].update(maxW=7520)
for k, y in (('n1', 0), ('n2', 640), ('n3', 1180)):
    d['notes'][k].update(x=7600, y=y)
d['notes']['n1']['text'] = '''Why it looks like this

Flat sidebar, 9 task-named destinations, no submenus, never scrolls: depth costs memory, breadth does not (Larson & Czerwinski 1998; working memory is about 3 to 5 chunks, Cowan 2010).

Today answers three questions: where do I need to be, what is due, is anything wrong.

Attendance per course as a progress bar: classes attended (present or late) out of classes marked. Ashoka allows 3 undocumented absences per course; past that the bar turns amber.

Ashoka jaali (traced from the campus screens): sidebar and the veil over grades. Brick as structure: the red sidebar and the term-week bricks.'''
d['notes']['n3']['text'] = '''For reviewers

Press Play on any screen. Links work between Today, Schedule, Registration and Space Booking.

Try: the name at the bottom of the sidebar (switch to Teaching staff), Show grades on Today, expanding a course in the catalogue, and the Open now / Booked now filters in Space Booking.

Space Booking is view only: no booking can be made from the dashboard.

All names, courses, dates and numbers are sample data.'''
d['noteOrder'] = ['t1', 'n1', 'n2', 'n3']
json.dump(d, open(p, 'w'), indent=2)
exec(open(os.path.join(HERE, 'src', 'extra_pages.py')).read())
exec(open(os.path.join(HERE, 'src', 'site.py')).read())
print('gen4 done')
