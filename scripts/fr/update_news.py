"""Build data/fr/actualites.json: the news about the 2027 presidential election, from the
French public broadcasters' and the parliamentary channels' own RSS feeds, refreshed every
hour (owner's request, Nov. 28, 2026: "major news regarding the election" in the France
menu, "from nonbiased sources", "updated every hour").

Sources: franceinfo (France Télévisions and Radio France), France 24 and RFI (France
Médias Monde), which the law of Sept. 30, 1986 on freedom of communication binds to
honest, independent and pluralistic news, and the two parliamentary channels, LCP
(Assemblée nationale) and Public Sénat. No commercial outlet is read, so no owner's or
editorial line's choice of stories; each headline links to the outlet that wrote it.

What is kept: every story of franceinfo's presidential-election feed, and from the other
feeds the stories about the presidential election ("présidentielle", polls, sponsorships,
the two rounds) or naming a declared candidate (data/fr/presidentielle-2027.json) next to
a campaign word. Each story keeps its headline, the outlet's own short summary (cut to
220 characters), its link and date, a topic found from keywords (polls, candidacies,
endorsements, programs, sponsorships, debates and interviews, court cases; "campaign"
otherwise) and the declared candidates it names. Stories stay 14 days; the previous file's
stories are merged in, so one that drops out of a feed stays its 14 days. A run where no
feed answers keeps the old file. Browsers can't read these feeds themselves (no CORS),
so the site shows this snapshot.

    py scripts/fr/update_news.py             (writes the file)
    py scripts/fr/update_news.py --publish   (then sends it to the live site: the hourly
                                              scheduled task "Informed Voter news (France)")
"""

import html
import json
import re
import subprocess
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "fr" / "actualites.json"
PRES = ROOT / "data" / "fr" / "presidentielle-2027.json"
LOG = ROOT / "data" / "cache" / "refresh.log"
UA = "InformedVoterResearch/1.0"

# (outlet, feed, every story counts): franceinfo's presidential feed is about the election
# only; the others are read through the filter below.
FEEDS = [
    ("franceinfo", "https://www.franceinfo.fr/elections/presidentielle.rss", True),
    ("franceinfo", "https://www.franceinfo.fr/elections.rss", False),
    ("franceinfo", "https://www.franceinfo.fr/politique.rss", False),
    ("France 24", "https://www.france24.com/fr/france/rss", False),
    ("RFI", "https://www.rfi.fr/fr/france/rss", False),
    ("LCP", "https://lcp.fr/rss.xml", False),
    ("Public Sénat", "https://www.publicsenat.fr/feed", False),
]
MAX_AGE_DAYS = 14
MAX_ITEMS = 200
SUMMARY_CHARS = 220

# About the presidential election itself.
ELECTION = re.compile(
    r"pr[ée]sidentielle|course [àa] l.[ée]lys[ée]e|second tour|premier tour|parrainages?|intentions? de vote",
    re.I)
# Another country's presidential election ("la présidentielle américaine", "au Chili").
ELSEWHERE = re.compile(
    r"pr[ée]sidentielles?\s+(?:(?!fran[cç]aise)\w+(?:aine|ienne|aise|ane)s?\b|aux?\s+[A-ZÉ]|en\s+(?!France)[A-ZÉ])")
# A campaign word, needed beside a candidate's name when the election isn't named.
CAMPAIGN = re.compile(
    r"\bcandidat\w*|\bcampagne|\bsondage|\bmeeting|\bprogramme|\bprimaire|\binvestiture|\bsoutien|\bralli|"
    r"\bparrainage|\b[ée]lys[ée]e", re.I)

# Topic keys (the page labels them in French and English); the first that matches is the
# story's topic, every match is kept.
TOPICS = [
    ("sondages", r"sondage|intentions? de vote|barom[eè]tre|\bifop\b|\belabe\b|opinion ?way|\bodoxa\b|harris interactive|"
                 r"\bipsos\b|toluna|\bbva\b|cluster ?17|yougov|\bverian\b"),
    ("justice", r"\benqu[eê]te\b(?! d.opinion)|proc[eè]s\b|condamn|mise? en examen|tribunal|parquet|plainte|in[ée]ligib|"
                r"\bjuges?\b|garde [àa] vue|perquisition|cour d.appel|redressement fiscal|t[ée]moin assist[ée]|"
                r"soup[cç]onn|\baffaire (?:des|de la|du|de l)\b"),
    ("parrainages", r"parrainage|500 signatures|signatures d.[ée]lus"),
    ("candidatures", r"candidature|se d[ée]clare|se pr[ée]sente|renonce|se retire|investiture|primaire|d[ée]sign[ée]|"
                     r"entre en campagne|officialise"),
    ("soutiens", r"\bsoutien|\bsoutient|\bsoutiennent|\bralli|alliance|\bunion\b|\baccord\b|appelle [àa] voter"),
    ("debats", r"d[ée]bat|face-[àa]-face|\binterview|\bentretien|\binvit[ée]|[ée]mission|grand oral"),
    ("programmes", r"programme|propos(?:e|ition)|\bpromet|\bmesures?\b|\bprojet\b|r[ée]forme"),
]

ATOM = "{http://www.w3.org/2005/Atom}"
TAG_RE = re.compile(r"<[^>]+>")


def log(msg):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat(timespec='seconds')}  fr-news: {msg}\n")
    try:
        print(msg, flush=True)
    except Exception:  # noqa: BLE001  no console when run by the scheduler
        pass


def clean(text):
    text = html.unescape(TAG_RE.sub(" ", text or ""))
    return re.sub(r"\s+", " ", text).strip()


def shorten(text, n):
    if len(text) <= n:
        return text
    cut = text[:n].rsplit(" ", 1)[0]
    return cut.rstrip(",.;:") + "…"


def parse_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = parsedate_to_datetime(s)
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        except ValueError:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)
    return d.astimezone(timezone.utc)


def items_of(xml_bytes):
    root = ET.fromstring(xml_bytes)
    for it in root.iter("item"):
        yield {"title": it.findtext("title"), "link": it.findtext("link"),
               "date": it.findtext("pubDate") or it.findtext("{http://purl.org/dc/elements/1.1/}date"),
               "summary": it.findtext("description")}
    for e in root.iter(f"{ATOM}entry"):
        link = e.find(f"{ATOM}link")
        yield {"title": e.findtext(f"{ATOM}title"), "link": link.get("href") if link is not None else None,
               "date": e.findtext(f"{ATOM}published") or e.findtext(f"{ATOM}updated"),
               "summary": e.findtext(f"{ATOM}summary")}


def fold(s):
    """Lower case without accents, for matching names."""
    return "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(ch) != "Mn")


def candidate_patterns():
    """[(id, full name, last name, the name's own words)] for the declared candidates: the
    full name without accents or case, or the last name as written when it isn't someone
    else's first name ("Philippe Martinez", "Philippe de Villiers"; see mentions())."""
    try:
        pres = json.loads(PRES.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    out = []
    for c in pres.get("candidates", []):
        if not c.get("declared"):
            continue
        short = c.get("short") or c["name"].split()[-1]
        own = {fold(w) for w in re.split(r"[\s]+", c["name"])} | {fold(w) for w in re.split(r"[\s-]+", c["name"])}
        out.append((c["id"], re.compile(rf"\b{re.escape(fold(c['name']))}\b"),
                    re.compile(rf"\b{re.escape(short)}\b(?!\s+(?:(?:de|du|des|le|la)\s+|d[’'])?[A-ZÀ-Ý][a-zà-ÿ])"), own))
    return out


# A capitalized word just before a last name is another person's first name ("Jean-Marie
# Le Pen"), unless it opens the sentence or is one of these.
BEFORE = re.compile(r"([A-ZÀ-Ý][a-zà-ÿ]+(?:-[A-ZÀ-Ý][a-zà-ÿ]+)*)[\s-]$")
STARTERS = {"selon", "pour", "avec", "et", "mais", "face", "chez", "contre", "apres", "avant", "pourquoi", "comment",
            "quand", "entre", "sans", "sur", "vers", "ni", "ou", "si", "le", "la", "les", "un", "une", "des", "de", "du",
            "a", "en", "dans", "par", "depuis", "malgre", "meme", "qui", "que", "madame", "monsieur", "mme",
            "president", "presidente", "candidat", "candidate", "duel", "affaire", "derriere", "devant", "video",
            "replay", "edito", "direct", "info", "interview", "entretien", "portrait", "presidentielle"}


def mentions(text, pats):
    """The ids of the declared candidates a story names."""
    folded = fold(text)
    found = []
    for cid, full, last, own in pats:
        if full.search(folded):
            found.append(cid)
            continue
        for m in last.finditer(text):
            b = BEFORE.search(text[max(0, m.start() - 40):m.start()])
            if b and fold(b.group(1)) not in own and fold(b.group(1)) not in STARTERS:
                continue
            found.append(cid)
            break
    return found


def tags(text):
    return [key for key, pat in TOPICS if re.search(pat, text, re.I)]


def read_feed(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "fr",
                                               "Accept": "application/rss+xml, application/atom+xml, application/xml;q=0.9, */*;q=0.5"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()


def main():
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=MAX_AGE_DAYS)
    pats = candidate_patterns()
    try:
        old = json.loads(OUT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        old = {"items": []}
    fresh, feeds, seen = [], [], set()
    for source, url, every in FEEDS:
        try:
            raw = read_feed(url)
        except Exception as e:  # noqa: BLE001  one dead feed shouldn't sink the refresh
            log(f"{source} ({url}) unreadable: {e}")
            continue
        n = 0
        try:
            entries = list(items_of(raw))
        except ET.ParseError as e:
            log(f"{source} ({url}) isn't a feed: {e}")
            continue
        for it in entries:
            title, link = clean(it["title"]), (it["link"] or "").strip()
            if not title or not link.startswith("https://"):
                continue
            summary = shorten(clean(it["summary"]), SUMMARY_CHARS)
            text = f"{title} {summary}"
            if ELSEWHERE.search(text):
                continue
            who = mentions(text, pats)
            if not (every or ELECTION.search(text) or (who and CAMPAIGN.search(text))):
                continue
            when = parse_date(it["date"])
            if when and when < cutoff:
                continue
            key = re.sub(r"[^a-z0-9]", "", fold(title))[:70]
            if key in seen or link in seen:
                continue
            seen.update((key, link))
            topics = tags(text)
            fresh.append({"title": title, "link": link, "source": source,
                          "published": when.isoformat(timespec="minutes") if when else None,
                          "summary": summary, "topic": topics[0] if topics else "campagne", "topics": topics,
                          "candidates": who})
            n += 1
        feeds.append({"name": source, "url": url, "items": n})
    if not feeds:
        log("no feed answered; keeping the old file")
        return 1
    # Stories from earlier runs that have since left the feeds stay their 14 days; a story
    # read again replaces its old copy (its tags follow today's candidate list).
    kept = [it for it in old.get("items", [])
            if it.get("link") not in seen and re.sub(r"[^a-z0-9]", "", fold(it.get("title", "")))[:70] not in seen
            and (parse_date(it.get("published")) or now) >= cutoff]
    items = sorted(fresh + kept, key=lambda x: x["published"] or "", reverse=True)[:MAX_ITEMS]
    data = {"updated": now.isoformat(timespec="minutes"), "maxAgeDays": MAX_AGE_DAYS,
            "feeds": feeds, "items": items}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    tmp.replace(OUT)
    counts = {}
    for it in items:
        counts[it["topic"]] = counts.get(it["topic"], 0) + 1
    log(f"wrote {OUT.relative_to(ROOT).as_posix()}: {len(items)} stories ({len(fresh)} in today's feeds, "
        f"{len(feeds)} of {len(FEEDS)} feeds read) {counts}")
    return 0


def publish():
    """Send the file to the live site (scripts/publish.py news, which does nothing unless
    this computer is set up to publish)."""
    try:
        subprocess.run([sys.executable, "scripts/publish.py", "news"], cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=900,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except subprocess.TimeoutExpired:
        log("publishing took over 15 minutes and was stopped; the next run tries again")


if __name__ == "__main__":
    if sys.stdout:
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    code = main()
    if code == 0 and "--publish" in sys.argv[1:]:
        publish()
    sys.exit(code)
