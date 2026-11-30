# Extra pages for the single-page site: Attendance, Courses, Grades & degree,
# Requests & help, Profile, Announcements. Executed by build.py (uses page(), OUT, json).
# They reuse the same sample data as the Today page and add no new data.

EXTRA_OUT = os.path.join(HERE, 'site', 'pages')
os.makedirs(EXTRA_OUT, exist_ok=True)
_OUT_SAVE = OUT
OUT = EXTRA_OUT

STUDENT_EXPR = "{ name: 'Aanya Sharma', id: '1020250417' }"
PROPS = {"$preview": {"width": 1440, "height": 1000}}

DATA_JS = r'''
    var D = {
      date: 'Thursday, 19 November', term: 'Monsoon 2026', week: 'week 13 of 16',
      student: { name: 'Aanya Sharma', id: '1020250417', cgpa: '3.41', credits: '46', lastGpa: '3.52', major: 'Computer Science' },
      courses: [
        { code: 'FC-0306', title: 'Mind and Behaviour', faculty: 'Prof. M. Das', next: 'Today 11:40', room: 'AC-02 · 210', s: 'PPPAPPPPPPPPLPPPPPPPPPPP', fb: 'open' },
        { code: 'ECO-1001', title: 'Introduction to Economics', faculty: 'Prof. T. Banerjee', next: 'Today 15:10', room: 'AC-01 · 004', s: 'PPAPPAPPPAPPPPLPPAPPPPP', fb: 'done' },
        { code: 'CS-2203', title: 'Discrete Mathematics', faculty: 'Prof. K. Menon', next: 'Fri 10:10', room: 'AC-04 · 102', s: 'PPPPPPPPPPPPPPPPPPPPPPP', fb: 'open' },
        { code: 'CS-2201', title: 'Data Structures and Algorithms', faculty: 'Prof. R. Iyer', next: 'Mon 08:30', room: 'AC-04 · 105', s: 'PPPPPPLPPPAPPPPPPPPPPPPP', fb: 'done' },
        { code: 'ENT-2103', title: 'Venture Design Studio', faculty: 'Prof. S. Kapoor', next: 'Tue 13:30', room: 'AC-03 · 301', s: 'PPPPLPPPAPPPPPPPPPPPPPP', fb: 'done' }
      ],
      news: [
        { title: 'Spring 2027 Course Catalogue is now live', from: 'Office of Academic Affairs', date: '18 Nov' },
        { title: 'Library hours extended through examinations', from: 'HDFC Library', date: '17 Nov' },
        { title: 'Weekend shuttle timings revised', from: 'Campus updates', date: '15 Nov' }
      ],
      requests: [
        { title: 'Room AC not cooling', meta: 'Service request SR-20418 · raised 16 Nov', status: 'In progress', fg: 'var(--warn)', bg: 'var(--warn-bg)' },
        { title: 'Extended exam time', meta: 'Academic accommodation · Monsoon 2026', status: 'Approved', fg: 'var(--ok)', bg: '#E7F2EA' },
        { title: 'Office hours, Prof. K. Menon', meta: 'Fri 20 Nov, 16:00 · AC-04 · 312', status: 'Booked', fg: 'var(--ok)', bg: '#E7F2EA' }
      ]
    };
    function stats(c) {
      var t = { P: 0, L: 0, A: 0 };
      c.s.split('').forEach(function (ch) { if (t[ch] !== undefined) t[ch]++; });
      var marked = t.P + t.L + t.A;
      var over = Math.max(0, t.A - 3);
      var pctNum = marked ? Math.round(((t.P + t.L) / marked) * 1000) / 10 : 0;
      return { t: t, marked: marked, over: over, pctNum: pctNum };
    }
'''

HEADER = '''<main style="flex: 999 1 560px; min-width: 0; padding: 28px 32px 48px; box-sizing: border-box; display: flex; flex-direction: column; gap: 18px; max-width: 1360px">
  <header style="display: flex; flex-direction: column; gap: 4px">
    <h1 class="serif" style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 700; color: var(--blue)">%(h1)s</h1>
    <span style="font-size: 13.5px; color: var(--mut)">%(sub)s</span>
  </header>
'''

# ---------------- ATTENDANCE ----------------
att_main = HEADER % {'h1': 'Attendance', 'sub': '{{term}}, {{week}} · counted per course, classes attended out of classes marked'} + '''
  <div role="note" style="display: flex; gap: 10px; align-items: center; padding: 10px 14px; border-radius: 8px; background: var(--beige-2); border: 1px solid #EADFC6; font-size: 13px">
    <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--blue)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v5M12 8h.01"></path></svg>
    <span>Each course allows 3 undocumented absences. After that, the instructor’s own policy applies.</span>
  </div>
  <div style="display: flex; gap: 18px; font-size: 12.5px; color: var(--mut); flex-wrap: wrap">
    <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 12px; height: 12px; border-radius: 3px; background: var(--blue)"></span>Present</span>
    <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 12px; height: 12px; border-radius: 3px; background: #6D8AA6"></span>Late (counts as attended)</span>
    <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 12px; height: 12px; border-radius: 3px; background: #fff; border: 2px solid var(--warn); box-sizing: border-box"></span>Absent</span>
  </div>
  <div style="display: flex; flex-direction: column; gap: 14px">
    <sc-for list="{{rows}}" as="c" hint-placeholder-count="5">
      <section class="card" style="padding: 18px 22px; display: flex; flex-direction: column; gap: 12px">
        <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px; flex-wrap: wrap">
          <div><span class="mono" style="font-size: 12px; color: var(--mut)">{{c.code}}</span><h2 class="h2" style="font-size: 16px; margin-top: 2px">{{c.title}}</h2><div style="font-size: 12.5px; color: var(--mut)">{{c.faculty}}</div></div>
          <div style="text-align: right"><div style="font-size: 26px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.1">{{c.pct}}</div><div style="font-size: 12.5px; color: {{c.absColor}}">{{c.line}}</div></div>
        </div>
        <div role="progressbar" aria-label="{{c.label}}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{{c.pctNum}}" style="height: 8px; border-radius: 4px; background: var(--sunk); box-shadow: inset 0 0 0 1px var(--line); overflow: hidden">
          <div style="height: 100%; width: {{c.pctWidth}}; background: {{c.barColor}}; border-radius: 4px"></div>
        </div>
        <div style="display: flex; flex-wrap: wrap; gap: 4px" aria-label="Class by class record">
          <sc-for list="{{c.sessions}}" as="x" hint-placeholder-count="20"><span title="{{x.title}}" style="width: 18px; height: 18px; border-radius: 3px; background: {{x.bg}}; border: {{x.border}}; box-sizing: border-box"></span></sc-for>
        </div>
      </section>
    </sc-for>
  </div>
</main>
'''
att_js = DATA_JS + r'''
    var rows = D.courses.map(function (c) {
      var s = stats(c);
      var sessions = c.s.split('').map(function (ch, i) {
        var bg = ch === 'P' ? 'var(--blue)' : (ch === 'L' ? '#6D8AA6' : '#fff');
        return { bg: bg, border: ch === 'A' ? '2px solid var(--warn)' : '0', title: 'Class ' + (i + 1) + ': ' + (ch === 'P' ? 'present' : ch === 'L' ? 'late' : 'absent') };
      });
      return {
        code: c.code, title: c.title, faculty: c.faculty, sessions: sessions,
        pct: s.pctNum.toFixed(1) + '%', pctNum: s.pctNum, pctWidth: s.pctNum + '%',
        barColor: s.over ? 'var(--warn)' : 'var(--blue)', absColor: s.over ? 'var(--warn)' : 'var(--mut)',
        label: 'Attendance ' + s.pctNum.toFixed(1) + ' percent',
        line: (s.t.P + s.t.L) + ' of ' + s.marked + ' classes · ' + s.t.A + ' absent' + (s.over ? ', policy applies' : '')
      };
    });
    return Object.assign(shell, { rows: rows, term: D.term, week: D.week });
'''
page('Attendance.dc.html', 'Ashoka AMS, Attendance', att_main, att_js, PROPS, 'attendance', 'false', STUDENT_EXPR)

# ---------------- COURSES ----------------
crs_main = HEADER % {'h1': 'Courses', 'sub': '{{term}} · {{count}} courses this term'} + '''
  <section class="card" style="overflow: hidden">
    <div style="overflow-x: auto">
      <table style="width: 100%; border-collapse: collapse; min-width: 760px; text-align: left">
        <thead><tr style="background: var(--sunk); border-bottom: 1px solid var(--line)">
          <th scope="col" style="padding: 11px 14px 11px 22px; font-size: 12.5px; font-weight: 600; color: var(--mut)">Course</th>
          <th scope="col" style="padding: 11px 14px; font-size: 12.5px; font-weight: 600; color: var(--mut)">Next class</th>
          <th scope="col" style="padding: 11px 14px; font-size: 12.5px; font-weight: 600; color: var(--mut)">Attendance</th>
          <th scope="col" style="padding: 11px 22px 11px 14px; font-size: 12.5px; font-weight: 600; color: var(--mut)">Feedback</th>
        </tr></thead>
        <tbody>
          <sc-for list="{{rows}}" as="c" hint-placeholder-count="5">
            <tr class="trow" style="border-bottom: 1px solid var(--line)">
              <th scope="row" style="padding: 14px 14px 14px 22px; font-weight: 400; vertical-align: middle">
                <span class="mono" style="font-size: 12px; color: var(--mut)">{{c.code}}</span>
                <span style="display: block; font-size: 14.5px; font-weight: 600">{{c.title}}</span>
                <span style="display: block; font-size: 12.5px; color: var(--mut)">{{c.faculty}}</span>
              </th>
              <td style="padding: 14px; vertical-align: middle; font-size: 13.5px; white-space: nowrap"><span style="font-weight: 600">{{c.next}}</span><div style="font-size: 12.5px; color: var(--mut)">{{c.room}}</div></td>
              <td style="padding: 14px; vertical-align: middle; font-size: 13.5px"><span style="font-weight: 600">{{c.pct}}</span><div style="font-size: 12.5px; color: {{c.absColor}}">{{c.line}}</div></td>
              <td style="padding: 14px 22px 14px 14px; vertical-align: middle; font-size: 13px">
                <sc-if value="{{c.fbDone}}" hint-placeholder-val="{{ true }}"><span style="color: var(--mut)">Submitted</span></sc-if>
                <sc-if value="{{c.fbOpen}}" hint-placeholder-val="{{ false }}"><a href="#" style="font-weight: 600">Fill now</a></sc-if>
              </td>
            </tr>
          </sc-for>
        </tbody>
      </table>
    </div>
  </section>
  <div style="display: flex; gap: 10px; flex-wrap: wrap">
    <a class="btn" href="#/schedule">Weekly timetable</a>
    <a class="btn" href="#/attendance">Attendance details</a>
    <a class="btn" href="#/registration">Course Catalogue</a>
  </div>
</main>
'''
crs_js = DATA_JS + r'''
    var rows = D.courses.map(function (c) {
      var s = stats(c);
      return { code: c.code, title: c.title, faculty: c.faculty, next: c.next, room: c.room,
        pct: s.pctNum.toFixed(1) + '%', absColor: s.over ? 'var(--warn)' : 'var(--mut)',
        line: (s.t.P + s.t.L) + ' of ' + s.marked + ' classes · ' + s.t.A + ' absent' + (s.over ? ', policy applies' : ''),
        fbDone: c.fb === 'done', fbOpen: c.fb === 'open' };
    });
    return Object.assign(shell, { rows: rows, term: D.term, count: rows.length });
'''
page('Courses.dc.html', 'Ashoka AMS, Courses', crs_main, crs_js, PROPS, 'courses', 'false', STUDENT_EXPR)

# ---------------- GRADES & DEGREE ----------------
VEIL = '''<pattern id="veilP2" width="22" height="22" patternUnits="userSpaceOnUse" viewBox="0 0 40 40">
          <g fill="none" stroke="rgba(196,18,47,0.55)" stroke-width="1.3" stroke-linejoin="round">
            <rect x="12" y="12" width="16" height="16"></rect>
            <rect x="12" y="12" width="16" height="16" transform="rotate(45 20 20)"></rect>
            <rect x="-8" y="-8" width="16" height="16"></rect><rect x="32" y="-8" width="16" height="16"></rect><rect x="-8" y="32" width="16" height="16"></rect><rect x="32" y="32" width="16" height="16"></rect>
            <rect x="-8" y="-8" width="16" height="16" transform="rotate(45 0 0)"></rect><rect x="32" y="-8" width="16" height="16" transform="rotate(45 40 0)"></rect><rect x="-8" y="32" width="16" height="16" transform="rotate(45 0 40)"></rect><rect x="32" y="32" width="16" height="16" transform="rotate(45 40 40)"></rect>
            <path d="M20 0v5.9M20 34.1V40M0 20h5.9M34.1 20H40"></path>
            <circle cx="20" cy="20" r="3"></circle>
          </g>
        </pattern>'''
grd_main = HEADER % {'h1': 'Grades &amp; degree', 'sub': 'Hidden until you choose to see them'} + '''
  <section class="card" style="padding: 22px 26px; display: flex; flex-direction: column; gap: 16px; max-width: 760px">
    <div style="display: flex; justify-content: space-between; align-items: baseline">
      <h2 class="h2">Your standing</h2>
      <sc-if value="{{revealed}}" hint-placeholder-val="{{ false }}"><button class="btn btn-sm" onClick="{{toggle}}">Hide</button></sc-if>
    </div>
    <div style="position: relative; border-radius: 6px; overflow: hidden; min-height: 96px">
      <div style="display: flex; gap: 48px; padding: 10px 0 14px" aria-hidden="{{veiled}}">
        <div><div style="font-size: 44px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.1">{{s.cgpa}}</div><div style="font-size: 13px; color: var(--mut)">CGPA</div></div>
        <div><div style="font-size: 44px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.1">{{s.lastGpa}}</div><div style="font-size: 13px; color: var(--mut)">Last term GPA</div></div>
      </div>
      <sc-if value="{{veiled}}" hint-placeholder-val="{{ true }}">
        <div style="position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; background: var(--surface)">
          <svg aria-hidden="true" width="100%" height="100%" style="position: absolute; inset: 0">
            <defs>''' + VEIL + '''</defs>
            <rect width="100%" height="100%" fill="url(#veilP2)"></rect>
          </svg>
          <button class="btn" onClick="{{toggle}}" style="position: relative">Show grades</button>
        </div>
      </sc-if>
    </div>
    <dl style="margin: 0; display: grid; grid-template-columns: 1fr auto; gap: 10px 12px; font-size: 14px; padding-top: 14px; border-top: 1px solid var(--line)">
      <dt style="color: var(--mut)">Credits counted</dt><dd style="margin: 0; font-weight: 600">{{s.credits}}</dd>
      <dt style="color: var(--mut)">Programme declaration</dt><dd style="margin: 0; font-weight: 600; text-align: right">{{s.major}}</dd>
    </dl>
  </section>
</main>
'''
grd_js = DATA_JS + r'''
    var revealed = !!st.revealed;
    return Object.assign(shell, { s: D.student, revealed: revealed, veiled: !revealed,
      toggle: function () { self.setState({ revealed: !revealed }); } });
'''
page('Grades.dc.html', 'Ashoka AMS, Grades and degree', grd_main, grd_js, PROPS, 'grades', 'false', STUDENT_EXPR)

# ---------------- REQUESTS & HELP ----------------
req_main = HEADER % {'h1': 'Requests &amp; help', 'sub': 'Everything you have raised this term'} + '''
  <section class="card" style="overflow: hidden; max-width: 860px">
    <ul style="list-style: none; margin: 0; padding: 0">
      <sc-for list="{{rows}}" as="q" hint-placeholder-count="3">
        <li class="trow" style="padding: 16px 22px; border-bottom: 1px solid var(--line); display: flex; justify-content: space-between; gap: 16px; align-items: center">
          <div style="min-width: 0"><div style="font-size: 14.5px; font-weight: 600">{{q.title}}</div><div style="font-size: 12.5px; color: var(--mut)">{{q.meta}}</div></div>
          <span style="height: 24px; padding: 0 9px; display: inline-flex; align-items: center; border-radius: 4px; font-size: 12px; font-weight: 600; white-space: nowrap; background: {{q.bg}}; color: {{q.fg}}">{{q.status}}</span>
        </li>
      </sc-for>
    </ul>
  </section>
  <div role="note" style="display: flex; gap: 10px; align-items: center; padding: 10px 14px; border-radius: 8px; background: var(--beige-2); border: 1px solid #EADFC6; font-size: 13px; max-width: 860px">
    <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--blue)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v5M12 8h.01"></path></svg>
    <span>New requests are raised in the official AMS. This view shows what you have already sent.</span>
  </div>
</main>
'''
req_js = DATA_JS + r'''
    return Object.assign(shell, { rows: D.requests });
'''
page('Requests.dc.html', 'Ashoka AMS, Requests and help', req_main, req_js, PROPS, 'requests', 'false', STUDENT_EXPR)

# ---------------- PROFILE ----------------
prf_main = HEADER % {'h1': 'Profile', 'sub': '{{roleLabel}}'} + '''
  <section class="card" style="padding: 22px 26px; display: flex; flex-direction: column; gap: 18px; max-width: 760px">
    <div style="display: flex; align-items: center; gap: 16px">
      <span aria-hidden="true" style="width: 56px; height: 56px; border-radius: 10px; background: var(--red); color: #fff; display: grid; place-items: center; font-weight: 700; font-size: 20px">{{initials}}</span>
      <div><div class="serif" style="font-size: 22px; font-weight: 700; color: var(--blue)">{{s.name}}</div><div style="font-size: 13.5px; color: var(--mut)">{{s.major}}</div></div>
    </div>
    <dl style="margin: 0; display: grid; grid-template-columns: 1fr auto; gap: 10px 12px; font-size: 14px; padding-top: 14px; border-top: 1px solid var(--line)">
      <dt style="color: var(--mut)">Student ID</dt><dd style="margin: 0; font-weight: 600">{{s.id}}</dd>
      <dt style="color: var(--mut)">Programme declaration</dt><dd style="margin: 0; font-weight: 600; text-align: right">{{s.major}}</dd>
      <dt style="color: var(--mut)">Term</dt><dd style="margin: 0; font-weight: 600; text-align: right">Monsoon 2026</dd>
    </dl>
    <div style="padding-top: 14px; border-top: 1px solid var(--line)">
      <div style="font-size: 13px; color: var(--mut); margin-bottom: 8px">View AMS as</div>
      <div role="radiogroup" aria-label="View AMS as" style="display: inline-flex; gap: 2px; padding: 3px; background: var(--sunk); border-radius: 7px">
        <sc-for list="{{profiles}}" as="p" hint-placeholder-count="2"><button role="radio" aria-checked="{{p.checked}}" class="{{p.cls}}" onClick="{{p.pick}}">{{p.label}}</button></sc-for>
      </div>
      <div style="font-size: 12.5px; color: var(--mut); margin-top: 8px">Student TAs can switch to the teaching staff view here or from the name at the bottom of the menu.</div>
    </div>
  </section>
</main>
'''
prf_js = DATA_JS + r'''
    var pr = shell.profiles.map(function (p) { return Object.assign({}, p, { cls: p.on ? 'seg seg-on' : 'seg' }); });
    return Object.assign(shell, { s: D.student, profiles: shell.profiles, profs: pr });
'''
# the segmented control reuses shell.profiles; add the seg class on each
prf_main = prf_main.replace('{{profiles}}" as="p"', '{{profs}}" as="p"')
page('Profile.dc.html', 'Ashoka AMS, Profile', prf_main, prf_js, PROPS, 'profile', 'false', STUDENT_EXPR)

# ---------------- ANNOUNCEMENTS ----------------
ann_main = HEADER % {'h1': 'Announcements', 'sub': 'From offices and campus services'} + '''
  <section class="card" style="overflow: hidden; max-width: 860px">
    <ul style="list-style: none; margin: 0; padding: 0">
      <sc-for list="{{rows}}" as="n" hint-placeholder-count="3">
        <li class="trow" style="padding: 16px 22px; border-bottom: 1px solid var(--line); display: grid; grid-template-columns: 64px minmax(0,1fr); gap: 14px">
          <span style="font-size: 12.5px; color: var(--mut); padding-top: 2px">{{n.date}}</span>
          <div><a href="#" style="font-size: 14.5px; font-weight: 600; color: var(--ink)">{{n.title}}</a><div style="font-size: 12.5px; color: var(--mut)">{{n.from}}</div></div>
        </li>
      </sc-for>
    </ul>
  </section>
</main>
'''
ann_js = DATA_JS + r'''
    return Object.assign(shell, { rows: D.news });
'''
page('Announcements.dc.html', 'Ashoka AMS, Announcements', ann_main, ann_js, PROPS, 'today', 'false', STUDENT_EXPR)

OUT = _OUT_SAVE
