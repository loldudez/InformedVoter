# How the race data is built

`data/races.json` holds every 2026 U.S. Senate, U.S. House and governor race. It is
**generated**: `scripts/update_races.py` rebuilds it every 8 hours (through
`scripts/refresh_all.py`), so don't edit it by hand. To add or correct
researched details, edit the research scripts described below.

Each race in `races.json` replaces the demo race with the same id and loses its
DEMO tag. State legislative races are not in it: they live in one file per state,
`data/legislature/ST.json`, loaded with that state's chamber map (see "State
legislative races").

## Where each piece comes from

| Data | Source | Notes |
|---|---|---|
| Candidates on the ballot, incumbents, partisan lean (Cook PVI) | Wikipedia's national 2026 Senate, governor and House pages | Used as an aggregator (CC BY-SA). Incumbents are identified by the Wikipedia article they link to. |
| Forecasters' ratings | The same pages' prediction tables (Senate, governors) and the House ratings page | Up to 11 outlets: Cook, Inside Elections, Sabato, Decision Desk HQ, The Economist, FiftyPlusOne, Fox News, NBC News, RealClearPolitics, Silver Bulletin, Split Ticket. |
| Polls | Each race's Wikipedia page (House: each state's page, by district) | Only tables whose every candidate is on the ballot, so hypothetical match-ups are skipped. One row per poll (likely-voter version preferred). Each poll links to the citation Wikipedia gives for it. |
| Published polling averages | The aggregator table on each race page | A check on our average, not an input. |
| Fundraising | FEC API when a key is set (see README); FEC financial summaries read on fec.gov for every Senate candidate and every House candidate with a 2026 report (`scripts/research/fec_2026.py`, `fec_house_2026.py`); otherwise the FEC totals cited in Wikipedia's fundraising tables | See "Money by source". Governors: totals from state filings via Wikipedia, without a breakdown; Florida's from the state's own database, grouped by source (`florida_money_2026.py`); where neither exists, the latest news report of the filings as a dated note (`governor_money_2026.py`). |
| Campaign websites | Each race page's "External links" list of official campaign websites, such as "Ted Brown (L)" (`campaign_sites` in `scripts/lib/elections.py`) | Attached when the name (and major party, where given) matches one candidate without doubt. A researched `officialSite` wins; `officialSite: null` in an overlay drops a dead link. California's page lists none, so `scripts/research/campaign_sites_2026.py` adds links from candidates' own Wikipedia articles and BallotReady profiles, kept only when the site answers and shows the candidate's name. |
| National environment | Generic congressional ballot average on the Senate page | Feeds the partisan baseline. |
| Seats held today | Wikipedia's party summaries for the 119th Congress; governors from the 36 races plus the 14 not on the ballot | Expected gains are measured from these. |
| Who sits in Congress (the seat charts on `#/congress`) | The House Clerk's member list (`MemberData.xml`: party, caucus, state, district, vacancies and why, delegates); Wikipedia's "List of current United States senators" (senate.gov refuses scripts) and each chamber's infobox for its leaders and which side the independents caucus with; Wikidata for the President (P35 of Q30) | `scripts/update_congress.py`, once a day; keeps the previous file when the Clerk's list or the senators' table can't be read. Democrats blue, Republicans red, independents gray, with the side they caucus with in the tooltip. |
| Candidates' photos | Wikidata's image (P18) for the Wikipedia article each candidate's name links to (`wiki`), on Wikimedia Commons with its author and license (`scripts/lib/wikiphotos.py`, shared with the France section) | `scripts/update_photos.py` → `data/photos.json`, once a day, answers cached a week in `data/cache/wiki/photos.json`. Kept only when the item is a person, a U.S. citizen wherever Wikidata gives a citizenship, and the article's title carries the candidate's last name. Shown in gray with the credit in the tooltip and a "Photo credits" list on each page; candidates without one keep their initials. The President's and Congress leaders' photos sit in `data/congress.json`. |
| Left-right scores of members of Congress (only the seat order within each party on `#/congress`; no score is shown since Nov. 28, 2026) | Voteview (UCLA): the first dimension of DW-NOMINATE in its member files, one per chamber and Congress, 107th Congress (2001) on | `scripts/lib/nominate.py`, read by `update_congress.py` once a day (`nom` on each member, `voteview.former` for former members on the 2026 ballot); see "Left-right scores". |
| Caucus membership (the caucus buttons on `#/congress` and each member's card) | The caucuses' own rosters where they publish one (the Progressive Caucus, the New Democrats, the Blue Dogs and Main Street on their House sites; the Governance Group's PAC), else Wikipedia's list (the Freedom Caucus, the Study Committee, the DSA's members in Congress); members-elect from Wikipedia | `scripts/lib/caucus_rosters.py`, read by `update_officeholders.py` once a day (`py scripts/update_officeholders.py --caucuses` for only this); see "Who holds each office". |
| House members' positions | The House Clerk's roll-call XML for 44 votes (2021 to 2026), then the bills they sponsored or cosponsored (the Library of Congress's BILLSTATUS files on govinfo.gov) | See "Positions from votes" and "Positions from bills". |
| Betting market | Polymarket's Senate and House control markets | A cross-check shown beside the model, never an input. |
| Projected votes | 2024 presidential votes by state × 0.75 (House: divided by districts) | Midterm turnout ran 0.71 of the presidential vote in 2022 and 0.85 in 2018. |
| Early vote | The University of Florida Election Lab's 2026 tracker (Michael McDonald): `US.csv` for states, `ST_cd.csv` for House districts (`scripts/lib/early_vote.py`) | Refreshed with the races. Districts only where the file covers every district and 98% of the state's ballots. CC BY-NC-ND: credited on every Early vote tab, no commercial use, so since the site carries ads (Nov. 3, 2026) it is neither read nor shown: `EARLY_VOTE` in `update_races.py` and `SHOW_EARLY_VOTE` in `js/config.js` are off, to be turned back on together. |
| Elections email reminders may cover | Election Day and the runoffs in `data/races.json`; the French elections in `data/fr/calendrier.json` whose dates are fixed | `scripts/update_reminders.py` → `data/reminders.json`, every refresh, no network. The mail service (`services/mail/Code.gs`) reads it from the live site, so its emails carry the site's names and dates, never a visitor's text. |
| State legislative races | Each chamber's 2026 Wikipedia page, such as "2026 Michigan House of Representatives election" (`scripts/lib/legislature.py`) | Seats on the ballot, holders, 2024 presidential margins, November candidates where listed, forecasters' district ratings. No win odds. |
| Results (from Nov. 3, 2026) | Calls: the green check marks in Wikipedia's national Senate, governor, House and down-ballot office tables. Counts: each race page's general-election box, which cites the official returns (`scripts/lib/results.py`) | A race is decided only when a national table check-marks its winner; counts alone never call one. Counts are unofficial until each state certifies them. See "Results". |
| Statewide offices below governor | Wikipedia's national 2026 attorney general, secretary of state, lieutenant governor, state treasurer and state auditor pages (`scripts/lib/offices.py`) | → `data/offices.json`. Candidates, holders, Sabato's Crystal Ball ratings, results, and the race pages' polls, money and campaign sites. No win odds. See "Statewide offices below governor".

Wikipedia pages are cached by revision in `data/cache/wiki/`, so a refresh only
downloads pages edited since the last one (about 30 requests on a quiet day).
Wikimedia's 2026 limits allow a script 200 requests a minute when its User-Agent
gives a contact and 10 when it doesn't, so without a contact
(`INFORMED_VOTER_CONTACT` or `~/.informed-voter/contact`, see README) requests go
out 7 seconds apart, and a 429 or 503 waits out the Retry-After it carries.

## The forecast

1. **Baseline (expected margin).** Where forecasters rate a race, each rating sets a
   band: Safe/Solid 15+ points, Likely 7-15, Lean 3-7, Tilt 0.5-3, Toss-up within 2.
   The partisan lean (2 × PVI + the generic ballot margin) places the race inside
   each band, and the outlets are averaged (`priorKind: "ratings"`). Unrated House
   races start from the lean alone, at least 15 points toward the favored party
   (`priorKind: "pvi"`). One-candidate races are `"uncontested"`.
2. **Polls.** Recency-weighted average (14-day half-life), weighted by sample size
   and voter screen (LV > RV > A); a poll without a sample size counts as 600. The
   average gets up to 85% of the say as polling accumulates.
3. **Uncertainty.** A typical miss of 7 points (statewide) or 8 (district) for rated
   races without polls, 9 or 11 for unrated ones, narrowing to 5.5 or 7 with plenty
   of polls, plus drift for the days left.
4. **Chamber control.** 20,000 simulated elections, each with one shared national
   polling miss of 3.5 points, so races move together. Democrats need 51 Senate seats
   (the vice president breaks ties), 218 House seats and 26 governorships.

**Who the margin is between.** Candidates are ordered by their latest poll share,
then incumbency, then money. The baseline margin is between the strongest
Republican and the strongest non-Republican, which is usually the Democrat but an
independent where one leads the opposition (Nebraska's and Montana's Senate races).
The margin reads "D +x" only when a Democrat and a Republican are the top two;
otherwise it is the leader's margin.

**Ranked-choice races** (Alaska; Maine's Senate and House races, `rcv: true`): the
forecast models the final round, adding each party's other candidates' votes to its
strongest candidate. Independent and third-party votes stay put. Candidate cards
show both rounds.

`scripts/lib/model.py` is a line-for-line Python copy of `js/model/forecast.js`.
Each race carries the Python result (`modelCheck`); the site re-runs the
JavaScript model at the same moment and reports any disagreement on the About page.

**Open primaries** (Louisiana's House races this year) get no win probabilities:
the site shows the field, the polls as published, forecasters' ratings and the
expected split between the parties.

## Automatic checks

Every refresh writes `data/status.json`, shown on the About page:

- every race on the ballot was found (35 Senate, 36 governor, 436 House);
- seats held plus seats on the ballot add up to 100 and 50;
- every race has an expected margin;
- the model's favorite matches the forecasters' consensus (a few disagreements are
  allowed: they are races where polls point the other way);
- our polling average is within 4 points of the published averages;
- expected seats fall within the range of each forecaster's own seat count;
- control odds are within 20 points of the betting market (after Election Day, a note
  of the final forecast next to the settling market instead);
- the national environment was found, and fundraising data is current;
- close statewide races have a poll from the last 30 days (after Election Day, from
  the campaign's last 30 days);
- from Election Day on: how many races each table has called and how many race pages
  have counts, that every check-marked winner leads its count (or is one of the two
  advancing to a runoff; ranked-choice winners can trail the first round, so they
  aren't held to it), and which boxes' shares were worked out from their votes.

`scripts/validate_races.py` then checks the file itself (stances, sources, poll
fields, baseline shares, donation links). If it fails, `refresh_all.py` restores
the last good files.

## Positions from votes

Every current U.S. House member on the ballot gets positions from these votes,
each linked to its roll call on clerk.house.gov:

| Vote | Question | Yes | No |
|---|---|---|---|
| Respect for Marriage Act (2022) | soc-10 | +2 | -1 |
| Women's Health Protection Act (2022) | soc-03 | +2 | -1 |
| ACA premium tax credit extension, H.R. 1834 (2026) | hea-07 | +2 | -1 |
| Inflation Reduction Act (2022) | hea-02; hea-07 without the 2026 vote | +1 | -1 |
| Infrastructure Investment and Jobs Act (2021) | eco-06 | +1 | -1 |
| CHIPS and Science Act (2022) | agr-02 | +1 | -1 |
| H.R. 1 (2025), which cut Medicaid | hea-03 | -1 | not used |
| Ukraine aid, H.R. 8035 (2024) | def-13 | +2 | -2 |
| Ukraine aid, H.R. 2913 (2026) | def-13 without the 2024 vote; def-14 | +1 | -1 (def-13 only) |
| Israel aid, H.R. 8034 (2024) | def-12 | +2 | -2 |
| ICC sanctions, H.R. 23 (2025) | def-11 | +1 | not used |
| Rescissions package, H.R. 4 (2025) | def-10 | +1 | -1 |
| Secure the Border Act (2023) | imm-01 | +1 | not used |
| Laken Riley Act, S. 5 (2025) | imm-07 | +1 | not used |
| Fracking, H.R. 26 (2025), then LNG exports, H.R. 1949 (2025) | ene-03 | +1 | -1 |
| Lower Energy Costs Act (2023), when neither is cast | ene-03 | +1 | not used |
| Methane fee repeal, H.J.Res. 35 (2025) | ene-06 | -1 | +1 |
| California clean-car waiver repeal, H.J.Res. 88 (2025) | ene-04 | -1 | +1 |
| Protection of Women and Girls in Sports Act, H.R. 28 (2025) | soc-12 | -1 | +1 |
| Gender-transition treatment of minors as a federal crime, H.R. 3492 (2025) | soc-11 | -2 | +1 |
| Critical minerals, H.R. 4090 (2026) | agr-05 | +1 | not used |
| Farm bill, H.R. 7567 (2026) | agr-01 | +1 | not used |
| Ending the Canada tariff emergency, H.J.Res. 72 (2026) | eco-10 | -1 | +1 |
| Balanced budget amendment, H.J.Res. 139 (2026) | eco-07 | +1 | -1 |
| Stock-purchase ban with a voter photo ID requirement, H.R. 7008 (2026) | gov-02, gov-05 | +1 | not used |
| Union bargaining: federal workers' rights, H.R. 2550 (2025), and first-contract deadlines, H.R. 5408 (2026) | eco-09 | +2 if every vote cast is yes | -2 for no on both, -1 for a single no; a split is 0 |
| 11 war powers resolutions, 2025-26 (Western Hemisphere, Venezuela twice, Lebanon twice, Iran six times) | def-04; the six Iran votes also def-15, reversed | see below | |

A question answered by several rows takes the first one the member cast, in the
order listed. War powers votes count as a run: all one way gives ±2 with three or
more votes (±1 with fewer), at least 75% one way gives ±1, anything less is 0, and
the source names the votes and how the member cast them. "Not used" marks bills
where a no vote could mean many things (omnibus packages, or a bill that pairs two
issues). The 2025-26 votes give members first elected in 2024 about 20 positions
each. The rules live in `scripts/lib/house_votes.py`. Former members on the 2026 ballot
whose service overlaps these roll calls are named by the Clerk's member id in
`FORMER_MEMBERS` (`update_races.py`: Mary Peltola, Jerry Carl, Colin Allred, Elaine
Luria), checked by hand because a name search also finds relatives and namesakes. When
a sitting member shares a surname with a predecessor the Clerk lists by surname alone
(Adelita and Raúl Grijalva), the one in the latest roll call is used.

**Senators** get positions the same way from Senate roll calls (`scripts/lib/senate_votes.py`):
the Respect for Marriage Act, the Women's Health Protection Act and the Reproductive
Freedom for Women Act, the Inflation Reduction Act, the 2025 ACA credit extension, the
infrastructure and CHIPS acts, H.R. 1 (2025), the Ukraine and Israel aid votes and others
listed in `SENATE_VOTES`, with house_votes.py's strengths. senate.gov refuses scripts (and
shows a bot check even in a browser), so the votes come from Voteview (UCLA), which copies
the Senate's own records into one file of roll calls, members and votes per Congress; each
position cites the roll call's page on voteview.com, and every roll call used is checked
against the bill number written in the table, so a wrong roll number can't attach a vote
to the wrong bill. Finished Congresses are downloaded once; the current one is reread when
over a day old. All 100 senators sitting now have positions (Nov. 25 build); the 2028
presidential field uses the same votes, matched by Bioguide id. `SENATE_VOTES` has 31 roll
calls since Nov. 27 and `house_votes.py` 44: the votes added then cover the owner's seven
topics (universal health care, trans rights, oil and gas, renewable energy, stock trading
by members of Congress, money in politics, immigration).

### Positions from bills

Where no recorded vote answers one of those seven topics' questions, `scripts/lib/cosponsors.py`
uses the bills a member sponsored or cosponsored while in office (owner's request, Nov. 27:
the voting record first, "but if not available, mostly going on what they have endorsed or
pushed votes for while in office"): 36 bills in 12 families, among them Medicare for All,
the Equality Act, the TRUST in Congress and Ban Congressional Stock Trading acts, the
DISCLOSE Act and the American Dream and Promise Act. The records are the Library of
Congress's bill status files on govinfo.gov (BILLSTATUS, public domain): the sponsor, every
cosponsor and the date each signed on. A name on a bill counts for the question the bill
squarely answers, at house_votes.py's strengths (2 for a bill about that one issue, 1 where
it reaches only part of the way); not cosponsoring says nothing, and a cosponsor who
withdrew is left out. Each position cites the bill's congress.gov page and says it comes
from a bill, not a vote. Every file's own title is checked against the one written in the
table, so a wrong number can't attach a member to another bill; finished Congresses are
downloaded once, the current one reread when over a week old. House members get these in
`update_races.py`, senators in `update_officeholders.py`, the 2028 field in
`update_president_2028.py`.

### Left-right scores

The Congress page orders each party's seats by the first dimension of DW-NOMINATE
(Voteview, UCLA): its most moderate members nearest the middle, those furthest from the
center on the outer edge. For one day (Nov. 27, 2026) it also shaded them by score; at the
owner's request the seats went back to plain party colors the same day, with caucus buttons
that light up each caucus's members (see "Who holds each office"). Since Nov. 28 the score
itself is shown nowhere (the owner's request: "remove this altogether as it's more
complicated than necessary. The seat order can stay"): the tooltip and the member list have
no score, the note under the chart says only that the order comes from members' roll-call
votes, and the sources line credits "Voteview (UCLA): members' roll-call votes, for the
seat order". The score comes from every roll call a member has cast and runs from about −1
(most liberal) to +1 (most conservative), one score for a whole career, shared by the House
and the Senate.
`scripts/lib/nominate.py` reads Voteview's member files from the 107th Congress (2001) on
(cached with the roll calls; the current Congress's reread after a day):

- `nom` on each sitting member of `data/congress.json`, by Bioguide id; a senator's id comes
  from the Senate member file, matched on state and last name (first name to break a tie).
  A member who changed parties keeps the score of their current party (Kevin Kiley's as an
  independent, +0.153).
- `voteview.former`: the latest score of every living former member since 2001 who was on
  the 2026 ballot (38 on Nov. 27), so the 120th Congress view can place one elected again.
- The page (`js/views/congress.js`) takes a 2026 winner's score from the same seat,
  otherwise from exactly one member matching state, last name, party and the first three
  letters of a first name. Members with no score sit in the middle of their party,
  independents in gray between the parties. Nothing is estimated.

DW-NOMINATE measures how members vote, not what they say: those who vote against their own
party's bills for not going far enough (Ilhan Omar −0.296, Rashida Tlaib −0.290) score
nearer the center than their stated positions would put them, so they sit among their
party's moderates, and the page's note says so. If Voteview can't be read, the previous
build's scores are kept.

## Researched races (overlays)

Hand-researched details live in `data/research/*.json`, written by the scripts in
`scripts/research/`: one per state for the competitive races (`alaska_2026.py`,
`texas_2026.py`, ...), plus `safe_races_2026.py` (safe Senate races and the senators
running for governor), `governors_2026.py` (safe governor races),
`positions_2026.py` (more positions for candidates who had few, from their campaign
sites' issue pages, signed bills and news coverage), `house_2026.py` (both main
candidates in every House race rated Toss-up, Tilt or Lean by any forecaster:
guides.vote voters guides where they exist, campaign issue pages elsewhere, news
reports when a site lists no issues) and `fec_2026.py` (money by source, see above).
`candidates_2026.py` (third-party and independent Senate and governor candidates) and
`house_challengers_2026.py` (House challengers outside the competitive races: 584
candidates, Oct. 26-27) cover only some of each race's candidates, so they are
`partial`. Their sources: campaign sites (those that render only in a browser were
read in the browser pane), newsroom voter guides, KQED's candidate summaries (four
Northern California races), KATU's "Know Your Candidates" interview transcripts
(Oregon and southwest Washington) and VOTE411, the League of Women Voters' guide, whose
candidates answer the League's questions in their own words; VOTE411 renders in a
JavaScript widget, so it was read race by race in the browser. Where a guide prints a
candidate's own answers, they are quoted; where it summarizes in its own words (Iowa
Capital Dispatch, Maine Morning Star, Alabama Reflector, Tennessee Lookout, Virginia
Mercury, Oklahoma Voice, KQED), the summary is the source title and only the
candidate's own words are quoted. `ivoterguide_2026.py` adds candidates' own answers to
iVoterGuide's questionnaire (244 candidates). iVoterGuide is run by AFA Action, the
American Family Association's advocacy arm, so only the candidates' agree/disagree
answers and multiple-choice picks are used, never its ratings, and only for the
statements that ask what one of the site's questions asks; its docstring lists each
statement, the question it answers and the cap on its stance. It adds a question only
where the candidate has no other source for it, so it is regenerated after hand
research. `campaign_sites_2026.py` adds only campaign links (117, mostly
California's), from candidates' Wikipedia articles and BallotReady profiles, each
checked live; the other overlays set `officialSite` for sites found in guides.
`governors_elected_2026.py` (Nov. 28, 2026) is `partial` as well: 68 positions for the
seven governors elected in 2026 whose race research left them fewer than ten (Sanders,
Scott, Mazzei, Shapiro, Pritzker, Weiser, Foulkes; now 13 to 21 each), from their State of
the State, inaugural and budget addresses, Mazzei's plan, Rhode Island Current's and
Colorado Newsline's voter guides and news reports of bills they signed, each on a question
no other file answers, so nothing already shown changes.
Overlays are merged in file-name order, case-insensitively.
`update_races.py` merges each overlay onto the automatic race with the same id;
researched positions are added to the automatic vote positions, winning where both
answer a question. To add a race, copy one of these scripts, keep every source next
to the stance it supports, run it, then run `py scripts/update_races.py`.

`scripts/research/common.py` builds the sources so each one names its evidence:

| Helper | Use |
|---|---|
| `guide(name, url, read_on)` | A guides.vote voters guide, which ties each stance to a vote, bill or statement. |
| `article(outlet, url, date)` | A news report, debate story or newsroom candidate questionnaire, dated when published. |
| `page(title, url, read_on)` | A live page (campaign site, OnTheIssues), dated when read. |
| `vote_positions(member, votes)` | Recorded House votes, by the rules above. |
| `senate_vote_positions(member, url, votes, read_on)` | Key Senate votes as Ballotpedia lists them (senate.gov refuses scripted reads). Same rules as the House votes: `SENATE_RULES` maps the marriage, abortion-rights, Inflation Reduction Act, infrastructure, CHIPS, 2025 tax law, 2024 foreign aid, Laken Riley, voting-rights, 2024 border, retirement-ESG and PACT Act votes; ambiguous "no" votes are not used. |
| `combine(auto_rows, *rows)` | Hand-researched rows plus vote rows, the hand-researched ones winning. |

| Overlay field | What it does |
|---|---|
| `candidates[]` | Matched to the automatic candidates by id, then by name. Adds `bio`, `officialSite`, `donateUrl`, `positions`, `aliases`, `incumbent`; `finance` too, unless the automatic figures are newer (equal totals count as the same report, so the overlay's breakdown and true report date win). Researched ids replace automatic ones everywhere in the race. Two research files may cover one race: candidates merge by id and positions pool by question. |
| `financeOnly: true` | The overlay adds money only (`fec_2026.py`): the race is not marked researched, so matching stays off where positions are missing. |
| `partial: true` | The overlay researches only some of the race's candidates: positions and bios are added, but the race is not marked researched unless another file covering it is. |
| `officialSite: null` (candidate) | Drops the campaign link the refresh found, for a domain that is dead or parked. It survives merging with later research files, where any other `null` means "not researched here". |
| `name` (candidate) | Replaces the automatic name, for spellings Wikipedia gets wrong (Dave Wood, CO-8; Maria Rodriguez, KY-3; Timothy Teagan, MI-6). The id stays the same. |
| `candidatesOnly: true` | The researched list is the qualified list: automatic candidates not on it are dropped, with a note in the refresh log (used where Wikipedia's list was wrong). |
| `aliases[]` (candidate) | Old candidate ids, so visitors' saved likes follow the candidate. |
| `polls[]` | Merged with the automatic polls; the researched version of the same poll (pollster and end date) wins. Poll fields: `sponsor`, `url`, `note`, `approx` (shows "~" before the sample size). |
| `excludePolls[]` | Pollster names to leave out of the average (e.g. a poll whose only source is a social media post). |
| `notes[]` | Context lines under the headline (`text`, optional `source` and `url`). |
| `earlyVote` | `ballots`, `pctOfTurnout`, `asOf`, `label`, `byParty` (registration shares in percent), `mail` and `inPerson` (only when both are reported), `of2022` (ballots as a share of the 2022 total vote), `note`, `source`, `stateSource`. The refresh fills it from the UF Election Lab (`scripts/lib/early_vote.py`); an overlay's figure is used only when it is newer. |
| `turnout`, `format`, `runoff`, `open`, `districtName` | Override the automatic values. |
| `ratings[]`, `ratingsSource` | Used only when no automatic ratings exist. |

### Race ids

| Race | Id | Example |
|---|---|---|
| U.S. Senate | `ST-SEN` | `GA-SEN` |
| Governor | `ST-GOV` | `GA-GOV` |
| U.S. House | `ST-H-DD` (two digits; at-large `00`; D.C. `98`) | `TX-H-23` |
| State senate | `ST-SS-CODE` | `TX-SS-014` |
| State house | `ST-SH-CODE` | `MA-SH-001` |
| Nebraska Legislature | `NE-LEG-CODE` | `NE-LEG-002` |
| Statewide office below governor | `ST-AG`, `ST-SOS`, `ST-LG`, `ST-TREAS`, `ST-AUD` | `AZ-AG` |

Candidate ids are `RACEID:surname` (`TX-SEN:talarico`), or `RACEID:full-name` when
two candidates share a surname (`AK-SEN:dan-s-sullivan`).

### Position fields

- `stance`: 2 strongly supports, 1 supports, 0 neutral or mixed, -1 opposes, -2 strongly opposes.
- `source`: `title`, `url` (https), `date`; `accessed: true` when the date is when a live page was read; optional `quote` (the candidate's own words, 25 words at most).
- Question ids: `eco-01`..`13`, `hea-01`..`10`, `edu-01`..`10`, `imm-01`..`10`, `cri-01`..`10`, `soc-01`..`12`, `ene-01`..`10`, `def-01`..`17`, `gov-01`..`13`, `hou-01`..`11`, `agr-01`..`08`, `sta-01`..`12` (see `js/data/questions.js`). Federal races skip `sta`, state races skip `def`.

## Rules for positions

Each stance needs a source a reader can open: the candidate's own website, a
recorded vote, a bill they signed or wrote, a questionnaire they answered, a
debate, or a news report of their stance. Never infer a stance from party. If a
statement is ambiguous, leave the question out; it shows as "unclear" and is kept
out of the score. Below 5 documented positions a candidate gets no match score,
and races where not every candidate has been researched offer no side-by-side match.

## Money by source

Each candidate's money follows the lines of their FEC report (Form 3, all reports
for the 2026 election), mapped to the Money tab's categories:

| Site category | FEC lines |
|---|---|
| Small donors | Unitemized individual contributions (under $200) |
| Large individual donors | Itemized individual contributions |
| PACs | Other committee contributions (corporations can't give directly; this is where business, labor and issue PACs show up) |
| Party committees | Party committee contributions |
| Self-funding | Candidate contributions plus loans made by the candidate |
| Public financing | Always 0 for Congress |
| Transfers | Transfers from other authorized committees: joint fundraising committees and the candidate's earlier campaigns |
| Other | Other loans, offsets to operating expenditures (refunds) and other receipts |

Each line is rounded to the dollar on its own, so the parts can miss the total by a
few dollars; they are never padded to match. The validator warns when the parts and
total differ by more than $10 or 0.1%. "Other" can come out negative when a filing
reports negative other receipts; the chart leaves it out and the card says why the
rest adds up to more than the total. `fec_2026.py` holds the summaries read on
fec.gov on Oct. 25, 2026 (coverage mostly through Oct. 14): every Senate candidate with
money, Louisiana's 6th District and the 77 House races at least one forecaster rates
Toss-up, Tilt or Lean. `fec_house_2026.py` adds every other House candidate whose FEC
page shows 2026 receipts (read Oct. 26), each matched by state, district and last name
and checked against the page's own name and seat. A newer API report replaces them
automatically. Missing figures are not evidence that a candidate has filed nothing:
the Money tab says the figures haven't loaded and links to an FEC search, and only a
researched note may say "no report on file". A $0 total counts as a figure only with
the filing's coverage dates (`hasFigures` in `js/data/world.js`); Wikipedia lists some
candidates who have filed nothing at a bare $0.

Governors whose state filings Wikipedia doesn't tabulate get the latest news report
of those filings (`governor_money_2026.py`): each candidate's figures as the report
gives them, with their period and a link, shown as a note instead of a "Raised" total.

Florida's governor candidates come from the state itself (`florida_money_2026.py`):
the Division of Elections database itemizes every contribution, so each campaign
account is grouped by who gave. State matching funds (Florida matches Floridians'
gifts of $250 or less for candidates who accept spending limits) are public
financing; the candidate's own money and loans, self-funding; the state and county
parties, party committees; businesses, unions, PACs and clubs (by words in the name
or an occupation such as "POLITICAL ORGANIZATION"), the PAC line, since Florida lets
corporations give to state candidates directly; people whose gifts total $200 or less,
small donors, and the rest large donors. Refunds are netted against the giver.
"Spent" is the sum of the account's expenditures. Each major candidate's political
committee raises unlimited money separately; its total and largest givers are in
the note, never in the account's figures. The script reads the database at most
once a day (the refresh runs it each time; `--force` refetches).

House candidates with nothing to show get a researched note from an FEC search
(`fec_notes_2026.py`, Oct. 26): the FEC lists them but has no 2026 report yet, or no
FEC record for them in that district turned up (candidates who raise or spend under
$5,000 don't have to register). A note never replaces figures: `update_races.py`
uses a note-only overlay only while the candidate has no figures, so a report that
arrives later (from the API once a key is set) shows instead.

## State legislative races

`scripts/lib/legislature.py` reads each chamber's 2026 Wikipedia page during the
refresh (88 chambers in the 46 states with legislative elections) and writes
`data/legislature/ST.json`, one file per state, which the site loads with that
state's chamber map. Districts are matched to the Census map by number ("1st",
"District 1A", "A") or by name ("1st Barnstable", "Addison-1", "Belknap 1").

| What | Where it comes from |
|---|---|
| Seats on the ballot, holder and party | The page's district summary table. Where every seat in the chamber is up, a district the page doesn't cover is still listed, with its candidates "not listed yet". |
| 2024 presidential margin | The summary table's "2024 Pres." column, where the page has one |
| November candidates | In order: the district's general-election box (found by its caption), a "Candidates" column, the district's election infobox, Pennsylvania's combined candidate table, each party's "Nominee" or "Advanced to general" list, and finally the bold winners in the district's primary boxes. Lists of declared primary candidates are never used. |
| Party | The candidate's listed party; where a page marks it only with the color of a "▌" marker (Colorado, Oklahoma), the color. Unknown colors stay "Party not listed". |
| Forecasters' ratings | District rating tables (State Navigate, Capitol Inside, Marquette) where a page has them |

These races carry `format: "field"` and get no win probabilities: almost none are
polled and few are rated, so a forecast would invent precision. The map colors
districts by their 2024 presidential margin, or by the party holding the seat where
a chamber's page has no margins. A race built from nominee lists or primary winners
says that an independent or unopposed candidate may be missing. Candidates' money
isn't loaded for these races. Researched candidates (bios, campaign sites and
positions) go in `data/research/legislature/*.json`, written by
`scripts/research/legislature_2026.py` and merged by race id; a candidate the page
doesn't list is added with a warning, and the race counts as researched only when
every candidate has positions (which turns on its "Where they stand" tab and the
side-by-side match).

## Results

From Election Day (polls close Nov. 3, 2026, 8 p.m. local time: `ELECTION_DAY` in
`js/model/forecast.js`) every race can carry a `result`, built by
`scripts/lib/results.py` during the refresh:

| Field | What it holds |
|---|---|
| `status` | `won` (a national table check-marks the winner), `runoff` (two candidates check-marked for one seat, or listed under "Runoff:" in Louisiana's open primaries) or `counting` (votes posted, nobody marked) |
| `winners`, `advance` | Candidate ids of the check-marked winners and of the candidates going to a runoff |
| `rows` | The race page's general-election box as published, in its order: candidate id, name, party, votes, share, the running mate (`mate`) where a governor's box names one, and `final` (the last round's share) where a ranked-choice tabulation repeats "Votes \| %" per round. Write-in and "other" lines, and names not on the candidate list, have no id |
| `total`, `reporting` | Total votes, and the share of the vote reporting when the box's caption gives one |
| `precincts` | The share of precincts reporting, when that is all a caption gives (never used as a share of the vote) |
| `official`, `countAsOf` | Set when the count comes from the state itself (California, below), with the state's reporting time |
| `outcome`, `note`, `flip` | "Democratic gain", "Republican hold"; the table's status text; whether the winner's party differs from the holder's |
| `source`, `page` | The official returns the box cites; the Wikipedia page read, with its last edit |
| `sharesFromVotes` | Set when the box's percentages didn't match its counts (Iowa's governor box printed 55.5% and 45.5%), so the shares were worked out from the votes |
| `via`, `totalFromShares` | `via: "infobox"` when a statewide race page's results box is still blank and the count comes from its infobox instead (below); `totalFromShares` when the infobox lists only the leading candidates, so the total is worked out from their votes and shares and an "Others" line takes the share that remains |

**The infobox while the box is blank.** On the night of the count, editors often fill a
statewide race page's infobox first ("Reporting 96% as of 6:32 PM EST", citing the AP
and the New York Times, then each leading nominee's "Popular vote" and "Percentage")
and leave the results box blank. `page_box` in results.py reads the infobox only then,
only for Senate, governor and office pages (a state's House page has one infobox for all
its districts), and only when it is dated November 3, 2026 (never a primary's or a
December runoff's): every nominee it names needs votes and a share, and the shares may
not add up to more than 100.5. When they add up to less than 99.95, the total is the
nominees' votes over their shares, rounded to what the printed shares allow (to the
hundred with two decimals, the thousand with one), and "Others" takes the rest; it reads
"About 948,600" on the page. The "Reporting" line becomes `reporting` (or `precincts`
if it says so), and its first cited source becomes `source`. As of Nov. 4, 2026 this
gave counts to 86 statewide races, the four uncalled ones among them (Mississippi's
Senate race: Colom 49.01%, Hyde-Smith 48.89%, 96% reporting).

A race with no mark and no count after Election Day shows "No result yet". The
final forecast stays on every race page ("The final forecast", with the waffle and
stat tiles) and is compared with the count once there is one.

On the site, `resultsIn()` (js/data/world.js) switches maps and lists to results
once any real race has one: the home map and each state's House map open on
**Results** with a **Final forecast** switch (remembered for the visit, `setMapView`);
winners take their party's color, flips the same color with stripes (an SVG pattern,
one id per map), the leader of an uncalled count a lighter tint, runoffs gray
hatching, and races without a result plain gray. The seat tallies count called races
plus the seats not up this year (`holdover` in `control.json`, the same rule as
`seat_tally` in update_races.py); independents are counted apart, since a result
doesn't say whom a newly elected independent caucuses with. Close elections becomes
"Results within 5 points", and My elections, starred races and liked candidates show
each race's result.

### Certification

The results stay "unofficial" in the strip at the top of every U.S. page until all 50
states and D.C. have certified (the owner's choice, Nov. 25, 2026: "Switch when all
certify"). No state publishes its certification in a form a script can read, so the list
is kept by hand in `scripts/research/certified_2026.py`, which writes `data/certified.json`
every run (no network):

```json
{"checked": "2026-11-25", "jurisdictions": 51,
 "states": {"MN": {"date": "2026-11-19",
                   "source": {"title": "Minnesota Secretary of State: State Canvassing Board Certifies ...", "url": "https://sos.mn.gov/..."},
                   "pending": {"MN-H-01": "recount"},
                   "other": [["Minnesota Senate, District 4 (recount)", "Sénat du Minnesota, district 4 (recompte)"]]}}}
```

- A state goes in only once its own election office announced the certification (the
  secretary of state's or the board's release, minutes or canvass), or a news report of
  the vote did, read before it goes in; `date` is the day the board or official
  certified. A deadline that passed is never evidence (congresscountdown.com's tracker of
  deadlines, from Ballotpedia's calendar, and news round-ups are finders only).
- `pending` names races on this site that the state left out (a recount, Louisiana's
  Dec. 12 runoffs), `other` the contests that aren't races here (legislative seats,
  district attorneys), in English and French. They come out only once the state certifies
  them; add a `later` line with that day and source.
- The site (`certifiedIn`, `certifiedRace`, `certPending`, `allCertified` in world.js):
  race pages say "<State> certified its results on <date>" with the source, and that the
  counts shown (Wikipedia's compilation) may lag the certified canvass, never that they
  are the certified ones; a pending race says what it waits for; state pages, the
  legislative chamber maps and "Official results in <state>" say the same. The strip
  turns to "2026 results · official" only when every state is listed with nothing pending
  and every Senate, House and governor race is decided. The About page lists the states
  confirmed so far and the rest.

As of Nov. 25, 2026: South Carolina (Nov. 11), North Dakota (Nov. 18), Minnesota (Nov. 19,
except the 1st District's recount and Senate District 4) and North Carolina (Nov. 24,
except two recounts). The Center Square counted 22 states by Nov. 24 without naming them.

### Counts from the states

`scripts/lib/official_results.py` reads a state's own count where a script can: so far
California, whose Secretary of State publishes JSON (`api.sos.ca.gov/returns/<contest>`)
for the governor, the five statewide offices and all 52 House districts (58 contests).
The governor's contest is read first; the rest only when its reporting time has moved
since the last read (cached in `data/cache/official/ca.json`), 0.3 seconds apart, under
the User-Agent "InformedVoterResearch/1.0". A state's count replaces the race page's box
only when its top two names match the race's candidates; it recomputes the shares, drops
`reporting`, `precincts` and `sharesFromVotes`, and links the state's own results page
(`electionresults.sos.ca.gov`, which a script can't read) as the source. Calls still come
only from Wikipedia's check marks. "Precincts reporting" is never read as a share of the
vote: California counts mail ballots for weeks after every precinct has reported.

### Projections from the count

A race counted but not called (`status: counting`) gets a projection, `live()` in
`js/model/forecast.js`, mirrored by `live()` in `scripts/lib/model.py`:

- **How much is counted** (`frac`): the share reporting where the results give one
  (`basis: "reported"`); otherwise the votes counted over the expected turnout
  (`race.turnout`: the state's 2024 presidential vote × 0.75, shared among its districts
  for House seats), tried at five turnouts, 20% (one standard deviation) either side at
  the 10th, 30th, 50th, 70th and 90th percentiles, and never above 98% counted
  (`basis: "estimated"`).
- **The votes still out** lean like the count in proportion to the share counted, and like
  the final forecast otherwise. Their uncertainty runs from the forecast's own (`sigma`)
  when little is counted to 12 points (`REST_SD`) near the end, when the last ballots
  (provisional, late mail) can lean differently, plus 0.3 points for the count itself
  (`COUNT_SD`).
- The chance (`pLead`) is the average over the five turnouts. The projected leader is
  whoever has at least an even chance, so the projected margin's sign can differ from it
  in a near-tie (the page then says "About even"). Shares, the margin and its 80% range
  come from the same blend.
- Ranked-choice races are projected on their final round, as they are forecast; open
  primaries and races without odds get none.

Every counted race carries `modelCheck.live` (`lead`, `pLead`, `margin`, `frac`) from the
Python copy, which the browser checks like the forecast (pLead within 0.002, the margin
within 0.02); the About page reports any mismatch. The final forecast itself is frozen at
poll closing (`forecast_as_of`, `forecastAsOf`: the earlier of now and `ELECTION_DAY`), so
late polls or rating changes never move it.

**Chamber projections** (`control.json`, `projection` in each chamber, after Election
Day): called seats count as they are, and each race still out is drawn on its own,
20,000 times: a counted race by its projected chance, a runoff between the parties by the
seat's lean, any other by its final forecast (`projection_entries` and `project_control`
in model.py). Fields: `pD`, `pR`, `pNone` (each side's chance of a majority, or neither),
`meanD`, `meanR`, `medianD`, `medianR`, `range80D`, `range80R`, `sims`, and `asOf`,
`open` (races still out), `counting` (with a projection) and `runoff`. Races are drawn
independently, so the 80% range is probably a little narrow.

### Results every 10 minutes

`scripts/update_results.py` (README, "Results every 10 minutes") rebuilds only the
results, projections and seat tallies between full refreshes, and stamps when:
`resultsUpdated` in `status.json`, `control.json` and both files' `meta`;
`nextResultsMinutes` in `status.json` (10 while any race is open, null after);
`resultsWarnings` (its last run's warnings, at most 50). Its own status checks start with
"results" and replace the previous run's. The pages re-read `status.json` every 10
minutes while anything is being counted (`refreshData` in js/data/world.js) and redraw
the views marked `live`.

## Statewide offices below governor

`scripts/lib/offices.py` reads Wikipedia's national 2026 pages for attorney general,
secretary of state, lieutenant governor, state treasurer and state auditor (the
comptroller or controller where the state calls it that): each "Race summary" row
gives the state, the officeholder and party, a status and the candidates, check-marked
once called, and links the race's own page, where the refresh reads the results box,
polls, money and campaign sites like any race page. The "Predictions" table carries
Sabato's Crystal Ball, the one outlet that rates these races; its rating is shown as
is (`consensus`), with no margin or odds drawn from it. Lieutenant governors elected
on a ticket with the governor are not separate races (the governor's results box
names the running mate).

The races go to `data/offices.json` with `format: "office"`, `level: "state"` and ids
`ST-AG`, `ST-SOS`, `ST-LG`, `ST-TREAS` and `ST-AUD`. Like state legislative races
they get no win probabilities (almost none are polled), only the state's 2024
presidential margin for context, any rating, and the results. They appear in the
state pages' "Statewide offices" list, in My elections after the governor, and on
their own race pages, where the match with My views uses the state-level questions
(as for governors: defense and foreign policy are left out).

Research overlays merge into them exactly as for federal races.
`scripts/research/offices_2026.py` (→ `data/research/offices.json`) holds positions
from the States Newsroom voter guides' statewide contest pages, read Nov. 4, 2026: the
candidates' own survey answers first published by Ballotpedia, the newsroom's
interviews (quoted) and its platform summaries (cited, not quoted). Eleven states'
guides answer issues (Alabama, Arizona, Colorado, Georgia, Idaho, Indiana, Iowa,
Maryland, Nebraska, New Mexico, Rhode Island); the Arkansas, Florida, Kansas, Michigan,
Minnesota, North Dakota, Ohio, Oklahoma, South Carolina, South Dakota and Wisconsin
pages carry only bios, so their races have no positions yet. A race whose main
candidates all have positions there is marked researched, which turns on side-by-side
matching; otherwise the entry is `partial`. Below five compared questions no
percentage is shown, as everywhere.

## The national House map

`data/maps/cd-us.json`, for the House view of the home page's map, is built by
`scripts/build_house_map.py` from the state district maps (`data/maps/cd/ST.json`, Census
TIGER 2026): each state's districts are simplified again as one coverage (0.012 degrees,
three decimals, islands under 0.2% of their district dropped), so neighbours keep a
shared border, with clockwise rings. Ids are the race ids without the "-H-" (`CA-13` for
`CA-H-13`, `AK-00`, `DC-98`), with `st`, `n` and `lp` as in the state maps; 436 districts,
about 0.9 MB, loaded only when the House view first opens. The state lines are drawn over
them (`borders` in `drawMap`). Rebuild it after `build_maps.py`.

## Who holds each office (from January 2027)

After the election the home map, the state pages and the Congress page show people, not
races (the owner's request, Nov. 25, 2026). `js/data/holders.js` decides who holds each
seat: the called 2026 winner where the race is decided (`fromRace`), otherwise the person
in office now; a seat in a runoff or still counted says so, never guessing.

| Who | Source | File |
|---|---|---|
| Senators whose seats weren't up | The House Clerk's list and Wikipedia (`update_congress.py`) | `data/congress.json` |
| Governors, lieutenant governors, attorneys general, secretaries of state, treasurers, auditors (elected ones only) | Wikipedia's tables of current officeholders (`scripts/update_officeholders.py`, daily) | `data/officeholders.json` → `offices.GOV.ST` and so on: name, party, wiki, since, term end, term-limited |
| Caucus membership (checked against the caucuses' own lists since Nov. 28, 2026) | The rosters the caucuses publish (`scripts/lib/caucus_rosters.py`): the Progressive Caucus (progressives.house.gov, its senator included), the New Democrats (newdemocratcoalition.house.gov), the Blue Dogs (bluedogs-gluesenkampperez.house.gov, named for the chair), the Main Street Caucus (mainstreetcaucus.house.gov) and the Republican Governance Group's PAC (republicangovernance.com, "Congressional Members"). They decide who belongs now; Wikipedia's page for each adds the article links and the members-elect, which no roster lists before January. The Freedom Caucus and the Republican Study Committee publish no roster (Wikipedia names 150 of the Study Committee's 189), so their lists are Wikipedia's, as is the DSA's (rows marked "member" only). Every current entry gets the sitting member's id (the Clerk's, or a senator's Bioguide id): the same last name and party (an independent fits either), then the seat, else the state, else the first name, never a seat alone | `officeholders.json` → `caucuses.defs` in `caucuses.order`: `source` (the roster, or Wikipedia), `listSource` (Wikipedia, beside a roster), `fromRoster`, and `house`/`senate` entries `{n, seat or st, wiki, id, elect}`; a roster that can't be read keeps its previous read, a Wikipedia page the previous build's list; `py scripts/update_officeholders.py --caucuses` redoes only this on the last build |
| Senators' recorded positions | Voteview's Senate roll calls (`senate_votes.py`, above) | `officeholders.json` → `senators` |
| Governors' positions (since Nov. 27, 2026) | Hand research for the 14 governors whose seats weren't up in 2026 (`scripts/research/governors_sitting.py` → `data/research/governors-sitting.json`: their own speeches, releases, executive orders and the bills they signed or vetoed, quotes checked word for word), the 2028 research for those in that field, and, for the four who served in Congress since 2021, their House or Senate votes and bills (`house_votes.py`, `senate_votes.py`, `cosponsors.py`); the research wins where both answer. The governors elected in 2026 use their race research instead (seven of them topped up on Nov. 28 by `governors_elected_2026.py`, see "Researched races") | `officeholders.json` → `offices.GOV.ST`: `positions`, `positionsFrom` (`research`, `votes` or `research+votes`), `votesCast`, `bioguide`; `py scripts/update_officeholders.py --governors` redoes only this on the last build |
| Bios, photos, websites | The first two sentences of each person's article, their Wikidata photo and official site (`people.py`), as on the upcoming elections | `officeholders.json` → `people` |
| State legislators whose seats weren't up (and chambers that didn't vote) | Open States' current-members files (data.openstates.org, CC0; `scripts/update_legislators.py`, daily), placed on the district maps by the chamber pages' own district-name matching; a member it can't place goes to `unmatched`, never guessed onto a district | `data/legislators/ST.json` |
| 2026 legislative winners | The chamber pages (`legislature.py`): the summary table's "Elected" cell, else the check-marked names in a "Candidates" column or the general-election box | `data/legislature/ST.json` |

Each person is drawn by `js/components/person.js`: photo, party, office and term,
caucus, the bio with its source, links, documented positions with "Compare with my views"
(`js/components/compare.js`, the "Match with My views" layout: agreements left,
differences right, unknown positions along the bottom; below five compared questions no
percentage) and, for 2026 federal and governor winners, their campaign money by filing
line beside the main opponent's total. On the Congress page every seat wears its party's
color (Democrats blue, Republicans red, independents gray), each party's seats ordered by
left-right score (above, "Left-right scores"; the score isn't shown). A member's caucuses,
from the owner's list (DSA, Progressive, Blue Dog, New Democrat; Freedom, Main Street,
Governance Group, Study Committee), show in the tooltip and the member list, and the buttons
above the chart, one per caucus with members in that chamber, light up one caucus's members
wherever they sit and narrow the member list to them (owner's request, Nov. 27, 2026).
`caucusesOf` (holders.js) matches sitting members by id, and the members re-elected in 2026
by the sitting id their winner's card carries (`sittingId`: same state, party and last name,
the district breaking a tie), since a roster's "Joe Morelle" is the ballot's "Joseph
Morelle"; a member-elect matches by article link, or by last name in the same seat, and two
people with one last name in a state (Sylvia and Johnny Garcia) need the same first three
letters of a first name. The note under the chart links each caucus's list and says which
caucuses publish none. The home map's Senate view
colors a state by its two senators: both Democrats blue, both Republicans red, one of each
`--split` purple (checked with the palette validator against D, R and the independents'
gray in both themes), a party and an independent striped. A source that can't be read
keeps its part of the previous file.

## What the winners raised

Since Nov. 27, 2026 (owner's request) a winner's money is on their own card
(`moneyBlock` in `js/components/person.js`), which opens from a click on their seat or
name on the state pages' maps, with the same filing lines and the main opponent's total.
`#/money` (`js/views/money.js`) is no longer in the menu, but old links still open it. It lists
every called Senate and House winner with their campaign's money by FEC filing line (the
same `finance` as the race pages: small donors, large donors, PACs, party, self-funding,
public financing, transfers, other), with the totals, the median, and the small-donor and
PAC shares of whatever the filters show (chamber, party, sort by total or by a source's
share). Each bar splits one winner's total by source at full width, with the amount
printed beside it: on one scale, a $146 million Senate campaign left most House winners'
bars a few pixels long. The runner-up's total sits underneath. A winner without figures
is listed as not loaded yet; races not called are named, not counted. Figures are the
pre-general reports through Oct. 14, 2026 until the post-general reports (due Dec. 3)
reach the refresh.

## Upcoming elections (2027-2029)

`data/upcoming.json`, for `#/upcoming`, is rebuilt once a day by
`scripts/update_upcoming.py` from English Wikipedia's national pages for each office and
year (the governor, lieutenant governor, attorney general, secretary of state, treasurer
and auditor pages for 2027-2029 where they exist, the 2028 Senate and presidential pages,
and each odd year's special Senate elections from the "U.S. Senate" line of "<year>
United States elections"). Each entry of `races`:

| Field | What it holds |
|---|---|
| `id` | `2027-KY-GOV`, `2028-AL-SEN`, `2028-TN-SEN-SP` (special), `2028-US-PRES`, `2028-US-HOUSE` |
| `year`, `date` | Election day: the page's own date, "October 9 (Louisiana)" for Louisiana's open primary (`dateNote` says so), else the first Tuesday after the first Monday in November |
| `office`, `officeName`, `state`, `special` | As for the 2026 races; `officeName` from the race page's title ("Auditor of Public Accounts") |
| `holder` | `name`, `party`, `wiki`; `name: null` with `appointment: true` for a seat to be filled by appointment, and with neither where the table says "TBD in 2026" (Vermont's two-year offices: the page then names the 2026 winner from the site's own results) |
| `firstElected`, `lastRace` | The table's "First elected" (or the Senate's "Electoral history") and "Last race" ("52.5% D") |
| `statusText`, `plans` | The table's status as written ("Term-limited", "Incumbent's intent unknown") and `running`, `leaving` or `unknown` |
| `candidates` | Declared candidates only: the "Candidates" column ("TBD" and any part headed "Potential:" or "Declined:" left out), the officeholder added when the status says "Incumbent running", then the "Declared" lists of the race's own page, which the tables lag behind (Kentucky's 2027 governor table lacked four of them): a person already listed gains the page's `experience`, article and campaign site, anyone else is added with the party of the primary they are listed under ("I" under "Independents"), and an officeholder listed as declared is running again. For president, the "Declared" tables of each party's primaries, with `announced`, `experience` and `home`, and `primaries` counting them per party |
| `page`, `source` | The race's own Wikipedia page (linked from the table, or from the navigation box where the table points at its own section), or the national page's section; and the table read, with its last edit (`asOf`). A race page that redirects to a page about many races (most of 2028's, and Kentucky's 2027 offices, which go to "2027 Kentucky elections") isn't read for candidates |

No forecasts: none of these races are rated, and the only polls test people who aren't
running. The 2028 House entry has the date only (Wikipedia has no 2028 House page yet).
The 2026 runoffs at the top of the page come from `races.json` (`result.status:
"runoff"`, `runoff` for the date).

Offices the "<year> United States elections" navigation box lists without a national page
(2028's ten attorneys general) join `races` with their holder from the office's own
article (its infobox's "Incumbent", or "Agency executive" and the like: Montana's
attorney general heads its Department of Justice), `holderSource` naming it, and a
`source` noting the navigation box. Below the national pages, four more keys (pages built
before them read only `races`):

| Key | What it holds | Where it comes from |
|---|---|---|
| `more` | Other statewide offices, `level: "state"`: agriculture and insurance commissioners, superintendents, labor and public lands commissioners, state supreme court seats (`2027-MS-AGRICULTURE`, `2027-WI-SUPREME-COURT`) | Each office's section of "<year> <State> elections" (the states on the navigation box's "States and territories" line): the holder from the section's "Incumbent …" sentence, else the office's article; declared candidates from the section or its main article. Offices elected by district (public service commissions, appeals courts) are left out |
| `local` | Mayors (`office: "mayor"`, `place`, `terms`; `2027-IL-MAYOR-chicago`) and county offices (`office: "county"`, `county`; `2028-CA-los-angeles-county-district-attorney`), `level: "local"` | Mayors from the "Mayoral elections" lists of "<year> United States elections" (the city, the mayor, their terms and plans), with the date, declared candidates and campaign sites from each race's own page where one exists (only that year's section when it redirects to a city's general article). County offices from the county pages on the navigation box's "Local" line (so far "2028 Los Angeles County elections"); boards, councils and courts, elected by district, are left out. `date: null` where no page gives one |
| `legislatures` | One entry per chamber (`2027-LA-HD`, `2027-VA-SD`): `chamber`, `layer` (`sldu`, `sldl`, as in the Census answer), `seats`, and `districts` {"12": [members]}, each member with `name`, `party`, `wiki`, `firstElected`, `dr` (the district's 2024 presidential margin, where the election page gives it), `statusText` and `plans`; an empty seat is `{"name": null, "vacant": true}` | The chambers on the navigation box's "State legislatures" line: the election page's "results by district" table (New Jersey, Virginia's Senate), else the chamber's own article's members table; plans from the election page's retirement lists and term-limit columns |
| `people` | {Wikipedia link: `bio`, `photo`, `site`, `party`} for everyone above whose name links to an article | `scripts/lib/people.py`: the first two sentences of the article (TextExtracts, CC BY-SA, without pronunciation respellings), the Wikidata photo (`wikiphotos.py`, U.S. rules), the official website (Wikidata P856, without an end date, the one Wikidata ranks preferred first) and the current party (P102, kept only when all agree), which fills in a party the page's list leaves out, except for judges (`JUDICIAL`): most states print no party for them on the ballot, and the party of an earlier career isn't the one running. Kept only when the article's title has the person's last name and the item is a person; each website, and each candidate's campaign `site`, must answer, show the last name and not be a parked domain (checked weekly, cached in `data/cache/sites.json`; sites made with a website builder such as godaddysites.com count) |

Dates come from each page's own sentence ("will be held on November 2, 2027"), passing
over sentences about primaries, runoffs and deadlines. Louisiana's chambers take the date
of its statewide offices' first round, with the same note: they share that open primary,
and their own pages give the runoff's day.

`moreSources` lists the extra pages read, with their revisions. An officeholder whose
own page gives no plans but who has declared for another office the same year
(Mississippi's agriculture commissioner for governor in 2027) gets "Running for
<office>" as `statusText` (and `plans: "leaving"` when it is on the same state's ballot),
matched by article, or by name within the state. Not covered yet: district attorneys
and other county offices beyond the county pages Wikipedia has, city councils, school
boards, courts below the supreme court, offices elected by district (county
supervisors, public service commissions), primaries, and the 2028 state legislatures
(Wikipedia has no 2028 chamber pages yet).

## The 2028 presidential field

`#/2028` (`js/views/president2028.js`; "View the potential candidates for 2028 Presidency"
at the top of every U.S. page and in the U.S. menu) lists who might run for President,
party by party, from `data/president-2028.json`, built once a day by
`scripts/update_president_2028.py`. Since Nov. 27 (owner's request) it opens on three
doors, Democrats in blue, Republicans in red, independents and other parties in gray, each
with its count of people and of those with positions, leading to `#/2028/D`, `#/2028/R` and
`#/2028/other`:

- **Who:** everyone who has declared, formed an exploratory committee or said publicly
  they're weighing a run, each with that status (the owner's choice, Nov. 25, 2026).
  People only speculated about by the media, and people who declined, are left out.
- **From:** Wikipedia's "2028 Democratic Party presidential primaries" and "2028
  Republican Party presidential primaries" ("Declared", exploratory-committee tables and
  the "Expressed interest" galleries, with each person's subsection: what they said about
  2028, word for word, with the news reports it cites) and "2028 United States
  presidential election" for third parties, independents and the incumbent.
- **Each person:** a summary from their article's lead, their photo and website as on the
  upcoming elections (the campaign's site from the table, else their official one,
  checked to answer and show their name), birth date and Bioguide id from Wikidata.
- **Positions:** never inferred. Recorded votes since 2021 for anyone who served in
  Congress then (House roll calls; Senate roll calls from Voteview), matched by Bioguide
  id so a relative or namesake can't lend their votes, the Senate's record winning on a
  question both answer, then the bills they sponsored or cosponsored ("Positions from
  bills"); hand research in `scripts/research/president_2028.py` →
  `data/research/president-2028.json` (`{"people": {wiki link: {"positions": {...}}}}`, the
  overlays' format) wins over both: the person's own platforms, speeches, op-eds,
  interviews and their office's releases, or official acts (bills signed or vetoed, budgets
  proposed), never an advocacy group's rating. Quotes are verbatim, at most 25 words, and
  were checked against the page's text in the browser pane (`--quotes` lists them by page).
  No polls or odds this early.

If the pages can't be read, or list fewer than five people, the previous file is kept.
As of Nov. 27, 2026: 30 people (5 declared, 2 exploratory committees, 23 who expressed
interest), 12 Democrats, 12 Republicans and 6 others; 27 have positions (517 in all), and
the research covers 17 of them with 219.

## Rules for donation links

A link appears only if `donateUrl` uses https and points either to the
`officialSite` domain or to `secure.actblue.com`, `secure.winred.com` or
`secure.anedot.com`, the processors campaigns use. Copy the link from the
campaign's own site; look-alike and scam-PAC pages are the main risk.

## Sites that refuse scripted reads

senate.gov, GovTrack, the Louisiana Illuminator and fec.gov's bulk downloads refuse
automated requests. The States Newsroom sites (Alaska Beacon, Florida Phoenix, Idaho
Capital Sun and the rest) refuse Python's default user agent but answer requests that
name themselves; keep those requests slow and identified. Don't work around a refusal: read news pages in the browser,
or use a source that cites them (guides.vote and Ballotpedia link each Senate roll
call). Ballotpedia itself starts returning empty pages after about 50 quick loads,
so read its pages one at a time. fec.gov refuses to be framed; read candidate
pages one at a time in a tab of their own (navigating away wipes any script running
in the page).

Summaries from automated page readers can misquote: one returned a Hochul quote that
appears nowhere in the release it cited. Check every quote against the page text
(in the browser pane) before it goes into a research script.

## The France section

Everything for France lives apart from the U.S. data: pages under `#/fr`, code in
`js/fr/`, data in `data/fr/`, builders in `scripts/fr/`, and a visitor's answers and
address under their own browser key (`iv:fr:v1`). `scripts/refresh_all.py` runs the
builders after the U.S. steps; each keeps its previous file if it can't build a new
one, and a France failure never triggers the U.S. restore.

| What | Source | Builder, schedule |
|---|---|---|
| 2027 presidential dates and declared candidates | French Wikipedia, "Élection présidentielle française de 2027" (infobox and the "Candidats déclarés" tables), cross-checked against franceinfo's tracker of declared candidates and the hand check in `candidats_2027.py` | `update_presidentielle.py`, daily |
| First- and second-round polls | French Wikipedia, "Liste de sondages sur l'élection présidentielle française de 2027", each row linked to its notice at the Commission des sondages (or matched to one in the Commission's list of notices) | same |
| Election news (`#/fr/actualites`) | The RSS feeds of franceinfo (its presidential-election feed whole, its elections and politics feeds filtered), France 24, RFI, LCP and Public Sénat | `update_news.py` → `data/fr/actualites.json`, every hour (its own scheduled task) and every refresh; see "News" below |
| Candidates' and leaders' photos | Wikidata (P18) and Commons, with author and license | `frwiki.photos` (`scripts/lib/wikiphotos.py`), cached a day |
| Parties: leader, position, ideology, seats, site | Each party's French Wikipedia infobox, "current" part only | `partis.py`, daily |
| Who sits in Parliament: deputies and senators with their group, party, constituency and seat; the chambers' presidents; the government | The Assemblée nationale's open data (AMO10) and the Sénat's (`senateurs.json`, `ODSEN_GENERAL.csv`), Licence Ouverte; French Wikipedia's tables of each chamber's groups (presidents, declared positions); Wikidata (President P35, Prime Minister P6, chamber presidents P488) | `parlement.py`, daily |
| Election calendar | One French Wikipedia page per election, hand-checked | `calendrier.py`, every run |
| Regions and departments | IGN ADMIN EXPRESS COG CARTO via the Géoplateforme WFS (Licence Ouverte 2.0) | `build_maps_fr.py`, by hand |
| Largest cities | geo.api.gouv.fr (INSEE populations), five per region, two overseas | same |
| Address to commune | Géoplateforme geocoder (IGN), in the browser, after consent | `js/fr/geocode.js` |
| Candidates' positions on the 144 questions | Programs, campaign sites, party documents, speeches, interviews and press reports, read by hand | `positions_2027.py` (no network), every run |
| "Les grands enjeux": economy, inflation, immigration, crime, wealth gap, education, salaries | Eurostat (JSON-stat API, monthly asylum applications included), the OECD (SDMX API), the World Bank (API, with the UN's migrant estimates and UNODC's homicide rates), the U.S. BLS (public API), INSEE's macroeconomic database (BDM, SDMX: monthly consumer prices), the Interior Ministry's crime statistics (SSMSI, on data.gouv.fr: yearly by region, monthly for France); INSEE's, the ONS's and PISA's published figures typed in `enjeux_sources.py` | `enjeux.py` → `data/fr/enjeux.json`, daily; see "Les grands enjeux" below |

**Who is running.** Only declared candidates are listed, averaged and compared; people
polls test without a candidacy (Hollande, Bardella) keep their values in the poll
tables' line-ups and nowhere else. Wikipedia's "Candidats déclarés" table is the daily aggregator, cross-checked every day
against franceinfo's tracker of declared candidates; `scripts/fr/candidats_2027.py`
records the check made person by person (on Nov. 2, 2026, and again on Nov. 28): each candidate with the
article that reports their own announcement, and the people polls test or trackers list
who aren't running, with the reason and its source. Someone checked as declared stays
declared unless franceinfo marks them withdrawn or neither tracker lists them any more;
someone checked as not running stays out unless both trackers list them; anyone else
needs both. Every disagreement goes to the data's `checks`, shown on the About page, to
be settled in `candidats_2027.py` with a source. On Nov. 2 the trackers differed on
eight people: franceinfo left out Zemmour and Bertrand (both announced) and listed
Lassalle (whose statement was conditional on a fundraiser); Wikipedia still listed
Cazeneuve (who said on Oct. 21 that he would help Glucksmann win) and left out Branco, Legendre, Billetdoux,
Collovati and Rohou. That gave 35 declared candidates of the 47 people listed or tested.
The Nov. 28 check found Teddy Riner (Nov. 9, franceinfo) and Dominique de Villepin
(Nov. 20, LCP) declared and François Ruffin withdrawn (Nov. 21, Ouest-France; franceinfo
marks him "Retiré"). franceinfo's tracker (updated Nov. 25) now lists Zemmour and adds
Joël Chevé (La France adulte) and Serge Tinland, whom Wikipedia doesn't list, so they were
checked in by hand like Branco and the others; Wikipedia's table dropped Egger and
Mikolajczak with no withdrawal reported, and franceinfo still lists both, so they stay.
That gives 38 declared candidates of the 50 people listed or tested. Positions of people
who aren't running (Ruffin, Cazeneuve, Bardella) stay on their own pages for reference
and count nowhere else.

**Polls.** A row counts only with its notice at the Commission des sondages. Wikipedia
links most rows to it; a row linked to the pollster's own page instead gets the one
vote-intention notice in the Commission's list from that pollster, filed within ten
days after the fieldwork ended and not already another poll's, and stays out without
one. A vote-intention notice newer than every listed poll goes to `checks` as a poll
Wikipedia hasn't added yet. A poll often tests several line-ups of candidates (one
table row each); the average takes each poll once, using the candidate's median across
that poll's line-ups made only of declared candidates (a line-up with someone who isn't
running counts only for a candidate the poll tested nowhere else), over the 30 days
before the latest poll, and shows the lowest-to-highest range beside it. "<1" counts as
0.5, and a value cell that names someone else ("6,5 / Hollande (PS)") goes to that
person. Second-round match-ups need two declared candidates and are averaged the same
way; one not polled in 60 days is shown as stale. There are no win probabilities. Polls
refresh every day (44 first-round polls and 7 match-ups on Nov. 2; 55 and 7 on Nov. 28,
11 of the 55 in the window from Oct. 29 to Nov. 26).

**Ranking** (owner's request, Nov. 28: "re-rank candidates by percentage of vote ... for
the first round and second round"). The first-round average lists the declared candidates
from the highest share down, each with their place ("3e position sur 17": `rankOf` and
`place` in `js/fr/data.js`; equal averages, to the tenth, share a place), on the
presidential page, the home page and each candidate's page; the presidential page names
the declared candidates no poll in the window tested under the chart, in alphabetical
order (21 on Nov. 28). The second-round match-ups run from the closest down (the trailing
candidate's average share, highest first, then the most polled: `rankDuels`), and each
card puts whoever leads on top (`duelSides`).

**News** (`#/fr/actualites`, "L'actualité de l'élection" in the France menu; owner's
request, Nov. 28: "major news regarding the election ... from nonbiased sources to be
updated every hour"). `scripts/fr/update_news.py` reads the RSS feeds of the public
broadcasters, franceinfo (France Télévisions and Radio France), France 24 and RFI (France
Médias Monde), which the law of Sept. 30, 1986 on freedom of communication binds to
honest, independent and pluralistic news, and of the parliamentary channels, LCP and
Public Sénat. No commercial outlet is read, so no owner's choice of stories comes in, and
the page says that no outlet is neutral in everything. Every story of franceinfo's
presidential-election feed counts; from the other feeds, a story counts when it is about
the presidential election ("présidentielle", polls, sponsorships, either round; another
country's presidential election doesn't count) or names a declared candidate beside a
campaign word. Each keeps its headline, the outlet's own summary cut to 220 characters,
its link and date, the declared candidates it names and its topics, found from keywords
(polls, investigations and courts, sponsorships, candidacies, endorsements and alliances,
debates and interviews, programs; the first match is its topic, "campagne" when none
matches). Stories stay 14 days, at most 200, with the previous file's merged in; a run
where no feed answers keeps the old file. The page filters by topic, candidate and outlet
and shows headlines and summaries as published, in French (`lang="fr"`). The feeds send
no CORS headers, so browsers read the snapshot, again after ten minutes on the site. The
scheduled task "\InformedVoter\Informed Voter news (France)" runs the script every hour at
:05 and publishes the file alone (`publish.py news`); the cloud workflow
`.github/workflows/news-fr.yml` runs at :20 and, on its schedule, only when the live file
is over 100 minutes old. The full refresh runs it too. `data/fr/actualites.json` has
`updated`, `maxAgeDays`, `feeds` (`name`, `url`, `items`: stories read from it) and `items`
(`title`, `link`, `source`, `published`, `summary`, `topic`, `topics`, `candidates`); 96
stories from all seven feeds on Nov. 28.

**Parliament** (`#/fr/parlement`, and `#/congress` for the U.S.). Each chamber is a
half-circle of seats (`js/components/hemicycle.js`) filled left to right by group: in the
Assembly by where the group's members sit (the median seat number, which runs from right
to left), in the Senate by each group's stated position in its Wikipedia infobox. A
group takes the color of the party most of its members belong to (the Assembly's data
gives each deputy's party; Senate groups take the first party their infobox lists, set by
group code in `parlement.py`). A group whose party has no color of its own is gray
(`--seat-other`, darker than the parties' gray, which failed the colorblind check beside
pink), and groups sharing a color get a different seat shape (circle, square, diamond).
A seat's tooltip gives the member's name, office if any, group, party (deputies only: the
Senate publishes groups, not parties), constituency and region; empty seats are vacancies. The page names the President of the Republic, the
Prime Minister and government, each chamber's president and the group presidents; the
Wikidata names are checked against the chambers' own data, and a mismatch goes to the
file's `checks`.

**Parties.** Infobox fields often list a party's past beside its present ("Actuel : …
Historique : …") or its internal currents; only the current part is kept, so the
Communist Party shows communism, not the Stalinism of its history. Links to party
congresses are dropped from ideologies. English mode translates the terms
(`js/fr/views/partis.js`).

**Calendar.** Departmental elections leave out Paris, Corsica, Martinique, French Guiana
and Mayotte (no departmental council) and note the Lyon Metropolis; regional elections
leave out Mayotte and note that Corsica, Martinique and French Guiana elect their
assemblies the same day. Dates not yet set by decree carry only a month and show no day
count; the legislative date is a deadline ("au plus tard").

**Questionnaire.** The 144 questions in `js/fr/questions.js` are the owner's French text,
numbered as given; the English is a labelled translation.

### Candidates' positions (France)

`scripts/fr/positions_2027.py` holds every position by hand and writes
`data/fr/positions.json`: for each candidate id, question id → `{stance, source, quote}`.
Stances run from +2 (très favorable / tout à fait d'accord) to -2, as the visitor's
answers do. As of Nov. 28, 2026 it covers 28 of the 38 declared candidates, 921
positions (989 with Ruffin, who withdrew on Nov. 21, Cazeneuve and Bardella, kept for
reference), from 3 (Mikolajczak) and 4 (Egger) to 80 (Tondelier). Ten declared candidates
have no program or usable statement yet (Platret, Durif, Lalanne, Mathieu, Mlekuz,
Billetdoux, Collovati, Rohou, Chevé, Tinland). Each source records the day it was read
and its quotes checked (`accessed`: Oct. 28; Nov. 2 for the candidates in `LATER` and
sources wrapped in `later()`; Nov. 28 for sources wrapped in `nov28()`, which `accessed()`
leaves as written); a candidate page shows its latest, and the About page the latest
across declared candidates.

- **Sources.** The candidate's program, campaign site, own speeches, op-eds and
  interviews, and their party's program or booklets (Rassemblement national,
  Renaissance's thematic conventions, Les Républicains' "Nos propositions pour la
  France", Les Écologistes, Place publique, the PCF's congress texts and "cahiers",
  Debout la France, Nouvelle Énergie, Lutte ouvrière), labelled as party documents.
  programmes-2027.fr and votons-2027.fr, independent directories of the programs, were
  used only to find them; nothing is cited from them, and their links were followed to
  the candidate's own text (they sometimes point at a home page or an older program).
  A PDF is cited page by page (`#page=N`). Asselineau's positions come from his 2022
  program, which the UPR still presents as its program (none for 2027 yet); Bardella's
  from the RN's 2024 legislative program (his signed foreword as candidate for Prime
  Minister) and European program (he led the list). Markovic's party (Parti animaliste)
  has no 2027 program, so its 2022 national and 2024 European programs are cited as the
  party's; Egger's party (Solution Démocratique) publishes a program limited on purpose to
  institutions. Legendre's manifesto is a Google Doc, read through its public text view
  (`/mobilebasic`) and cached under the cited link. Becht and Polony have no program yet:
  their positions come from interviews published as transcripts (Sud Radio) and, for
  Polony, Pleinchamp's report of her remarks at the Sommet de l'élevage. Sites that refuse
  scripts (generationecologie.fr) were read in the browser pane; the text read there was
  saved to the check's cache so the quotes could be compared all the same.
- **New programs, read on Nov. 28.** Mélenchon's L'Avenir en commun in its 2027 edition
  (Nov. 6, chapter by chapter on melenchon2027.fr; what it doesn't repeat stays cited from
  the 2025 edition), Villepin's « Réussir à nouveau » (258 proposals, Nov. 20, on
  lafrancehumaniste.fr, cited by proposal number), Philippe's « Croire en nous » (volume
  1, 142 proposals, Nov. 18), cited theme by theme from edouardphilippe.fr because the
  booklet is sent only in exchange for a name and an email address (that form is never
  filled in), Lisnard's program as Le Figaro Magazine published it, reposted by his party
  (Nov. 27), Le Pen's LCP interview and LCP's account of the RN's pension reform (Nov. 15
  and 17), and Riner's first proposals, from LCP's summary and a France 24 report (Nov. 10
  and 26; he has no program yet).
- **Quotes.** Copied word for word, at most 25 words, and checked against the source's
  text (on the cited PDF page) before they go in. A press report that describes a
  proposal without quoting the candidate is cited with `quote: null`, and the page
  says it is a press summary. A program's new edition can reword a proposal, so a quote
  is checked against the edition it cites.
- **Stances.** Taken from what the text says, never from party or reputation. Where a
  proposal answers a question only partly (repealing a law that sped up evictions, a
  bigger EU budget that may come from its own resources), the stance is ±1. A candidate
  who opposes keeping the retirement age at 64 because they want 65 (Philippe) or no
  legal age at all (Attal) gets -1 there, not -2. A carbon border adjustment isn't read
  as a carbon tax. A program that leaves a choice to a referendum or a constituent or
  citizens' assembly (Legendre's manifesto, Branco's "La Voie") gives no position on it;
  only what it proposes itself counts, and a view on a past reform (Legendre on
  retirement at 60 and the 35-hour week) is a partial answer. A question nothing answers
  stays out.
- **Matching** (`js/fr/match.js`) uses the U.S. rule: each question both sides answered
  scores 1 - |gap| / 4, and fewer than 5 shared questions give no percentage. "Mes
  élections" has the "Comparer avec mes opinions" button, which leads to the ranking
  (`#/fr/elections/comparer`); each candidate card and candidate page
  (`#/fr/candidat/<id>`) has its own button. Each opens the three-panel comparison of
  `js/fr/compare.js`, laid out like the U.S. one: agreements left, differences right,
  questions the visitor answered but the candidate has no known position on along the
  bottom. The candidate page also lists every position by topic with quotes and links.

To add positions: find the candidate's own text, add a row `(qid, stance, source,
quote)` to their list (sources through the helpers at the top of each block), and run
the script; it checks ids, stances, https links and quote length. The quote check
against the source text was done with scratch tools (fetch the page or PDF, extract
the text with pypdf, compare after normalizing spaces, apostrophes and quotation
marks); do the same for new quotes. Saved page text turns inline tags into spaces
("vote</span>, sans" reads "vote , sans"), so the check drops a space before `,` `.` `)`
and after `(`; a quote that matches only on letters and digits (PDF text that splits
words) is checked by eye.

Every cited link was opened again on Nov. 28 (225 of them; scratch `link_check.py` reads
each answer's status and where its redirects land). All answer with the page cited except
on sites that refuse scripts, two RN pages behind a JavaScript check and three on
generationecologie.fr (403), all five opened in the browser pane instead. A link that now redirects
somewhere else counts as dead: its positions were re-read on the new page (Solution
Démocratique's under `/notre-solution/`, a Europe 1 article whose address changed with
its headline) or replaced (Philippe's four "priorités" pages, which now lead to his
program's index).

### Les grands enjeux (France)

`scripts/fr/enjeux.py` writes `data/fr/enjeux.json` (23 blocks, about 193 KB) once a
day from `refresh_all.py`; the page is `js/fr/views/enjeux.js` (`#/fr/enjeux?t=<tab>`,
in the France menu), seven tabs: economy, inflation, immigration, crime, the wealth gap,
education and salaries in France.

- **The latest months** (owner's request, Nov. 28: "updating the major issues statistics
  up to this month if possible"). Three monthly blocks bring the inflation, immigration
  and crime tabs up to the newest month published. `insee_cpi`: INSEE's consumer price
  index (its macroeconomic database, BDM, over SDMX with no key; all items and its main
  groups, 2025 base, annual change), whose provisional estimate for a month comes out on
  that month's last working days (status "P", kept as Eurostat's "p" and shown as
  provisional), two weeks before the final figure and Eurostat's HICP for the month.
  `asylum_m`: Eurostat's first-time asylum applicants by month (`migr_asyappctzm`, EU
  countries only, a month or two behind, per 100,000 inhabitants on the page). `crime_m`:
  the SSMSI's monthly series for France (its "base des séries chronologiques" on
  data.gouv.fr: seasonally and working-day adjusted except homicides, revised every
  month, through the month before last). On Nov. 28 that meant November's consumer
  prices (provisional) and October for the HICP, asylum and crime. A line chart whose
  values can't go below zero starts its axis there (`floor` in `drawLine`, an option the
  U.S. charts don't use): the padded axis had dipped under zero.

- **One source per comparison.** Every country in a chart comes from the same source
  wherever one exists (Eurostat for EU countries, the OECD or the World Bank where the
  UK and the US are needed), so the definitions match. Where only national sources exist
  (median pay in the UK, from the ONS's earnings survey, and in the US, from BLS's Current
  Population Survey) the page says so. Each block names its dataset and the day its
  source last updated it.
- **Stale blocks.** A block whose source can't be read keeps its last good values and its
  id goes into `stale`; the page then says those figures weren't reread today.
- **Hand figures.** Publications with no API (INSEE's private-sector salaries for 2025,
  the ONS's earnings survey, PISA 2025) are typed in `enjeux_sources.py`, each with its
  source, publication date, `accessed` and the sentence its main figure comes from
  (verbatim, under 25 words). A new edition replaces the entry instead of editing numbers
  in place: INSEE's salaries and the ONS survey every October, PISA every three years.
  oecd.org refuses scripts, so PISA's tables were read in the browser pane.
- **Salaries: the median, never the mean or GDP per head** (the owner asked for medians
  throughout on Nov. 3, as more realistic). GDP per head isn't an income: it divides
  everything produced, company profits, investment and what taxes pay for included, by
  every inhabitant, children and retirees included, and an average is pulled up by the
  highest pay. The median salary is what the employee in the middle earns. The page
  explains this, shows the three measures side by side (median full-time pay, median
  disposable income, GDP per head) and how far the US is ahead of France on each. France's
  own figures are INSEE's: the median, the deciles, and the medians for women and men
  (figure 4). INSEE gives pay by occupational category (cadres, employés, ouvriers) only
  as means, so that chart was dropped; the mean appears only where the page explains
  why it misleads (the "why the median" card, the histogram's dashed line, one choice in
  the index chart, and the net-to-gross note).
- **Money across countries** is converted with the OECD's yearly figures two ways: at the
  year's average exchange rate, and at purchasing power parities for household
  consumption ("euros at French prices": what the amount buys in France), the default.
  GDP per head uses GDP parities. A year the OECD hasn't published takes the nearest
  year's rates.
- **By sector, not by job.** No source publishes median pay by occupation for these
  countries: Eurostat's Structure of Earnings Survey gives occupations only as means
  (`earn_ses22_21`, `_25`, `_28`), with medians only by sex, age, education, contract and
  economic activity, and the OECD's teachers' and health workers' pay are means too. So
  the "By sector" card shows Eurostat's median gross hourly earnings by NACE section
  (`earn_ses_pub2n`: employees except apprentices, part-timers included, firms with 10 or
  more employees; the latest survey, 2022) for France, Germany, Belgium, Italy, Spain and
  the Netherlands, all 17 sections from B to S except O plus all of them together, with
  hourly figures to the cent. A sector counts everyone it employs (education isn't only
  teachers, and the card says so). The statutory minimum wage stays, as a yearly amount
  (the OECD; Italy has none, the US figure is the federal minimum): the OECD has no
  hourly minimum for Belgium or the Netherlands. The teacher and health figures (the
  OECD's `DF_TCH` and `DF_REMUN`) and the eight ISCO groups were removed with this. An
  entry opens directly with `#/fr/enjeux?t=salaires&metier=<id>` (`sector-P`, linked from
  the Education tab; `sector-all`, `minimum`).
- **Country colors.** Each country takes its flag's color (owner's request, Nov. 3):
  France navy, Spain yellow, the EU white, Germany gray, Belgium black, Italy green, the
  Netherlands orange, the UK red, the US light blue (`--cty-*` in `css/styles.css`, one
  set per theme), and the OECD average stays hatched gray. See CLAUDE.md, Conventions.
- **Crime** counts offences recorded by the police and the gendarmerie (SSMSI), not every
  offence committed, and the page says that reporting and police checks move them;
  homicide rates (UNODC, via the World Bank) are the only crime figure compared across
  countries.
- **Candidates.** Each tab ends with the questionnaire's questions on its issue and which
  declared candidates are for, against or have no known position, from `positions.json`;
  nothing is inferred from the figures.
- **Colors.** France in ink (`--text-1`), every other country in gray, aggregates (EU,
  OECD) hatched, so no country borrows a party's color. The pair passes the palette
  validator's colorblind and contrast checks in both themes (CVD ΔE 39.0 dark and 44.4
  light; normal vision 39.1 and 44.3); its lightness-band and chroma checks fail, as they
  do for any neutral pair, and every value is printed beside its bar.
