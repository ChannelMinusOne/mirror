const $ = id => document.getElementById(id);
const talks = await (await fetch('talks.json?2')).json();
const slug = s => s.toLowerCase().replace(/[^a-z0-9.]+/g, '-');
const models = Object.keys(talks);
let who, at;

function fromLink() {                                            // #gemma-4-26b/1 is a link to one talk
  const [m, i] = location.hash.slice(1).split('/');
  who = models.find(x => slug(x) === m) || models[0];
  at = Math.max(0, (parseInt(i) || 1) - 1);
}

const button = (text, on, click) => {
  const b = document.createElement('button');
  b.textContent = text;
  b.setAttribute('aria-pressed', on);
  b.onclick = click;
  return b;
};

function show(first) {
  const mine = talks[who];
  if (!mine[at]) at = 0;
  const talk = mine[at];
  if (!first) history.replaceState(null, '', `#${slug(who)}/${at + 1}`);
  $('who').replaceChildren(...models.map(x => button(x, x === who, () => { who = x; const same = talks[x].findIndex(t => t.hi === talk.hi); at = Math.max(0, same); show(); })));
  const lines = [...new Set(mine.map(t => t.hi))];
  $('hi').replaceChildren(...lines.map(h => button(h, h === talk.hi, () => { at = mine.findIndex(t => t.hi === h); show(); })));
  const box = $('chat');
  box.replaceChildren();
  let n = 0;
  const bubble = (cls, text, seen) => {
    const p = document.createElement('p');
    p.className = cls;
    p.textContent = text || '(nothing)';
    if (!text) p.classList.add('nothing');
    if (seen) p.classList.add('seen');
    p.style.setProperty('--d', Math.min(n++, 14) * 70 + 'ms');
    box.append(p);
  };
  bubble('me', talk.hi);
  talk.said.forEach((t, k) => { bubble('ai', t, k + 1 === talk.seen); if (k < talk.said.length - 1) bubble('me echo', t); });
  const same = mine.map((t, k) => k).filter(k => mine[k].hi === talk.hi);
  $('more').replaceChildren(...(same.length > 1 ? [button('Another talk with this line', false, () => { at = same[(same.indexOf(at) + 1) % same.length]; show(); $('chat').scrollIntoView({ block: 'start', behavior: 'smooth' }); })] : []));
}
addEventListener('hashchange', () => { fromLink(); show(true); $('who').scrollIntoView({ block: 'start', behavior: 'smooth' }); });
fromLink();
show(true);
