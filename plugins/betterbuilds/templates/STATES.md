# State matrix: <screen or flow>

Every screen ships with every row below covered by a fixture, a preview and a snapshot (or a web gallery state).
A design is not done until each row has an answer, even if the answer is "same as typical".

| State | Data | What the person sees | What they can do next | Fixture / preview name | Covered |
|---|---|---|---|---|---|
| First run, nothing yet | empty account | | the one action that gets them started | `<Screen>_FirstRun` | ☐ |
| Empty after use | had data, now none (all done, all deleted) | | | `<Screen>_EmptyAfterUse` | ☐ |
| One item | exactly one | | | `<Screen>_One` | ☐ |
| Typical | the designed artboard | | | `<Screen>_Typical` | ☐ |
| Heavy | 10× typical, long names, big numbers | | | `<Screen>_Heavy` | ☐ |
| Partial | some fields missing (no goal, no time, no image) | | | `<Screen>_Partial` | ☐ |
| Loading | first load, slow network | | | `<Screen>_Loading` | ☐ |
| Offline / stale | cached data, no network | | | `<Screen>_Offline` | ☐ |
| Error | server error, permission denied | | | `<Screen>_Error` | ☐ |
| Time edges | midnight, end of week, time zone change, past/future day | | | `<Screen>_TimeEdge` | ☐ |
| Accessibility | largest Dynamic Type, VoiceOver order, reduced motion | | | `<Screen>_XL` | ☐ |
| Dark | | | | `<Screen>_Dark` | ☐ |

Notes on states that the design doesn't cover (and the proposal for each):
- 
