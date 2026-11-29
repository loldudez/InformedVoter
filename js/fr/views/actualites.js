// "L'actualité de l'élection" (owner's request, Nov. 28, 2026): the news about the 2027
// presidential election from the public broadcasters (franceinfo, France 24, RFI) and the
// parliamentary channels (LCP, Public Sénat), refreshed every hour by
// scripts/fr/update_news.py (data/fr/actualites.json). Headlines and summaries are the
// outlets' own, in French, and link to them; topics and names are found by keywords.

import { html, raw, fetchJSON, fmtDate, timeAgo } from '../../util.js';
import { icon } from '../../icons.js';
import { L } from '../../i18n.js';
import { loadPres, candById } from '../data.js';

// The file changes every hour: it is read again after ten minutes, with the hour in the
// address so no cache serves an older copy.
let cache = null;
async function loadNews() {
  if (cache && Date.now() - cache.at < 10 * 60e3) return cache.data;
  const data = await fetchJSON(`data/fr/actualites.json?h=${Math.floor(Date.now() / 36e5)}`);
  cache = { at: Date.now(), data };
  return data;
}

// The builder's topic keys, in the order the filters show them.
const TOPICS = () => [
  ['sondages', L('Sondages', 'Polls')],
  ['candidatures', L('Candidatures', 'Candidacies')],
  ['soutiens', L('Soutiens et alliances', 'Endorsements and alliances')],
  ['programmes', L('Programmes', 'Programs')],
  ['parrainages', L('Parrainages', 'Sponsorships')],
  ['debats', L('Débats et entretiens', 'Debates and interviews')],
  ['justice', L('Affaires et justice', 'Investigations and courts')],
  ['campagne', L('Campagne', 'Campaign')],
];
const OUTLETS = () => ({
  franceinfo: L('franceinfo (France Télévisions et Radio France)', 'franceinfo (France Télévisions and Radio France)'),
  'France 24': L('France 24 (France Médias Monde)', 'France 24 (France Médias Monde)'),
  RFI: L('RFI (France Médias Monde)', 'RFI (France Médias Monde)'),
  LCP: L('LCP, la chaîne de l’Assemblée nationale', 'LCP, the National Assembly’s channel'),
  'Public Sénat': L('Public Sénat, la chaîne du Sénat', 'Public Sénat, the Senate’s channel'),
});
const LAW = 'https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000512205';

export const actualites = {
  title: () => L('L’actualité de l’élection', 'Major election news'),
  async render(ctx) {
    let news = null;
    try { news = await loadNews(); } catch { news = null; }
    const pres = await loadPres();
    if (!news) {
      return html`<div class="wrap page"><div class="empty">${icon.news()}<h3>${L('Les actualités ne sont pas disponibles', 'The news isn’t available')}</h3><p>${L('Lancez', 'Run')} <code>scripts/fr/update_news.py</code> ${L('pour récupérer les derniers titres.', 'to fetch the latest headlines.')}</p></div></div>`;
    }
    const q = ctx.query;
    const topics = TOPICS();
    const topic = topics.some(([k]) => k === q.theme) ? q.theme : null;
    const outlets = [...new Set(news.feeds.map((f) => f.name))];
    const source = outlets.includes(q.source) ? q.source : null;
    // Declared candidates the stories name, the most named first.
    const named = new Map();
    for (const it of news.items) for (const id of it.candidates || []) named.set(id, (named.get(id) || 0) + 1);
    const people = [...named].map(([id, n]) => ({ c: candById(pres, id), n })).filter((x) => x.c?.declared)
      .sort((a, b) => b.n - a.n || a.c.name.localeCompare(b.c.name, 'fr'));
    const who = people.some((x) => x.c.id === q.candidat) ? q.candidat : null;
    const items = news.items.filter((it) => (!topic || it.topic === topic || (it.topics || []).includes(topic))
      && (!source || it.source === source) && (!who || (it.candidates || []).includes(who)));
    const link = (k, v) => {
      const p = new URLSearchParams({ ...(topic && { theme: topic }), ...(source && { source }), ...(who && { candidat: who }) });
      if (p.get(k) === v) p.delete(k); else p.set(k, v);
      return `#/fr/actualites${p.toString() ? `?${p}` : ''}`;
    };
    const chip = (k, v, cur, label, n) => html`<a class="chip" href="${link(k, v)}" ${raw(cur === v ? 'aria-current="page" style="background:var(--text-1);color:var(--bg);border-color:var(--text-1)"' : '')}>${label}${n != null ? html` <span class="faint">${n}</span>` : ''}</a>`;
    const count = (pred) => news.items.filter(pred).length;
    const topicName = new Map(topics);
    const sourceNames = news.feeds.map((f) => f.name).filter((n, i, a) => a.indexOf(n) === i);
    return html`<div class="wrap page stack">
      <nav class="crumbs"><a href="#/fr">${L('France', 'France')}</a><span>/</span><span>${L('L’actualité de l’élection', 'Election news')}</span></nav>
      <div><div class="eyebrow">${L('Présidentielle 2027', '2027 presidential election')}</div>
        <h1 style="margin:6px 0 8px">${L('L’actualité de l’élection', 'Major news regarding the election')}</h1>
        <p class="muted" style="margin:0">${L(
          `Les titres sur la présidentielle des médias publics : le service public de l’audiovisuel, que la loi oblige à l’honnêteté, à l’indépendance et au pluralisme de l’information, et les chaînes parlementaires. Mis à jour toutes les heures ; dernière mise à jour ${timeAgo(news.updated)} (${fmtDate(news.updated)}).`,
          `Headlines about the presidential election from France’s public media: the public broadcasters, which the law requires to provide honest, independent and pluralistic news, and the parliamentary channels. Updated every hour; last updated ${timeAgo(news.updated)} (${fmtDate(news.updated)}).`,
        )}</p></div>
      <div class="stack-sm">
        <div class="filters" role="group" aria-label="${L('Thème', 'Topic')}"><span class="eyebrow">${L('Thème', 'Topic')}</span>${topics.filter(([k]) => count((it) => it.topic === k || (it.topics || []).includes(k))).map(([k, label]) => chip('theme', k, topic, label, count((it) => it.topic === k || (it.topics || []).includes(k))))}</div>
        ${people.length ? html`<div class="filters" role="group" aria-label="${L('Candidat', 'Candidate')}"><span class="eyebrow">${L('Candidatures', 'Candidates')}</span>${people.map(({ c, n }) => chip('candidat', c.id, who, c.name, n))}</div>` : ''}
        <div class="filters" role="group" aria-label="${L('Média', 'Outlet')}"><span class="eyebrow">${L('Média', 'Outlet')}</span>${outlets.map((o) => chip('source', o, source, o, count((it) => it.source === o)))}</div>
      </div>
      <p class="small muted" style="margin:0">${items.length === 1 ? L('1 article', '1 story') : L(`${items.length} articles, du plus récent au plus ancien`, `${items.length} stories, newest first`)}${topic || source || who ? html` · <a href="#/fr/actualites">${L('tout afficher', 'show all')}</a>` : ''}</p>
      <div class="news-list">${items.length ? items.map((it) => html`<article class="news-item">
        <div class="news-meta"><span class="src">${it.source}</span><span>${it.published ? timeAgo(it.published) : ''}</span><span class="topic-tag">${topicName.get(it.topic) || it.topic}</span>${(it.candidates || []).slice(0, 4).map((id) => { const c = candById(pres, id); return c ? html`<a class="topic-tag" href="#/fr/candidat/${c.id}">${c.name}</a>` : ''; })}</div>
        <a class="headline" href="${it.link}" target="_blank" rel="noopener noreferrer" lang="fr">${it.title}</a>
        ${it.summary ? html`<p class="small muted" style="margin:0" lang="fr">${it.summary}</p>` : ''}
      </article>`) : html`<div class="empty">${L('Aucun article ne correspond à ces filtres.', 'No stories match these filters.')}</div>`}</div>
      <div class="card stack-sm">
        <h2 style="margin:0;font-size:18px">${L('D’où viennent ces titres', 'Where these headlines come from')}</h2>
        <ul class="small" style="margin:0">${sourceNames.map((n) => html`<li>${OUTLETS()[n] || n} : ${news.feeds.filter((f) => f.name === n).map((f, i) => html`${i ? ', ' : ''}<a href="${f.url}" target="_blank" rel="noopener noreferrer">${L('flux RSS', 'RSS feed')}</a>`)}</li>`)}</ul>
        <p class="small muted" style="margin:0">${raw(L(
          html`Aucun média n’est neutre en tout, mais ceux-ci n’appartiennent pas à un groupe privé : France Télévisions, Radio France et France Médias Monde sont tenus par la <a href="${LAW}" target="_blank" rel="noopener noreferrer">loi du 30 septembre 1986</a> à l’honnêteté, à l’indépendance et au pluralisme de l’information, et LCP et Public Sénat sont les chaînes de l’Assemblée nationale et du Sénat. Le site ne choisit ni ne réécrit les articles : il garde ceux qui parlent de la présidentielle, avec le titre et le résumé du média, pendant ${news.maxAgeDays || 14} jours.`,
          html`No outlet is neutral in everything, but these belong to no private group: France Télévisions, Radio France and France Médias Monde are bound by the <a href="${LAW}" target="_blank" rel="noopener noreferrer">law of Sept. 30, 1986</a> to honest, independent and pluralistic news, and LCP and Public Sénat are the National Assembly’s and the Senate’s channels. The site neither picks nor rewrites stories: it keeps those about the presidential election, with the outlet’s own headline and summary, for ${news.maxAgeDays || 14} days.`,
        ))}</p>
        <p class="tiny faint" style="margin:0">${L('Les thèmes et les noms des candidats sont repérés automatiquement d’après des mots-clés et peuvent être faux. Les titres et résumés restent en français, tels que les médias les publient.', 'Topics and candidates’ names are found automatically from keywords and can be wrong. Headlines and summaries stay in French, as the outlets publish them.')}</p>
      </div>
    </div>`;
  },
};
