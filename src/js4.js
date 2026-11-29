    var revealed = !!st.revealed;
    var sample = (this.props.data ?? 'Sample') === 'Sample';
    var P = {
      date: 'Day, DD Month', term: 'Term YYYY', week: 'Week NN of NN', weekNow: 0, weekTotal: 16,
      student: { name: 'Student Name', id: '0000000000', cgpa: '0.00', credits: '00', lastGpa: '0.00', major: 'Declared major' },
      primaryAction: 'Primary action', primaryHint: 'Why this is the next step',
      spaces: [0, 1, 2, 3].map(function (i) { return { name: 'Room name', where: 'Building · capacity N', open: i % 2 === 0, status: i % 2 === 0 ? 'Open until HH:MM' : 'Booked until HH:MM' }; }),
      needs: [
        { title: 'Task title', meta: 'Detail · due DD Mon', kind: 'todo', status: 'Status' },
        { title: 'Task title', meta: 'Detail · due DD Mon', kind: 'check', status: 'Status' },
        { title: 'Task title', meta: 'Detail · opens DD Mon', kind: 'later', status: 'Status' },
        { title: 'Task title', meta: 'Detail', kind: 'done', status: 'Done' }
      ],
      courses: [0, 1, 2, 3, 4].map(function () { return { code: 'DEPT-0000', title: 'Course title', faculty: 'Faculty name', next: 'Day HH:MM', room: 'Building · Room', s: '', fb: 'open', ph: true }; }),
      today: [
        { start: 'HH:MM', end: 'HH:MM', code: 'DEPT-0000', kind: 'Lecture', title: 'Course title', room: 'Building · Room', faculty: 'Faculty name', st: 'done', status: 'Done' },
        { start: 'HH:MM', end: 'HH:MM', code: 'DEPT-0000', kind: 'Lecture', title: 'Course title', room: 'Building · Room', faculty: 'Faculty name', st: 'next', status: 'In N min' },
        { start: 'HH:MM', end: 'HH:MM', code: 'DEPT-0000', kind: 'Discussion', title: 'Course title', room: 'Building · Room', faculty: 'TF name', st: 'later', status: 'Later' }
      ],
      reg: [
        { title: 'Registration step', when: 'Date · in N days', st: 'next' },
        { title: 'Registration step', when: 'Date · in N days', st: 'later' },
        { title: 'Registration step', when: 'Date · in N days', st: 'later' }
      ],
      news: [0, 1, 2].map(function () { return { title: 'Announcement subject', from: 'Sending office', date: 'DD Mon' }; }),
      requests: [0, 1, 2].map(function () { return { title: 'Request type', meta: 'Reference · raised DD Mon', status: 'Status', fg: 'var(--mut)' }; })
    };

    var S = {
      date: 'Thursday, 19 November', term: 'Monsoon 2026', week: 'week 13 of 16', weekNow: 13, weekTotal: 16,
      student: { name: 'Aanya Sharma', id: '1020250417', cgpa: '3.41', credits: '46', lastGpa: '3.52', major: 'Computer Science' },
      primaryAction: 'Fill mid-semester feedback',
      primaryHint: '2 courses left · closes Tue 24 Nov',
      spaces: [
        { name: 'AC-02 · 210', where: 'Academic Block 2 · seats 40', open: true, status: 'Open until 11:40' },
        { name: 'AC-04 · Seminar Room 3', where: 'Academic Block 4 · seats 24', open: false, status: 'Booked until 14:00' },
        { name: 'Library Group Study 2', where: 'Library, 1st floor · seats 8', open: true, status: 'Open until 18:00' },
        { name: 'Amphitheatre', where: 'Central lawns · seats 200', open: true, status: 'Open until 17:30' }
      ],
      needs: [
        { title: 'Mid-semester feedback for 2 courses', meta: 'FC-0306, CS-2203 · closes Tue 24 Nov', kind: 'todo', status: 'To do' },
        { title: 'ECO-1001: 4 absences recorded', meta: 'Past the 3 undocumented absences · read the instructor’s policy', kind: 'check', status: 'Check' },
        { title: 'Drop Course request window', meta: 'Optional · closes Sat 28 Nov', kind: 'later', status: 'Closes 28 Nov' },
        { title: 'Provide your ABC ID', meta: 'Received 3 Sep', kind: 'done', status: 'Done' }
      ],
      courses: [
        { code: 'FC-0306', title: 'Mind and Behaviour', faculty: 'Prof. M. Das', next: 'Today 11:40', room: 'AC-02 · 210', s: 'PPPAPPPPPPPPLPPPPPPPPPPP', fb: 'open' },
        { code: 'ECO-1001', title: 'Introduction to Economics', faculty: 'Prof. T. Banerjee', next: 'Today 15:10', room: 'AC-01 · 004', s: 'PPAPPAPPPAPPPPLPPAPPPPP', fb: 'done' },
        { code: 'CS-2203', title: 'Discrete Mathematics', faculty: 'Prof. K. Menon', next: 'Fri 10:10', room: 'AC-04 · 102', s: 'PPPPPPPPPPPPPPPPPPPPPPP', fb: 'open' },
        { code: 'CS-2201', title: 'Data Structures and Algorithms', faculty: 'Prof. R. Iyer', next: 'Mon 08:30', room: 'AC-04 · 105', s: 'PPPPPPLPPPAPPPPPPPPPPPPP', fb: 'done' },
        { code: 'ENT-2103', title: 'Venture Design Studio', faculty: 'Prof. S. Kapoor', next: 'Tue 13:30', room: 'AC-03 · 301', s: 'PPPPLPPPAPPPPPPPPPPPPPP', fb: 'done' }
      ],
      today: [
        { start: '08:30', end: '10:00', code: 'CS-2201', kind: 'Lecture', title: 'Data Structures and Algorithms', room: 'AC-04 · 105', faculty: 'Prof. R. Iyer', st: 'done', status: 'Done' },
        { start: '11:40', end: '13:10', code: 'FC-0306', kind: 'Lecture', title: 'Mind and Behaviour', room: 'AC-02 · 210', faculty: 'Prof. M. Das', st: 'next', status: 'In 25 min' },
        { start: '15:10', end: '16:40', code: 'ECO-1001', kind: 'Discussion', title: 'Introduction to Economics', room: 'AC-01 · 004', faculty: 'TF: N. Rao', st: 'later', status: 'Later' }
      ],
      reg: [
        { title: 'Drop Course request closes', when: 'Sat 28 Nov · in 9 days', st: 'next' },
        { title: 'Spring 2027 preregistration opens', when: 'Wed 2 Dec · in 13 days', st: 'later' },
        { title: 'Spring 2027 Course Catalogue', when: 'Live now · browse before preregistration', st: 'later' }
      ],
      news: [
        { title: 'Spring 2027 Course Catalogue is now live', from: 'Office of Academic Affairs', date: '18 Nov' },
        { title: 'Library hours extended through examinations', from: 'HDFC Library', date: '17 Nov' },
        { title: 'Weekend shuttle timings revised', from: 'Campus updates', date: '15 Nov' }
      ],
      requests: [
        { title: 'Room AC not cooling', meta: 'Service request SR-20418 · raised 16 Nov', status: 'In progress', fg: 'var(--warn)' },
        { title: 'Extended exam time', meta: 'Academic accommodation · Monsoon 2026', status: 'Approved', fg: 'var(--ok)' },
        { title: 'Office hours, Prof. K. Menon', meta: 'Fri 20 Nov, 16:00 · AC-04 · 312', status: 'Booked', fg: 'var(--ok)' }
      ]
    };

    var d = sample ? S : P;

    var weeks = [];
    for (var w = 1; w <= d.weekTotal; w++) {
      weeks.push({ bg: w < d.weekNow ? 'var(--red)' : (w === d.weekNow ? 'var(--blue)' : 'var(--misty)') });
    }

    var needsStyle = {
      todo: { bg: 'var(--todo-bg)', fg: 'var(--blue)', weight: '600', titleColor: 'var(--ink)' },
      check: { bg: 'var(--warn-bg)', fg: 'var(--warn)', weight: '600', titleColor: 'var(--ink)' },
      later: { bg: 'var(--sunk)', fg: 'var(--mut)', weight: '600', titleColor: 'var(--ink)' },
      done: { bg: 'transparent', fg: 'var(--mut)', weight: '400', titleColor: 'var(--mut)' }
    };
    var needs = d.needs.map(function (t) { return Object.assign({}, t, needsStyle[t.kind]); });
    var open = d.needs.filter(function (t) { return t.kind !== 'done'; }).length;

    var courses = d.courses.map(function (c) {
      var t = { P: 0, L: 0, A: 0 };
      c.s.split('').forEach(function (ch) { if (t[ch] !== undefined) t[ch]++; });
      var marked = t.P + t.L + t.A;
      var over = Math.max(0, t.A - 3);
      var pctNum = marked ? Math.round(((t.P + t.L) / marked) * 1000) / 10 : 0;
      return {
        code: c.code, title: c.title, faculty: c.faculty, next: c.next, room: c.room,
        pct: c.ph ? '00.0%' : pctNum.toFixed(1) + '%',
        pctNum: c.ph ? 0 : pctNum,
        pctWidth: (c.ph ? 0 : pctNum) + '%',
        barColor: over ? 'var(--warn)' : 'var(--blue)',
        absColor: over ? 'var(--warn)' : 'var(--mut)',
        absLabel: c.ph ? 'Attendance placeholder' : ('Attendance ' + pctNum.toFixed(1) + ' percent, ' + (t.P + t.L) + ' of ' + marked + ' classes'),
        attended: c.ph ? 'N of N classes · N absent' : ((t.P + t.L) + ' of ' + marked + ' classes · ' + t.A + ' absent' + (over ? ', policy applies' : '')),
        fbDone: c.fb === 'done', fbOpen: c.fb === 'open'
      };
    });

    var today = d.today.map(function (c, i) {
      var next = c.st === 'next', done = c.st === 'done';
      return Object.assign({}, c, {
        opacity: done ? '0.6' : '1',
        bar: next ? 'var(--red)' : 'var(--line)',
        statusColor: next ? 'var(--red)' : 'var(--mut)',
        rule: i === 0 ? '0' : '1px solid var(--line)'
      });
    });

    var reg = d.reg.map(function (r, i, arr) {
      var next = r.st === 'next';
      return Object.assign({}, r, { dot: next ? 'var(--red)' : 'var(--surface)', dotBorder: next ? 'var(--red)' : 'var(--ctl)', line: i === arr.length - 1 ? 'transparent' : 'var(--line)' });
    });


    return Object.assign(shell, {
      d: d, weeks: weeks,
      weeksLabel: d.term + ', ' + d.week,
      needs: needs, needsCount: sample ? open + ' open' : 'N open',
      courses: courses, today: today, reg: reg,
      spaces: d.spaces.map(function (s) { return Object.assign({}, s, { bg: s.open ? '#E7F2EA' : 'var(--sunk)', fg: s.open ? 'var(--ok)' : 'var(--mut)', dot: s.open ? 'var(--ok)' : 'transparent', dotBorder: s.open ? '0' : '1.5px solid var(--ctl)' }); }),
      spacesNow: sample ? 'Now, 11:15' : 'Now, HH:MM',
      revealed: revealed, veiled: !revealed,
      toggle: function () { self.setState({ revealed: !revealed }); }
    });
