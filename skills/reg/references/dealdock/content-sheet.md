# DealDock Content sheet (planning and tracking)

The owner's Google Sheet for all DealDock social content. Confirmed by the owner on 19 Dec 2026.

- Title: **DealDock Content**
- Spreadsheet ID: `1mv7dd5HeUYsPUn1aDGPVd4-_GFQJgmpRT-yJRkgC8RA`
- Link: https://docs.google.com/spreadsheets/d/1mv7dd5HeUYsPUn1aDGPVd4-_GFQJgmpRT-yJRkgC8RA/edit
- Access: through the Google Sheets connector (`get_values`, `append_values`, `update_values`). The Drive connector can read it but may refuse changes to it.

Read the `READ ME (for AI)` tab before planning. If it conflicts with this skill, the newest dated rule wins. Two known conflicts are listed at the end.

## Tabs

| Tab | Sheet ID | Use |
|---|---|---|
| READ ME (for AI) | 1005 | Brief for any AI: purpose, tab guide, live counts, content patterns, video steps, rules, posting windows, dated REG design rules |
| Content Calendar | 1003 | One row per piece and version: slot, status, style, folder, notes |
| Video Scripts & Results | 1004 | One row per video: script, hook, pattern, voice, caption, results after 48 h |
| Image Styles | 0 | Rows 1 to 94 are legacy and review only. Rows 95 to 116 are the 22 saved REG styles |
| Video Styles | 1001 | Historical video styles. New looks still come from REG |
| Style Sources | 1002 | REG is the required design source. Other libraries are historical |
| Research & SEO | 1949953499 | Caption, sources, alt text, checks and measurement plan per piece |

## Content Calendar columns (A to P)

`Slot date` · `Day` · `Window (IST / ET)` · `Content ID` · `Title` · `Platform` · `Format` · `Status` · `Bucket` · `Funnel` · `Urgency` · `Style` · `Folder` · `Posted date` · `Link` · `Notes`

- **Content ID:** `YYYY-MM-DD_short-slug`, with `-v2`, `-v3` for revisions. Every revision gets its own row. Keep the earlier rows and say in Notes which version replaces them.
- **Status values in use:** `idea`, `scripted`, `building`, `built`, `ready to post`, `parked`, `posted`.
- **Slot date:** `YYYY-MM-DD`, or `TBD` when no publishing slot is agreed.
- **Window:** A is 19:30 to 21:00 IST / 09:00 to 10:30 ET (main). B is 06:00 to 07:30 IST / 19:30 to 21:00 ET the previous day.
- **Style:** for new work, name the REG style ID, for example `REG minimal-creator-editorial`.
- **Notes:** say what was checked, what is still pending, and that nothing was published.

## Research & SEO columns (A to P)

`Piece ID` · `Version` · `Prepared` · `Platform` · `Format` · `Topic` · `Audience / search intent` · `Primary search phrase` · `Supporting phrases` · `Final caption` · `Research notes / sources` · `Alt text / post pack` · `Telegram review` · `Review status` · `Checks / limitations` · `Measurement plan`

Sources and disclaimers go here and in the caption, never on artwork. `Telegram review` is filled only by the local Telegram workflow. Cloud sessions leave it blank.

## Working rules

- Read the calendar before proposing ideas. Do not repeat a topic or a near repeat already listed.
- After a piece reaches a new stage, add or update its Content Calendar row and its Research & SEO row. Routine sheet updates are already authorised (see `rejected-and-preferences.md`).
- Never fill `Posted date` or `Link`, and never set `posted`. The owner posts. AI never posts.
- Write plain text the way the Sheets UI would read it. Prefix a value with an apostrophe if it must not turn into a number or date.
- Change rows in place. Don't create a copy of the sheet.

## Known conflicts with this skill (19 Dec 2026)

1. **Prices and offer.** The READ ME "Offer" row lists Solo, Studio and Roster prices and "30 days free · No card needed". This skill's newer rules forbid prices in public content and use `Comment PILOT` as the CTA. Follow `offer-and-claims.md` and `current-card.md`. Do not copy prices or the free-trial line into posts.
2. **Reference location.** READ ME section 11 points to a local Windows folder for REG references. In this repository the registered references ship under `skills/reg/assets/design-references/`.
