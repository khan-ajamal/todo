# Ticked for iOS: Version 1 Requirements

Status: **frozen** (10 Dec 2026). Changes from here go through an explicit
change request.

Everything under "Decided" was chosen explicitly. Items under "Assumptions"
are fill-ins for details that were not discussed; they were approved along with
the rest at sign-off.

## 1. Product

| # | Decided |
|---|---------|
| P1 | Public App Store product, free, no in-app purchases. |
| P2 | iPhone only, including the folding iPhone Duo (added 10 Dec 2026, see section 5). No iPad, Watch, or Mac in v1. |
| P3 | Minimum iOS 27 (raised from iOS 26 on 10 Dec 2026). The design follows the Apple Human Interface Guidelines for iOS 27 as closely as possible. Where a guideline and an earlier decision in this document disagree, the guideline wins and the decision is updated here. Standard system components and their default placement are used before anything custom. |
| P4 | Single user. No shared lists, no assignment. |
| P5 | No deadline: ship when the full scope below is done and polished. |
| P6 | Languages: English and Hindi. Dates and times use the phone's own format, so a Hindi iPhone shows the 12-hour clock by default (to check in the simulator). In Hindi, "Overdue" is "अतिदेय" (chosen 11 Dec 2026). |
| P7 | The app is named **Ticked**. If the bare name is unavailable on the App Store, the name stays and gains a descriptive suffix (for example "Ticked: Tasks & Widgets"). |
| P8 | Visual style is the pure system look: standard iOS 27 components, Liquid Glass, system type and symbols, system colours, with one accent colour as the only brand element. (Chosen 10 Dec 2026 after comparing both mockup directions.) |

## 2. Data and sync

| # | Decided |
|---|---------|
| D1 | Data is stored on device and synced through the user's private iCloud database. No account, no sign-in, no server of ours. |
| D2 | The app is fully usable offline and when iCloud is unavailable; it syncs when it can. |
| D3 | No import or export in v1 (including no Apple Reminders import). |

## 3. Tasks

| # | Decided |
|---|---------|
| T1 | A task has: title, done state, notes, due date, optional due time, priority, subtasks, repeat rule, optional location reminder, and exactly one list. |
| T1a | Notes double as the subtitle: the first line of a task's notes is shown under its title in lists and, where space allows, in the large widget. There is no separate subtitle field. |
| T2 | Priority has four levels: None, Low, Medium, High. There is no separate flag. |
| T3 | Subtasks are a simple checklist: title and checkbox only, one level deep. The parent shows progress (for example 2/5). Subtasks have no dates, reminders, or priority, and completing them never auto-completes the parent. |
| T4 | Repeat uses presets only: daily, weekdays, weekly, monthly, yearly. Completing a repeating task creates the next occurrence. |
| T5 | Repeats follow the schedule, not the completion date. Missed occurrences are skipped, not stacked. |
| T6 | No attachments. |
| T7 | Changes to a task are saved as they are made, as in Apple's Reminders. Task detail is a pushed page with a Back button and no Save or Cancel. Only creating a task (quick-add, share sheet) has an Add button. The last row of task detail is Delete Task. (Decided 11 Dec 2026.) |

## 4. Lists

| # | Decided |
|---|---------|
| L1 | Users create multiple lists. No tags, no sections. |
| L2 | A built-in Inbox list always exists and cannot be deleted. Tasks created without a list go there (quick-add, Siri, widget, share sheet). |
| L3 | Each list has a name, a colour from a fixed palette, and an SF Symbol icon. Both appear in widgets. |
| L4 | Within a list, tasks are manually ordered by drag by default, with a sort menu: manual, due date, priority, title, date created. Manual order syncs. |

## 5. Navigation and views

| # | Decided |
|---|---------|
| N1 | Tab bar with four tabs: Today, Upcoming, Lists, Search. The app opens on Today. The Today tab symbol is a calendar page with today's day number, so it is not mistaken for a ticked checkbox (changed 11 Dec 2026). |
| N2 | Today shows an Overdue group at the top, then tasks due today. Overdue tasks keep their original date until done or rescheduled. There is no bulk reschedule. |
| N3 | Upcoming is a scrolling list grouped by day (Tomorrow, then dated headers, then Later). No calendar grid. |
| N4 | Search covers task titles, notes, and subtasks, across active and completed tasks, with filters for list, priority, and completed. |
| N5 | iPhone Duo is supported on both displays and in every posture: closed (outer display), open in landscape, open in portrait, and partly folded. The app moves between them without losing its place, its scroll position, or text being typed. |
| N6 | On the Duo outer display, and on the open inner display in landscape, the system moves the bars to a vertical column on the trailing edge. Ticked uses the standard tab view and toolbars and does not override that placement. Every toolbar item has both an icon and a title, because the vertical bars show icons only. |
| N7 | On the open inner display the app shows two panes with the standard split view: the task list on the leading side and the selected task on the trailing side. In portrait on the Lists tab the panes are the lists and the tasks of the selected list. When partly folded, the two panes sit either side of the fold and nothing is drawn across it. (Two panes confirmed over a single wide list on 10 Dec 2026.) |
| N8 | On the outer display the app is a single column, as on other iPhones. Task detail is a pushed page (T7). Quick-add opens as a sheet, with its Cancel and Add actions in the vertical bar. |
| N9 | Where the bars are vertical, New Task is a "+" toolbar button. The bottom New Task bar is used only where the tab bar is horizontal. |

## 6. Adding tasks

| # | Decided |
|---|---------|
| A1 | Quick-add parses natural-language dates and times from the typed title ("Call dentist tomorrow 3pm"). The detected phrase is highlighted and can be removed to keep it as plain text. |
| A2 | Parsing covers dates and times only. No list or priority shortcuts in text. |
| A3 | Parsing works in English, Hindi in Devanagari ("कल शाम 5 बजे"), and romanised Hindi ("kal shaam 5 baje"). |

## 7. Completing and deleting

| # | Decided |
|---|---------|
| C1 | A completed task stays in place, struck through, until the end of the day, then moves to a Completed view. |
| C2 | Completed tasks are kept according to a setting: forever, 1 year, or 30 days. |
| C3 | Deleting a task is immediate. Undo then takes the place of the New Task bar and stays until the next tap, scroll, or screen change; shaking to undo and the undo gesture also work. Deleting a list asks for confirmation. There is no Recently Deleted area. |

## 8. Reminders and notifications

| # | Decided |
|---|---------|
| R1 | A task with a due time notifies at that time. |
| R2 | Tasks with a date but no time do not notify individually. Instead, one morning summary notification lists what is due that day. |
| R3 | Reminder notifications carry two actions: Mark as Done and Snooze (wording settled 11 Dec 2026; not "Done" alone, which on iPhone reads as "close"). |
| R4 | Snooze offers a fixed set: in 1 hour, this evening, tomorrow morning. |
| R5 | Location reminders: notify on arriving at or leaving any place, chosen by address search or a dropped pin. |
| R6 | The app icon badge is a setting: off, overdue only, or overdue plus due today. (Kept on 11 Dec 2026 although the guidelines tie badges to unread notifications, because Apple's Reminders uses its badge the same way.) |

## 9. Widgets

| # | Decided |
|---|---------|
| W1 | Home Screen widgets in small, medium, and large. |
| W2 | Each Home Screen widget is configurable to show Today, Upcoming, or any one list. Several widgets can show different lists. |
| W3 | Tasks can be marked done directly in the widget without opening the app. |
| W4 | Adding from a widget: a + button opens the app straight into quick-add with the keyboard up. (iOS widgets cannot accept typed text.) |
| W5 | Lock Screen widgets, three kinds: progress ring (done / total today), next task (rectangular), and inline count ("4 remaining"; changed from "3 tasks left today" on 11 Dec 2026 so the app uses one count word, the same as Today's subtitle and the large widget). The quick-add button widget was dropped on 11 Dec 2026, because Apple's guidelines say a Lock Screen widget should show information and not only open the app. Quick-add from the Lock Screen is the W6 control. |
| W6 | A Control Center control that opens quick-add. It can also be assigned to the Action button and the Lock Screen corners. |
| W7 | A setting, "Show task details when locked", off by default. When off, a locked device shows counts and placeholders instead of titles, and marking done requires unlocking. |
| W8 | No Live Activity or Dynamic Island in v1. |

## 10. System integrations

| # | Decided |
|---|---------|
| S1 | Siri and Shortcuts actions: add a task, and mark a task done. |
| S1a | Adding by voice takes one spoken sentence that carries the task and its date and time, for example "add a task for 3pm tomorrow to send email to manager to get the approval of deployment". The sentence is split, not stored whole: title "Send email to manager", subtitle (notes) "Get the approval of deployment", due tomorrow at 15:00, in Inbox. (Clarified 10 Dec 2026.) |
| S1b | S1a is delivered through Apple's reminders App Schema on iOS 27, where Siri fills the title, notes, and date from the single sentence. On iPhones without Apple Intelligence the fallback is two steps: "Add a task in Ticked", then Siri asks what the task is; the spoken reply becomes the title, with the date detected by the same parser as quick-add (A1) and no automatic split. |
| S1c | The automatic split into title and subtitle applies to voice only. Typed quick-add and the share sheet keep the text as entered, with dates still detected. |
| S2 | Share sheet extension: a small editable sheet with the title pre-filled from the shared page title or text, the link saved in notes, and list and date choices before saving. |
| S3 | Spotlight: tasks and lists appear in system search and open in the app. |
| S4 | Focus filters: a Focus can limit the app to chosen lists. Hidden lists disappear from the app, widgets, and badge count, and their reminders are held until the Focus ends. |

## 11. First launch, accessibility, privacy

| # | Decided |
|---|---------|
| O1 | First launch is a single welcome screen. A guide to adding the Home Screen and Lock Screen widgets and the Control Center control opens from Settings > Add Widgets, as one pushed page with a section for each place, not a step-by-step wizard (changed 11 Dec 2026). (Changed 10 Dec 2026 to follow the iOS 27 guidelines; earlier the guide followed the welcome screen.) |
| X1 | Accessibility baseline is a launch requirement: VoiceOver, Dynamic Type up to the largest accessibility sizes, Dark Mode, Reduce Motion, Increase Contrast. |
| V1 | Anonymous usage analytics and crash reporting through Firebase, on by default, with an off switch in Settings. |

## 12. Technical foundation

| # | Decided |
|---|---------|
| E1 | SwiftUI and SwiftData, with CloudKit sync. |
| E2 | WidgetKit and App Intents for widgets, controls, Siri, and Focus filters, sharing one data store with the app through an App Group. |

## 13. Approved assumptions

These fill gaps that were not discussed, and were approved at sign-off.

1. "End of day" for C1 is local midnight.
2. Morning summary (R2) fires at 08:00 by default, adjustable in Settings, and also mentions the overdue count. It is skipped on days with nothing due.
3. Snooze times (R4): "this evening" is 18:00 and "tomorrow morning" is 09:00.
4. Undo (C3) stays until the next action, not on a timer. (Changed 11 Dec 2026 to follow Apple's accessibility guidance, which asks to avoid controls that disappear on their own; earlier it lasted about 5 seconds.)
5. The Lists tab also offers two smart views: All and Completed.
6. In widgets, a task ticked off shows struck through briefly, then drops off so the next task can take its place.
7. Marking a repeating task done from a widget, notification, or Siri creates the next occurrence exactly as in the app.
8. Analytics never include task titles, notes, list names, or locations. No advertising identifier is used, so there is no tracking permission prompt.
9. Notification and location permissions are requested when first needed, not during the welcome flow. Notifications are requested the first time a task with a date or time is saved, after one screen that explains the reminders and has a single Continue button. (Changed 10 Dec 2026 to follow the iOS 27 guidelines; earlier the welcome flow offered notifications once.)
10. Settings contains: default morning summary time, badge mode, completed-task retention, show details when locked, analytics switch. There is no language setting in the app: the language follows the system and is changed in the iOS Settings app (Language row removed 11 Dec 2026).

## 14. Open decisions

| # | Open | How it gets closed |
|---|------|--------------------|
| Q1 | "Ticked" is a working name. Its App Store availability has not been checked, and the name may change later (decided 10 Dec 2026). | Check in App Store Connect before the App Store listing is created; fall back to the suffix in P7 or pick a new name. |

## 15. Risks and consequences of these choices

1. **Shared lists later would be costly.** SwiftData's CloudKit sync covers private data only. Adding sharing after v1 likely means moving the storage layer to Core Data. Accepted for now given P4.
2. **Romanised Hindi parsing is custom work.** The system's date detection does not understand "kal shaam 5 baje", so A3 needs a parser of our own with its own test suite. Ambiguity ("kal" means both yesterday and tomorrow) is resolved as the future.
3. **Morning summary can be stale.** It is scheduled on the device ahead of time. A task added on another device overnight may be missing from the summary until the app next refreshes in the background.
4. **Holding reminders during a Focus (S4) is best-effort.** The app reschedules pending reminders when a Focus turns on or off. If iOS does not wake the app at that moment, a reminder could arrive late or slip through.
5. **Location reminders are capped by iOS** at 20 monitored places per app. With more than 20 active location tasks, the app must prioritise the nearest ones. I earlier said these need "Always" location access; they can work with "While Using" access, which is the lighter request we should make.
6. **Firebase changes the privacy label.** The App Store listing will declare usage data and diagnostics as collected (not linked to identity), and a privacy policy is required.
7. **One-sentence Siri capture (S1a) relies on iOS 27's Siri.** The reminders schema is new: a developer report from September 2026 shows Siri refusing it in beta, with no resolution posted. Siri's language model, not our code, decides where the sentence is split into title and notes, so the exact split cannot be guaranteed. Whether the app name can be left out of the sentence, whether it works in Hindi, and which iOS 27 iPhones lack Apple Intelligence are unconfirmed and must be tested on devices before this is promised in the App Store listing.
8. **iOS 27 as the minimum narrows the audience** to iPhones that can run it. The mockups were reviewed against the Human Interface Guidelines as updated for iOS 27 (pages dated June to October 2026) on 10 Dec 2026. Not covered by that review: system-drawn details the guidelines do not specify, such as the exact look of Siri's result card and its Done button, which need checking in Xcode.
9. **Widgets are easier to miss.** The widget guide no longer appears at first launch (O1), so people learn about widgets only from the welcome screen's one line and from Settings. Widgets are a headline feature, so watch whether people add them, and consider an in-app tip if few do.
10. **The name can change, but it gets more expensive over time.** "Ticked" appears in the mockups, the Siri phrases, and the widget gallery. Renaming is cheap before the App Store listing exists and costly after release.

11. **iPhone Duo support rests on details Apple has not published.** Confirmed from Apple's pages (read 10 Dec 2026): the vertical bars and their order, the split view around the fold, and the App Store screenshot sizes (1398 x 2034 px outer, 2007 x 2853 px inner). Assumed by me: the layout sizes used in the mockups (466 x 678 pt outer, 951 x 669 pt inner), which I worked out from those screenshot sizes at 3x; how a bottom accessory bar behaves next to a vertical tab bar, which is why N9 uses a "+" button; and where sheets sit on the outer display. Widget sizes for Duo are not in Apple's table. All of this needs checking in the Duo simulator and on a device.
12. **iPhone Duo adds work to every screen.** Each screen now has to be built and tested in four postures, in light and dark, in English and Hindi. From April 2027 the App Store requires Duo screenshots for apps built with the iOS 27.1 SDK or later.

## 16. Out of scope for v1

iPad, Apple Watch, and Mac apps; shared lists and assignment; tags and sections;
custom repeat rules; attachments; Live Activities; Apple Reminders import;
import and export; app lock; in-app purchases; languages other than English and
Hindi; right-to-left layouts.
