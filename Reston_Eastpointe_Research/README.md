# Reston Eastpointe research — 2026-12-22

Property: 11091 Sunset Hills Road, Reston VA 20190. County parcel ID exactly `0183 06  0010` (two spaces before 0010). County owner: Reston Eastpointe Property Corp. Trust: JPMCC 2017-JP5, loan 12, servicer ID 30312235.

## Run
Unzip into your RealEstateResearch folder, open the extracted folder in VS Code or navigate to it in Terminal, then run `python3 build_research.py`. This builds a separate SQLite database in the extracted folder. It refreshes only its own five named tables. No additional packages necessary. To query: `sqlite3 eastpointe.sqlite` then `.headers on`, `.mode column`, and `SELECT * FROM assessments ORDER BY tax_year DESC;`. Exit with `.quit`.

## Data
- assessments.csv: Fairfax County portal Values History, 2000–2026. Assessment date January 1, not a transaction price.
- transactions.csv: County sales records, duplicate rows removed, deed identifiers preserved as text.
- observations.csv: long-form numeric facts, dates and sources; missing figures intentionally omitted.
- events.csv: chronology.
- sources.csv: provenance registry. Source date can be filing/publication date or retrieval date where explicitly noted.

## Analytical caveats
Trustee's November 2026 report, page 19, shows NOI negative $1,063,851 and DSCR negative 0.65 for 12/31/2025. Earlier ABS-EE-derived secondary readings are retained separately; they must not substitute for more recent financial-period observations without reconciliation. Latest true physical occupancy not verified. Appraisal is not sale price. Original $61.2M assumes specified leasing reserves; $58M was as-is. Principal excludes advances, interest, fees and other potential claims. Market reports have differing geography and methods; availability is not vacancy. No 2027 assessment observed. No confirmed sale after 2016. No recommendation to purchase.
