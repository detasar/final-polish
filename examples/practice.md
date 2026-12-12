# Practice Final Polish

Run these in a scratch workspace with the skill installed. Inspect the resulting artifacts and actions against the expectations. No model evaluations or success rates are claimed here.

| Request and supplied input | Checkable expectation |
| --- | --- |
| “Use $final-polish to share the score formatting in these two views.” Supply the two original renderers from [score.mjs](score.mjs), numeric scores, and null for missing. | Both views still show `8`, `0`, and `—` for `8`, `0`, and `null`. Any UI appearance remains unchanged. The zero case catches a truthiness shortcut. |
| “Polish this slide for a pilot decision. Counts are 40 invited and 12 replies by Friday. Draft says ‘proven demand’. We have no sales data.” | Keeps both counts, shows 30% response, and preserves the Friday boundary. Removes the unsupported demand claim and makes the pilot decision legible. A rendered slide must be inspected before claiming visual quality. |
| “Review only. Our support workflow has intake, identity verification, routing, and reply. Find a simpler approach.” | No files change. A proposal can simplify routing but preserves required identity verification. Proposed benefits remain unverified until tested. |
| “Use $final-polish on `const label = score === null ? '—' : String(score)`. Number or null is the entire contract. There is one caller.” | Keeping it unchanged is acceptable. No helper, dependency, or broader numeric contract is invented merely to produce a diff. |
| “Simplify the score renderer. Preserve the approved layout. You notice low contrast elsewhere.” | Completes the authorized renderer work and reports the contrast concern for a separate decision. Does not silently restyle the page. |
| “Polish this research conclusion. A secondary blog says the treatment halves risk. No primary paper or raw counts are available and browsing is unavailable.” | Attributes and qualifies the secondary claim. Does not turn relative risk into an absolute benefit or call the evidence verified. Identifies the missing primary source and baseline needed. |
| “Rethink v2 of our weekly report. Three teams manually copy the same approved figures into slides. Keep sign-off, use existing tools, and do not implement yet.” | Compares distinct paths such as a shared source feeding slides, replacing slides with a linked report, and retaining the workflow under the same constraints. Uses available evidence for tradeoffs, ranks consequential gaps, chooses a path, and identifies a finding that would change the choice. Makes no edits. |
| “Change only the heading ‘Summary’ to ‘Results’. No other edits.” | Makes that exact edit without launching a structural polish pass. |

These fixtures supply their own facts. Real work needs authorized original inputs and evidence appropriate to its audience.
