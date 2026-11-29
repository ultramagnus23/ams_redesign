exec(open('/home/claude/ams-dash/gen.py').read())

# ---------- TODAY ----------
main_today = open('/tmp/newmain.html').read()
js_today = open('/tmp/newjs.js').read()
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
        <a class="seg" href="#">Week</a>
        <a class="seg" href="Planner.dc.html">Semester</a>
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
      <span style="font-size: 13.5px; color: var(--mut)">Spring 2027 · Undergraduate Programme · Course Preregistration opens Wed 2 Dec</span>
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
    <section aria-label="Courses" style="flex: 999 1 640px; min-width: 0; display: flex; flex-direction: column; gap: 14px">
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
                <th scope="col" style="font-weight: 600; padding: 10px 12px; border-bottom: 1px solid var(--line)">Faculty</th>
                <th scope="col" style="font-weight: 600; padding: 10px 20px 10px 12px; border-bottom: 1px solid var(--line); text-align: right">Action</th>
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
                  <td style="padding: 13px 12px; vertical-align: top; font-size: 13px">{{r.faculty}}<div style="font-size: 12px; color: var(--mut)">TF: {{r.tf}} · UGTA/ GA: {{r.ta}}</div></td>
                  <td style="padding: 11px 20px 11px 12px; vertical-align: top; text-align: right">
                    <sc-if value="{{r.added}}" hint-placeholder-val="{{ false }}"><button class="btn btn-sm" onClick="{{r.add}}" style="color: var(--ok); border-color: var(--line)"><svg aria-hidden="true" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>On your list</button></sc-if>
                    <sc-if value="{{r.notAdded}}" hint-placeholder-val="{{ true }}"><button class="btn btn-sm" onClick="{{r.add}}">Add to list</button></sc-if>
                  </td>
                </tr>
                <sc-if value="{{r.expanded}}" hint-placeholder-val="{{ false }}">
                  <tr style="border-bottom: 1px solid var(--line); background: var(--beige-2)">
                    <td colspan="5" style="padding: 4px 20px 18px 44px">
                      <div style="display: grid; grid-template-columns: minmax(0,2fr) minmax(0,1fr); gap: 24px">
                        <p style="margin: 0; font-size: 13.5px; line-height: 1.65; max-width: 68ch">{{r.desc}}</p>
                        <dl style="margin: 0; display: grid; grid-template-columns: auto 1fr; gap: 6px 12px; font-size: 13px">
                          <dt style="color: var(--mut)">Timing</dt><dd style="margin: 0; font-weight: 600">{{r.timing}}</dd>
                          <dt style="color: var(--mut)">Prerequisites</dt><dd style="margin: 0; font-weight: 600">{{r.prereq}}</dd>
                          <dt style="color: var(--mut)">Clash</dt><dd style="margin: 0; font-weight: 600; color: {{r.clashFg}}">{{r.clash}}</dd>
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

    <aside aria-labelledby="h-list" class="card" style="flex: 1 1 300px; max-width: 340px; display: flex; flex-direction: column; overflow: hidden">
      <div style="padding: 18px 20px 6px">
        <h2 id="h-list" class="h2">Your preregistration list</h2>
        <div style="font-size: 12.5px; color: var(--mut)">Spring 2027 · kept on this device until preregistration opens</div>
      </div>
      <ul style="list-style: none; margin: 0; padding: 0 20px">
        <sc-for list="{{picked}}" as="p" hint-placeholder-count="3">
          <li style="display: flex; justify-content: space-between; gap: 12px; padding: 11px 0; border-top: 1px solid var(--line)">
            <span style="min-width: 0"><span style="display: block; font-size: 13.5px; font-weight: 600">{{p.title}}</span><span style="display: block; font-size: 12px; color: var(--mut)">{{p.code}} · {{p.timing}}</span></span>
            <span style="font-size: 13px; font-weight: 600; white-space: nowrap">{{p.credits}} cr</span>
          </li>
        </sc-for>
      </ul>
      <sc-if value="{{empty}}" hint-placeholder-val="{{ false }}">
        <p style="margin: 0; padding: 14px 20px; font-size: 13px; color: var(--mut)">Nothing yet. Add courses from the catalogue to plan your term.</p>
      </sc-if>
      <div style="padding: 12px 20px; border-top: 1px solid var(--line); display: flex; justify-content: space-between; font-size: 13.5px">
        <span style="color: var(--mut)">Total credits</span><span style="font-weight: 700">{{creditTotal}}</span>
      </div>
      <div style="padding: 14px 20px 18px; display: flex; flex-direction: column; gap: 8px; background: var(--ground); border-top: 1px solid var(--line)">
        <a class="btn" href="Planner.dc.html">See it as a weekly timetable</a>
        <button class="btn btn-p" aria-disabled="true" style="opacity: 0.55; cursor: not-allowed">Go to Course Preregistration</button>
        <span style="font-size: 12.5px; color: var(--mut); text-align: center">Opens Wed 2 Dec, 10:00 · in 13 days</span>
      </div>
      <div aria-hidden="true" style="height: 56px; position: relative; overflow: hidden; border-top: 1px solid var(--line)">
        <svg width="100%" height="100%" style="position: absolute; inset: 0"><defs>''' + jali('listJali', 28, 'rgba(196,18,47,0.28)', 1.3) + '''</defs><rect width="100%" height="100%" fill="url(#listJali)"></rect></svg>
      </div>
    </aside>
  </div>
</main>
'''

js_cat = r'''
    var COURSES = [
      { id: 1, code: 'CT-0145', title: 'Reading the City', cat: 'Critical Thinking', credits: 4, faculty: 'Prof. A. Bose', tf: 'R. Kumar', ta: 'S. Jain', timing: 'Mon, Wed 11:40-13:10', prereq: 'None', clash: 'None with your list', desc: 'How cities are read, argued over and written about, from Delhi’s colonies to Sonipat’s new towns. Weekly field notes and one long essay.' },
      { id: 2, code: 'FC-0301', title: 'Indian Civilizations', cat: 'Foundation', credits: 4, faculty: 'Prof. N. Rao', tf: 'T. Ali', ta: 'K. Mehra', timing: 'Tue, Thu 10:10-11:40', prereq: 'None', clash: 'None with your list', desc: 'A survey of ideas, institutions and material culture across the subcontinent, built around primary sources read in translation.' },
      { id: 3, code: 'CS-2304', title: 'Operating Systems', cat: 'Major', credits: 4, faculty: 'Prof. K. Menon', tf: 'P. Das', ta: 'A. Shah', timing: 'Mon, Wed 15:10-16:40 · DS Fri 10:10-11:40', prereq: 'CS-2201 Data Structures and Algorithms', clash: 'None with your list', desc: 'Processes, scheduling, memory, file systems and concurrency, with weekly programming assignments in C on a teaching kernel.' },
      { id: 4, code: 'ECO-2101', title: 'Intermediate Microeconomics', cat: 'Major', credits: 4, faculty: 'Prof. T. Banerjee', tf: 'M. Iyer', ta: 'R. Sen', timing: 'Tue, Thu 13:30-15:00 · DS Fri 13:30-15:00', prereq: 'ECO-1001 Introduction to Economics', clash: 'None with your list', desc: 'Consumer and producer theory, general equilibrium and welfare, taught with problem sets and two in-class tests.' },
      { id: 5, code: 'PHI-1201', title: 'Ethics', cat: 'Major', credits: 4, faculty: 'Prof. S. Kapoor', tf: 'V. Rao', ta: 'L. Paul', timing: 'Mon, Wed 11:40-13:10', prereq: 'None', clash: 'Same time as CT-0145 Reading the City', desc: 'What we owe each other: consequentialist, deontological and virtue traditions, with Indian and Western texts read side by side.' },
      { id: 6, code: 'CC-0110', title: 'Theatre Lab', cat: 'Co Curricular', credits: 2, faculty: 'Ms. R. Dutta', tf: 'None', ta: 'None', timing: 'Fri 16:50-18:20', prereq: 'None', clash: 'None with your list', desc: 'A practice-based studio ending in a short public performance in the Amphitheatre.' },
      { id: 7, code: 'ENT-2210', title: 'Product Management', cat: 'Major', credits: 4, faculty: 'Prof. P. Narang', tf: 'H. Gill', ta: 'D. Roy', timing: 'Tue, Thu 15:10-16:40', prereq: 'None', clash: 'None with your list', desc: 'From problem discovery to launch: interviews, roadmaps and metrics, with a team project for a campus partner.' },
      { id: 8, code: 'MAT-1102', title: 'Linear Algebra', cat: 'Major', credits: 4, faculty: 'Prof. J. Thomas', tf: 'S. Bhat', ta: 'N. Arora', timing: 'Mon, Fri 08:30-10:00', prereq: 'None', clash: 'None with your list', desc: 'Vector spaces, linear maps, eigenvalues and inner products, with an eye to data and computation.' }
    ];
    var cat = st.cat || 'All Courses';
    var open = st.open === undefined ? 1 : st.open;
    var list = st.list || [1, 2, 3, 5, 6];
    var counts = { 'All Courses': 184, 'Foundation': 9, 'Critical Thinking': 14, 'Co Curricular': 22 };
    var cats = ['All Courses', 'Foundation', 'Critical Thinking', 'Co Curricular'].map(function (l) {
      var on = l === cat;
      return { label: l, n: counts[l], cls: on ? 'seg seg-on' : 'seg', sel: on ? 'true' : 'false', pick: function () { self.setState({ cat: l }); } };
    });
    var shown = COURSES.filter(function (c) { return cat === 'All Courses' || c.cat === cat; });
    var rows = shown.map(function (c, i) {
      var ex = open === c.id, added = list.indexOf(c.id) >= 0;
      return Object.assign({}, c, {
        expanded: ex, rot: ex ? 'rotate(90deg)' : 'none',
        rule: ex ? '0' : '1px solid var(--line)', rowBg: ex ? 'var(--beige-2)' : 'transparent',
        added: added, notAdded: !added,
        clashFg: c.clash.indexOf('Same time') === 0 ? 'var(--warn)' : 'var(--ink)',
        toggle: function () { self.setState({ open: ex ? 0 : c.id }); },
        add: function () { self.setState({ list: added ? list.filter(function (x) { return x !== c.id; }) : list.concat([c.id]) }); }
      });
    });
    var picked = COURSES.filter(function (c) { return list.indexOf(c.id) >= 0; });
    var credits = picked.reduce(function (a, c) { return a + c.credits; }, 0);
    return Object.assign(shell, {
      cats: cats, rows: rows, total: cat === 'All Courses' ? 184 : counts[cat],
      picked: picked, empty: picked.length === 0, creditTotal: String(credits)
    });
'''
page('Catalogue.dc.html', 'Ashoka AMS, Course Catalogue', main_cat, js_cat,
     {"$preview": {"width": 1440, "height": 1300}}, 'registration', "'3'", SAMPLE_STUDENT)

# ---------- canvas.json ----------
p = OUT + '/canvas.json'
d = json.load(open(p))
d['boards'] = {
  'Main.dc.html': {'x': 0, 'y': 0, 'w': 1440, 'h': 1460, 'title': 'Today', 'expand': 'fill', 'is_interactive': True},
  'Calendar.dc.html': {'x': 1520, 'y': 0, 'w': 1440, 'h': 1500, 'title': 'Schedule · Semester calendar', 'expand': 'fill', 'is_interactive': True},
  'Catalogue.dc.html': {'x': 3040, 'y': 0, 'w': 1440, 'h': 1300, 'title': 'Registration · Course Catalogue', 'expand': 'fill', 'is_interactive': True}
}
d['order'] = ['Main.dc.html', 'Calendar.dc.html', 'Catalogue.dc.html']
d['notes']['t1'].update(text='Ashoka AMS: Today, Semester calendar, Course Catalogue', maxW=4480)
d['notes']['n1'].update(x=4560, y=0)
d['notes']['n2'].update(x=4560, y=640, text='''Brand

Ashoka Red PANTONE 200 C #C4122F: sidebar, used absences, past weeks, key dates.
Ashoka Blue PANTONE 540 C #0D3862: page titles, links, buttons.
Neutrals: brand beige #F7EBD3 / #FBF3DF, cool grey #6D7F89, blue grey #7F93A0, misty grey #C9D4DB.
Type: Open Sans, Georgia for page titles.

Light mode only: Ashoka Red on near-black measures about 3.1:1, below the 4.5:1 needed for text.

Sample data throughout. To confirm: does L (late) count as present; official reversed logo file.''')
json.dump(d, open(p, 'w'))
print('done')
