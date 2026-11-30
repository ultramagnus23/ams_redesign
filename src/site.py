# Assembles the single-page site (index.html) from the generated page files.
# Executed by build.py after all pages are written. Uses HERE, OUT, json, os, re.
import re

PAGES = [
    # route, file, dir, document title
    ('today', 'Main.dc.html', OUT, 'Today'),
    ('schedule', 'Timetable.dc.html', OUT, 'Schedule'),
    ('calendar', 'Calendar.dc.html', OUT, 'Academic calendar'),
    ('attendance', 'Attendance.dc.html', EXTRA_OUT, 'Attendance'),
    ('courses', 'Courses.dc.html', EXTRA_OUT, 'Courses'),
    ('registration', 'Catalogue.dc.html', OUT, 'Course Catalogue'),
    ('grades', 'Grades.dc.html', EXTRA_OUT, 'Grades & degree'),
    ('requests', 'Requests.dc.html', EXTRA_OUT, 'Requests & help'),
    ('spaces', 'Spaces.dc.html', OUT, 'Space Booking'),
    ('profile', 'Profile.dc.html', EXTRA_OUT, 'Profile'),
    ('announcements', 'Announcements.dc.html', EXTRA_OUT, 'Announcements'),
]
ROUTE_OF = {f: r for r, f, d, t in PAGES}

def between(s, a, b):
    i = s.index(a) + len(a)
    return s[i:s.index(b, i)]

css_lines, seen = [], set()
specs = []
for route, fname, d, title in PAGES:
    src = open(os.path.join(d, fname)).read()
    for ln in between(src, '<style>', '</style>').split('\n'):
        if ln.strip() and ln not in seen:
            seen.add(ln); css_lines.append(ln)
    root_open = src.index('<div class="root"')
    tpl = src[src.index('\n', root_open) + 1: src.index('</div>\n</x-dc>')]
    js = between(src, "data-dc-script data-props='", '</script>')
    js = js[js.index('\n') + 1:]          # drop the rest of the script tag line

    # links between pages become routes
    for f, r in ROUTE_OF.items():
        tpl = tpl.replace('href="%s"' % f, 'href="#/%s"' % r)
        js = js.replace("'%s'" % f, "'#/%s'" % r)
    js = re.sub(r"\['(attendance|courses|grades|requests|profile)', '([^']*)', '#'\]", r"['\1', '\2', '#/\1']", js)
    js = js.replace("['registration', 'Registration', '#/registration']", "['registration', 'Registration', '#/registration']")
    # sidebar menu: Profile link
    tpl = re.sub(r'<a href="#"([^>]*)>Profile</a>', r'<a href="#/profile"\1>Profile</a>', tpl)
    # buttons that used to be dead ends
    for label, rt in [('Open Attendance', 'attendance'), ('Open Grades', 'grades'), ('Open Requests', 'requests')]:
        tpl = re.sub(r'(<a [^>]*?)href="#"([^>]*>\s*)' + label, r'\1href="#/%s"\2%s' % (rt, label), tpl)
    tpl = re.sub(r'(<a [^>]*?)href="#"([^>]*>\s*)Open Campus', r'\1href="#/announcements"\2All announcements', tpl)
    js = js.replace("href: opts.href || '#'", "href: opts.href || '#'")
    # Calendar entry links that pointed at pages
    if route == 'registration':
        # working search box on the catalogue
        js = js.replace("return cat === 'All Courses' || c.cat === cat; });",
                        "return (cat === 'All Courses' || c.cat === cat) && (!st.cq || (c.code + ' ' + c.title + ' ' + c.faculty).toLowerCase().indexOf(st.cq.toLowerCase()) > -1); });")
        js = js.replace("total: cat === 'All Courses' ? 184 : counts[cat]",
                        "total: st.cq ? shown.length : (cat === 'All Courses' ? 184 : counts[cat])")
        assert 'st.cq' in js
    tpl = tpl.replace('<main ', '<main id="main-content" tabindex="-1" ', 1)
    specs.append({'route': route, 'title': title, 'tpl': tpl, 'js': js})

# the profile page now has the shell's own page heading; make the route set explicit
ROUTES = [{'route': s['route'], 'title': s['title']} for s in specs]

def js_literal(s):
    return json.dumps(s).replace('</', '<\\/')

page_defs = ',\n'.join('  %s: { title: %s, tpl: %s, src: %s }' % (
    js_literal(s['route']), js_literal(s['title'] + ' | Ashoka AMS'), js_literal(s['tpl']), js_literal(s['js'])) for s in specs)

RUNTIME = open(os.path.join(HERE, 'src', 'runtime.js')).read()

html = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Today | Ashoka AMS</title>
<meta name="description" content="Prototype of a redesigned Ashoka University AMS student dashboard. All data is sample data.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>
''' + '\n'.join(css_lines) + '''
html{scroll-behavior:auto}
.root{font-family:'Open Sans',system-ui,-apple-system,'Segoe UI',sans-serif}
.side{position:sticky!important;top:0;align-self:flex-start;height:100vh!important;max-height:none!important;min-height:620px!important}
#toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%);background:var(--ink);color:#fff;font-size:13px;padding:10px 16px;border-radius:8px;box-shadow:0 8px 24px rgba(26,37,48,.25);opacity:0;pointer-events:none;transition:opacity .18s;z-index:50;max-width:calc(100vw - 32px)}
#toast.on{opacity:1}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:var(--blue);padding:8px 12px;border-radius:6px;z-index:60;font-weight:600}
.skip:focus{left:8px}
@media (max-width:860px){
  .side{position:static!important;height:auto!important;min-height:0!important;flex:1 1 100%!important}
  .side nav{flex-direction:row!important;flex-wrap:wrap}
  .side nav a{height:36px}
  .side>div[aria-hidden="true"]{display:none}
  main{padding:20px 16px 40px!important}
}
</style>
</head>
<body style="margin:0;background:var(--ground)">
<button class="skip" onclick="var m=document.getElementById('main-content');if(m)m.focus()" style="border:0;font:inherit">Skip to content</button>
<div id="app" class="root" style="min-height: 100vh; display: flex; flex-wrap: wrap"></div>
<div id="toast" role="status" aria-live="polite"></div>
<script>
var PAGES = {
''' + page_defs + '''
};
var ROUTE_ORDER = ''' + json.dumps([s['route'] for s in specs]) + ''';
''' + RUNTIME + '''
</script>
</body>
</html>
'''
assert '—' not in html and '–' not in html
open(os.path.join(HERE, 'index.html'), 'w').write(html)
print('site built:', len(html), 'bytes,', len(specs), 'routes')
