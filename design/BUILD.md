# Building Ticked design boards

Ticked is an iOS 27 to-do app (iPhone and the folding iPhone Duo). The boards are
`.dc.html` Design Component files in `design/project/`, shown on a claude.ai
design canvas. They are mockups of an app that will be built in SwiftUI.
Rule from the owner: follow Apple's Human Interface Guidelines for iOS 27 as
closely as possible; pure system look (standard components, Liquid Glass,
system type and symbols, one accent colour). No AI slop: no decoration without
a job, no filler text, no counts nobody needs, no gradients, no emoji, no
glows, no fake status bars or keyboards drawn as detail (a plain block labelled
"System keyboard" is fine).

Requirements: `docs/REQUIREMENTS.md` (read it). Format reference: the
`.dc.html` rules are shown by the existing files; the key ones are below.

## How a board is built

Look at `project/Main.dc.html` first. Every screen follows it.

- One light board per screen, `<Name>.dc.html`. Its dark twin
  `<Name>Dark.dc.html` already exists and is one line:
  `<dc-import name="<Name>" theme="dark">`. Do not edit dark twins.
- Head: `<script src="./support.js"></script>` exactly, then
  `<link rel="stylesheet" href="ticked.css">`. Helmet: the Inter Google Fonts
  link (as in Main) and `<style>body{margin:0}</style>`.
- Root: `<div class="tk" data-theme="{{theme}}" style="width: 390px; height: 844px; position: relative; overflow: hidden; background: var(--bg)">`.
  The script reads `theme = this.props.theme ?? 'light'` and declares
  `"theme"` in `data-props` as an enum light/dark, plus `$preview`.
- Links between boards depend on the theme: compute them in `renderVals()`
  as `'SystemX' + (dark ? 'Dark' : '') + '.dc.html'` and bind
  `href="{{...}}"`. Pass `theme="{{theme}}"` to every part that contains links
  (Tasks, TabBar).
- Colours: ONLY `var(--token)` from `project/ticked.css`. Never a hex,
  `rgb()` or `rgba()` in a board or part. If a token is missing, do not
  invent a colour: report it.
- Text styles: use the classes in ticked.css (`t-large`, `t-title1`,
  `t-title2`, `t-head`, `t-body`, `t-sub`, `t-sub-b`, `t-foot`, `t-cap`,
  `t-tab`). No other font sizes.
- Copy is literal text in the markup (people retype it on the canvas), except
  data that comes from the shared parts.
- Real controls: `<a href>` or `<button>`, `aria-label` on icon-only
  controls, decorative SVG `aria-hidden="true"`. Hit targets at least 44 x 44.
- Layout with flex or grid plus `gap`.

## Shared parts (use them, do not copy them)

- `Icon`: `<dc-import name="Icon" icon="plus" size="22" weight="2" hint-size="22px,22px"></dc-import>`.
  Colour comes from the parent's CSS `color` (set `color: var(--tint)` on the
  parent). Glyph names are listed in `Icon.dc.html` (`data-props` options and
  the `S` and `F` tables). Icon sizes: 22 for toolbar and form glyphs,
  17 inside 30 px tiles (weight 2.4), 24 in the tab bar. If you need a glyph
  that is missing, add ONE line to the `S` table and the options list with
  the Edit tool (re-read the file if the edit fails: others may add glyphs
  too). Never draw an inline icon in a board.
- `Tasks`: the ONE sample data set. Every task, list, count, date and the
  task detail form come from it: `<dc-import name="Tasks" view="today" theme="{{theme}}" hint-size="358px,520px">`.
  Views: today, today-sub (the "Thursday 10 December · 4 remaining" line),
  upcoming, list-work, completed, search, lists, sidebar, detail, notify, siri,
  summary, and the widget views. Props: `lang="hi"`, `select="t4"` (selected
  row), `hide="t15"` (row removed), `swipe="t15"` (row swiped to Delete),
  `query="demo"` (search), `empty="{{true}}"` (a day with no tasks: every view
  shows its empty state), `surface="sheet"` (cards on a sheet) or
  `surface="plain"` (rows straight on a glass sidebar).
  Never type a task, count or date into a board that Tasks can show. If a
  screen needs something Tasks cannot show, report it rather than typing it.
- `TaskRow`: one task row (used by Tasks).
- `TabBar`: `<dc-import name="TabBar" selected="today" theme="{{theme}}" hint-size="358px,62px">`,
  placed `position: absolute; left: 16px; bottom: 28px`. `collapsed="{{true}}"`
  gives only the Back to Today circle (Search screen). `lang="hi"`.
- `NewTaskBar`: placed `position: absolute; left: 16px; right: 16px; bottom: 100px`.
  Props `href`, `label`, `undoText` (shows the Undo state instead).
- `BarButton`: round glass toolbar button, `icon`, `label`, `href`,
  `prominent` (accent fill), `size` (44 phone, 48 Duo).
- `TaskChips`: the chips under a new task (quick-add, share sheet): `date`,
  `detected`, `list`, `extras` (Priority, Repeat, Location), `lang`, `on-clear`.
- `DuoRail`: the Duo side column; toolbar items go here, never in a pane (N6).

## Copy and behaviour rules (decided)

- British English: colour, Customise, Control Centre, mum.
- Title Case for buttons, menu items, row actions, chips, section headers and
  toolbar `aria-label`s ("Due Today", "My Lists", "Add Date", "New Task").
  Sentence case for headlines, footers, descriptions and placeholders.
- Sheets: dismiss is an X in a glass circle on the leading side, labelled
  Cancel when there is a confirm button, Close when there is none. Confirm is
  a checkmark in an accent circle on the trailing side. Never a text button
  that says Close or Back.
- Tasks save as they change (T7). Task detail, Location and Add Widgets are
  pushed pages: a back chevron in a glass circle on the leading side
  (`aria-label` = the previous page's title), a centred title, no Save, no
  Cancel. Only creating a task (quick-add, share sheet) has an Add button.
- One verb: "Mark as Done", never "Done" alone (on iPhone "Done" means close,
  and Edit List uses it for save and close). Time is 24-hour ("09:30") in English. Relative
  days: Yesterday, Today, Tomorrow; otherwise "Fri 11 Dec".
- No count subtitles under titles (Today's "Thursday 10 December · 4
  remaining" is the one exception). No footers that describe the design.
- Undo after delete takes the New Task bar's place and stays until the next
  action (C3).
- Lock Screen widgets: three kinds only (no quick-add "+" widget, W5).
- Settings has no Language row.
- The Today tab symbol is the calendar with the day number (`tabToday`).
- Hindi: dates and times as a Hindi iPhone shows them (12-hour, "5:00 pm");
  "Overdue" is "अतिदेय"; nukta used consistently ("ख़रीदें", "बाक़ी").
- Do not draw a status bar on phone boards (the Duo boards keep their time and
  status glyph in the side column: that is what they demonstrate).
- Every toolbar button has a job you can name. Today's top button is Settings
  (gear). A "..." appears only where it opens a drawn menu (the Work list's
  Sort and Options). Pushed pages keep an empty 44 px slot so the title stays
  centred.
- Boards that scroll put `<div class="tk-edge" aria-hidden="true"></div>` just
  before the bottom bars (the iOS scroll edge effect).
- Task titles and the meta line wrap; only the note line (the first line of
  notes, T1a) is cut with "…".
- The open Duo's leading pane is the floating sidebar: a glass panel inset
  8 px, with Tasks `surface="plain"` inside.
- One count word: "remaining" (Today, large widget, Lock Screen inline).
- Privacy wording, the same everywhere: "Ticked sends anonymous usage and
  crash data. It never includes your tasks."
- Snooze actions name their time: "Snooze 1 Hour", "Snooze Until 18:00",
  "Snooze Until Tomorrow, 09:00".
- Hindi: "कल" is used only for tomorrow (it also means yesterday); past days
  show their date ("बुध, 9 दिसंबर").
- Draw only system UI the app owns: no captions explaining a board, no guessed
  system buttons (Siri shows only the app's result card).

## Sample data (all of it lives in Tasks; this is for reference)

Today is Thursday 10 December 2026. Lists: Inbox (graphite, tray) 3, Work
(blue, briefcase) 7, Personal (green, person) 6, Home (orange, house) 5,
Reading (indigo, book) 2, All 23, Completed 3 (tasks done today stay in place
until midnight, C1). Completed tasks are kept Forever by default.
Timed reminder notification: title "Prepare slides for Friday demo",
subtitle "14:00 · Work", body "Cover Q4 sales and the new pricing".
Morning summary at 08:00: title "Due Today", body "Buy groceries. 1 overdue:
Renew car insurance." Siri creates "Send email to manager", note "Get the
approval of deployment", Tomorrow, 15:00, Inbox.

## Checking your work

Run `python3 tools/lint.py` and `node tools/check_tasks.js` from `design/`.
They must show no problem for your files (other people's unfinished files will
still be listed; ignore those).
Then read each board top to bottom as a browser would and add up heights
against the 844 px frame: nothing may overflow, collide, or be cut off, and
every `{{hole}}` must come from `renderVals()`. You cannot see the canvas;
the lead will check every board in the real viewer and send fixes back.
Do not publish anything and do not edit `canvas.json`.

Return: per board, what you built and which findings you applied; anything you
could not do, and why; any token, glyph or Tasks view you needed and did not
have.

## Notes for the SwiftUI build (found in review, not drawn)

- Dynamic Type up to AX5 (X1): no fixed row heights; list, detail and Settings
  rows grow, and titles wrap. Long list names need a length limit or "…".
- Plurals come from the String Catalog ("1 subtask", "0 remaining" says
  "All done").
- Large widget: show only whole rows, then "N more". Test Hindi in widgets
  (12-hour times are wider) and Devanagari marks at tight line heights.
- VoiceOver: priority is spoken ("High priority"), not read as "!!!"; Undo is
  announced; swipe to delete and drag to reorder have accessibility actions.
- Increase Contrast comes from the system colours; check the accent and red.
- Quick-add and New List: Add is disabled while the title is empty.
