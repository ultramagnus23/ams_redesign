exec(open('/home/claude/ams-dash/gen2.py').read())

main_plan = '''<main style="flex: 999 1 560px; min-width: 0; padding: 28px 36px 56px; box-sizing: border-box; display: flex; flex-direction: column; gap: 20px; max-width: 1360px">
  <header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap">
    <div style="display: flex; flex-direction: column; gap: 6px">
      <h1 class="serif" style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 700; color: var(--blue)">Schedule</h1>
      <span style="font-size: 13.5px; color: var(--mut)">Your semester, week by week. Add courses to see how the term fits together.</span>
    </div>
    <div style="display: flex; gap: 12px; align-items: center; flex-wrap: wrap">
      <nav aria-label="Schedule views" style="display: inline-flex; gap: 2px; padding: 3px; background: var(--sunk); border-radius: 7px">
        <a class="seg" href="#">Week</a>
        <a class="seg seg-on" href="Planner.dc.html" aria-current="page">Semester</a>
        <a class="seg" href="Calendar.dc.html">Academic calendar</a>
      </nav>
      <div role="tablist" aria-label="Term" style="display: inline-flex; gap: 2px; padding: 3px; background: var(--sunk); border-radius: 7px">
        <sc-for list="{{terms}}" as="tm" hint-placeholder-count="2">
          <button class="{{tm.cls}}" role="tab" aria-selected="{{tm.sel}}" onClick="{{tm.pick}}">{{tm.label}}<span style="font-size: 11.5px; font-weight: 600; color: var(--mut)">{{tm.tag}}</span></button>
        </sc-for>
      </div>
    </div>
  </header>

  <section aria-label="Term overview" class="card" style="padding: 16px 22px 18px; display: flex; flex-direction: column; gap: 12px">
    <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 12px; flex-wrap: wrap">
      <h2 class="h2">{{t.name}}: {{t.span}}</h2>
      <span style="font-size: 12.5px; color: var(--mut)">Each brick is one week</span>
    </div>
    <div role="img" aria-label="{{t.stripLabel}}" style="display: grid; grid-template-columns: repeat(18, minmax(0,1fr)); gap: 3px">
      <sc-for list="{{strip}}" as="w" hint-placeholder-count="18">
        <div style="display: flex; flex-direction: column; gap: 5px; min-width: 0">
          <span style="height: 12px; border-radius: 2px; background: {{w.bg}}; box-shadow: {{w.ring}}"></span>
          <span style="font-size: 11px; color: {{w.fg}}; font-weight: {{w.weight}}; text-align: center; white-space: nowrap">{{w.label}}</span>
        </div>
      </sc-for>
    </div>
  </section>

  <div style="display: flex; gap: 20px; align-items: flex-start; flex-wrap: wrap">
    <section aria-labelledby="h-week" class="card" style="flex: 999 1 640px; min-width: 0; overflow: hidden">
      <div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 16px 20px 12px; flex-wrap: wrap">
        <h2 id="h-week" class="h2">A typical week</h2>
        <div style="display: flex; gap: 16px; font-size: 12.5px; color: var(--mut); flex-wrap: wrap">
          <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 14px; height: 10px; border-radius: 2px; background: var(--todo-bg); border: 1px solid var(--blue)"></span>Lecture</span>
          <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 14px; height: 10px; border-radius: 2px; background: var(--beige-2); border: 1px dashed var(--ctl)"></span>Discussion section</span>
          <span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 14px; height: 10px; border-radius: 2px; background: var(--warn-bg); border: 1.5px solid var(--warn)"></span>Clash</span>
        </div>
      </div>
      <div style="overflow-x: auto">
        <div role="table" aria-label="Weekly timetable" style="min-width: 720px; display: grid; grid-template-columns: 92px repeat(5, minmax(0,1fr)); border-top: 1px solid var(--line)">
          <div role="row" style="display: contents">
            <span role="columnheader" style="padding: 8px 12px; font-size: 12px; color: var(--mut); background: var(--sunk); border-bottom: 1px solid var(--line)"></span>
            <sc-for list="{{days}}" as="d" hint-placeholder-count="5">
              <span role="columnheader" style="padding: 8px 10px; font-size: 12.5px; font-weight: 700; background: var(--sunk); border-bottom: 1px solid var(--line); border-left: 1px solid var(--line)">{{d.label}}<span style="font-weight: 400; color: var(--mut)"> · {{d.load}}</span></span>
            </sc-for>
          </div>
          <sc-for list="{{grid}}" as="r" hint-placeholder-count="6">
            <div role="row" style="display: contents">
              <span role="rowheader" style="padding: 10px 12px; font-size: 12px; color: var(--mut); border-bottom: 1px solid var(--line); line-height: 1.3"><span style="display: block; font-weight: 700; color: var(--ink)">{{r.start}}</span>{{r.end}}</span>
              <sc-for list="{{r.cells}}" as="c" hint-placeholder-count="5">
                <div role="cell" style="min-height: 76px; padding: 5px; border-bottom: 1px solid var(--line); border-left: 1px solid var(--line); display: flex; gap: 4px; background: {{c.bg}}">
                  <sc-for list="{{c.items}}" as="b" hint-placeholder-count="1">
                    <button onClick="{{b.select}}" style="flex: 1 1 0; min-width: 0; text-align: left; font: inherit; cursor: pointer; border-radius: 5px; padding: 6px 8px; background: {{b.bg}}; border: {{b.border}}; color: var(--ink); display: flex; flex-direction: column; gap: 1px; box-shadow: {{b.ring}}">
                      <span style="font-size: 11.5px; font-weight: 700; color: {{b.codeFg}}">{{b.code}}<span style="font-weight: 600; color: var(--mut)">{{b.kind}}</span></span>
                      <span style="font-size: 12.5px; font-weight: 600; line-height: 1.3; overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical">{{b.title}}</span>
                      <sc-if value="{{b.clash}}" hint-placeholder-val="{{ false }}"><span style="font-size: 11px; font-weight: 700; color: var(--warn); display: inline-flex; align-items: center; gap: 4px"><svg aria-hidden="true" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4l9 16H3zM12 10v4M12 17h.01"></path></svg>Clash</span></sc-if>
                    </button>
                  </sc-for>
                </div>
              </sc-for>
            </div>
          </sc-for>
        </div>
      </div>
      <div style="display: flex; gap: 22px; padding: 12px 20px; font-size: 13px; color: var(--mut); flex-wrap: wrap; border-top: 1px solid var(--line)">
        <span><span style="font-weight: 700; color: var(--ink)">{{hours}}</span> hours of class a week</span>
        <span>Free afternoons: <span style="font-weight: 700; color: var(--ink)">{{freePm}}</span></span>
        <span>Busiest day: <span style="font-weight: 700; color: var(--ink)">{{busiest}}</span></span>
      </div>
    </section>

    <aside aria-labelledby="h-mine" class="card" style="flex: 1 1 320px; max-width: 360px; display: flex; flex-direction: column; overflow: hidden">
      <div style="padding: 18px 20px 8px; display: flex; justify-content: space-between; align-items: baseline">
        <h2 id="h-mine" class="h2">Courses this semester</h2>
        <span style="font-size: 13px; color: var(--mut)"><span style="font-weight: 700; color: var(--ink)">{{credits}}</span> credits</span>
      </div>
      <sc-if value="{{hasClash}}" hint-placeholder-val="{{ true }}">
        <div role="status" style="margin: 4px 20px 6px; padding: 10px 12px; border-radius: 6px; background: var(--warn-bg); border: 1px solid #E9D3A6; font-size: 13px; display: flex; gap: 8px; align-items: flex-start">
          <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--warn)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex: 0 0 auto; margin-top: 2px"><path d="M12 4l9 16H3zM12 10v4M12 17h.01"></path></svg>
          <span>{{clashText}}</span>
        </div>
      </sc-if>
      <ul style="list-style: none; margin: 0; padding: 0 20px">
        <sc-for list="{{mine}}" as="m" hint-placeholder-count="5">
          <li style="display: grid; grid-template-columns: minmax(0,1fr) auto; gap: 2px 10px; padding: 11px 0; border-top: 1px solid var(--line); background: {{m.bg}}; margin: 0 -8px; padding-left: 8px; padding-right: 8px; border-radius: 4px">
            <button onClick="{{m.select}}" style="font: inherit; text-align: left; border: 0; background: none; padding: 0; cursor: pointer; color: var(--ink); min-width: 0">
              <span style="display: block; font-size: 13.5px; font-weight: 600">{{m.title}}</span>
              <span style="display: block; font-size: 12px; color: var(--mut)">{{m.code}} · {{m.cat}} · {{m.credits}} cr</span>
              <span style="display: block; font-size: 12px; color: {{m.timeFg}}">{{m.timing}}</span>
            </button>
            <button class="btn btn-sm" onClick="{{m.remove}}" aria-label="{{m.removeLabel}}" style="align-self: start">Remove</button>
          </li>
        </sc-for>
      </ul>
      <div style="padding: 14px 20px; border-top: 1px solid var(--line); display: flex; flex-direction: column; gap: 8px">
        <span style="font-size: 12.5px; font-weight: 700">Add from the catalogue</span>
        <label style="display: flex; align-items: center; gap: 8px; height: 36px; padding: 0 10px; border: 1px solid var(--ctl); border-radius: 6px; color: var(--mut)">
          <svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>
          <span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Search catalogue</span>
          <input type="search" placeholder="Title or LS code" style="flex: 1; min-width: 0; border: 0; background: transparent; font: inherit; font-size: 13.5px; outline: none; color: var(--ink)">
        </label>
        <ul style="list-style: none; margin: 0; padding: 0">
          <sc-for list="{{suggest}}" as="s" hint-placeholder-count="3">
            <li style="display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 8px 0">
              <span style="min-width: 0"><span style="display: block; font-size: 13px; font-weight: 600">{{s.title}}</span><span style="display: block; font-size: 12px; color: {{s.fitFg}}">{{s.fit}}</span></span>
              <button class="btn btn-sm" onClick="{{s.add}}">Add</button>
            </li>
          </sc-for>
        </ul>
        <a class="btn" href="Catalogue.dc.html" style="align-self: flex-start">Browse Course Catalogue</a>
      </div>
      <div style="padding: 14px 20px 18px; display: flex; flex-direction: column; gap: 8px; background: var(--ground); border-top: 1px solid var(--line)">
        <button class="btn btn-p" aria-disabled="{{ctaDisabled}}" style="opacity: {{ctaOpacity}}">{{ctaLabel}}</button>
        <span style="font-size: 12.5px; color: var(--mut); text-align: center">{{ctaHint}}</span>
      </div>
      <div aria-hidden="true" style="height: 64px; position: relative; overflow: hidden; border-top: 1px solid var(--line); background: var(--red)">
        <svg width="100%" height="100%" style="position: absolute; inset: 0"><defs>''' + jali('planJali', 64, 'rgba(255,255,255,0.32)', 2.2) + '''</defs><rect width="100%" height="100%" fill="url(#planJali)"></rect></svg>
      </div>
    </aside>
  </div>
</main>
'''

js_plan = r'''
    var SLOTS = [['08:30', '10:00'], ['10:10', '11:40'], ['11:40', '13:10'], ['13:30', '15:00'], ['15:10', '16:40'], ['16:50', '18:20']];
    var DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'];
    var COURSES = {
      spring: [
        { id: 1, code: 'CT-0145', title: 'Reading the City', cat: 'Critical Thinking', credits: 4, meets: [[0, 2], [2, 2]] },
        { id: 2, code: 'FC-0301', title: 'Indian Civilizations', cat: 'Foundation', credits: 4, meets: [[1, 1], [3, 1]] },
        { id: 3, code: 'CS-2304', title: 'Operating Systems', cat: 'Major', credits: 4, meets: [[0, 4], [2, 4]], ds: [[4, 1]] },
        { id: 4, code: 'ECO-2101', title: 'Intermediate Microeconomics', cat: 'Major', credits: 4, meets: [[1, 3], [3, 3]], ds: [[4, 3]] },
        { id: 5, code: 'PHI-1201', title: 'Ethics', cat: 'Major', credits: 4, meets: [[0, 2], [2, 2]] },
        { id: 6, code: 'CC-0110', title: 'Theatre Lab', cat: 'Co Curricular', credits: 2, meets: [[4, 5]] },
        { id: 7, code: 'ENT-2210', title: 'Product Management', cat: 'Major', credits: 4, meets: [[1, 4], [3, 4]] },
        { id: 8, code: 'MAT-1102', title: 'Linear Algebra', cat: 'Major', credits: 4, meets: [[0, 0], [4, 0]] }
      ],
      monsoon: [
        { id: 11, code: 'CS-2201', title: 'Data Structures and Algorithms', cat: 'Major', credits: 4, meets: [[0, 0], [3, 0]] },
        { id: 12, code: 'FC-0306', title: 'Mind and Behaviour', cat: 'Foundation', credits: 4, meets: [[1, 2], [3, 2]] },
        { id: 13, code: 'ECO-1001', title: 'Introduction to Economics', cat: 'Major', credits: 4, meets: [[1, 4], [3, 4]], ds: [[2, 3]] },
        { id: 14, code: 'CS-2203', title: 'Discrete Mathematics', cat: 'Major', credits: 4, meets: [[2, 1], [4, 1]] },
        { id: 15, code: 'ENT-2103', title: 'Venture Design Studio', cat: 'Major', credits: 4, meets: [[1, 3], [4, 3]] }
      ]
    };
    var TERM = {
      spring: { name: 'Spring 2027', span: '11 Jan to 15 May', tag: 'Planning', now: 0, labels: ['Jan 11', '', '', '', 'Feb 8', '', '', 'Break', 'Mar 8', '', '', '', 'Apr 5', '', '', 'Apr 26', 'Exams', 'May 10'] },
      monsoon: { name: 'Monsoon 2026', span: '24 Aug to 20 Dec', tag: 'Current', now: 13, labels: ['Aug 24', '', '', '', 'Sep 21', '', '', 'Break', 'Oct 19', '', '', '', 'Nov 16', '', '', 'Dec 7', 'Exams', 'Dec 14'] }
    };
    var term = st.term || 'spring';
    var T = TERM[term];
    var all = COURSES[term];
    var defaults = { spring: [1, 2, 3, 5, 6], monsoon: [11, 12, 13, 14, 15] };
    var picked = (st.picked && st.picked[term]) || defaults[term];
    var sel = st.sel || 0;
    var setPicked = function (ids) { var p = Object.assign({}, st.picked || {}); p[term] = ids; self.setState({ picked: p }); };

    var terms = ['spring', 'monsoon'].map(function (k) {
      var on = k === term;
      return { label: TERM[k].name, tag: TERM[k].tag, cls: on ? 'seg seg-on' : 'seg', sel: on ? 'true' : 'false', pick: function () { self.setState({ term: k, sel: 0 }); } };
    });
    var strip = T.labels.map(function (lab, i) {
      var w = i + 1, isBreak = w === 8, isExam = w === 16 || w === 17, now = w === T.now, past = w < T.now;
      return { bg: now ? 'var(--blue)' : isBreak ? 'var(--beige)' : isExam ? 'var(--misty)' : past ? 'var(--red)' : 'var(--sunk)', ring: (isExam || isBreak) && !past ? 'inset 0 0 0 1px var(--ctl)' : 'none', label: now ? 'Now' : lab, fg: now ? 'var(--blue)' : 'var(--mut)', weight: now ? '700' : '400' };
    });

    var mineC = all.filter(function (c) { return picked.indexOf(c.id) >= 0; });
    var cell = {};
    mineC.forEach(function (c) {
      (c.meets || []).forEach(function (m) { var k = m[0] + '-' + m[1]; (cell[k] = cell[k] || []).push({ c: c, ds: false }); });
      (c.ds || []).forEach(function (m) { var k = m[0] + '-' + m[1]; (cell[k] = cell[k] || []).push({ c: c, ds: true }); });
    });
    var clashIds = {};
    Object.keys(cell).forEach(function (k) { if (cell[k].length > 1) cell[k].forEach(function (e) { clashIds[e.c.id] = true; }); });

    var grid = SLOTS.map(function (s, si) {
      return { start: s[0], end: s[1], cells: DAYS.map(function (d, di) {
        var es = cell[di + '-' + si] || [];
        var clash = es.length > 1;
        return { bg: clash ? 'var(--warn-bg)' : 'transparent', items: es.map(function (e) {
          var isSel = sel === e.c.id;
          return {
            code: e.c.code, kind: e.ds ? ' · DS' : '', title: e.c.title, clash: clash,
            bg: e.ds ? 'var(--beige-2)' : 'var(--todo-bg)',
            border: clash ? '1.5px solid var(--warn)' : (e.ds ? '1px dashed var(--ctl)' : '1px solid rgba(13,56,98,.35)'),
            ring: isSel ? '0 0 0 2px var(--red)' : 'none',
            codeFg: isSel ? 'var(--red)' : 'var(--blue)',
            select: function () { self.setState({ sel: isSel ? 0 : e.c.id }); }
          };
        }) };
      }) };
    });

    var dayLoad = DAYS.map(function (d, di) { var n = 0; SLOTS.forEach(function (s, si) { n += (cell[di + '-' + si] || []).length ? 1 : 0; }); return n; });
    var days = DAYS.map(function (d, i) { return { label: d, load: dayLoad[i] + (dayLoad[i] === 1 ? ' class' : ' classes') }; });
    var slotsUsed = dayLoad.reduce(function (a, b) { return a + b; }, 0);
    var free = DAYS.filter(function (d, di) { return [3, 4, 5].every(function (si) { return !(cell[di + '-' + si] || []).length; }); });
    var maxLoad = Math.max.apply(null, dayLoad);
    var busiest = DAYS.filter(function (d, i) { return dayLoad[i] === maxLoad; }).join(', ');

    var fmt = function (c) {
      var parts = {};
      (c.meets || []).forEach(function (m) { var k = SLOTS[m[1]].join('-'); (parts[k] = parts[k] || []).push(DAYS[m[0]]); });
      var out = Object.keys(parts).map(function (k) { return parts[k].join(', ') + ' ' + k; });
      (c.ds || []).forEach(function (m) { out.push('DS ' + DAYS[m[0]] + ' ' + SLOTS[m[1]].join('-')); });
      return out.join(' · ');
    };
    var mine = mineC.map(function (c) {
      return { title: c.title, code: c.code, cat: c.cat, credits: c.credits, timing: fmt(c), timeFg: clashIds[c.id] ? 'var(--warn)' : 'var(--mut)',
        bg: sel === c.id ? 'var(--sunk)' : 'transparent', removeLabel: 'Remove ' + c.title,
        select: function () { self.setState({ sel: sel === c.id ? 0 : c.id }); },
        remove: function () { setPicked(picked.filter(function (x) { return x !== c.id; })); } };
    });
    var taken = {}; Object.keys(cell).forEach(function (k) { taken[k] = true; });
    var suggest = all.filter(function (c) { return picked.indexOf(c.id) < 0; }).slice(0, 3).map(function (c) {
      var hits = (c.meets || []).concat(c.ds || []).filter(function (m) { return taken[m[0] + '-' + m[1]]; }).length;
      return { title: c.code + ' ' + c.title, fit: hits ? 'Clashes with your timetable' : 'Fits your week · ' + c.credits + ' cr', fitFg: hits ? 'var(--warn)' : 'var(--ok)',
        add: function () { setPicked(picked.concat([c.id])); } };
    });
    var clashNames = mineC.filter(function (c) { return clashIds[c.id]; }).map(function (c) { return c.code; });
    var credits = mineC.reduce(function (a, c) { return a + c.credits; }, 0);
    var planning = term === 'spring';
    return Object.assign(shell, {
      terms: terms, t: { name: T.name, span: T.span, stripLabel: T.name + ', 18 weeks; break in week 8; examinations in weeks 16 and 17' }, strip: strip,
      days: days, grid: grid, mine: mine, suggest: suggest,
      credits: String(credits), hours: String(slotsUsed * 1.5).replace('.0', ''),
      freePm: free.length ? free.join(', ') : 'none', busiest: busiest,
      hasClash: clashNames.length > 0,
      clashText: clashNames.join(' and ') + ' meet at the same time. Keep one, or pick another section in the catalogue.',
      ctaLabel: planning ? 'Send to Course Preregistration' : 'Open Timetable View',
      ctaDisabled: planning ? 'true' : 'false', ctaOpacity: planning ? '0.55' : '1',
      ctaHint: planning ? 'Opens Wed 2 Dec, 10:00 · in 13 days' : 'Registered courses for this term'
    });
'''
page('Planner.dc.html', 'Ashoka AMS, Semester timetable', main_plan, js_plan,
     {"$preview": {"width": 1440, "height": 1240}}, 'schedule', "'3'", SAMPLE_STUDENT)

p = OUT + '/canvas.json'
d = json.load(open(p))
d['boards'] = {
  'Main.dc.html': {'x': 0, 'y': 0, 'w': 1440, 'h': 1460, 'title': '1 · Today', 'expand': 'fill', 'is_interactive': True},
  'Planner.dc.html': {'x': 1520, 'y': 0, 'w': 1440, 'h': 1240, 'title': '2 · Schedule: Semester timetable', 'expand': 'fill', 'is_interactive': True},
  'Calendar.dc.html': {'x': 3040, 'y': 0, 'w': 1440, 'h': 1500, 'title': '3 · Schedule: Academic calendar', 'expand': 'fill', 'is_interactive': True},
  'Catalogue.dc.html': {'x': 4560, 'y': 0, 'w': 1440, 'h': 1300, 'title': '4 · Registration: Course Catalogue', 'expand': 'fill', 'is_interactive': True}
}
d['order'] = ['Main.dc.html', 'Planner.dc.html', 'Calendar.dc.html', 'Catalogue.dc.html']
d['launch'] = {'view': 'canvas'}
d['notes']['t1'].update(text='Ashoka AMS redesign: review set', maxW=6000, x=0, y=-300)
d['notes']['n1'].update(x=6080, y=0)
d['notes']['n2'].update(x=6080, y=640)
d['notes']['n3'] = {'x': 6080, 'y': 1180, 'w': 420, 'size': 'm', 'fill': 'blue', 'text': '''For reviewers

Press Play on any screen. Links work between Today, Schedule and Registration.

Try: the name at the bottom of the sidebar (switch to Teaching staff), Show grades on Today, Add and Remove on the semester timetable (watch clashes and credits update), Spring 2027 vs Monsoon 2026, and expanding a course in the catalogue.

All names, courses, dates and numbers are sample data.'''}
json.dump(d, open(p, 'w'))
print('planner done')
