#!/usr/bin/env python3
"""Builds index.html for /foshizzlemozilla. Run from anywhere: python3 build-page.py
One self-contained file: no external requests, no storage, no tracking."""
import html, os, json
e = html.escape
B = "https://noblefathercreations.com"
HERE = os.path.dirname(os.path.abspath(__file__))

# id, name, project, place, what they are building, the piece, the moment, why it helps, phone title, phone rows
fellows = [
("arghya", "Arghya Bhattacharya", "Adalat AI adoption playbook", "Bengaluru",
 "An adoption playbook for AI inside cautious public institutions, drawn from Adalat AI's work in India's courts.",
 "A desk plate with a locked chip",
 "A court clerk sits down at a desk where a new AI tool arrived last week. She was not in the meeting that approved it, and nobody has explained it to her. She taps the plate on the desk with her own phone. One page opens, in her language: what the tool does at this desk, what it does not do, who signed off on it, and who to tell when it gets something wrong.",
 "A playbook can win every meeting and still lose at the desk, where one person decides whether to trust the tool in front of them. The plate puts the playbook's hardest chapter in the room where it is needed. The chip is locked, so nobody can quietly swap what it says. It points to a page the institution controls, so one update reaches every desk on the same day. It needs no login, no app and no training session.",
 "At this desk", ["What the AI does here", "What it does not do", "Who approved it", "Report a problem"]),
("rose", "Rose Njeri Tunguru", "Open Elections Kenya", "Nairobi",
 "Open Elections Kenya, finished before the 2027 election and published as an open-source blueprint other democracies can build on.",
 "A polling-station notice with a chip sealed inside",
 "The count is finished and the result form is posted on the wall. A voter holds a phone to the notice beside it. The published result for this exact station opens, drawn from the open data, and she compares it with the paper in front of her. If the two disagree, the same page tells her where to report it.",
 "Open data only protects an election when ordinary people can reach it at the moment it matters. A printed QR code can be covered by a fake in seconds. A chip sealed inside the notice and locked is far harder to swap, and it costs pennies a station. That makes it a natural page in the blueprint: any democracy that copies the software can copy the notice too.",
 "This polling station", ["The published result", "Compare with the posted form", "Where the data comes from", "Report a mismatch"]),
("rudy", "Rudy Fraser", "Permissioned posts on the AT Protocol", "New York",
 "Permissioned posts for the AT Protocol, with a spec, documentation and a reference implementation, so communities can run spaces they govern themselves.",
 "A wax-sealed invitation",
 "A moderator presses a wax seal onto an envelope and hands it to someone she trusts. He taps the seal with his phone, and the join page for that one space opens. No feed recommended him and no algorithm ranked him. A person who already belongs vouched for him by hand.",
 "A space that governs itself needs a front door that matches its values. The seal makes joining a human act: one member, one invitation, one handshake. The moderator can rewrite the seal when the invitation changes, or retire it altogether. For the reference implementation it is also a demonstration people remember, because they can watch a permission pass from one hand to another.",
 "You have been invited", ["A space run by its members", "Who invited you", "Read the house rules", "Join"]),
("tazin", "Tazin Khan Norelius", "No Clear Remedy", "New York",
 "No Clear Remedy, which asks what restitution looks like after AI-generated image abuse, through a documentary, a policy memo, a research brief and a training framework for law enforcement.",
 "A seat card for screenings, and a desk card for a police station",
 "The credits roll and the lights come up. On every seat is a card. One tap opens the policy memo, and beside it a plain page for anyone in the room this has happened to: what to save tonight, who can help, and what the law currently offers. Weeks later, at a police front desk, a second card opens the first-response steps from the training framework.",
 "A documentary moves a room for an evening. The seat card sends the next step home in a pocket, for the policymaker and the survivor alike. The desk card keeps the training in the building after the officer who took it has moved on. For a survivor who needs privacy, the same idea fits inside a piece of jewellery, which is the work I know best.",
 "If this happened to you", ["What to save tonight", "Who can help", "What the law offers today", "Read the policy memo"]),
("violeta", "Violeta Ayala", "Paqarina", "Bolivia and Australia",
 "Paqarina: community-governed movement datasets, so Indigenous communities in Bolivia can own and license the movement data that embodied AI learns from.",
 "A chip sewn into a dancer's costume",
 "Before a camera rolls, the crew taps the hem of the dancer's costume. The community's own terms open: who may record this dance, for what purpose, what a licence allows, and who to ask. The dancer does not have to explain anything or carry any paperwork. The answer is already in the cloth.",
 "Movement data begins in a body, wearing regalia a community made. Paqarina gives the community ownership of the dataset. The chip gives the same ownership a place at the moment of recording, attached to the costume itself. When the community changes its rules, it rewrites the cloth. The terms travel with the dance to any festival, studio or lab, and they never sit on someone else's server.",
 "Before you record", ["Who may record this dance", "What the licence allows", "Who to ask", "The community's terms"]),
("ammara", "Ammara Yasin", "Euqda", "London",
 "Euqda, which makes the hidden infrastructure dependencies of civil society in West Asia and North Africa visible, with a network toolkit, a legal database, and reports and threat models in Arabic and English.",
 "A sticker on each laptop, router and phone",
 "An office manager walks around the room with her phone. She taps the router, then the shared laptop, then the director's handset. Each one opens its own page: which services this device depends on, where those services are based, and the one step to take first if they are cut off. She reads it in Arabic. Her colleague reads it in English.",
 "A threat model usually lives in a report, while the dependencies live in the room. The stickers turn the report into a walk any staff member can take without technical training. On the day a service is withdrawn, the first step is already on the device that just stopped working. The stickers cost cents, and the office rewrites them as its setup changes.",
 "This router", ["What it depends on", "Where that service is based", "If it is cut off, do this first", "العربية  |  English"]),
("delphine", "delphine nyaboke", "Bias Lens", "Nairobi",
 "Bias Lens, co-designed with communities through hackathons and piloted with more than a hundred journalists.",
 "A press card, and a sticker for newsroom devices",
 "A reporter in the field runs an interview through an AI tool, and it gets a local phrase badly wrong. She taps the press card on her lanyard. A short form opens, and in twenty seconds she has logged what the tool said, what the speaker meant, and where it happened. Back in the newsroom, a sticker on the shared computer opens the same form.",
 "Bias is easiest to record in the moment it appears and hardest to recall a week later. The card puts the Bias Lens checklist and the logging form within reach of every journalist in the pilot, in their own words. At a hackathon, participants can program their own cards in a minute, so the people the tool is designed with also shape how it is carried.",
 "Bias Lens", ["Field checklist", "Log what the AI got wrong", "What the speaker meant", "Takes twenty seconds"]),
("iara", "Iara Passos", "Fogo Cruzado", "São Paulo",
 "Fogo Cruzado's expansion to all 27 Brazilian states with a sovereign language pipeline, and micro-grants for journalists and activists who audit what the AI gets wrong, including regional police jargon.",
 "An auditor's card that arrives with every micro-grant",
 "A micro-grant arrives, and with it a card. An auditor far from São Paulo is reading a police report where the AI has misread a local term. She taps the card. The audit guide opens, with a one-screen form: the term, what it means here, and where she saw it. Her correction goes straight to Fogo Cruzado's own pipeline.",
 "Twenty-seven states means twenty-seven vocabularies, and the people who know them are the grantees. The card makes every one of them a contributor from the first day, with no account to set up and nothing to install. The pipeline learns regional language from the people who speak it, which is what makes it sovereign in practice as well as in name.",
 "Audit guide", ["Report a misread term", "What it means locally", "Where you saw it", "Sent to Fogo Cruzado only"]),
("mathys", "Mathys Rennela", "emlint", "Paris",
 "An open-source community around emlint, grown through workshops, hackathons and calls, so more people can work with quantum software.",
 "A small glowing piece for the workshop table",
 "At the start of a workshop, each participant picks up a small glowing piece. A tap opens the tutorial for exactly the concept on the table. At the end of the day they rewrite it themselves, so it points to their first open issue. It goes home in a pocket and ends up beside a keyboard.",
 "Communities grow when people come back. A link in a chat scrolls away by evening, while an object on a desk is still there next month. Rewriting the piece is also a first small act of contribution, done with their own hands. A year later the same piece can open the next community call or the pull request they are proudest of.",
 "emlint workshop", ["Today's tutorial", "Your first open issue", "Next community call", "Rewrite this piece"]),
("valentina", "Valentina Aguana Villegas", "Auditing open-source investigation tools", "Venezuela and Spain",
 "A security audit of open-source investigation tools, including Bellingcat's Online Investigation Toolkit, with an open security framework and practical safety guidance for investigators.",
 "A sticker inside a notebook cover, holding a short note",
 "An investigator crosses a border with an ordinary notebook. Inside the cover is a sticker. Written on it, in words only she understands, are a contact and a meeting point. To a border officer it is a notebook. Nobody knows there is anything to scan, so nobody scans it.",
 "This is the idea I would most like her to attack. Hiding works only while nobody knows to look, and a tool that asks people to trust it with their safety should be tested by someone who does that for a living. Her framework is the right test, and whatever she finds, I will publish.",
 "Notebook", ["A contact", "A meeting point", "In words only she understands", "Nobody knows to scan it"]),
]

notes = {
"arghya": (
 "I read what Mozilla published about your adoption playbook, and one idea in it stuck with me: a tool can win every meeting and still lose at the desk, where one clerk decides whether to trust it.",
 "A small plate on the clerk's desk, with a chip inside. She taps it with her own phone and a page opens in her language: what the AI does at this desk, what it doesn't do, who approved it, and who to tell when it gets something wrong.",
 "The chip is locked, so nobody can quietly change what it says, and it points to a page you control, so one update reaches every desk on the same day. There is no login, no app and no training session. You will know far better than I do what that page should say. I would just like to make the plate.",
 "If you want one, I'll make a first plate and send it."),
"rose": (
 "Open Elections Kenya is meant to be copied by other democracies, so I thought about the last few feet between your open data and a voter standing in front of a wall.",
 "A chip sealed inside the polling-station notice. After the count, a voter holds her phone to the notice and the published result for that exact station opens, drawn from your open data. She compares it with the form posted beside it. If the two disagree, the same page tells her where to report it.",
 "A printed QR code can be covered by a fake sticker in seconds. A locked chip sealed inside the notice is much harder to swap, and it costs pennies a station, so any country that copies your blueprint can copy the notice too.",
 "I'd be glad to make a few for a pilot, whenever it suits you."),
"rudy": (
 "A community that governs its own space still needs a front door. Reading about permissioned posts for the AT Protocol, I kept thinking about invitations.",
 "A wax-sealed invitation. A moderator presses the seal onto an envelope and hands it to someone she trusts. He taps the seal with his phone and the join page for that one space opens. No feed recommended him and no algorithm ranked him. A person who already belongs vouched for him by hand.",
 "The moderator can rewrite the seal when the invitation changes, or retire it. For your reference implementation it is also a demo people remember, because they can watch a permission pass from one hand to another.",
 "If it is useful, I'll seal a set for your next community call."),
"tazin": (
 "No Clear Remedy has to work in a screening room and at a police front desk, and I wanted to help it travel between the two. I came up with two pieces, one for each.",
 "A card on every seat at a screening. One tap opens the policy memo, and beside it a plain page for anyone in the room this has happened to: what to save tonight, who can help, and what the law currently offers. Later, a second card sits on the front desk of a police station and opens the first-response steps from your training framework.",
 "A film moves a room for one evening. The seat card sends the next step home in a pocket, for the policymaker and the survivor alike. The desk card keeps the training in the building after the officer who took it has moved on. For a survivor who needs privacy, the same idea fits inside a piece of jewellery, which is the work I know best.",
 "Tell me which screening comes first and I'll have the cards made."),
"violeta": (
 "Paqarina gives Indigenous communities in Bolivia ownership of the movement data that embodied AI learns from. I wondered what that ownership looks like at the exact moment a camera turns on.",
 "A chip sewn into the hem of a dancer's costume. Before a camera rolls, the crew taps it and the community's own terms open: who may record this dance, for what, what a licence allows, and who to ask. The dancer does not have to explain anything or carry any paperwork. The answer is already in the cloth.",
 "The terms travel with the dancer to any festival, studio or lab. When the community changes its rules, it rewrites the cloth. Nothing sits on someone else's server. I would only ever make this with the community's say-so, and the words on it would be theirs, not mine.",
 "If the community is interested, I'd start with one costume and one conversation."),
"ammara": (
 "Euqda makes the hidden dependencies of civil society in West Asia and North Africa visible. Your threat models live in reports. The dependencies live in the room, so I came up with a way to connect the two.",
 "A sticker on each laptop, router and phone. An office manager walks around with her phone and taps each one. Every device opens its own page: which services it depends on, where those services are based, and the first step to take if they are cut off. She reads it in Arabic. Her colleague reads it in English.",
 "The report becomes a walk any staff member can take without technical training. On the day a service is withdrawn, the first step is already on the device that just stopped working. The stickers cost cents, and the office rewrites them as its setup changes.",
 "If it helps, I'll make a set for one office and you can tell me what's wrong with it."),
"delphine": (
 "Bias Lens grew out of hackathons with communities and a pilot with more than a hundred journalists. Bias is easiest to record in the moment and hardest to remember a week later, so I looked for a way to catch it as it happens.",
 "A press card with a chip inside. A reporter in the field runs an interview through an AI tool and it gets a local phrase badly wrong. She taps the card on her lanyard and a short form opens. In twenty seconds she has logged what the tool said, what the speaker meant, and where it happened. A sticker on the shared newsroom computer opens the same form.",
 "The checklist and the logging form sit within reach of every journalist in the pilot, in their own words. At a hackathon, participants can program their own cards in a minute, so the people you build with also shape how it is carried.",
 "I'd be glad to make a batch for the next pilot."),
"iara": (
 "Fogo Cruzado is going to all 27 states, and an AI that reads police reports has to learn 27 ways of talking. The people who know those words are the grantees you are already funding.",
 "A card that arrives with every micro-grant. An auditor far from São Paulo is reading a police report where the AI has misread a local term. She taps the card and a one-screen form opens: the term, what it means here, and where she saw it. Her correction goes straight to your pipeline.",
 "Twenty-seven states means twenty-seven vocabularies, and the people who know them are your grantees. The card makes each of them a contributor from the first day, with no account to set up and nothing to install. That is how a language pipeline becomes sovereign in practice as well as in name.",
 "If you like it, I'll make the first batch to go out with the next round of grants."),
"mathys": (
 "I read about the open-source community you are growing around emlint, through workshops, hackathons and calls. A link in a chat scrolls away by evening, so here is something that doesn't.",
 "A small glowing piece for the workshop table. At the start of the day each participant picks one up, and a tap opens the tutorial for exactly the concept on the table. At the end of the day they rewrite it themselves so it points to their first open issue. It goes home in a pocket and ends up beside a keyboard.",
 "An object on a desk is still there next month. Rewriting it is also a first small act of contribution, done with their own hands. A year later the same piece can open the next community call, or the pull request they are proudest of.",
 "I'll make a set for your next workshop if you'd like."),
"valentina": (
 "I read about your security audit of open-source investigation tools, including Bellingcat's toolkit. This one is a request as much as an idea.",
 "A sticker inside a notebook cover, holding a short note: a contact and a meeting point, in words only the investigator understands. To a border officer it is a notebook. Nobody knows there is anything to scan, so nobody scans it.",
 "The chip needs no battery, no app and no account, so there is nothing on her phone to find. The honest part is that hiding works only while nobody knows to look. A tool that asks people to trust it with their safety should be tested by someone who does that for a living, and your framework is the right test. Whatever you find, I will publish.",
 "I'd be grateful if you attacked it."),
}

moz = [
("A MozFest badge you keep",
 "I would like every attendee to arrive to a badge with a chip inside. At a table near the door they write whatever they like onto it in under a minute: their project, their contact, the session they are running. For three days it is their introduction. On the fourth day it is still theirs, and they can rewrite it for the rest of its life.",
 "How NFC helps: conference badges usually send data to an organiser. This one stores nothing anywhere except in the attendee's hand, so a festival about who controls technology gets to hand every guest a small, working answer."),
("A poster that answers back",
 "Your wildposting already puts arguments on walls. I would put a locked chip behind the paper of each poster. Someone walking past holds up a phone and the poster answers: the action to take, the story behind the line, or a recording of it read aloud.",
 "How NFC helps: a QR code can be covered by a fake in seconds, and it tells everyone it is there. A chip behind the paper is far harder to tamper with, and it turns a wall into a conversation. The stunt becomes a campaign people can act on while they are still standing in front of it."),
("A piece for every Fellow",
 "At the July kick-off I would hand each Fellow a piece made for their project. One tap opens their current work. As the project moves, they rewrite it themselves, and by the end of the year the cohort carries its own living directory in its pockets.",
 "How NFC helps: Fellows spend a year explaining difficult work to funders, journalists and strangers. A piece that opens the newest version, with no card to reprint and no link gone stale, is a small daily kindness. I will make them at my own bench and bring my portable studio to every gathering."),
("Common Voice at the library desk",
 "A small glowing piece sits on the front desk of a public library. A visitor taps it and Common Voice opens in the local language. In under a minute they have given a sentence of their voice, with nothing to install.",
 "How NFC helps: Common Voice grows when contributing is easy for people who would never go looking for it, and libraries already serve every language in a town. One piece per desk costs less than a cup of coffee, and a librarian can repoint it to a new language whenever they choose."),
]

uses = [
("A coat", "It tells whoever finds a man with dementia his first name and who to call, and nothing more."),
("A jar", "It says what is inside, out loud, for a neighbour who cannot see the label."),
("A care-home door", "It tells the night staff what calms the woman who lives there."),
("A cafe table", "It carries today's menu and allergens, changed by the owner each morning."),
("A clinic card", "It opens directions and instructions in the patient's own language."),
("A lunchbox", "It opens the allergy plan for whoever is serving lunch."),
("A recovery coin", "It opens a sponsor's number and tonight's meeting."),
("A boiler", "It carries its own repair history for the next person who opens the panel."),
("A painting", "It plays the artist's voice explaining why they made it."),
("A festival lanyard", "It opens the harm-reduction guide and the way to the medic tent."),
("A pet's collar", "It opens the way home and the vet's number."),
("A library desk", "It opens the card sign-up in six languages."),
("A farm stand", "It lists what was picked this morning."),
("A luggage tag", "It opens a contact without printing an address on the outside."),
("A memorial", "It carries a life story in the family's own words."),
("A guitar pick", "It opens the new record."),
("A classroom model", "It opens the lesson that goes with it."),
("Yours", "Name the obstacle. I will program the answer while we talk."),
]

books = [
("The Sovereign Divine Feminine", "Recovery for women, in 42 chapters.", "feminine"),
("The Silence", "For men in coercive relationships.", "silence"),
("Playground Protectors", "For children and their guardians.", "children"),
("The Slow Take", "Elder financial exploitation, for the adult child.", "slowtake"),
("At Will", "The coercive workplace.", "atwill"),
("The Sacred Divide", "Honor the faith and name the machinery.", "faith"),
("The Loop", "The machine that learns you.", "loop"),
("The Long After", "What happens once you have left.", "longafter"),
("The Repair", "For the person on the other side of it.", "repair"),
("The Weighing", "How to be right about people.", "scale"),
("The Fractal", "The architecture of control, 29 sectors wide.", "fractal"),
("The Fracture", "The wealth transfer, with 195 citations.", "fracture"),
("The Root", "Shadow work, guided.", "shadowroot"),
("The Festie Codex", "Festival and field harm reduction.", "wook"),
("The Festie Bible", "Twenty-one field guides for the festival world.", "festival"),
]
groups = [
("If you are living it", "Written for the person inside it, and for the people around them.", [
 ("The Sovereign Divine Feminine", "Recovery for women, in 42 chapters.", "feminine"),
 ("The Silence", "For men in coercive relationships.", "silence"),
 ("Playground Protectors", "For children and their guardians.", "children"),
 ("The Slow Take", "Elder financial exploitation, for the adult child.", "slowtake"),
 ("At Will", "The coercive workplace.", "atwill")]),
("How control works", "The machinery, laid out so it can be seen.", [
 ("The Fractal", "The architecture of control, 29 sectors wide.", "fractal"),
 ("The Fracture", "The wealth transfer, with 195 citations.", "fracture"),
 ("The Loop", "The machine that learns you.", "loop"),
 ("The Weighing", "How to be right about people.", "scale")]),
("After, and the other side", "Leaving, repairing, and what faith and shadow have to do with it.", [
 ("The Long After", "What happens once you have left.", "longafter"),
 ("The Repair", "For the person on the other side of it.", "repair"),
 ("The Sacred Divide", "Honor the faith and name the machinery.", "faith"),
 ("The Root", "Shadow work, guided.", "shadowroot")]),
("Field guides", "Harm reduction for the festival world.", [
 ("The Festie Codex", "Festival and field harm reduction.", "wook"),
 ("The Festie Bible", "Twenty-one field guides for the festival world.", "festival")]),
]
work = [
("The Pattern Decoder", "335 manipulation tactics in plain words, each with a safe next step.", "playbook"),
("How to Program NFC Tags", "A free guide with 139 recipes. Make your own.", "nfc"),
("The glowing pieces", "The objects themselves, in resin.", "portals"),
("The wax seals", "NFC wax seals, pressed by hand.", "press"),
("The resin work", "Castings with a chip inside.", "resin"),
("The Listening Room", "Original music, free to play.", "music"),
]
quarters = [
("Q1", "June to August", "Experts first", "I pay survivors, shelter workers, psychologists and a security expert, and give them a veto. The $25,000 pays them and the materials. At the July kick-off, every Fellow gets a piece for their project."),
("Q2", "September to November", "Into the open", "The wildposted campaign opens at MozFest: name an obstacle, leave with a piece you own. A thousand more, locked so nobody can tamper with them, wait in cafes and bus shelters labelled \"Answers to you,\" and teach strangers to make their own."),
("Q3", "December to February", "Into shelters", "Reviewers finish the 335 Decoder tactics and the crisis guidance in fifteen books. Each partner shelter, festival and faith community gets a piece that opens the library with a tap, and residents get five hundred personal pieces, each programmed with its wearer."),
("Q4", "March to May", "Open kit", "The kit ships: the reviewed library, the phone-history test, a guide to when hiding is the wrong answer, and an honest list of what failed."),
]
faq = [
("If the method is public, can't someone just look for it?", "Anyone can scan any object with a phone. That is why the pieces exist in the thousands. Most hold a recipe, a menu or a name, so a scan finds nothing worth finding. The hidden ones carry words that mean nothing to anyone but the wearer. And the open kit includes a guide to when hiding is the wrong answer, because for some people it is."),
("What if someone checks her phone?", "Nothing about her plan lives on her phone. There is no account, no message and no history to find. Reading the words takes a free tag-reader app, the same one people use for recipes and wifi cards. The help sits in an object that looks like jewellery."),
("Who is it for?", "It starts with people whose attacker is close, the one a privacy tool cannot help: survivors planning to leave, elders being robbed, people with dementia and their carers, teenagers whose feeds are learning them, and the shelters, festivals and faith communities that protect them. Then it is for everyone, because each owner programs their own piece for their own life."),
("Why not just use an app?", "An app needs an account, a server and a place on her phone, and any of those can be found, switched off or read by someone who lives with her. A chip needs none of them. Nobody can log in to it, and no company can end it."),
("Can a stranger write something bad onto a public piece?", "Not onto the ones I leave in public. I lock them against rewriting, so they can only be read. The pieces people rewrite are the ones they take home, and I teach them to make their own."),
("Is it safe? Who has checked it?", "Today, one survivor who writes and makes. That is the honest answer, and it is why the year starts by paying licensed psychologists, shelter workers, survivors and a security expert, and giving them a veto. Until they have checked the work, the books and the Decoder are not professionally reviewed."),
("How is it paid for?", "A chip costs cents, and any NFC chip works. My craft studio sells custom pieces to cafes, artists, care homes and families who would rather own their tools than rent them, and for every piece it sells, one goes to a shelter free. Sales pay for the library and the free pieces, so the work never waits on another grant. No Fellowship money goes into the studio."),
("Does this page track me?", "No analytics, no cookies, no accounts, and nothing loaded from anywhere else. My host keeps the standard server logs every web host keeps, and I do not use them to follow anyone."),
("Who made this page?", "I did. I used Claude to help write the code and tidy the wording. The ideas are mine. Each Fellow idea uses only what the Fellow has published about their project, and no Fellow has asked for it or endorses it."),
]
tools = [
("The Pattern Decoder", "335 manipulation tactics in plain words, each with a safe next step.", "playbook"),
("How to Program NFC Tags", "A free guide with 139 recipes.", "nfc"),
("The glowing pieces", "The objects themselves.", "portals"),
]

demo = [
("A grandmother's recipe", ["Sunday bread, in her handwriting", "Read aloud in her voice"]),
("A way home", ["My name is Walter", "Please call my daughter"]),
("A medical card", ["Allergies and medication", "Who to call first"]),
("A safety plan", ["Where to go tonight", "The number that answers"]),
("A cafe menu", ["Today's soup and allergens", "Changed every morning"]),
("Anything its owner needs", ["No account, no server", "No company in the middle"]),
]

def phone(title, rows, tag=None):
    r = "".join(f"<li>{e(x)}</li>" for x in rows)
    t = f'<figcaption><span class="dot" aria-hidden="true"></span>{e(tag)}</figcaption>' if tag else ""
    return f'<figure class="phone"><div class="screen"><p class="k">One tap opens</p><p class="t">{e(title)}</p><ul>{r}</ul></div>{t}</figure>'

def bookcard(t,d,sl): return f'<li><a href="{B}/{sl}"><span class="t">{e(t)}</span><span class="d">{e(d)}</span><span class="go">Read free</span></a></li>'
def workcard(t,d,sl): return f'<li><a href="{B}/{sl}"><span class="t">{e(t)}</span><span class="d">{e(d)}</span><span class="go">Open</span></a></li>'
booksec = "".join(f'<div class="grp"><h3>{e(g)}</h3><p class="gs">{e(gs)}</p><ul class="bk">{"".join(bookcard(*b) for b in bs)}</ul></div>' for g,gs,bs in groups)
worksec = "".join(workcard(*w) for w in work)
qsec = "".join(f'<article class="card q"><p class="num sm" aria-hidden="true">{e(q)}</p><p class="when">{e(w)}</p><h3>{e(h)}</h3><p>{e(t)}</p></article>' for q,w,h,t in quarters)
faqsec = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in faq)
chips = "".join(f'<a href="#{f[0]}">{e(f[1].split()[0])}</a>' for f in fellows)
panels = "".join(f'''<article class="fellow" id="{i}">
<div class="txt">
<p class="num" aria-hidden="true">{k:02d}</p>
<p class="where">{e(place)}</p>
<h3>{e(name)}</h3>
<p class="proj">{e(proj)}</p>
<p class="hello">{e(name.split()[0])},</p>
<p>{e(notes[i][0])}</p>
<h4>What I came up with</h4><p>{e(notes[i][1])}</p>
<h4>How NFC could help</h4><p>{e(notes[i][2])}</p>
<p class="close">{e(notes[i][3])} <span class="sig">Shae</span></p>
</div>
{phone(pt, pr, piece)}
</article>''' for k, (i, name, proj, place, build, piece, moment, why, pt, pr) in enumerate(fellows, 1))
mozc = "".join(f'<article class="card"><p class="num sm" aria-hidden="true">{k:02d}</p><h3>{e(t)}</h3><p>{e(a)}</p><p class="why">{e(b)}</p></article>' for k, (t, a, b) in enumerate(moz, 1))
usec = "".join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a, b in uses)
bl = "".join(f'<li><a href="{B}/{s}"><span class="t">{e(t)}</span><span class="d">{e(d)}</span></a></li>' for t, d, s in books)
tl = "".join(f'<li><a href="{B}/{s}"><span class="t">{e(t)}</span><span class="d">{e(d)}</span></a></li>' for t, d, s in tools)

CSS = '''
:root{color-scheme:light dark;--bg:#fff;--alt:#f5f5f7;--ink:#1d1d1f;--soft:#5c5c62;--line:#d2d2d7;--card:#fff;--acc:#0a7d5a;--glow:#7df0c0}
@media (prefers-color-scheme:dark){:root{--bg:#000;--alt:#101012;--ink:#f5f5f7;--soft:#a1a1a6;--line:#2c2c2e;--card:#1c1c1e;--acc:#5fe0ad;--glow:#5fe0ad}}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:72px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.53 -apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
a{color:var(--acc);text-decoration:none}a:hover{text-decoration:underline}
a:focus-visible,button:focus-visible{outline:2px solid var(--acc);outline-offset:3px;border-radius:8px}
.wrap{max-width:1024px;margin:0 auto;padding:0 24px}
nav{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 78%,transparent);-webkit-backdrop-filter:saturate(180%) blur(20px);backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid var(--line)}
nav .wrap{display:flex;align-items:center;gap:16px;height:48px;overflow-x:auto;white-space:nowrap;scrollbar-width:none}
nav .wrap::-webkit-scrollbar{display:none}
nav b{font-weight:600;font-size:15px;margin-right:auto;padding-right:16px;flex:none}
nav a{color:var(--ink);font-size:13px;opacity:.82;padding:14px 0;flex:none}nav a:hover{opacity:1;text-decoration:none}
header{padding:88px 0 96px}
.hero{display:grid;gap:64px;align-items:center;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr)}
.eyebrow{color:var(--acc);font-size:17px;font-weight:600;margin:0 0 16px}
h1{font-size:clamp(44px,7.4vw,84px);line-height:1.03;letter-spacing:-.03em;font-weight:600;margin:0 0 24px}
.lede{font-size:clamp(19px,2.3vw,23px);line-height:1.42;color:var(--soft);max-width:30em;margin:0}
.lede strong{color:var(--ink);font-weight:500}
.aside{margin:24px 0 0;font-size:15px;color:var(--soft)}
.demo{text-align:center}
.orb{width:104px;height:104px;margin:24px auto 56px;border-radius:50%;background:radial-gradient(circle at 50% 45%,#fff 0,var(--glow) 38%,color-mix(in srgb,var(--glow) 35%,transparent) 62%,transparent 72%);position:relative;animation:breathe 4s ease-in-out infinite}
.orb::after{content:"";position:absolute;inset:-22px;border-radius:50%;border:1px solid color-mix(in srgb,var(--acc) 30%,transparent);box-shadow:0 0 0 18px color-mix(in srgb,var(--acc) 5%,transparent)}
@keyframes breathe{50%{transform:scale(1.06);filter:brightness(1.12)}}
.phone{margin:0 auto;width:100%;max-width:272px}
.screen{background:var(--card);border:1px solid var(--line);border-radius:36px;padding:44px 24px 28px;text-align:left;position:relative;box-shadow:0 24px 48px -24px rgba(0,0,0,.28)}
.screen::before{content:"";position:absolute;top:16px;left:50%;width:72px;height:8px;margin-left:-36px;border-radius:8px;background:var(--line)}
.screen .k{margin:0 0 4px;font-size:12px;font-weight:600;color:var(--acc);letter-spacing:.02em}
.screen .t{margin:0 0 12px;font-size:21px;line-height:1.2;font-weight:600;letter-spacing:-.01em;color:var(--ink)}
.screen ul{list-style:none;margin:0;padding:0}
.screen li{padding:12px 0;border-top:1px solid var(--line);font-size:15px;line-height:1.35;color:var(--ink)}
.phone figcaption{margin-top:16px;font-size:13px;color:var(--soft);display:flex;gap:8px;align-items:flex-start;justify-content:center;text-align:left}
.dot{flex:none;width:10px;height:10px;margin-top:4px;border-radius:50%;background:var(--glow);box-shadow:0 0 12px var(--glow)}
.demo .screen{min-height:216px;transition:opacity .25s ease}
.demo .screen.swap{opacity:0}
.btn{margin:24px 0 0;font:inherit;font-size:17px;font-weight:500;color:#fff;background:#0a7d5a;border:0;border-radius:980px;padding:12px 24px;min-height:48px;cursor:pointer;transition:transform .2s ease,background .2s ease}
.btn:hover{background:#0c8f67}.btn:active{transform:scale(.97)}
.demo small{display:block;margin-top:12px;font-size:13px;color:var(--soft)}
section{padding:96px 0}
section.film{padding:0 0 96px;text-align:center}
.vids{display:flex;flex-wrap:wrap;gap:32px;justify-content:center;align-items:flex-start}
.vid{margin:0;flex:0 1 340px}
.vid h3{font-size:21px;font-weight:600;letter-spacing:-.01em;margin:0 0 16px}
.vid video{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:24px;background:#000;display:block;box-shadow:var(--shadow)}
.vid figcaption{margin:12px 0 0;font-size:15px;color:var(--soft)}
section.alt{background:var(--alt)}
section.dark{background:#000;color:#f5f5f7;--ink:#f5f5f7;--soft:#a1a1a6;--line:#2c2c2e;--card:#1c1c1e;--acc:#5fe0ad;--glow:#5fe0ad;background-image:radial-gradient(60% 50% at 50% 0,rgba(95,224,173,.16),transparent 70%)}
h2{font-size:clamp(32px,5vw,56px);line-height:1.07;letter-spacing:-.025em;font-weight:600;margin:0 0 16px}
.sub{font-size:21px;line-height:1.4;color:var(--soft);max-width:36em;margin:0 0 48px}
.dark .sub{color:#d2d2d7}
.grid{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,296px),1fr))}
.two{grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))}
.card{background:var(--card);border-radius:18px;padding:32px}
section:not(.alt):not(.dark) .card{background:var(--alt)}
.card h3{font-size:24px;line-height:1.2;letter-spacing:-.01em;font-weight:600;margin:0 0 12px}
.card p{margin:0;color:var(--soft)}
.card .why{margin-top:16px;color:var(--ink)}
.card.honest{border:1px solid color-mix(in srgb,var(--acc) 45%,transparent);background:transparent}
.num{margin:0 0 16px;font-size:56px;line-height:1;font-weight:600;letter-spacing:-.03em;color:color-mix(in srgb,var(--acc) 55%,transparent)}
.num.sm{font-size:32px}
.card .num{margin:0 0 12px;color:color-mix(in srgb,var(--acc) 55%,transparent)}
.stats{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));margin-top:56px}
.stats div{border-top:1px solid var(--line);padding-top:16px}
.stats b{display:block;font-size:48px;line-height:1.1;letter-spacing:-.02em;font-weight:600}
.stats span{color:var(--soft);font-size:15px}
.steps{counter-reset:s;list-style:none;padding:0;margin:48px 0 0;display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))}
.steps li{counter-increment:s;border-top:1px solid var(--line);padding-top:16px;color:var(--soft)}
.steps li::before{content:counter(s);display:block;font-size:13px;font-weight:600;color:var(--acc);margin-bottom:8px}
.steps b{display:block;color:var(--ink);font-size:19px;font-weight:600;margin-bottom:4px}
.uses{list-style:none;margin:0;padding:0;display:grid;gap:0 32px;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))}
.uses li{border-top:1px solid var(--line);padding:16px 0;color:var(--soft)}
.uses b{display:block;color:var(--ink);font-size:19px;font-weight:600}
.uses li:last-child b{color:var(--acc)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}
.chips a{font-size:15px;color:var(--ink);background:var(--alt);border-radius:980px;padding:10px 16px;min-height:44px;display:inline-flex;align-items:center;transition:background .2s}
.chips a:hover{background:color-mix(in srgb,var(--acc) 14%,var(--alt));text-decoration:none}
.fellow{display:grid;gap:48px;grid-template-columns:minmax(0,1fr) 272px;align-items:start;padding:64px 0;border-top:1px solid var(--line);scroll-margin-top:64px}
.fellow .phone{position:sticky;top:96px}
.fellow h3{font-size:clamp(28px,4vw,40px);line-height:1.1;letter-spacing:-.02em;font-weight:600;margin:0 0 8px}
.fellow .where{font-size:13px;font-weight:600;color:var(--acc);margin:0 0 8px}
.fellow .proj{font-size:21px;color:var(--soft);margin:0 0 8px}
.fellow h4{font-size:13px;font-weight:600;color:var(--soft);margin:32px 0 8px;letter-spacing:.01em}
.fellow p{margin:0;max-width:38em}
.fellow .hello{font-size:24px;font-weight:600;letter-spacing:-.01em;color:var(--ink);margin:32px 0 8px}.fellow .close{margin-top:32px;color:var(--ink);font-weight:500}.fellow .sig{display:block;margin-top:4px;color:var(--soft);font-weight:400}.fellow .piece{font-size:21px;font-weight:600;letter-spacing:-.01em}
.note{margin:32px 0 0;font-size:15px;color:var(--soft);max-width:44em}
.list{list-style:none;margin:0;padding:0;display:grid;gap:0 48px;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr))}
.list a{display:block;padding:16px 0;border-top:1px solid var(--line);color:var(--ink)}
.list a:hover{text-decoration:none}.list a:hover .t{color:var(--acc)}
.list .t{display:block;font-weight:600;transition:color .2s}.list .d{display:block;color:var(--soft);font-size:15px}
h4.h{font-size:21px;font-weight:600;margin:48px 0 8px}
footer{padding:64px 0 96px;color:var(--soft);font-size:15px;border-top:1px solid var(--line)}
footer p{margin:0 0 8px;max-width:44em}footer a{color:var(--ink);text-decoration:underline}
footer .big{font-size:clamp(24px,3.4vw,32px);line-height:1.25;color:var(--ink);font-weight:600;letter-spacing:-.015em;margin-bottom:24px;max-width:24em}
.why{padding:0 0 96px}.why .wrap{max-width:760px}.why h2{margin-bottom:24px}.why p{font-size:19px;color:var(--soft);margin:0 0 16px}.why .big2{font-size:clamp(21px,2.6vw,26px);line-height:1.4;color:var(--ink);letter-spacing:-.01em}.btnrow{display:flex;flex-wrap:wrap;gap:12px;margin:32px 0 0}
.b{display:inline-flex;align-items:center;min-height:48px;padding:12px 24px;border-radius:980px;font-size:17px;font-weight:500;background:#0a7d5a;color:#fff;transition:background .2s,transform .2s}
.b:hover{background:#0c8f67;text-decoration:none}.b:active{transform:scale(.97)}
.b.alt{background:transparent;color:var(--ink);border:1px solid var(--line)}.b.alt:hover{background:var(--alt)}
.kick{font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--acc);margin:0 0 12px}
.q .when{font-size:13px;color:var(--soft);margin:0 0 8px}
details{border-top:1px solid var(--line);padding:0}
details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;list-style:none;padding:20px 40px 20px 0;font-size:19px;font-weight:600;position:relative;min-height:44px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:4px;top:16px;font-size:28px;font-weight:300;color:var(--acc);transition:transform .2s}
details[open] summary::after{transform:rotate(45deg)}
details p{margin:0 0 24px;max-width:42em;color:var(--soft)}
/* ---- design pass: warmth, tactility, depth ---- */
:root{--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;--paper:#fffdf8;--shadow:0 1px 2px rgba(20,20,30,.05),0 18px 40px -22px rgba(20,40,30,.28)}
@media (prefers-color-scheme:dark){:root{--paper:#161618;--shadow:0 1px 0 rgba(255,255,255,.04) inset,0 24px 48px -28px rgba(0,0,0,.9)}}
header{position:relative;overflow:hidden;padding:104px 0 112px;background:radial-gradient(55% 60% at 82% 28%,color-mix(in srgb,var(--glow) 22%,transparent),transparent 70%),radial-gradient(40% 40% at 8% 90%,color-mix(in srgb,var(--glow) 9%,transparent),transparent 70%)}
h1{font-size:clamp(48px,8vw,96px);letter-spacing:-.04em;line-height:1}
.lede{font-family:var(--serif);font-size:clamp(21px,2.5vw,26px);line-height:1.45}
.lede strong{font-weight:600}
.eyebrow{display:inline-flex;align-items:center;gap:10px;font-size:14px;letter-spacing:.04em;text-transform:uppercase;background:color-mix(in srgb,var(--acc) 10%,transparent);padding:8px 16px;border-radius:980px}
.eyebrow::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--glow);box-shadow:0 0 10px var(--glow)}
.aside{font-family:var(--serif);font-size:18px;line-height:1.5;border-left:3px solid var(--glow);padding-left:16px;margin-top:32px}
.orb{width:128px;height:128px;margin:32px auto 64px;box-shadow:0 0 80px 10px color-mix(in srgb,var(--glow) 55%,transparent)}
.orb::after{inset:-26px;animation:ripple 3.2s ease-out infinite;box-shadow:none}
.orb::before{content:"";position:absolute;inset:-26px;border-radius:50%;border:1px solid color-mix(in srgb,var(--acc) 40%,transparent);animation:ripple 3.2s ease-out 1.6s infinite}
@keyframes ripple{0%{transform:scale(.8);opacity:.9}100%{transform:scale(1.9);opacity:0}}
.screen{box-shadow:var(--shadow);border-radius:40px;background:linear-gradient(180deg,var(--card),color-mix(in srgb,var(--card) 92%,var(--glow)))}
.btn,.b{box-shadow:0 8px 20px -10px rgba(10,125,90,.7)}.b.alt{box-shadow:none}
.btn:hover,.b:hover{transform:translateY(-1px)}
nav b::before{content:"";display:inline-block;width:9px;height:9px;margin-right:10px;border-radius:50%;background:var(--glow);box-shadow:0 0 10px var(--glow)}
h2{font-size:clamp(36px,5.6vw,64px);letter-spacing:-.035em}
.kick{display:inline-block;padding:6px 14px;border-radius:980px;background:color-mix(in srgb,var(--acc) 10%,transparent)}
.why{padding:24px 0 112px}
.why .wrap{max-width:820px;background:var(--paper);box-shadow:var(--shadow);border-radius:32px;padding:64px 64px 56px;margin:0 auto}
.why .big2{font-family:var(--serif);font-size:clamp(23px,2.9vw,30px);line-height:1.38}
.why p{font-family:var(--serif)}
@media(max-width:640px){.why .wrap{padding:40px 24px;border-radius:24px;margin:0 16px;max-width:none}}
.card{box-shadow:var(--shadow);transition:transform .3s ease,box-shadow .3s ease}
.card:hover{transform:translateY(-4px)}
section.dark .card{background:linear-gradient(160deg,#202024,#141416);border:1px solid #2a2a2e;box-shadow:none}
section.dark .card:hover{border-color:color-mix(in srgb,var(--glow) 40%,#2a2a2e)}
.card h3{font-size:22px}
.stats b{font-size:56px;background:linear-gradient(120deg,var(--ink),var(--acc));-webkit-background-clip:text;background-clip:text;color:transparent}
.uses li{transition:background .2s,padding .2s}
.uses li:hover{padding-left:12px}
#fellows .fellow{background:var(--paper);box-shadow:var(--shadow);border:0;border-radius:32px;padding:56px;margin:0 0 32px;position:relative}
#fellows .fellow::before{content:"";position:absolute;left:56px;top:0;width:72px;height:4px;border-radius:0 0 4px 4px;background:var(--glow)}
#fellows .fellow p{font-family:var(--serif);font-size:19px;line-height:1.6}
#fellows .fellow .hello{font-family:var(--serif);font-size:28px;font-style:italic;font-weight:500}
#fellows .fellow h4{font-family:inherit;text-transform:uppercase;letter-spacing:.08em;font-size:12px;color:var(--acc)}
#fellows .fellow .close{font-size:20px}
#fellows .fellow .sig{font-family:var(--serif);font-style:italic;font-size:24px;color:var(--acc);margin-top:8px}
#fellows .fellow .num{font-size:72px;letter-spacing:-.05em}
#fellows .fellow .phone .screen{background:linear-gradient(180deg,#fff,#f1fbf6)}
@media(prefers-color-scheme:dark){#fellows .fellow .phone .screen{background:linear-gradient(180deg,#1c1c1e,#12201a)}}
@media(max-width:820px){#fellows .fellow{padding:32px 24px;border-radius:24px}#fellows .fellow::before{left:24px}}
body{--sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif}.why .kick,#fellows .fellow .screen *,#fellows .fellow .where,#fellows .fellow .proj{font-family:var(--sans)!important}
#fellows .fellow .screen .k{font-size:12px;line-height:1.3}#fellows .fellow .screen .t{font-size:21px;line-height:1.2;font-weight:600}#fellows .fellow .screen li{font-size:15px;line-height:1.35}
#doors .card{display:flex;flex-direction:column;justify-content:flex-start}#doors .card .seealso{margin-top:auto;padding-top:16px;color:var(--ink);font-size:15px}#doors .grid{align-items:stretch}
details{transition:background .2s}details[open]{background:color-mix(in srgb,var(--acc) 5%,transparent)}
@media (prefers-reduced-motion:reduce){.orb,.orb::before,.orb::after{animation:none}.card:hover,.uses li:hover{transform:none;padding-left:0}}

.mt{margin-top:32px}.grp{margin:0 0 56px}.grp h3{font-size:28px;letter-spacing:-.015em;font-weight:600;margin:0 0 4px}.gs{margin:0 0 20px;color:var(--soft)}
.bk,.wk{list-style:none;margin:0;padding:0;display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}
.bk a,.wk a{display:flex;flex-direction:column;height:100%;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px;color:var(--ink);transition:transform .25s ease,border-color .25s ease}
.bk a:hover,.wk a:hover{transform:translateY(-3px);border-color:var(--acc);text-decoration:none}
.bk .t,.wk .t{font-size:19px;font-weight:600;line-height:1.25;margin-bottom:6px}
.bk .d,.wk .d{color:var(--soft);font-size:15px;flex:1}
.go{margin-top:16px;font-size:14px;font-weight:600;color:var(--acc)}.go::after{content:" \\2192"}
.rise{opacity:0;transform:translateY(16px);transition:opacity .5s ease,transform .5s ease}
.rise.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}.rise{opacity:1;transform:none}}
@media (max-width:820px){.hero{grid-template-columns:1fr;gap:56px}.fellow{grid-template-columns:1fr;gap:32px;padding:48px 0}.fellow .phone{position:static}}
@media (max-width:600px){nav b{display:none}nav .wrap{gap:12px;justify-content:space-between}header{padding:56px 0 64px}section{padding:64px 0}.card{padding:24px}.sub{font-size:19px;margin-bottom:32px}}
'''

# Two films, each shown only when its file sits beside this script (intro.mp4, demo.mp4).
FILMS = [
 ("intro.mp4", "Introducing myself", "A short hello from Shae."),
 ("demo.mp4", "Demonstration of how it works", "Real pieces, rewritten on camera with a free app."),
]
_figs = ""
for _fn, _title, _cap in FILMS:
    if os.path.exists(os.path.join(HERE, _fn)):
        _figs += f'''<figure class="vid"><h3>{_title}</h3><video controls playsinline preload="metadata" poster="/foshizzlemozilla/poster-{_fn[:-4]}.jpg" aria-label="{_title}"><source src="/foshizzlemozilla/{_fn}" type="video/mp4"></video><figcaption>{_cap}</figcaption></figure>'''
FILMSEC = f'''<section class="film" id="film"><div class="wrap"><div class="vids">{_figs}</div></div></section>''' if _figs else ""
d0 = demo[0]
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>For Mozilla: hidden in plain sight</title>
<meta name="description" content="Wearables that hide a way out in plain sight, an idea for each of the 2026 Mozilla Fellows, four for Mozilla itself, and a free library. By Shae Stovell, Noble Father Creations.">
<style>{CSS}</style>
</head>
<body>
<nav aria-label="Sections"><div class="wrap"><b><a href="{B}">Noble Father Creations</a></b><a href="#hidden">Hidden</a><a href="#doors">Where</a><a href="#year">The year</a><a href="#fellows">Fellows</a><a href="#mozilla">Mozilla</a><a href="#cohort">Cohort</a><a href="#library">Books</a><a href="{B}">Home</a></div></nav>

<header><div class="wrap hero">
<div>
<p class="eyebrow">For the Mozilla Foundation Fellowships team</p>
<h1>Hidden in plain sight.</h1>
<p class="lede">Most privacy tools assume the attacker is far away. I hide a rewritable chip inside glowing jewellery, for the person whose attacker lives with them. <strong>To anyone else it is a pendant. To its owner it is the way out.</strong></p>
<p class="aside">I'm Shae. I read what each of the ten 2026 Fellows is building and wrote each of them a short note, with an idea for how a hidden chip could help. Four more notes are for Mozilla itself.</p>
<div class="btnrow"><a class="b" href="#fellows">See the ten ideas</a><a class="b alt" href="#library">Read the free books</a></div>
</div>
<div class="demo">
<div class="orb" aria-hidden="true"></div>
<figure class="phone"><div class="screen" id="demo" aria-live="polite"><p class="k">This piece now holds</p><p class="t">{e(d0[0])}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in d0[1])}</ul></div></figure>
<button class="btn" id="rewrite" type="button">Rewrite it</button>
<small>One piece. Press the button to see it change.</small>
</div>
</div></header>

{FILMSEC}

<section class="why" id="why"><div class="wrap">
<p class="kick">Why you are reading this</p>
<h2>I started before I applied.</h2>
<p class="big2">Mozilla's call asks for someone who takes initiative, so I took some. I read what each of the ten 2026 Fellows is building. For each one I came up with something that might help, and I wrote it to them directly. For Mozilla I came up with four more. Nobody asked me to, and nobody paid me.</p>
<p>This is what working with me looks like. I listen to what is in your way, I come back with an object you can hold, and I make it by hand. Then I give away what I learned, so the next person can make their own.</p>
<p>I built all of this alone, and I'd rather not. That is what the cohort is for.</p><p>If you would like to hold one, tell me where to send it and I will mail it to you.</p>
<div class="btnrow"><a class="b" href="#fellows">Read the ten notes</a><a class="b alt" href="#mozilla">The four for Mozilla</a></div>
</div></section>

<section class="dark" id="hidden"><div class="wrap">
<h2>To whoever searches her bag, it is jewellery.</h2>
<p class="sub">To the woman wearing it, it is her way out. Someone who controls her reads her phone, her messages and her accounts. I know how that goes, so I put the help somewhere they never look.</p>
<div class="grid">
<article class="card"><h3>I made it look like nothing</h3><p>A glowing pendant, a bracelet, a keychain, a wax seal on a letter. I seal the chip inside the resin, where nobody can see it or feel it. There is no screen, no battery and no light that blinks. I wanted a person who is being watched to have nothing to explain.</p></article>
<article class="card"><h3>What I put inside</h3><p>A safety plan. The number that answers at night. The list of documents to take. Where to go and who is waiting. I write the words onto the chip itself, so a free tag-reader app shows them with no signal and no browser history. A link would need a connection, so the safety words stay as words.</p></article>
<article class="card"><h3>Nobody knows to look</h3><p>The best protection I have found is that no one knows the object holds anything. A pendant, a statue on a shelf, a bracelet she has worn for years. I write the note in words that mean nothing to anyone but her.</p></article>
<article class="card"><h3>She can change it herself</h3><p>She rewrites it in a minute, with a free tag app on any phone she trusts, and I never need to touch it again. The plan for leaving becomes the plan for staying safe, then one day a recipe, because she no longer needs a plan.</p></article>
<article class="card"><h3>I won't design this alone</h3><p>I survived this, but I am one person. With the Fellowship I would pay survivors, shelter workers and licensed psychologists to tell me where I am wrong, and I would give the first five hundred pieces to shelters free.</p></article>
<article class="card honest"><h3>When hiding is the wrong answer</h3><p>Some people check everything, and any phone can read an unlocked chip. For some people, carrying one would add danger. So I write the words so only she understands them, I want a security expert who can veto my work, and my open kit will say plainly who should not use it.</p></article>
</div>
</div></section>

<section class="alt" id="built"><div class="wrap">
<h2>It is already built.</h2>
<p class="sub">I did not wait for funding to start. Nothing on this page is waiting for it to exist. A chip costs a few cents and needs no battery. I seal it inside an object, and any phone reads it with a tap. A free tag app writes to it.</p>
<div class="grid">
<article class="card"><h3>Any object</h3><p>A pendant, a wax seal, a desk plate, a coat tag or a sticker. Many of mine glow in the dark, so they can be found at night.</p></article>
<article class="card"><h3>Only its owner decides</h3><p>There is no account to lose, no subscription to cancel and no company in the middle. The owner chooses what it carries.</p></article>
<article class="card"><h3>Rewritten in a minute</h3><p>When life changes, the owner taps the piece with a free tag app and writes something new. Nothing reports back to me, ever.</p></article>
</div>
<ol class="steps">
<li><b>Name the obstacle</b>A person, a shelter, a cafe or a court says what is getting in the way.</li>
<li><b>Choose what the tap opens</b>The words themselves, a contact, a page, or a link to a recording.</li>
<li><b>Hand it over</b>The piece belongs to them from then on.</li>
</ol>
<div class="stats">
<div><b>1,000+</b><span>people carrying a piece I made</span></div>
<div><b>Hundreds</b><span>more finished and ready on my bench</span></div>
<div><b>15</b><span>free books on how control works</span></div>
<div><b>335</b><span>manipulation tactics decoded</span></div>
<div><b>139</b><span>free NFC recipes</span></div>
<div><b>0</b><span>analytics, cookies or accounts</span></div>
</div>
</div></section>

<section id="bigger"><div class="wrap">
<p class="kick">The bigger picture</p>
<h2>Six things a pendant is quietly doing.</h2>
<p class="sub">I started with jewellery. When I looked at what I had made, it was doing more than I planned.</p>
<div class="grid">
<article class="card"><h3>It plans for the attacker in the room</h3><p>Most privacy tools protect you from a company or a stranger far away. They fail against someone who shares your bed and knows your passcode. I design for that person first, because I lived with one.</p></article>
<article class="card"><h3>Nobody can switch it off</h3><p>The chip needs no account, no battery and no server. No company can end the service, raise the price or read what is on it, and there is no password for a partner to guess.</p></article>
<article class="card"><h3>Every ordinary piece is cover</h3><p>Tor protects one person by looking like everyone. These work the same way. Each cafe menu, recipe and medical card worn in the open makes the one hidden plan harder to find.</p></article>
<article class="card"><h3>No feed decides who reads my books</h3><p>Each book is one file. It passes from an object to a phone, or from phone to phone with no internet. A platform cannot bury it, and nobody learns who read it.</p></article>
<article class="card"><h3>The Decoder can test an AI</h3><p>It names 335 manipulation tactics in plain words. Once licensed psychologists have checked it, anyone can hold an AI companion against that list before it reaches a lonely teenager.</p></article>
<article class="card"><h3>It is the cheapest proof I know</h3><p>For a few cents, a person holds technology that answers only to them. After that, it gets harder to accept a device, an app or an AI that answers to someone else.</p></article>
</div>
</div></section>

<section class="alt" id="doors"><div class="wrap">
<p class="kick">One piece, many doors</p>
<h2>It does not stop at the shelter door.</h2>
<p class="sub">A wearable helps one person. A piece in the right place helps everyone who walks past it. My books already reach each of these places, so I put the piece where the book is needed.</p>
<div class="grid">
<article class="card"><h3>A shelter's intake desk</h3><p>One glowing stone on the desk opens the whole library for every woman, man and child who comes in. No stack of printed books sits in a bag for someone to find.</p><p class="seealso"><a href="{B}/feminine">Sovereign Divine Feminine</a> · <a href="{B}/silence">The Silence</a> · <a href="{B}/children">Playground Protectors</a></p></article>
<article class="card"><h3>A festival gate or medic tent</h3><p>A piece on the gate or the medic tent opens the harm-reduction guides and the way to help, for a guest or a friend who needs them in the field with no signal to search.</p><p class="seealso"><a href="{B}/festival">The Festie Bible</a> · <a href="{B}/wook">The Festie Codex</a></p></article>
<article class="card"><h3>A faith community's welcome table</h3><p>A small piece on the table opens a book that honors the faith and names the machinery, for a member who suspects a leader is using their trust. I would only make this with the community's own leaders, and the care contacts on it would be theirs.</p><p class="seealso"><a href="{B}/faith">The Sacred Divide</a></p></article>
<article class="card"><h3>A care home or a carer's kitchen</h3><p>A piece by the door tells a visitor how a loved one is being looked after, and gives the adult child the plain guide to elder financial exploitation. A coat tag brings a man with dementia home.</p><p class="seealso"><a href="{B}/slowtake">The Slow Take</a></p></article>
<article class="card"><h3>A break room or a union hall</h3><p>A piece on the wall gives a worker the language for what a coercive workplace is doing, without a search that the employer's network can see.</p><p class="seealso"><a href="{B}/atwill">At Will</a></p></article>
<article class="card"><h3>A library, a clinic, a school</h3><p>Anywhere people wait, a piece can hold the book for the person who needs it and never say so out loud: recovery, leaving, and the long after.</p><p class="seealso"><a href="{B}/longafter">The Long After</a> · <a href="{B}/repair">The Repair</a></p></article>
</div>
<article class="card honest" style="margin-top:24px"><h3>What a tap leaves behind</h3><p>A fixed piece in a public place carries a link, and a phone's browser keeps a record of a link it opens. So for anything private, I write the words onto the chip itself, which leaves no history, and I suggest each place keeps a tablet beside the piece so nobody has to use their own phone. A chip holds only a few hundred characters, so it can never hold a book. It holds the way to one. Before I ship any of these I will test exactly what a tap leaves on an iPhone and on an Android, and publish the answer.</p></article>
</div></section>

<section id="potential"><div class="wrap">
<h2>One chip. No end of uses.</h2>
<p class="sub">The piece that hides a safety plan is the same piece that does all of these. Each owner programs it for their own life, which is why it is for everyone.</p>
<ul class="uses">{usec}</ul>
</div></section>

<section class="dark" id="year"><div class="wrap">
<p class="kick">The plan</p>
<h2>The year, quarter by quarter.</h2>
<p class="sub">The pieces already exist. Here is what I would do with your year and your people. Nobody funds this yet: it is too physical for technology funders and too technical for shelter funders.</p>
<div class="grid two">{qsec}</div>
<div class="btnrow"><a class="b" href="#questions">The hard questions</a><a class="b alt" href="{B}/nfc">See how a piece is made</a></div>
</div></section>

<section class="alt" id="fellows"><div class="wrap">
<h2>A note for each of the 2026 Fellows</h2>
<p class="sub">If you are one of the ten, hello. I read what Mozilla published about your project and asked where it might help to put your work in someone's hand. These are my answers.</p>
<div class="chips" aria-label="Jump to a Fellow">{chips}</div>
{panels}
<p class="note">Nobody asked me to write these, and no Fellow has seen them or endorses them. I used only what Mozilla published about each project, so I may have details wrong. If I have, tell me and I will fix it. Every idea is a gift, with no strings.</p>
</div></section>

<section id="mozilla"><div class="wrap">
<h2>Four ideas for Mozilla itself</h2>
<p class="sub">To the Fellowships team: the phrase in your call that stayed with me was \"an argument you can hold in your hand\". Here are four, written for you.</p>
<div class="grid two">{mozc}</div>
</div></section>

<section class="alt" id="cohort"><div class="wrap">
<p class="kick">If I am in the cohort</p>
<h2>What you get from me.</h2>
<p class="sub">A fellowship asks what a person will take. Here is what I would bring, and every item costs the cohort nothing.</p>
<div class="grid">
<article class="card"><h3>A piece for your project</h3><p>Every Fellow gets a piece made for their own work at the July kick-off, with a note like the ones above. Nothing to sign and nothing to return.</p></article>
<article class="card"><h3>An answer on any call</h3><p>Bring me any obstacle, on any call. I will program the answer while we talk, and you will see it work in your hand before we hang up.</p></article>
<article class="card"><h3>A studio you can borrow</h3><p>I bring a portable studio to cohort gatherings. Anyone can write, rewrite and test a chip at the table, and leave with a piece they own.</p></article>
<article class="card"><h3>A second pair of eyes on the tricks</h3><p>My books teach people to spot manipulation. When a Fellow asks, I will read their tool or their campaign for the ones it might be using on its own users.</p></article>
<article class="card"><h3>Everything open, so you can copy it</h3><p>The kit, the method, the phone-history test and the list of what failed are all free, so another Fellow can build on them without asking me.</p></article>
<article class="card"><h3>What I take</h3><p>Everything a self-taught person cannot learn alone: how to run this as a standard, how to reach the people who fund shelters, and a room of people who will tell me where I am wrong.</p></article>
</div>
</div></section>

<section id="questions"><div class="wrap">
<p class="kick">Before you ask</p>
<h2>The hard questions.</h2>
<p class="sub">The ones I would ask, answered straight.</p>
{faqsec}
</div></section>

<section class="alt" id="library"><div class="wrap">
<p class="kick">What I have built</p>
<h2>Fifteen books, all free.</h2>
<p class="sub">I wrote these after surviving narcissistic abuse. The books show people who controls them. The pieces hand control back. Every one is free to read, with no login and no tracking.</p>
{booksec}
<h2 class="mt">The tools and the workshop.</h2>
<p class="sub">Free to use, and free to learn from.</p>
<ul class="wk">{worksec}</ul>
<div class="btnrow"><a class="b" href="{B}">Everything, on the home page</a></div>
</div></section>

<footer id="about"><div class="wrap">
<p class="big">I'm Shae Stovell. I made all of this alone, and I would rather not keep doing it alone.</p>
<p>Noble Father Creations is one person in small-town Wisconsin: a single father of four who writes free books about manipulation and makes objects that answer only to their owner.</p>
<p>The address is /foshizzlemozilla because the call asked for a trickster.</p><p>This page uses no analytics and no cookies, and loads nothing from anywhere else. <a href="{B}">noblefathercreations.com</a></p>
</div></footer>
<script>
(function(){{
document.querySelectorAll('.vid video source').forEach(function(x){{x.addEventListener('error',function(){{var g=x.closest('.vid');if(g)g.remove();var f=document.getElementById('film');if(f&&!f.querySelector('.vid'))f.remove()}})}});
var D={json.dumps(demo)},i=0,s=document.getElementById('demo'),b=document.getElementById('rewrite');
function esc(x){{var d=document.createElement('div');d.textContent=x;return d.innerHTML}}
b.addEventListener('click',function(){{
i=(i+1)%D.length;s.classList.add('swap');
setTimeout(function(){{s.innerHTML='<p class="k">This piece now holds</p><p class="t">'+esc(D[i][0])+'</p><ul>'+D[i][1].map(function(x){{return '<li>'+esc(x)+'</li>'}}).join('')+'</ul>';s.classList.remove('swap')}},matchMedia('(prefers-reduced-motion:reduce)').matches?0:250);
}});
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){{
var els=document.querySelectorAll('section h2,section .sub,.card,.fellow,.uses li,.stats div');
var io=new IntersectionObserver(function(en){{en.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}})}},{{rootMargin:'0px 0px -8% 0px'}});
els.forEach(function(x){{x.classList.add('rise');io.observe(x)}});
}}
}})();
</script>
</body>
</html>
'''
open(os.path.join(HERE, "index.html"), "w").write(page)
print(len(page), "bytes; em dashes:", page.count("\u2014"))
