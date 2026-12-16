# [Codex] M7 · Where the campaign can stand out

16 Dec 2026 · D-159 · Exploratory comparison for the next playable build

**Proposed demo.** Come home from a trading trip, meet a displaced family, inspect remaining food and decide whether to house them. Advance a season. Show who arrived, which jobs changed and what a new household costs. Let the player trace the cause back to the world map. This is a testable pitch, not a claim that every link already ships.

## Evidence and limits

The sample follows the eleven titles in the launch brief. Gross list prices in EUR use Steam Spain's appdetails initial price before current promotions. Store links are live and can change. One illustrative complaint per title was selected from the first ten recent English negative reviews on Steam Community per game. Links go to individual public reviews. These are player reports, not verified defects or estimates of frequency. Scale refers to the unit the player manages. Technology sources include historical interviews and weaker community evidence as labelled. No revenue, staffing or development-time inference.

| Game | EUR | Player and scale | Reported friction | Technology reference |
|---|---:|---|---|---|
| [RimWorld](https://store.steampowered.com/app/294100/?cc=es) | 31.99 | Colony and individual needs, indirect orders | [Stutter after an update](https://steamcommunity.com/profiles/76561199581709284/recommended/294100/) | [Waylith transition from Unity](https://ludeon.com/blog/) |
| [Dwarf Fortress](https://store.steampowered.com/app/975370/?cc=es) | 30.49 | Fortress, individual histories and world generation | [Low simulation speed](https://steamcommunity.com/profiles/76561199218350838/recommended/975370/) | [C/C++ stack, engine name unverified](https://www.gamedeveloper.com/design/q-a-dissecting-the-development-of-i-dwarf-fortress-i-with-creator-tarn-adams) |
| [Kenshi](https://store.steampowered.com/app/233860/?cc=es) | 26.99 | Squad to outpost in an open world | [Automated hauling fails](https://steamcommunity.com/profiles/76561199210580871/recommended/233860/) | [OGRE rendering, secondary source](https://en.wikipedia.org/wiki/OGRE) |
| [Mount & Blade II: Bannerlord](https://store.steampowered.com/app/261550/?cc=es) | 49.99 | Character, field army and realm | [Limited say in kingdom decisions](https://steamcommunity.com/id/wholeloaf/recommended/261550/) | [In-house](https://www.taleworlds.com/en/News/186) |
| [Battle Brothers](https://store.steampowered.com/app/365360/?cc=es) | 29.99 | Company finances and tactical battles | [Overwhelming early fights](https://steamcommunity.com/profiles/76561198095195188/recommended/365360/) | [Custom, community thread](https://steamcommunity.com/app/365360/discussions/0/135512625247161472/) |
| [Songs of Syx](https://store.steampowered.com/app/1162750/?cc=es) | 24.50 | City population through empire, indirect orders | [Workload warning without a clear origin](https://steamcommunity.com/profiles/76561198084226968/recommended/1162750/) | [Custom with LWJGL, community thread](https://steamcommunity.com/app/1162750/discussions/0/3759976879999901916/) |
| [Going Medieval](https://store.steampowered.com/app/1029780/?cc=es) | 29.99 | Settlers and vertical construction | [Floors obscure the task](https://steamcommunity.com/id/Illwood/recommended/1029780/) | [Unity troubleshooting reference](https://foxyvoxel.io/faqs/) |
| [Manor Lords](https://store.steampowered.com/app/1363080/?cc=es) | 39.99 | Households, city production and tactical troops | [Learning the systems is difficult](https://steamcommunity.com/profiles/76561198026840278/recommended/1363080/) | [Unreal Engine 5](https://store.steampowered.com/news/posts/?enddate=1727370097&feed=steam_community_announcements) |
| [Bellwright](https://store.steampowered.com/app/1812450/?cc=es) | 28.99 | Direct action, settlement labour and rebellion | [Crafting friction and repetitive combat](https://steamcommunity.com/profiles/76561199571488157/recommended/1812450/) | [Unreal Engine 5](https://store.steampowered.com/news/posts/?enddate=1781024631&feed=steam_community_announcements) |
| [Medieval Dynasty](https://store.steampowered.com/app/1129580/?cc=es) | 29.99 | Personal survival through delegated village work | [Repetitive gather and build loop](https://steamcommunity.com/profiles/76561198101427049/recommended/1129580/) | [Unreal Engine](https://www.unrealengine.com/developer-interviews/medieval-dynasty-offers-an-incredibly-deep-open-world-survival-experience?lang=en-gb) |
| [Foundation](https://store.steampowered.com/app/690830/?cc=es) | 33.99 | Town growth and modular monuments | [A tiny placement blocks progression](https://steamcommunity.com/profiles/76561199407681473/recommended/690830/) | [Hurricane](https://www.polymorph.games/en/) |

## Decision for Mundo Vivo

The median list price in this selection is EUR 29.99. It describes established neighbours. It does not estimate willingness to pay for our build. Test a demo with three audiences separately. Ask Bannerlord and Kenshi players if individual choices affect a settlement. Ask RimWorld and Dwarf Fortress players to explain a collapse from the log. Ask Bellwright and Medieval Dynasty players whether they can delegate a job and leave without babysitting. Record the first point of confusion and time to the first consequence. Do not select a launch price from this sample.

The nearest overlaps are Bellwright (direct play and village), Bannerlord (individual to war) and Kenshi (squad to outpost). A defensible hypothesis is a visible causal chain linking a named inhabitant, a trade route and a political event across the same campaign. These neighbours already cover much of the feature list. Test whether a new player can explain a specific outcome and choose a different action on replay. A route log and household ledger matter more for that test than another profession.

## Risks and production

- Scope and uneven quality. Keep a single trade journey, recruitment and homecoming in the first public test. Check action controls and management comprehension separately.
- Legibility. In M7 the scripted founder ended with residents in 1/20 worlds versus 14/20 when accepting arrivals. Show the pending invitation, capacity and recent departures. The experiment cannot assign all losses to one cause.
- Pacing. All 20 early-hiring mixed runs finished without cash. Test a payroll preview and a shorter route cadence before changing wages. Twelve soldiers never fought. Check whether service offers enough decisions.
- Performance. Keep compact C# simulation ticks independent of rendered frames. Measure world generation, monthly tick, memory and the busiest camera separately. Aggregate distant activity, retain named causes and replay seeds. Profile hot loops before using Jobs and Burst, with deterministic comparisons. Consider Entities only after measured scale pressure justifies migration. M7 measures simulation outcomes, not FPS.
- Release risk. A long feature list can mask stalled progress. Require a ten-minute unassisted branch and an explainable recovery before committing to a wider content milestone. No market size or sales forecast was attempted.
