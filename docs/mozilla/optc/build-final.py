#!/usr/bin/env python3
"""Assembles docs/mozilla/MOZILLA-LOI-OPTION-C-FINAL.md from fields.py. Run from the repo root."""
import re
exec(open('docs/mozilla/optc/fields.py').read())
WHY={'Current Role & Organization/Affiliation': 'The form asks for a role. This gives the role, then the two bodies of work, and ends on the hidden wearables so the first box a reviewer reads already carries the idea.', 'Proposed Project Title': "The first half is the thing nobody else is submitting. The second half is Mozilla's first test (agency) in six plain words.", 'Your One-Liner': "The form asks: 'In one sentence, what makes your project interesting?' The interesting thing is the last clause. Because anyone can program a piece for anything, thousands of ordinary pieces exist, and that is exactly what hides hers. The potential and the hidden use stop being two ideas and become one.", 'Project Summary': "A reviewer who reads only this box now learns: it exists, what it is, who it is for, why the wide use matters, what the year does, why nobody else funds it, and that you can build. The backstory is down to nine words ('I learned how control works by surviving it'). Cut: the 2022 sentence and the 55-word passage about solitude. Those words now carry the plan for the year and the answer to Mozilla's first question, 'Is it early? Are the usual funders still catching up?' The joke stays because you asked for it and it costs five words; delete it if you want five more.", 'Target Users': "The form asks for 'the specific people or communities that will use' it. It keeps your instruction (everyone, because each owner programs it) and then names the specific people.", 'Traction to Date': "The form asks 'What are your numbers today?' and lists users first, so users come first. Then what is finished, what is live, how you counted, and one outside voice.", 'Project Impact': "The form asks what changes 'in the field'. The second paragraph is the picture. The third now names two changes in the field itself (shelters hand out pieces routinely; makers copy the kit) before the three bold lines.", 'Disruption': 'The form asks who and why. Two answers, each with its reason: the person whose control depends on reading a phone, and the companies that charge rent.', 'Project Milestones': "The form asks for a quarterly timeline with deliverables, so it is now Q1 to Q4 with the real months. MozFest is in October, which is Q2; version 12 had it in the wrong quarter. Q2 is new and is what makes this a Creative Advocacy project: Mozilla's call asks for 'participatory stunts' and 'a stunt into a campaign', and a thousand pieces left for strangers to rewrite is both. It also makes more ordinary pieces, which is more cover for the hidden ones.", 'Public benefit': "The form asks who benefits 'beyond the users of your project'. The first three words now answer that directly. It ends on who benefits after you.", 'Most Relevant Professional Experience': "The form asks for two or three examples with impact or leadership. It gives three. The opening joke is the reason to click, and the box still proves everything if they don't. The two Fellows named are two of the four Mozilla's own call showcases.", 'Technical Expertise': 'The form asks which skills equip you to carry out the project. It leads with hiding, then the facts a technical reviewer needs, then honesty about AI help.', 'Your Role in the Field': "The form asks who you are, who turns to you and what has changed. It answers in that order, adds a journalist because Mozilla asks whether 'journalists' would come to you, and ends on an offer no other applicant can make.", "What's Next?": "The form offers a list: 'A company, a cooperative, a public institution, a standard'. The first line picks two. This is the funding model: the studio sells pieces, every sale sends one to a shelter free, and sales pay for the library, so the work does not need another grant. It names who has to say yes, which the form asks for. NOTE: 'For every piece it sells, one goes to a shelter free' is a new promise. If you will not keep it, change it to 'A share of every sale pays for free shelter pieces.'", 'External Support': 'The form asks which programs you have applied to or been funded by. It answers that and nothing else. The father-of-four line is gone, as you asked.', 'Builder Profile (links)': 'The first link is described so a reviewer knows what the click gets them.', 'AI and Translation Disclosure (how used)': 'Unchanged. It is specific, it matches the Technical field, and it turns the weakness into the reason for the plan.'}
def strict(t): return len(re.findall(r"[A-Za-z0-9’']+",t))
o=[]
o.append("""# Mozilla Fellowship 2027/28 Letter of Intent, Option C, version 13

Track II (Independent Fellow). Primary Issue Area: Creative Advocacy. Deadline: Thursday 17 December 2026, 11:59 PM Pacific (1:59 AM Friday Central).

## What changed from version 12, and why

I went back through Mozilla's call and the form's own question under each box, and checked every answer against the question it is actually asked. Six things were off.

1. **The Summary spent about 70 of its 200 words on your past.** Those words now carry the plan for the year and the reason nobody else funds this. Your past is nine words.
2. **Nothing answered Mozilla's first question, "Is it early? Are the usual funders still catching up?"** The Summary now does: "Nobody funds this yet. It is too physical for technology funders and too technical for shelter funders."
3. **The year read like a social-service project, and you are applying for the Creative Advocacy seat.** That seat asks for someone "who can turn a stunt into a campaign" with "participatory stunts" and "speculative objects". The year now has a public campaign: MozFest, and a thousand pieces left in public for strangers to find and rewrite. The word "trickster" is still not used.
4. **The hidden use and the wide potential were two separate pitches.** They are now one idea: every ordinary piece in the world is cover for the hidden ones. The more people use it for recipes and menus, the better hers hides. This is also why a public campaign does not expose the people hiding a piece.
5. **The funding model was a vague sentence.** What's Next now opens "A company and a standard" and says how the money works: every piece the studio sells sends one to a shelter free.
6. **The Milestones were not quarterly and had MozFest in the wrong quarter.** The form asks for a quarterly timeline. MozFest is October, which is the second quarter.

## Does it stand on its own without the link?

Yes. The link appears in three boxes (Summary, Experience, Builder Profile), and in each one the box makes its full case before the link. A reviewer who never clicks still learns what the piece is, who it is for, what exists, what the year delivers, how it pays for itself and who checks it. The reasons to click are the odd address, "Yes, that's the real address", the joke that opens Experience, and the fact that the page holds an idea for people the reviewer knows by name.

## How each of Mozilla's questions is answered

| Mozilla asks | Where the letter answers |
|---|---|
| 1. Is it early? Are funders catching up? | Summary: "Nobody funds this yet..." |
| 2. Who is it for? "We want it to land somewhere real." | Target Users; the pendant scene in Summary and Impact |
| 3. Can you build it? A record of shipping? A clear picture of done? | "It is built"; Traction; Experience; Q4 open kit |
| 4. Who holds the power? Are the people most affected shaping it? | Survivors, shelter workers and psychologists, paid, with a veto (Summary, Q1) |
| 5. What do you bring to the cohort and take from it? | Role; a piece for every Fellow at kick-off; the Fellows page |
| 6. Could you become a defining voice? | Role; the question "who does it answer to?"; Impact |
| Agency | Title; "answers only to them" |
| Commons | Open kit, open code, free library, "I'd rather be copied" |
| Economic conditions, "bridges over moats" | Cheapest sticker; makers sell their own; Disruption |
| Creative Advocacy: "speculative objects... an argument you can hold in your hand" | The piece itself; phrase used once in Role |
| "turn a stunt into a campaign", "participatory stunts" | Q2; the Fellows page |
| "Show us the thing. Tell us who uses it and how you know." | Summary line one; Traction; the link |
| Not "a technology looking for a problem" | The Summary opens on the person and the problem |
| Not "designed about a community rather than with it" | The veto; "programmed with" is now implied by Q1 |
| Not "the funds without the cohort" | Role; Q1 kick-off pieces |
| "something of value that others can use or build on" | Q4 open kit |

## The letter (paste-ready)
""")
for n,L,r,u,t in F:
    if u=='c': head=f"({len(t)} of {L} characters)"
    elif L: head=f"({len(t.split())} words as a form counts them, {strict(t)} on the strictest count, limit {L})"
    else: head=f"({len(t.split())} words, no limit)"
    o.append(f"### {n}  {head}\n\n{t}\n\n*Why this answer:* {WHY[n]}\n")
o.append("""## Form choices

- **Track:** Track II, Independent Fellow. **Primary Issue Area:** Creative Advocacy.
- **Primary Project Outputs:** Creative or artistic work; Technology platform or tool; Educational resources.
- **Project Stage:** Deployed at scale (100+ users).
- **Charitable purpose:** Yes.
- **Work in the open:** Open sourcing code or other assets; Publishing educational materials; Openly sharing datasets; Public workshops or presentations.
- **Fellowship Motivation:** Funding to focus on my work; Peer learning with a cohort; Visibility and platforms to share my work.
- **Years of experience:** the true one. Counting from 2022, that is 3-5 years.
- **AI tools used:** Yes. **Website:** https://noblefathercreations.com

## Tonight, in this order

1. **Upload the page** (`docs/mozilla/foshizzlemozilla/index.html`) so that https://noblefathercreations.com/foshizzlemozilla opens it. Every field that mentions the link depends on this.
2. **Check the tracking is gone.** Open any live page, view source, search for "cloudflareinsights". The letter and the page both say there is none.
3. **Check the words against your bench.** The Summary says "pendants and bracelets". If the finished pieces are something else, name what they are. The page says "pendant, bracelet, keychain, wax seal".
4. **Read every field aloud and change any sentence you wouldn't say.** Mozilla requires your own voice, and the disclosure says you did this.
5. **Replace `[TikTok]`** in the Builder Profile with your link, or delete that line.
6. **Check "None" is true** in External Support. If you applied to the Freyd program or any other, name it.
7. **Paste, check and submit.** Compare the form's counter with the counts here, check the 😅 survives, and save a copy of what you submit. The Summary is the tightest field: if the form counts it over 200, delete "Yes, that's the real address."

## Statements the letter now makes that you make true

- **The two-code note.** The Summary, Technical and the page all say a second code opens a decoy. (An earlier draft said a wrong code opens it. That was inaccurate: the page shows "Nothing here" for any code that is not the real or the decoy code, and I have corrected the letter and the page.) The page that does this is on branch `claude/kind-bohr-13zjap` at `workshop/nfcguide/seal.html` and was not deployed when I last checked. Publish it, and seal a real note and a decoy onto one chip. This is the most important item after the upload, because a security-minded reviewer will ask to see it.
- **"Nobody can tell they are there."** Check one finished piece: the chip should not be visible through the resin in daylight.
- **"Readable with no signal."** Program one tag with plain words and read it in airplane mode. A small chip holds a few hundred characters, so keep a safety note short or use a larger chip.
- **A tap that plays a voice.** Program one.
- **Five hundred pieces to shelters, a thousand left in public, and one free piece for every piece sold.** These are promises for the Fellowship year. They need no action tonight, but only keep the ones you will honour.
- **The Decoder menu** still says "310 tactics" in one place. The letter says 335.
- **Add the CC BY-SA line** to the Decoder and the NFC guide.
- **Ask the psychologist** if you may quote "could save lives".

## Fallback lines

| If this isn't done | Change |
|---|---|
| The encryption page won't be live soon | Summary: "a note that a second code swaps for a decoy" becomes "a note only her code opens". Technical: "My encryption page seals" becomes "I am finishing an encryption page that seals" |
| Tracking can't be removed soon | Public benefit: delete "Every page I publish runs with no tracking and no cookies." |
| The psychologist says no | Delete the last sentence of Traction |
| The emoji breaks | "I hope you aren't narcissists. (Kidding. Mostly.)" |

## What I cannot promise

Nobody can prove a letter is the best possible one. What I can say is what was checked: every field is under its limit, there are no em dashes and none of the words you banned, every claim is either true today or on the list above for you to make true, and each box has a stated reason. The three real risks left are these.

1. **A reviewer may worry that a hidden tag could endanger someone.** The letter answers this three times (the security expert's veto, the shelter workers, the guide to when hiding is the wrong answer) and the page answers it in its own card. Do not cut those to save words.
2. **The letter makes a personal joke about narcissists.** You asked for it and it is yours. It will delight some reviewers and unsettle a few.
3. **The page claims to know each Fellow's project.** It uses only what Mozilla published, and it says no Fellow endorsed it. If you know a detail is wrong, change it before you upload.

## The page

Unchanged this round, as you said the site comes after the letter. It still matches the letter. One thing to add when you get to it: the public campaign (a thousand pieces left for strangers) is in the letter and is not on the page yet.
""")
open('docs/mozilla/MOZILLA-LOI-OPTION-C-FINAL.md','w').write("\n".join(o))
