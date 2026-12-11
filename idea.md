Problem: FFXIV endgame raiders and crafters spend 2+ hours per tier manually copying item level data from tooltips, wiki pages, and third-party databases (Alphabot, XIVDB) into spreadsheets to determine upgrade paths; the data goes stale within a patch cycle and sharing upgrades with static groups is painful because every person uses a different spreadsheet layout.

Who: FFXIV level 90 raiders and crafters (item level 500+) who need to make optimal gear decisions each tier; they are technically literate but dislike web-based tools that require account connections or constant internet access.

Today: They cope by maintaining manual Google Sheets or Excel files, copying text from wiki pages, reformatting data by hand, and cross-referencing multiple sites; this hurts because it is time-consuming, error-prone, and the spreadsheets become unmaintainable over time — one mis-typed item level invalidates the entire upgrade analysis.

Alternatives: 
1. Alphabot / Warrior Role: Web-based gear scoring that requires account connection, has no local data export/import, and cannot be run offline or integrated into a personal workflow; your data lives on their server, not your machine.
2. Manual spreadsheets: Full control but zero automation; every upgrade check is manual copy-paste, there is no built-in "is this an upgrade?" logic, and sharing means exchanging files that quickly diverge from reality.

Why this wins: A zero-dependency Python CLI that accepts simple item level inputs, computes gear scores locally, and outputs exportable JSON for programmatic use and Markdown for reports; stays out of the way of existing sites, never scrapes game data (educational only), is MIT-licensed so the data belongs to the user, and can be dropped into any workflow — CI, local scripts, or shared folders.

VERDICT: BUILD