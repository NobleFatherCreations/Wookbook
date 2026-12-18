import html
e=html.escape
B="https://noblefathercreations.com"
fellows=[
("arghya","Arghya Bhattacharya","Adalat AI adoption playbook","Bangaluru",
 "A desk plate","One page that says what the AI does at this desk, who approved it and how to report a problem. It needs no login and opens on the clerk's own phone.",
 "The hardest step in adopting AI happens at a desk, when a clerk has to trust a tool nobody explained. The plate is locked so nobody can quietly change it, and when the policy changes the page behind every plate updates at once."),
("rose","Rose Njeri Tunguru","Open Elections Kenya","Nairobi",
 "A polling-station notice with a chip sealed inside","The published result for that station, straight from the open data.",
 "Anyone can paste a fake QR sticker over a real one. A locked chip sealed into the notice is much harder to swap, and it costs pennies a station, so any democracy can copy it."),
("rudy","Rudy Fraser","Permissioned posts on the AT Protocol","New York",
 "A wax-sealed invitation","The join page for one community-run space.",
 "Membership starts with a person, not an algorithm. Someone who belongs hands the invitation to someone they trust, and the moderator rewrites the seal when the invite changes."),
("tazin","Tazin Khan Norelius","No Clear Remedy","New York",
 "A seat card for screenings, and a desk card for a police station","The seat card opens the policy memo and a plain page on what to do if this happens to you. The desk card opens the first-response steps from the training framework.",
 "The audience leaves with the next step in a pocket, and the training is still on the desk after the officer who took it moves on."),
("violeta","Violeta Ayala","Paqarina","Bolivia and Australia",
 "A chip sewn into a dancer's costume","The community's own terms: who may record, for what, and who to ask.",
 "The terms travel with the dancer. When the community changes its rules it rewrites the cloth, so the rules live in the regalia and not on someone else's server."),
("ammara","Ammara Yasin","Euqda","London",
 "A sticker on each laptop, router and phone","That device's own page: what it depends on, where that service is based, and the one step to take if it is cut off, in Arabic and English.",
 "The reports live on a screen, but the dependencies live in the room. An office can see its risks by tapping around it."),
("delphine","delphine nyaboke","Bias Lens","Nairobi",
 "A press card, and a sticker for newsroom devices","The press card opens the Bias Lens checklist in the field. The sticker opens a short form for logging the moment an AI tool gets a local language wrong.",
 "The dataset grows from the newsroom floor, in the journalist's own words, instead of from memory a week later."),
("iara","Iara Passos","Fogo Cruzado","São Paulo",
 "An auditor's card that comes with every micro-grant","The audit guide and a one-tap form for reporting a police term the AI misread, with what it means locally.",
 "The pipeline learns regional language from the people who speak it. Where a family chooses, a memorial piece they own can open the public record in their words."),
("mathys","Mathys Rennela","emlint","Paris",
 "A small cast object for the workshop table","The tutorial for exactly that concept.",
 "Each participant keeps one. It starts on their first tutorial and later points to their first open issue, so the thing on their desk keeps pulling them back into the community."),
("valentina","Valentina Aguana Villegas","Auditing open-source investigation tools","Venezuela and Spain",
 "A sticker inside a notebook cover","A sealed note, such as a contact or a meeting point, encrypted on the chip itself. A second code opens a harmless note.",
 "If a bag is searched, the decoy opens and nobody can tell there are two. The code is open, so the framework can test it like any other tool."),
]
moz=[
("A MozFest badge you keep","Every attendee gets a badge with a chip inside. During the festival they write their own project, contact or session onto it, and it goes home with them as their card. Nothing is stored on a server."),
("A poster that answers back","A locked chip sits behind the paper of a campaign poster. One tap opens the action, and the chip is much harder to cover or fake than a QR code."),
("A piece for every Fellow","At the July kick-off each Fellow gets a piece that always opens their current work. They rewrite it as the project moves, so the cohort carries its own directory in its pockets."),
("Common Voice at the library desk","A small desk piece opens Common Voice in the local language, so a visitor can give a sentence of their voice in under a minute, with no account to create first."),
]
books=[
("The Sovereign Divine Feminine","Recovery for women, in 42 chapters.","feminine"),
("The Silence","For men in coercive relationships.","silence"),
("Playground Protectors","For children and their guardians.","children"),
("The Slow Take","Elder financial exploitation, for the adult child.","slowtake"),
("At Will","The coercive workplace.","atwill"),
("The Sacred Divide","Honor the faith and name the machinery.","faith"),
("The Loop","The machine that learns you.","loop"),
("The Long After","What happens once you have left.","longafter"),
("The Repair","For the person on the other side of it.","repair"),
("The Weighing","How to be right about people.","scale"),
("The Fractal","The architecture of control, 29 sectors wide.","fractal"),
("The Fracture","The wealth transfer, with 195 citations.","fracture"),
("The Root","Shadow work, guided.","shadowroot"),
("The Festie Codex","Festival and field harm reduction.","wook"),
("The Festie Bible","Twenty-one field guides for the festival world.","festival"),
]
tools=[
("The Pattern Decoder","335 manipulation tactics in plain words, each with a safe next step.","playbook"),
("How to Program NFC Tags","A free guide with 139 recipes.","nfc"),
("The glowing pieces","The objects themselves.","portals"),
]
building={
"arghya":"An adoption playbook for AI inside cautious public institutions, drawn from Adalat AI's work in India's courts.",
"rose":"Open Elections Kenya, finished before the 2027 election and published as an open-source blueprint other democracies can build on.",
"rudy":"Permissioned posts for the AT Protocol, with a spec, documentation and a reference implementation, so communities can run spaces they govern themselves.",
"tazin":"No Clear Remedy, which asks what restitution looks like after AI-generated image abuse, through a documentary, a policy memo, a research brief and a training framework for law enforcement.",
"violeta":"Paqarina, community-governed movement datasets, so Indigenous communities in Bolivia can own and license the movement data that embodied AI learns from.",
"ammara":"Euqda, which makes the hidden infrastructure dependencies of civil society in West Asia and North Africa visible, with a network toolkit, a legal database, and reports and threat models in Arabic and English.",
"delphine":"Bias Lens, co-designed with communities through hackathons and piloted with more than a hundred journalists.",
"iara":"Fogo Cruzado's expansion to all 27 Brazilian states with a sovereign language pipeline, and micro-grants for journalists and activists who audit what the AI gets wrong, including regional police jargon.",
"mathys":"An open-source community around emlint, grown through workshops, hackathons and calls, so more people can work with quantum software.",
"valentina":"A security audit of open-source investigation tools, including Bellingcat's Online Investigation Toolkit, with an open security framework and practical safety guidance for investigators.",
}
chips="".join(f'<a href="#{i}">{e(n.split()[0])}</a>' for i,n,*_ in fellows)
cards="".join(f'''<article class="card" id="{i}">
<p class="where">{e(loc)}</p>
<h3>{e(n)}</h3>
<p class="proj">{e(p)}</p>
<dl>
<dt>What they are building</dt><dd>{e(building[i])}</dd>
<dt>The object</dt><dd>{e(o)}.</dd>
<dt>One tap opens</dt><dd>{e(t)}</dd>
<dt>Why it helps</dt><dd>{e(w)}</dd>
</dl>
</article>''' for i,n,p,loc,o,t,w in fellows)
mozc="".join(f'<article class="card"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t,d in moz)
bl="".join(f'<li><a href="{B}/{s}"><span class="t">{e(t)}</span><span class="d">{e(d)}</span></a></li>' for t,d,s in books)
tl="".join(f'<li><a href="{B}/{s}"><span class="t">{e(t)}</span><span class="d">{e(d)}</span></a></li>' for t,d,s in tools)
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>For Mozilla: technology that answers to you</title>
<meta name="description" content="An idea for each of the 2026 Mozilla Fellows, four for Mozilla itself, and a free library. By Shae Stovell, Noble Father Creations.">
<style>
:root{{color-scheme:light dark;--bg:#fff;--alt:#f5f5f7;--ink:#1d1d1f;--soft:#6e6e73;--line:#d2d2d7;--card:#fff;--acc:#0a7d5a;--glow:#7df0c0}}
@media (prefers-color-scheme:dark){{:root{{--bg:#000;--alt:#101012;--ink:#f5f5f7;--soft:#a1a1a6;--line:#2c2c2e;--card:#1c1c1e;--acc:#5fe0ad;--glow:#5fe0ad}}}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth;scroll-padding-top:72px;-webkit-text-size-adjust:100%}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}*{{transition:none!important}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.53 -apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}}
a{{color:var(--acc);text-decoration:none}}a:hover{{text-decoration:underline}}
a:focus-visible{{outline:2px solid var(--acc);outline-offset:3px;border-radius:6px}}
.wrap{{max-width:1024px;margin:0 auto;padding:0 24px}}
nav{{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 78%,transparent);-webkit-backdrop-filter:saturate(180%) blur(20px);backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid var(--line)}}
nav .wrap{{display:flex;align-items:center;gap:16px;height:48px;overflow-x:auto;white-space:nowrap;scrollbar-width:none}}
nav .wrap::-webkit-scrollbar{{display:none}}
nav b{{font-weight:600;font-size:15px;margin-right:auto;padding-right:16px;flex:none}}
nav a{{color:var(--ink);font-size:13px;opacity:.82;padding:14px 0;flex:none}}nav a:hover{{opacity:1;text-decoration:none}}
header{{text-align:center;padding:96px 0 80px}}
.eyebrow{{color:var(--acc);font-size:17px;font-weight:600;margin:0 0 16px}}
h1{{font-size:clamp(40px,8vw,80px);line-height:1.05;letter-spacing:-.025em;font-weight:600;margin:0 auto 24px;max-width:13ch}}
.lede{{font-size:clamp(19px,2.6vw,24px);line-height:1.4;color:var(--soft);max-width:34em;margin:0 auto}}
.lede strong{{color:var(--ink);font-weight:500}}
.aside{{margin:24px 0 0;font-size:15px;color:var(--soft)}}
.orb{{width:120px;height:120px;margin:56px auto 88px;border-radius:50%;background:radial-gradient(circle at 50% 45%,#fff 0,var(--glow) 38%,color-mix(in srgb,var(--glow) 35%,transparent) 62%,transparent 72%);position:relative}}
.orb::after{{content:"";position:absolute;inset:-28px;border-radius:50%;border:1px solid color-mix(in srgb,var(--acc) 30%,transparent);box-shadow:0 0 0 22px color-mix(in srgb,var(--acc) 5%,transparent)}}
section{{padding:96px 0}}section.film{{padding:0 0 96px;text-align:center}}.film video{{width:100%;max-width:880px;aspect-ratio:16/9;border-radius:18px;background:#000;display:block;margin:0 auto}}.film .cap{{margin:16px 0 0;font-size:15px;color:var(--soft)}}section.alt{{background:var(--alt)}}
h2{{font-size:clamp(32px,5vw,48px);line-height:1.1;letter-spacing:-.02em;font-weight:600;margin:0 0 16px}}
.sub{{font-size:21px;line-height:1.4;color:var(--soft);max-width:36em;margin:0 0 48px}}
.grid{{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
.two{{grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))}}
.card{{background:var(--card);border-radius:18px;padding:32px;scroll-margin-top:120px}}
section:not(.alt) .card{{background:var(--alt)}}section:not(.alt) .chips a{{background:var(--alt)}}
.card h3{{font-size:24px;line-height:1.2;letter-spacing:-.01em;font-weight:600;margin:0 0 8px}}
.card p{{margin:0;color:var(--soft)}}
.card .where{{font-size:13px;font-weight:600;color:var(--acc);margin-bottom:8px}}
.card .proj{{font-size:17px;margin-bottom:24px}}
dl{{margin:0}}dt{{font-size:13px;font-weight:600;color:var(--soft);margin-top:16px}}dd{{margin:4px 0 0;color:var(--ink)}}
.stats{{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));margin-top:48px}}
.stats div{{border-top:1px solid var(--line);padding-top:16px}}
.stats b{{display:block;font-size:48px;line-height:1.1;letter-spacing:-.02em;font-weight:600}}
.stats span{{color:var(--soft);font-size:15px}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 32px}}
.chips a{{font-size:15px;color:var(--ink);background:var(--card);border-radius:980px;padding:10px 16px;min-height:44px;display:inline-flex;align-items:center;transition:background .2s}}
.chips a:hover{{background:color-mix(in srgb,var(--acc) 14%,var(--card));text-decoration:none}}
.note{{margin:32px 0 0;font-size:15px;color:var(--soft);max-width:44em}}
.list{{list-style:none;margin:0;padding:0;display:grid;gap:0 48px;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr))}}
.list a{{display:block;padding:16px 0;border-top:1px solid var(--line);color:var(--ink)}}
.list a:hover{{text-decoration:none}}.list a:hover .t{{color:var(--acc)}}
.list .t{{display:block;font-weight:600;transition:color .2s}}.list .d{{display:block;color:var(--soft);font-size:15px}}
h4{{font-size:21px;font-weight:600;margin:48px 0 8px}}
.steps{{counter-reset:s;list-style:none;padding:0;margin:48px 0 0;display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))}}
.steps li{{counter-increment:s;border-top:1px solid var(--line);padding-top:16px;color:var(--soft)}}
.steps li::before{{content:counter(s);display:block;font-size:13px;font-weight:600;color:var(--acc);margin-bottom:8px}}
.steps b{{display:block;color:var(--ink);font-size:19px;font-weight:600;margin-bottom:4px}}
footer{{padding:64px 0 96px;color:var(--soft);font-size:15px;border-top:1px solid var(--line)}}
footer p{{margin:0 0 8px;max-width:44em}}footer .big{{font-size:24px;line-height:1.3;color:var(--ink);font-weight:600;letter-spacing:-.01em;margin-bottom:24px}}
@media (max-width:600px){{nav b{{display:none}}nav .wrap{{justify-content:space-between;gap:20px}}header{{padding:64px 0 56px}}section{{padding:64px 0}}.card{{padding:24px}}.sub{{font-size:19px;margin-bottom:32px}}}}
</style>
</head>
<body>
<nav aria-label="Sections"><div class="wrap"><b>Noble Father Creations</b><a href="#idea">The idea</a><a href="#fellows">For the Fellows</a><a href="#mozilla">For Mozilla</a><a href="#library">Free library</a><a href="#about">About</a></div></nav>

<header><div class="wrap">
<div class="orb" aria-hidden="true"></div>
<p class="eyebrow">For the Mozilla Foundation Fellowships team</p>
<h1>Technology that answers to you.</h1>
<p class="lede">A chip inside any object can carry whatever its owner needs and change whenever they say. <strong>This page shows what that could do for each of the ten 2026 Fellows, and for Mozilla itself.</strong></p>
<p class="aside">Yes, this is the real address.</p>
</div></header>

<section class="film" id="film"><div class="wrap">
<video controls playsinline preload="metadata" aria-label="A short introduction from Shae Stovell">
<source src="https://noblefathercreations.com/foshizzlemozilla/intro.mp4" type="video/mp4">
<source src="intro.mp4" type="video/mp4">
</video>
<p class="cap">A short hello, and one object rewritten on camera.</p>
</div></section>

<section class="alt" id="idea"><div class="wrap">
<h2>The idea</h2>
<p class="sub">A small NFC chip costs a few cents and needs no battery. I seal one inside an ordinary object, and a phone reads it with a tap.</p>
<div class="grid">
<article class="card"><h3>Any object</h3><p>A pendant, a wax seal, a desk plate, a coat tag or a sticker. Many of mine glow in the dark, so they can be found at night.</p></article>
<article class="card"><h3>Only its owner decides</h3><p>There is no account to lose, no subscription to cancel and no company in the middle. The owner chooses what it carries.</p></article>
<article class="card"><h3>Rewritten in a minute</h3><p>When life changes, the owner taps the object with a phone and writes something new. The same piece can hold a recipe this year and a medical card the next.</p></article>
</div>
<ol class="steps">
<li><b>Name the obstacle</b>A person, a shelter, a cafe or a court says what is getting in the way.</li>
<li><b>Choose what the tap opens</b>It can be the words themselves, a contact, a page, a voice recording or an encrypted note.</li>
<li><b>Hand it over</b>The object belongs to them from then on, and nothing reports back to me.</li>
</ol>
<div class="stats">
<div><b>15</b><span>free books on how control works</span></div>
<div><b>335</b><span>manipulation tactics decoded</span></div>
<div><b>139</b><span>free NFC recipes</span></div>
<div><b>1,000+</b><span>people carrying a piece I made</span></div>
</div>
</div></section>

<section id="fellows"><div class="wrap">
<h2>One idea for each 2026 Fellow</h2>
<p class="sub">I read each Fellow's public project description and asked one question: where would it help to put this work in someone's hand?</p>
<div class="chips" aria-label="Jump to a Fellow">{chips}</div>
<div class="grid two">{cards}</div>
<p class="note">These are designs, offered as gifts with no strings. No Fellow asked for them or endorses them, and each one uses only what the Fellow has published about their project. If any of them is useful, I would be glad to build it.</p>
</div></section>

<section class="alt" id="mozilla"><div class="wrap">
<h2>Four ideas for Mozilla itself</h2>
<p class="sub">Mozilla already argues that people should control their technology. These put that argument in people's hands.</p>
<div class="grid two">{mozc}</div>
</div></section>

<section id="library"><div class="wrap">
<h2>The free library</h2>
<p class="sub">I wrote these after surviving narcissistic abuse. Every one is free to read, with no login.</p>
<ul class="list">{bl}</ul>
<h4>Tools</h4>
<ul class="list">{tl}</ul>
</div></section>

<footer id="about"><div class="wrap">
<p class="big">I'm Shae Stovell. I made all of this alone, and I would rather not keep doing it alone.</p>
<p>Noble Father Creations is one person in small-town Wisconsin: a single father of four who writes free books about manipulation and makes objects that answer only to their owner.</p>
<p>This page and every page on my site use no tracking and no cookies. <a href="{B}">noblefathercreations.com</a></p>
</div></footer>
<script>
{{const f=document.getElementById('film'),v=f&&f.querySelector('video');if(v){{const last=v.querySelector('source:last-of-type');last.addEventListener('error',()=>f.remove());}}}}
</script>
</body>
</html>
'''
open('/home/user/Wookbook/docs/mozilla/foshizzlemozilla/index.html','w').write(page)
print(len(page))
