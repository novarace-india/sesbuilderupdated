# NovaRace Universal Builder

Race Expo startlist (.xlsx) → a race-ready RACE RESULT 14 event in one file: contests, age categories, timing points, splits, participants, then all the output lists, rankings, LED presenters, race-day timer checks and the finisher SMS / WhatsApp.

Open `index.html` in Chrome or Edge. Nothing to install. It needs internet to load its Excel and list libraries.

## The four modes (step 1)
| Mode | Steps | Use it for |
|---|---|---|
| **Set up this event from scratch** | Event → Contests → Startlist → Timing → Lists → Messages → Build → Test | A blank event (File → New) |
| **Only update participants** | Event → Contests → Startlist → Build | Late entries. Matched by bib, nothing deleted |
| **Only add lists, results & SMS** | Event → Lists → Messages → Build → Test | An event already set up in RaceResult |
| **Only run the test race** | Event → Test | An event that is already built |

## How to use
1. In RACE RESULT 14: **File → New** (a blank event) and open it.
2. Open `index.html`, then pick the event. It finds the events open in RR at `http://localhost`; for another PC type its address, e.g. `http://192.168.1.5`.
3. **Contests:** name, distance, timed or not, gun time. Timed contests also ask for **DisplayName** and **Distance** (pre-filled from the name and km, e.g. `10KM`); they are saved as the contest's User Defined Attributes; the WhatsApp badge shows the contest name and Distance. Quick-add buttons for 5K, 10K, half marathon, marathon and fun run.
   The event name and date are filled from the .ses event open in RaceResult (its file name if RaceResult still has a placeholder name).
   **Who gets a podium?** is asked before the age groups: *Overall only* skips the age groups, none are created. The podium lists then check only the gender: a finisher without a birth date still appears.
   **Age groups** work like RaceResult's own screen: *Same age groups for all contests* or *Separate age groups for each contest* (RaceResult's contest-specific switch). Then add each group: name, from age, to age (empty = and over), gender (men & women / men / women). "Quick fill" adds `18-34, 35-49, 50+` in one go; "Copy groups from…" and "Use these for every contest" save retyping. Overlapping groups are refused.
4. **Startlist:** the page shows how many runners fit no age group, per contest and age range (e.g. kids under the youngest group), so you can add `Under 18` before building.
   After the build, the check compares RaceResult with the Excel runner by runner: contest, chips (Transponder1/2) and age category. Any difference is shown in red, never as ✓. Update mode also assigns age categories to runners that have none.
    drop the Race Expo Excel. Headers are matched ignoring case, spaces and punctuation (`Transponder1`, `TRANSPONDER_1`, `Transponder 1`, `Chip No`, `RFID` all go to TRANSPONDER1). **Every other column** is listed with a choice: create it as an additional field (named after the column, renamable) or ignore it. Default: import all. A column whose name is one of RaceResult's own fields (e.g. `Status`, `Age`) is imported as `Expo Status` unless you choose RaceResult's field. Buttons: Import all / Ignore the empty ones / Ignore all. RaceResult's own import format (its Example.xlsx: Bib, FirstName, LastName, Year, Sex, Contest = contest ID, Nation, Street, ZIP, CellPhone…) is recognised too: `Year` = year of birth, `Contest` numbers go to the contest with that ID, and columns named exactly like a RaceResult field go into that field — except Status (Race Expo's is a payment status), Age and Time, or a field already filled by a matched column; those become a separate `Expo …` field. A table asks which contest each Race Expo category goes into (pre-filled by name, or by distance plus timed). Several categories can share a contest; a row can be "➕ New contest" or "Don't import". The checks flag duplicate bibs, missing gender and missing birth dates.
5. **Timing:** list your mats (backup box = `<name>_BKP`), then place them on each timed contest's course.
6. **Lists:** sport, podium rule (in a new setup already chosen on the Contests step) — *Overall only* (top 3 men/women per contest), *Overall + age groups* (overall top 3 men/women, then top 3 men/women per age group; overall winners not repeated) or *Age groups only* — places per podium (a builder-made podium list of the other type is removed on a rebuild), team results yes/no, chips collected yes/no, and whether to add the 00-Timer lists, an LED presenter per contest and backup special results.
7. **Messages:** finisher SMS (mTalkz) and WhatsApp badge (NovaRace). The SMS default is the Sarjapura Run 2026 production template. The mTalkz key and the event key are not in this (public) file: type them once per browser, or use “Copy keys from an open event”. The event slug is asked for every event.
8. **Build:** creates everything in order, imports the runners, then reads it all back and shows a check.
   Every build also sets **Timing → Settings → Chip File** to the 3rd option (`ChipFileBibToBib` = 2). RaceResult then reads a chip only if it is assigned to a runner (Transponder 1/2 or the chip file), so the log names runners that have no chip.

9. **Test:** see below.

## Test race (step 8)
Choose `NovaRaceParticipantList.xlsx` once (Bib, FirstName, LastName, Year, Sex, Contest, EMail, CellPhone); the browser remembers the runners. The file and the phone numbers are never part of this repository.
- Every contest gets at least one NovaRace runner: the contest in the Excel first, then the runners take turns with free bibs counting down from the lowest bib in the file.
- **Run the test race** imports them, assigns age categories, starts the finisher exporters, and adds reads for every split, as RaceResult's own Race simulation does (`times/add`, DeviceID `RaceSim`, times from the contest's real gun `TimeDifference`). The exporters then send the **real** SMS and WhatsApp. They are stopped again afterwards.
- It checks, per contest: age category against RaceResult's age groups, splits counted, finish time, exporter (contest, last split, split count, "sent" flag) and the message text (runner's name, event name, bib, time, mobile with country code, Distance, slug, key).
- "Handed over" means the gateway accepted the request; delivery shows only on the phones.
- Untick "Send the real SMS and WhatsApp" to check everything without sending.
- It refuses to run if the event has any read that isn't simulated.
- **Before race day press "Remove the test race and its runners".** Until then step 1 shows a red warning. What was added is kept in the event setting `NR_TestRace`; only simulated reads and runners the test added are removed.
- Exporters are started through RaceResult's timing service on port 35401.

## Lists, rankings, presenters (the StartList Builder, embedded)
The list code is the StartList Builder (`Old ListGeneratorProjects/SplitsGenerator/rr14_startlist_builder.html`), embedded whole in `index.html` and run unchanged in a hidden frame. This page gives it the event as RaceResult's API returns it and writes what it makes back through the API:
- output lists (`lists/save`), missing rankings and the podium rule (`ranks/save`), age groups ranked by ID
- names: First Name + Last Name columns when a row has both, otherwise `Name` is split at the last space; a single word goes into First Name. RaceResult's stock `DisplayName` formula is corrected so one-word names have no leading comma
- one age-group ranking: a new RaceResult event already has `AgeGroupRank`; every list, formula, exporter and presenter that reads it is moved to `AgeGroupRank1`, then `AgeGroupRank` is deleted (`ranks/delete`). It is kept, with a warning, if it groups differently or if a certificate or message template still reads it
- TM_ formula fields (`userdefinedfields/set`), fields such as ReturnedChip (`fields/save`)
- LED presenters (`Presenter_NR_Live_<contest>` + `PresentersOrder`; a rebuild keeps the URL key)
- backup special results + raw-data rules (`results/save`, `rawdatarules/save`; switching the option off removes the ones it added earlier)
- team results No: RR's sample team lists, team certificate and any team score nothing reads are removed

**NovaRace website upload:** one list, `2.ResultsUploadForNovaWebsite|Full Results` (02-Results), for all timed contests. It is built from the Lions Vision Run 2026 list, and its 95 column names and their order are what the website import reads, so never rename or reorder them. The website has fixed split columns: START, Split1–Split8 and Finish. Each contest's splits fill them in course order. Where the event's splits have other names (e.g. `5K`, `Water Point`), each cell picks the runner's own contest's split. Splits beyond the 8th are not uploaded, and the build's README says so. It replaces the old per-contest `…_ResultsUpload` lists, and a rebuild removes the ones the builder made earlier.

A list you made yourself is never overwritten. Lists the builder wrote are remembered in the event setting `NR_BuilderLists` and updated on a rebuild.

**After the StartList Builder changes**, re-embed it:
```
python3 ses-builder/tools/embed_engine.py
```

## Finisher SMS / WhatsApp
- Templates `FinisherSMSThroughMtalkzAPI` and `FinisherBadge_Whatsapp` (HTTP, type 3), which tick `FINISHER_SMS_SENT` / `FINISHER_BADGE_SENT` after sending.
- The SMS takes the event name from the event file: `{{eventname}}` in the message is written as RaceResult's `[EVENT.NAME]`. A name typed into the standard sentence is turned back into `{{eventname}}` when the page loads.
- One exporter per timed contest and channel (`10K_SMS`, `10K_WHATSAPP`…): `Contest = <id> AND <last split>.Splitcount > <splits − 1> AND <flag> = FALSE`, triggered by the last split. An existing finisher exporter for the same contest and channel is corrected in place.
- Nothing is sent until the exporters are started in RaceResult.
- The keys, sender ID and message are remembered in this browser; the event slug is entered per event. WhatsApp address: `…/finisher-communication/<event slug>/all?key=<event key>`, with `[Contest.Name]` and `[Contest.Distance]` (from the contest's User Defined Attributes).

## What RR14 does to a "blank" event (found 2026-12-12, handled by the builder)
- File → New holds 2 contests (5K, Half Marathon), timing point STARTFINISH, 4 splits, 28 male/female age groups, a TShirt field, 2 team scores, 2 team lists and a team certificate. With 0 participants the builder offers **Start clean**.
- Country is USA (EventCountry 840), so RR adds +1 to every mobile, and the time zone is blank, which RR treats as Europe/Amsterdam (currency EUR). The builder sets the country you pick (India = 356) plus its time zone (Asia/Kolkata) and currency (INR).
- Contest-specific age groups are ignored until ContestAgeGroups = true. The builder turns it on, then reassigns age groups.
- RegNo is a built-in field and can't be created again.
- RR guesses a missing gender from the first name. A birth year with no date is stored as 1 January.
- Imported STATE is stored in RR's State2 field.

## How it works
Everything goes through RR14's own web API, the same calls its web UI makes. The .ses file is never edited directly.

Split defaults match the Lions 2026 setup, which ran in RR14:
- START: −2 … +30 min from the gun.
- Other splits: pace from the previous split must be 2:30–20:00 min/km (TimeMode −3).
- Backup offset: −2 s.
