# Informed Voter

A nonpartisan guide to the November 3, 2026 U.S. elections, now with their results,
and the April 2027 French presidential election: every race on an interactive map, the voter's own
ballot from their address, forecasts or polls, and a questionnaire that matches
voters with candidates issue by issue, with sources. The France section speaks
French or English (the browser's language picks the first one; a switch in the
header changes it); the U.S. section is in English.

## Run it

You need Python (already installed on this machine). From this folder:

```
py scripts/serve.py
```

(`py` is the Windows Python launcher; on a Mac or Linux use `python3`.)

Then open <http://localhost:8765>. Double-clicking `index.html` will **not**
work: browsers block a page opened from disk from loading its own data files.

**The test site.** Double-click `scripts/test_site.cmd` to open this folder as it is
right now at <http://localhost:8770>, on this computer only (a "Test site" tag sits next
to the logo). Every change made here shows there on a reload; www.informedvoter.io
changes only when the GitHub folder is pushed from GitHub Desktop. Close the window
titled "Informed Voter test site" to stop it.

## What's real and what's demo

| Real | Demo (fictional, tagged **DEMO** on screen) |
|---|---|
| **Every U.S. Senate, U.S. House and governor race**, refreshed every 8 hours: candidates on the ballot, forecasters' ratings, polls (each linked to its source), fundraising, forecasts and chamber control | Nothing in the races is fictional; what isn't known yet is shown as missing |
| **2026 results** for every Senate, House and governor race and every statewide office below governor, refreshed every 8 hours: a race is called once Wikipedia's national results table marks its winner, and each race page's vote count is shown as unofficial until the state certifies it. The final forecast stays on every race page, next to the count | Races nobody has called yet say so ("No result yet") rather than showing the forecast as a result |
| **Who holds every office from January 2027**, after the election: both senators of each state (the 2026 winner and the senator not up), every House district's winner, the governor and the statewide officers below (Wikipedia's tables of current officeholders, daily), every state legislator (2026 winners from the chamber pages; the seats not up from Open States' current-members files, daily), each with a photo, a two-sentence bio, links and caucus (DSA, Progressive, Blue Dog, New Democrat, Freedom, Main Street, Governance Group, Republican Study Committee: each caucus's own published roster where it has one, otherwise Wikipedia's list), and "Compare with my views" from documented positions: research, House votes, and Senate votes from Voteview | A seat still counted or in a runoff says so; people with no documented positions say so instead of a score |
| **The 2028 presidential field** (`#/2028`): three doors (Democrats in blue, Republicans in red, independents and others in gray), each leading to that party's page of everyone who has declared, formed an exploratory committee or said publicly they're weighing a run, from Wikipedia's 2028 primaries pages (daily): status, office, summary, what they've said about 2028 with the cited reports, website, photo, and positions from their recorded votes and bills in Congress or, for the others, their own platforms, statements and official acts (27 of 30 people) | No polls or odds this early; three people have published nothing that answers a question |
| **What the winners raised** (`#/money`): every called Senate and House winner's campaign money by FEC filing line (small and large donors, PACs, party, self-funding, transfers, other), sortable and filterable, with the runner-up's total | FEC pre-general reports through Oct. 14, 2026 until the post-general reports (due Dec. 3) are read |
| **Certification**: the results strip says "official" only once all 50 states and D.C. have certified; each state's certification is entered by hand from its own announcement (`scripts/research/certified_2026.py`), and race pages say when their state certified | Until every state is listed, the strip says "unofficial" (4 of 51 confirmed on Nov. 25) |
| **Statewide offices below governor** (attorney general, secretary of state, lieutenant governor, treasurer, auditor or comptroller): 116 races from Wikipedia's national 2026 pages, with the candidates, who holds the office, Sabato's Crystal Ball ratings and the results, each one clickable from My elections and the state page. Sourced positions for 57 of their candidates in 33 races, from the States Newsroom voter guides (the candidates' own survey answers and interviews) | The other office candidates have no positions loaded yet; no win odds for these races |
| **Future elections, 2027 to 2029** (`#/upcoming`, and "Future elections for <year>" in My elections), read every day from Wikipedia: the President, the Senate, the House, governors and the statewide offices below them (106 races), four more statewide offices (agriculture and insurance commissioners, Wisconsin's Supreme Court), the 2027 state legislatures district by district (Louisiana, Mississippi, New Jersey, Virginia), 175 mayors and Los Angeles County's district attorney and county executive: the date, who holds the office and whether they can or will run again, declared candidates only, and for each person the first two sentences of their Wikipedia article, their photo and a website (their campaign's, else their official one), each checked to answer and show their name | No forecasts this early; primaries, district attorneys and other county offices outside Los Angeles County, school boards, the 2028 state legislatures and seats elected by district below the legislature aren't covered (Wikipedia has no pages for them) |
| **Every state legislative seat on the 2026 ballot** (88 chambers), refreshed every 8 hours from Wikipedia's chamber pages: who holds it, the district's 2024 presidential margin, and the November candidates where the page lists them (about 3,400 of 5,600 districts). No win odds for these races | State legislative candidates' positions and money aren't loaded |
| Early voting by state and House district, from the University of Florida Election Lab's tracker: switched off while the site carries ads, since the Lab's data is for non-commercial use only (`SHOW_EARLY_VOTE` in `js/config.js` and `EARLY_VOTE` in `scripts/update_races.py` turn it back on together) | |
| Issue positions for every current U.S. House member on the ballot, and four former members running again, from 44 recorded House votes (2021 to 2026, including war powers resolutions) and, where no vote answers a question, the bills they sponsored or cosponsored (36 bills on health care, trans rights, oil and gas, renewable energy, stock trading, money in politics and immigration) | Issue positions for candidates not yet researched are left blank, not invented |
| Hand-researched races (tagged **SOURCED**): bios and positions with sources for every Senate and governor race on the 2026 ballot, including 88 third-party and independent candidates, both main candidates in the 78 competitive House races (rated Toss-up, Tilt or Lean by any forecaster), Louisiana's six House districts, and 584 House challengers in safer seats, from campaign sites, newsroom voter guides and interviews, VOTE411 (the League of Women Voters' guide) and candidates' own iVoterGuide answers; sourced positions for 1,305 of the 1,418 federal and governor candidates (1,065 with the five a match percentage needs); campaign website links for 1,264 of them; money by source from FEC reports for every Senate candidate and every House candidate with a 2026 report; governors' fundraising from state filings (Florida's broken down by source from the state's own database, with each major candidate's political committee), or the latest news report of them where no table exists | About 113 candidates, mostly minor-party and independent, have no usable site, statement or guide answer; House candidates with no 2026 FEC report yet, and three governor candidates, show money as not loaded yet |
| District maps: Census Bureau 2026 TIGER/Line (120th Congress + 2026 state legislative districts) | |
| Address to district lookup (Census Bureau geocoder) | |
| How-to-vote links (vote.gov, every state's election office, NASS), all checked Oct 2026 | |
| News headlines from 18 outlets across the spectrum | |
| Inflation and interest rates (BLS, Federal Reserve, Freddie Mac via FRED) | |
| Party values (from each party's platform) and leadership (verified Oct 2026) | |
| Who sits in the U.S. House and Senate (the House Clerk's member list; Wikipedia for senators and leaders), refreshed daily | |
| **France:** the 2027 presidential election's dates and its 38 declared candidates only (each checked against a news report of their own announcement and franceinfo's tracker; people polls test who aren't running stay out of the average and the comparison), every published poll for both rounds (each linked to its official notice at the Commission des sondages), with the candidates ranked by their average share in the first round and the match-ups from the closest in the second, 12 parties with their leaders, position and ideology, and who sits in the Assemblée nationale and the Sénat (the chambers' own open data), and the official figures behind seven major issues (Eurostat, the OECD, the World Bank, BLS, the Interior Ministry's crime statistics, INSEE), up to the latest month published for prices, asylum and crime, all refreshed daily; the election news from the public broadcasters and the parliamentary channels, every hour; photos from Wikidata and Commons with credits; IGN region and department maps; the election calendar with a source for each date; sourced positions on the 144 French questions for 28 declared candidates (921 positions, each quote checked against its source), a page per candidate, and "Comparer avec mes opinions" as on the U.S. side: a ranking, then agreements, differences and unknown positions side by side | Ten declared candidates have no program or usable statement yet (Platret, Durif, Lalanne and others); most candidates cover 10 to 80 of the 144 questions, and the rest stay undocumented rather than guessed |

Races tagged **LIVE DATA** are refreshed automatically; **SOURCED** races also
carry researched positions. How the data is built and checked is in
**[DATA.md](DATA.md)**, and the site's About page shows the result of every
automatic check from the last refresh.

## Features

- **Intro screen**: choose a country. The United States and France are live; the UK and Canada are shown greyed out. A FR | EN switch sits at the top right.
- **France (`#/fr`)**: countdowns to both rounds of the presidential election (Sunday 18 April and Sunday 2 May 2027); France by region or department, with the largest cities clickable (each opens the race there and the elections that apply); the first-round poll average, ranked from the highest share with each candidate's place, and every poll and line-up tested; every second-round match-up, the closest first; the declared candidates in gray photos that blend into the page; the main parties with their leaders; the election calendar (linked from the home page), personal once an address is added; the 144-question "Mes opinions" questionnaire; "Mes élections" with reminders. Under the headline, "Préparer mon vote" opens two choices: see my elections, or help find the candidate right for me (the ranking against the visitor's answers, or the questionnaire first). Candidates and parties are colored by party (LFI purple, RN dark blue, LR blue, Ensemble yellow, Les Écologistes green, and so on).
- **L'actualité de l'élection (`#/fr/actualites`, in the France menu)**: the news about the presidential election from France's public broadcasters (franceinfo, France 24, RFI) and the two parliamentary channels (LCP, Public Sénat), refreshed every hour (see "France's election news every hour"): each outlet's own headline and summary, in French, linking to it, filterable by topic (polls, candidacies, endorsements, programs, sponsorships, debates, investigations), by declared candidate and by outlet, and kept for 14 days.
- **Parlement français (`#/fr/parlement`, in the France menu)**: the Assemblée nationale and the Sénat as half-circle seat charts, one button for each, colored by group with a key underneath; hover over or tap a seat for the member's name, group, party (deputies only: the Senate publishes groups, not parties), constituency and region. Above the chart: the President of the Republic, the Prime Minister and government, and both chambers' presidents; below it, every member in a searchable list.
- **U.S. Congress (`#/congress`, in the U.S. menu)**: the House and the Senate the same way, one button for each: Democrats blue, Republicans red, independents gray, with the leaders, the vacancies and every member's state and district. After the election it opens on the 120th Congress (January 2027): the 2026 winners and the senators not up. In both views every seat wears its party's color, and each party's seats run from its most moderate members, nearest the middle, to those furthest left or right, on the outer edge, by how they have voted (Voteview's DW-NOMINATE, built from every roll call a member has cast; since Nov. 28, 2026 the score itself isn't shown, at the owner's request); members new to Congress sit in the middle of their party, independents gray in the middle. Above each chart, a button for each caucus (DSA, Progressive Caucus, Blue Dogs, New Democrats; Freedom Caucus, Main Street, Governance Group, Republican Study Committee) lights up its members wherever they sit and narrows the member list to them. The members come from the caucuses' own rosters where they publish one (the Progressive Caucus, the New Democrats, the Blue Dogs, Main Street, and the Governance Group's PAC), otherwise from Wikipedia, which also gives the members-elect; the note under the chart links each list. Each member's caucuses are in the tooltip and the member list, and each name links to the person's card on their state page.
- **Les grands enjeux (`#/fr/enjeux`, in the France menu)**: the official figures behind seven debates, one tab each (economy, inflation, immigration, crime, the wealth gap, education, salaries in France), with France next to Germany, Belgium, Italy, Spain, the Netherlands, the UK and the US wherever the figures compare, and what the declared candidates answer on the questionnaire's matching questions. Prices, asylum applications and recorded crime go up to the latest month published (INSEE's monthly consumer prices, with the current month's provisional figure; Eurostat's monthly asylum applications; the Interior Ministry's monthly crime series). Salaries are measured by the median, never the mean or GDP per head (the page explains why): INSEE's median, deciles and medians for women and men in France, and, next door, median full-time pay, median disposable income, Eurostat's median hourly pay in 17 sectors (no source publishes medians by job for these countries; the averages by job were dropped) and the minimum wage, in euros at French prices or at the exchange rate. Each country takes its flag's color: France navy, Spain yellow, the EU white, Germany gray, Belgium black, Italy green, the Netherlands orange, the UK red and the US light blue.
- **Help button** (bottom right, every page): shortcuts to the main pages (search as you type), short answers, and a form to send a ticket about a question, an error or a data correction, which goes to theinformedvoter.help@gmail.com.
- **Reminders** in My elections (both countries) and the French calendar: a month, two weeks and/or a week before an election, as a calendar file, and by email from caissonez@informedvoter.io once the mail service is deployed (see below).
- **Get ready to vote**: the first button on the homepage, as "Préparer mon vote" on the France home page. It opens two choices, "Click here to view my elections" (My elections) and "Click here to help find the best candidate for me" (the My views questionnaire, whose answers My elections then matches against the candidates' sourced positions).
- **Homepage map**: three views, Senate, House and Governor; click the map itself to open a race or a state (the old "All states" view is gone). The Senate and governor views color each state, and a click opens the state's page; the House view shows all 436 districts with the state lines drawn over them, and a click on a district opens its race. Color by the forecast, or, from Election Day on, by the results: winners in their party's color, flips striped, the leader of a count not called yet in a lighter tint, runoffs hatched gray, with a switch back to the final forecast (each state's House map works the same way). After the election the Senate view shows who represents each state from January 2027: blue for two Democrats, red for two Republicans, purple for one of each, striped where an independent holds a seat, with both senators and their party on hover. Above it, Senate, House and governor control: before the election, chance of control, expected seats and the expected gain from today's totals, the 80% range, the betting market for comparison, and how the odds have moved; after it, the seats won so far, the projected final tally with its 80% range and, while races are still being counted, a "Still being counted" list.
- **Projections from the count**: every race counted but not called shows, on its page, in the ticker and on the map's tooltips, a projection that blends the votes counted so far with the final forecast (the share of the vote still out is estimated from the state's 2024 turnout). They are not calls. Counts are re-read every 10 minutes until every race is called (see "Results every 10 minutes").
- **Upcoming elections (`#/upcoming`, in the U.S. menu)**: every election from now through 2029 that Wikipedia lists, plus the 2026 runoffs still ahead: president, Congress, governor and the statewide offices below governor, and further down the other statewide offices (agriculture and insurance commissioners, a state supreme court seat), the 2027 state legislatures district by district, mayors, and the county offices Wikipedia covers (Los Angeles County's district attorney and its first county executive, in 2028). For each: the date, who holds the office and whether they can or will run again, the declared candidates, and who each person is: the start of their Wikipedia article, their photo and their website (the campaign's, else their official one, each checked to answer and show their name). Filterable by state and office. No forecasts this early.
- **2028 presidential field (`#/2028`, linked at the top of every U.S. page and from the U.S. menu)**: three doors, Democrats (blue), Republicans (red) and independents and others (gray), each opening that party's page (`#/2028/D`, `#/2028/R`, `#/2028/other`): the declared, the exploratory committees and the people weighing a run, each with a summary, website, what they've said and "Compare with my views" from their documented positions.
- **What the winners raised**: on each 2026 winner's card (a click on their seat or name on the state page's map), their campaign money by source beside their main opponent's total. The full list (`#/money`: every Senate and House winner, with totals, the median and the small-donor and PAC shares) left the menu on Nov. 27 but still opens from old links.
- **English or French**: the whole U.S. section is also in French (FR | EN at the top right), as the France section is in English; Wikipedia summaries, news headlines and the refresh's checks stay in English and say so.
- **State page**: Federal / State toggle, then Senators / House Representatives (Nebraska shows its single-chamber Legislature). After the election it shows the people in office from January 2027: on the federal side the governor, then both senators and every House district's winner; on the state side the governor, lieutenant governor, attorney general and the other statewide officers, then a map of each legislative chamber where a click shows the members elected there. Each person has a photo, party, term, caucus, bio, links and "Compare with my views", and the federal winners their 2026 campaign money. Every governor in office from January has documented positions: the 2026 winners from their race research, the 14 whose seats weren't up from their own speeches, orders and signed or vetoed bills, plus their votes in Congress for the four who served there. The governor's race appears whenever there is one, followed by the statewide offices below governor. House and legislature views show the real district map; click a district for its race. State legislative districts are colored by their 2024 presidential margin (or by the party holding the seat where a chamber's page has no margins), with no win odds.
- **Candidate photos**: candidates with a Wikipedia article show their Wikidata photo in black and white, ringed in their party's color, as on the France pages, with the photographer and license in the tooltip and a "Photo credits" list on each page; the others keep their initials. Congress's leaders have theirs too.
- **Race forecasts**: chance of winning, projected vote share and votes, 100 simulated elections, rating, 80% range and forecasters' ratings, plus tabs for polling (every poll as a dot, the average's change over 7 and 30 days, and a check against published averages), the trend since the first poll, early vote, money by source, and positions.
- **Star** races (star icon) and **like** candidates (heart icon); both lists have their own pages showing weekly changes and funding mix.
- **Close elections**: every race within 5 points, with daily trend charts; after Election Day, every result within 5 points.
- **Major news**: real headlines, filterable by topic (gains, scandals, endorsements, turnout, money, debates), race and party.
- **Inflation tracker**: 28 official series over 1 to 5 years.
- **Parties and values**: platforms and top-down leadership, including groups like DSA, the Progressive Caucus and the Freedom Caucus.
- **My profile**: US-flag avatar (changeable), **My views** (the 136-question questionnaire, one question per slide, with short definitions for harder terms on hover, focus or tap; the homepage's "Get ready to vote" button leads to it), **My location** (address with consent, matched by the Census Bureau).
- **My elections**: the races on your ballot, statewide offices such as attorney general and treasurer included, each opening its own page, and after Election Day each race's result; match with My views or answer fresh for one election; a ranking, then Similarities (left), Differences (right) and Unclear (bottom) with sources. Below them, "Future elections for 2027", "Future elections for 2028" and so on: one dropdown for each year with an election on your ballot (your state, your congressional and state legislative districts, your city or county), each race with its date, who holds the office, who they are and their website, and who has declared.
- **Donations**: official donation links for liked candidates (verified domains only).
- **Donate to the site** (`#/donate`, and `#/fr/soutenir` in French): "Donate via PayPal" first (`DONATE_URL` in `js/config.js`), then Cash App `$KoCai`.
- Dark and light themes; works on phones.

## Privacy

There is no server and no account. Views, address, stars, likes, reminder choices and
the profile picture live only in the browser's localStorage (the France section keeps
its own copy, apart from the U.S. one). Two things leave the browser, and only when the
visitor sends them: a help ticket, and the email address of a visitor who signs up for
email reminders (below). An address is sent only to a public geocoder
(the U.S. Census Bureau's, or IGN's Géoplateforme for France), and only after the
visitor ticks the consent box. Candidates' photos load from Wikimedia's image servers,
which, like any image host, see the visitor's IP address; nothing else is sent there.

**Ads.** `index.html`, the one page every route uses, loads Google AdSense (publisher
`ca-pub-5447501670286697`). Google and its ad partners therefore receive each visitor's
IP address, browser details and the page's address, and may set cookies to choose and
measure ads. The site sends them nothing else: answers, address and stars stay in the
browser. But the ad script runs inside every page, as ad scripts do, including the pages
that show a visitor's answers and matches. For visitors in the EEA, the UK and
Switzerland, Google requires consent through a Google-certified consent platform: set up
the "European regulations" message under Privacy & messaging in AdSense (no code change
here). Both About pages tell visitors this in their privacy card, with links to
Google's Ads Settings and its page on partner sites, as AdSense's policies require.
`ads.txt` names the publisher account for ad buyers.

**Email reminders and help tickets** go through one small mail service,
`services/mail/Code.gs`: a Google Apps Script web app that sends through the Gmail of the
site's Google Workspace account, caissonez@informedvoter.io. Help tickets are forwarded to
theinformedvoter.help@gmail.com, with the visitor's address as Reply-To. Reminders are
double opt-in: the visitor ticks a consent box, gets a confirmation email, and only then
receives reminders a month, two weeks and/or a week before each round, each with an
unsubscribe link. A sign-up (email address, election, chosen dates, language) is kept in
a Google Sheet of that account and deleted once the election is over, on unsubscribing,
or after 7 days unconfirmed. The emails' election names and dates come from the live
site's `data/reminders.json` (written by `scripts/update_reminders.py` at every refresh),
never from the request, so nobody can make the address send text of their choosing.
Gmail keeps a copy of every email it sends, address included, in that account's Sent
mail, so the service moves each copy to the trash as soon as the email has gone; Gmail
deletes it for good 30 days later. Both About pages' privacy cards say all this to
visitors.

It has run since Nov. 4, 2026: the Apps Script project "Informed Voter mail" in
caissonez@informedvoter.io's account, deployed as a web app (version 4 since Nov. 25,
2026), whose `/exec` address is `MAIL_SERVICE_URL` in `js/config.js`. Its sheet,
"Informed Voter: email reminder sign-ups", is in that account's Drive, and its daily run
is between 14:00 and 15:00, Paris time. The live site uses it. To set it up again
(another account, or a lost project):

1. Signed in to Google as caissonez@informedvoter.io, create a project at
   script.google.com. In Project Settings, tick "Show 'appsscript.json' manifest file in
   editor", then paste `services/mail/appsscript.json` into that file and
   `services/mail/Code.gs` into Code.gs.
2. Pick `setup` in the function menu and Run it once, accepting the permissions it asks
   for (Gmail, Google Sheets, read the site, triggers) with every box ticked. It
   creates the sheet "Informed Voter: email reminder sign-ups" and a daily run between
   14:00 and 15:00, Paris time.
3. Deploy → New deployment → Web app, with "Execute as: Me" and "Who has access:
   Anyone". If "Anyone" isn't offered, the Workspace admin console has to allow sharing
   outside the domain (Apps → Google Workspace → Drive and Docs → Sharing settings).
4. Copy the web app's address (ending in `/exec`) into `MAIL_SERVICE_URL` in
   `js/config.js`, and publish the site, `data/reminders.json` included.

Until `MAIL_SERVICE_URL` is set, the ticket form opens the visitor's own email app
addressed to theinformedvoter.help@gmail.com, reminders are calendar files only, and no
email address is collected. After editing Code.gs or appsscript.json, run `setup` once
in the editor (it asks for any permission still missing), then publish it as a new
version of the same deployment (Deploy → Manage deployments → Edit → New version) so the
address stays the same.

The script sends with GmailApp, not Apps Script's MailApp: on Nov. 5, 2026, while the
account was new and on its free trial, Google rejected every MailApp email to an outside
address the moment it was sent, though the service still told the site it had gone.
Each email is sent from a draft, because a draft's `send()` returns the sent message,
which then goes straight to the trash; a copy that can't be moved is retried by the daily
run for a week. That takes Gmail's "read, compose and send" permission (`gmail.modify`),
which can move mail to the trash but never delete it for good; `appsscript.json` lists
the permissions itself, so the editor asks for no more. Google's consent screen lets each
permission be unticked, and an unticked one is never asked for again: tickets failed
until Nov. 25, 2026 because the Gmail one was missing, and `setup` now asks for any that
are. To see whether mail really went out, open the admin console's Email Log Search
(Reporting → Email log search): each email says Delivered, or why it was refused. Errors
inside the script are on the project's Executions page, and a function run from the
editor shows the whole message.

Google lists about 1,500 emails a day for a Workspace account, but `setup` reported 100
for this one on Nov. 4, 2026, and again on Nov. 25. Confirmations, reminders and tickets
all count, and the service turns down new sign-ups when fewer than 10 are left and
tickets below 5, so a busy day can run out. To help delivery, add a DMARC record to
informedvoter.io's DNS (SPF and DKIM are already set up): a TXT record named `_dmarc`
with `v=DMARC1; p=none`.

## Automatic refresh (every 8 hours)

```
py scripts/refresh_all.py
```

refreshes everything in one go (about 30 seconds once its caches are warm): news,
inflation (daily), the research files, every race (with its result from Election Day
on) and the statewide offices below governor, the forecasts and chamber
control, then the validator. If the new race data fails validation, the previous
files are put back and the About page says so. Who sits in Congress and the
left-right scores that order their seats, the candidates' photos, the statewide officers, caucuses (their own rosters, `caucus_rosters.py`) and senators' votes
(`update_officeholders.py`), the state legislators not up in 2026 (`update_legislators.py`)
and the 2028 presidential field (`update_president_2028.py`) are reread once a day; the
list of states that have certified (`scripts/research/certified_2026.py`) every run. Then the France section, in files of their own: its candidates and polls, parties,
Parliament and the figures behind "Les grands enjeux" once a day (at the first run more
than 20 hours after the last), the
election calendar, the candidates' positions and the election news every run (the news
also has an hourly task of its own, below). Last, every run writes
`data/reminders.json`, the elections email reminders may cover. Each run is logged to
`data/cache/refresh.log`.

On this computer it is scheduled in Windows Task Scheduler as
**Informed Voter refresh** (in the InformedVoter folder), running at 5:00, 13:00 and 21:00
Central Standard Time (6:00, 14:00 and 22:00 in daylight saving time: the triggers are
fixed to UTC). A missed run, say while the PC was asleep, runs as soon as it wakes. To
change or remove it, open Task Scheduler, or run:

```
schtasks /Delete /TN "\InformedVoter\Informed Voter refresh" /F
```

**Fundraising:** the FEC's shared demo key allows only about ten requests an hour,
so without your own key the full breakdown by source (small and large donors, PACs,
party, self-funding, transfers) comes from the FEC summaries read on fec.gov on
Oct. 25-26, 2026 (`scripts/research/fec_2026.py` and `fec_house_2026.py`): every
Senate candidate with money and every House candidate with a 2026 report, through
Oct. 14. Candidates with nothing to show get a note from an FEC search. A
free personal key from <https://api.data.gov/signup/> unlocks full, self-updating FEC
data for every candidate: set it as the Windows user environment variable
`FEC_API_KEY` (or save it in `%USERPROFILE%\.informed-voter\fec_api_key`) and the next
refresh uses it.

**Wikipedia:** since 2026 Wikimedia allows a script only 10 requests a minute
unless its User-Agent gives a way to reach whoever runs it, so the refresh waits 7
seconds between requests (a few extra minutes per run). To let it run at full
speed (200 a minute), save an email address or the site's URL in
`%USERPROFILE%\.informed-voter\contact` (or the user environment variable
`INFORMED_VOTER_CONTACT`); it is sent only to Wikipedia, in the User-Agent header.

Maps only need rebuilding after redistricting: download the Census files listed
at the top of `scripts/build_maps.py`, then run it (needs `pip install shapely pyshp`),
then `scripts/build_house_map.py`, which joins the state district maps into the home
page's national House map (`data/maps/cd-us.json`).

## Results every 10 minutes

```
py scripts/update_results.py
```

Between the 8-hour refreshes, from the day after the election until every race is
called or sent to a runoff, this re-reads only what changes while votes are counted:
Wikipedia's national tables for the calls, the race pages edited since the last run for
the counts, and California's own count from the Secretary of State
(`api.sos.ca.gov`, the one state feed a script can read so far). It then recomputes
each uncalled race's projection from the count and the chambers' projected seats, and
rewrites `data/races.json`, `offices.json`, `control.json` and `status.json` in place;
the new files must pass the validator first. It takes one to three minutes.

On this computer it is scheduled in Windows Task Scheduler as **Informed Voter
results** (in the InformedVoter folder), every 10 minutes from Nov. 4, 2026. Once every
race is decided it turns its own task off, and the task ends on Dec. 31, 2026 in any
case. It shares a lock file (`data/cache/refresh.lock`) with the full refresh, so the two
never write the same files at once. Each run is logged to `data/cache/refresh.log`. To
stop it early:

```
schtasks /Change /TN "\InformedVoter\Informed Voter results" /DISABLE
```

The open pages re-read the data every 10 minutes too, while any race is being counted.

## France's election news every hour

```
py scripts/fr/update_news.py
```

reads the RSS feeds of France's public broadcasters (franceinfo, France 24, RFI) and of
the two parliamentary channels (LCP, Public Sénat), keeps the stories about the 2027
presidential election, and writes `data/fr/actualites.json`, the last 14 days of them,
in about ten seconds. If no feed answers, the old file stays.

On this computer it is scheduled in Windows Task Scheduler as **Informed Voter news
(France)** (in the InformedVoter folder), every hour at :05 from Nov. 28, 2026 until
May 31, 2027, four weeks after the second round. It runs with `--publish`, which sends
that one file to the live site (`py scripts/publish.py news`, see below). The full
refresh runs it too. To stop it:

```
schtasks /Change /TN "\InformedVoter\Informed Voter news (France)" /DISABLE
```

The cloud workflow **France election news** (`.github/workflows/news-fr.yml`) is the
fallback: at 20 minutes past every hour it rebuilds the file and commits it, but only
when the live file is more than 100 minutes old, so it stays idle while this computer
publishes. It runs once its code is pushed from GitHub Desktop, and can be started by
hand from the repository's Actions tab (France election news, Run workflow).

## Publishing from this computer

```
py scripts/publish.py --dry-run
```

The live site, www.informedvoter.io, is GitHub Pages from the repository
`loldudez/InformedVoter` (branch `main`). This computer sends it the new data itself:
`update_results.py` after every results run (the four files it rewrites, so results
reach the site every 10 minutes), `refresh_all.py` after every full refresh (every
data file that changed), and the hourly France news task (`data/fr/actualites.json`
alone: `py scripts/publish.py news`). `scripts/publish.py` works in a clone of its own,
`%LOCALAPPDATA%\InformedVoter\publish`, never the GitHub Desktop clone, and commits
only `data/` (`data/cache/` excepted) as "informed-voter-refresh". Code still reaches
the site only when it is pushed from GitHub Desktop, so a data file must change in a
way the code already online still reads (new keys, never renamed ones).

It is on when `%USERPROFILE%\.informed-voter\publish.json` names the repository:

```
{"repo": "https://github.com/loldudez/InformedVoter.git", "branch": "main"}
```

Delete that file to turn it off. Pushing uses this computer's git sign-in, made once
by hand (GitHub Desktop keeps its own sign-in, which command-line git can't use): run
this in a Command Prompt (in PowerShell, write `$env:LOCALAPPDATA` for
`%LOCALAPPDATA%`), choose "Sign in with your browser" in the Git Credential Manager
window, and authorize it as the repository's owner.

```
git -C "%LOCALAPPDATA%\InformedVoter\publish" push --dry-run origin main
```

Then `py scripts/publish.py --dry-run` lists what would go out and, when anything
would, tries the push: "The sign-in works: a real run would push." The script itself
never asks for a sign-in, so
no window opens from the scheduler; until the sign-in is made, each run logs "FAIL
results: this computer isn't signed in to GitHub for git" (or "FAIL news", "FAIL all")
in `data/cache/refresh.log` and the next one tries again. A push refused because the branch moved (a push from
GitHub Desktop in between) is redone on top of it.

Run these from a Command Prompt or PowerShell opened from the Start menu, never from a
terminal tab of the Claude desktop app or a Claude Code session in it. Windows keeps
the new files that the app's shells create under `AppData` in the app's own folder
(`%LOCALAPPDATA%\Packages\Claude_…\LocalCache\Local`) while letting them change and
delete the files already there, so git run there splits the clone in two: on Nov. 27,
2026 a fetch from a session put its new pack in the app's folder and deleted old ones
from the real clone, and the scheduled task's next runs found objects missing ("bad
object refs/heads/main"). `publish.py` now tests for this and refuses to run there,
logging "skipped: run from inside the Claude desktop app". A damaged clone is moved
aside (`publish.broken-<date>`, which can be deleted) and cloned again on the next
scheduled run.

## Deploying

It is a static site, so any static host works (GitHub Pages, Netlify, Cloudflare
Pages): upload the whole folder except `data/cache/`. AdSense reads `ads.txt` only at
the root of the domain, so a site served from a subfolder (a GitHub Pages project
site, say) needs it copied to the domain's root. The live site's data comes from this
computer (above). For when it is off, `.github/workflows/refresh.yml` runs the same
refresh on GitHub Actions every 8 hours, but only when the live data is more than 12
hours old (GitHub often starts scheduled runs late, and a cold cache can take over an
hour), and commits the new data; it can also be run by hand (Actions → Refresh election
data → Run workflow). Add `FEC_API_KEY` as a repository secret for full fundraising
data. It doesn't run the 10-minute results job.

## Project layout

```
index.html (the only page; it carries the AdSense tag), ads.txt, css/styles.css
js/main.js, router.js, store.js (browser storage), util.js, icons.js,
   i18n.js (French/English), config.js (mail service, ticket address, donation link,
   early-vote switch)
js/components/help.js (help button), reminders.js (reminders and calendar files),
   hemicycle.js (half-circle seat charts for both parliaments), person.js (the cards of
   people elected or in office), compare.js ("Compare with my views")
js/fr/        the France section: routes, shell, store, data, map, questions, match, compare, views/
data/fr/      presidentielle-2027.json, partis.json, parlement.json, calendrier.json,
              positions.json, enjeux.json, actualites.json (the election news), maps/ (generated)
scripts/fr/   update_presidentielle.py, candidats_2027.py (hand check of who is running),
              partis.py, parlement.py, calendrier.py, positions_2027.py, build_maps_fr.py, frwiki.py,
              enjeux.py and enjeux_sources.py (the figures behind "Les grands enjeux"),
              update_news.py (the election news, every hour)
.github/workflows/  refresh.yml (the cloud refresh) and news-fr.yml (France's news when
              this computer doesn't publish it)
services/mail/ Code.gs and appsscript.json: the mail service (reminders and tickets), a
              Google Apps Script the owner deploys; data/reminders.json lists the
              elections it may send for (scripts/update_reminders.py)
js/data/      states, questions, parties, demo dataset, world (data access), holders.js (who
              holds each seat from January 2027)
js/model/     forecast.js (polling average, win probability, chamber simulation), match.js
js/lib/       map.js, charts.js, census.js (address lookup)
js/views/     one file per page group
data/races.json, control.json, status.json   every race, chamber control, refresh checks (generated)
data/offices.json   statewide offices below governor (generated)
data/congress.json  who sits in Congress, with the left-right scores that order the seats (generated by scripts/update_congress.py)
data/photos.json    candidates' photos and credits (generated by scripts/update_photos.py)
data/upcoming.json  the elections of 2027-2029 (generated by scripts/update_upcoming.py)
data/officeholders.json  statewide officers, caucuses, senators' votes (scripts/update_officeholders.py)
data/legislators/  state legislators in office, one file per state (scripts/update_legislators.py)
data/president-2028.json  the 2028 presidential field (scripts/update_president_2028.py)
data/certified.json  the states that have certified their 2026 results (scripts/research/certified_2026.py)
data/legislature/  state legislative races, one file per state (generated)
data/research/  hand-researched overlays (generated by scripts/research/*.py)
data/news.json, data/inflation.json, data/maps/   (generated)
data/cache/   page and vote caches, refresh log (local only)
scripts/      refresh_all.py, update_races.py, validate_races.py, update_news.py,
              update_inflation.py, update_congress.py, update_photos.py, build_maps.py, serve.py,
              update_results.py (results every 10 minutes after Election Day),
              publish.py (sends the new data to the live site),
              update_upcoming.py (the elections of the next three years),
              build_house_map.py (the national House district map),
              update_officeholders.py, update_legislators.py, update_president_2028.py,
              test_site.cmd (the test site at localhost:8770)
scripts/lib/  wikitables.py, elections.py (parsers), model.py (Python copy of the
              forecast), house_votes.py, fec.py, early_vote.py, legislature.py,
              results.py (election results), official_results.py (states' own counts:
              California), offices.py (statewide offices),
              wikiphotos.py (people's photos from Wikidata and Commons, both sections),
              people.py (who the people on the upcoming elections are: bio, photo, website),
              senate_votes.py (Senate roll calls from Voteview),
              cosponsors.py (positions from bills members sponsored or cosponsored),
              nominate.py (Voteview's DW-NOMINATE left-right scores, for the seat order),
              caucus_rosters.py (the caucuses' own member lists)
scripts/research/  one script per researched state, plus common.py, certified_2026.py,
              president_2028.py (the 2028 field's own platforms and statements),
              governors_sitting.py (the 14 governors whose seats weren't up in 2026) and
              governors_elected_2026.py (more positions for seven governors elected in 2026)
vendor/       d3 v7.9.0 (ISC licence)
assets/fonts/ Inter, Bricolage Grotesque, JetBrains Mono (SIL Open Font Licence)
```
