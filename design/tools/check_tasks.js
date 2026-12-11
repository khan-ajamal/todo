// Checks the logic in project/Tasks.dc.html: counts, empty states and guards.
// Usage: node design/tools/check_tasks.js   (prints "ok" or throws)
const fs = require('fs');
const path = require('path');
const assert = require('assert');

const src = fs.readFileSync(path.join(__dirname, '..', 'project', 'Tasks.dc.html'), 'utf8');
const code = src.match(/<script type="text\/x-dc"[^>]*>([\s\S]*?)<\/script>/)[1];
class DCLogic { constructor(props) { this.props = props; this.state = null; } }
const Component = new Function('DCLogic', code + '\nreturn Component;')(DCLogic);
const run = (props) => new Component(props).renderVals();

// Today subtitle comes from the data, in both languages; no count when nothing is left.
assert.strictEqual(run({ view: 'today-sub' }).todaySub, 'Thursday 10 December · 4 remaining');
assert.strictEqual(run({ view: 'today-sub', lang: 'hi' }).todaySub, 'गुरुवार, 10 दिसंबर · 4 बाक़ी');
assert.strictEqual(run({ view: 'today-sub', empty: true }).todaySub, 'Thursday 10 December');

// Empty views show no group headers, only the empty state.
const emptyToday = run({ view: 'today', empty: true });
assert.strictEqual(emptyToday.groups.length, 0);
assert.strictEqual(emptyToday.isEmpty, true);
assert.strictEqual(emptyToday.emptyTitle, 'Nothing Due Today');
const noHits = run({ view: 'search', query: 'plumber' });
assert.strictEqual(noHits.isEmpty, true);
assert.strictEqual(noHits.emptyTitle, 'No Results for “plumber”');
assert.ok(run({ view: 'search', query: 'demo' }).groups[0].rows.length >= 3);

// Completed count matches the Completed view (tasks done today stay in place until midnight, C1).
const lists = run({ view: 'lists' });
const completedRow = lists.listGroups[2].rows[0];
const completedShown = run({ view: 'completed' }).groups.reduce((n, g) => n + g.rows.length, 0);
assert.strictEqual(completedRow.count, String(completedShown));

// Widgets and the morning summary survive a day with no tasks.
for (const view of ['w-lock-rect', 'w-lock-ring', 'w-lock-inline', 'w-small-today', 'w-medium-today', 'w-large-today', 'summary']) {
  const v = run({ view, empty: true });
  assert.ok(!/NaN/.test(v.w.dash), view + ': ring dash is NaN');
  assert.ok(!/^\./.test(v.m.body), view + ': summary starts with a full stop');
}

// Medium widget: one-line header, three full-width rows.
assert.strictEqual(run({ view: 'w-medium-today' }).w.rows.length, 3);

// Hindi: yesterday is shown as a date, because "कल" also means tomorrow.
const hiOverdue = run({ view: 'today', lang: 'hi' }).groups[0].rows[0];
assert.notStrictEqual(hiOverdue.when, 'कल');

// Swipe state reaches the row.
assert.strictEqual(run({ view: 'list-work', swipe: 't15' }).groups[0].rows.find(r => r.id === 't15').swiped, true);

console.log('ok');
