#!/usr/bin/env python3
"""Assembles docs/mozilla/MOZILLA-LOI-OPTION-C-FINAL.md from fields.py. Run from the repo root."""
import re
exec(open('docs/mozilla/optc/fields.py').read())
WHY={
"Current Role & Organization/Affiliation":"It states a role, then the two things you make, and ends on the hidden wearables so the first box already carries the idea. Considered and rejected: listing 'single father of four' here, because External Support says it where it does more work.",
"Proposed Project Title":"The first half is the thing nobody else is submitting. The second half is Mozilla's own value (agency) in six plain words. Considered and rejected: 'The Way Out You Can Wear' (strong, but it hides the wider potential) and the old 'Yours to Rewrite' (described a feature, and said nothing about who it is for).",
"Your One-Liner":"One sentence, three jobs: what you make (hidden rewritable chips in wearables), who needs it most (someone under another person's control), and the reach (anyone, anything). The old one-liner spent its last third on the Fellows page, which is proof and belongs in Experience.",
"Project Summary":"It opens on 'It is built', because the call says 'Show us the thing' and rules out 'a technology looking for a problem'. The second and third sentences are the picture a reviewer will repeat to a colleague. The library, the link, the cohort passage in your words, the ask, the psychologists and your joke all remain. Cut to make room: the 2022 sentence and 'It would be a dream to work beside people...'. If you would rather keep the dream line, swap it in for 'With Mozilla, psychologists check the library and the pieces reach shelters.'",
"Target Users":"It keeps your instruction (everyone, because each owner programs it) and then answers Mozilla's question 'who is this for' with people who have the least control, and the shelters as the route to them.",
"Traction to Date":"It answers 'who uses it and how do you know' in the fewest words: what is live, how many people carry a piece, how many are finished, how you counted and why you could not count any other way, and one outside voice.",
"Project Impact":"The opening sentence is the bold claim. The first scene is now the hidden pendant, which is the submission. Three short scenes follow to show the same chip serving very different lives, and 'its uses have no end' says the potential outright. The close keeps your three boldest lines.",
"Disruption":"It now leads with the person who controls someone by reading their phone, because that is the disruption only this project causes. The cloud-rent line stays as the wider version of the same point.",
"Project Milestones":"The first line says everything exists, so the year reads as checking and reach, which is cheaper and more believable than a year of building. New: five hundred hidden pieces to shelters, free, programmed with the people who will wear them. That answers 'designed with a community' and gives the $25,000 project budget an obvious use. The last line keeps the two honesty items a security-minded reviewer will look for.",
"Public benefit":"It lists the library by who each book is for, which shows scope without a number list. It adds the free shelter pieces. It keeps 'I'd rather be copied than be the only one', which is Mozilla's 'bridges over moats' in your voice.",
"Most Relevant Professional Experience":"The joke is the reason to click. The three proofs go from words, to objects, to generosity towards the cohort. The two Fellows named are two of the four Mozilla's own call showcases. The last line asks them to forward the page, which is how it reaches the people who will be on the panel's mind.",
"Technical Expertise":"It leads with hiding, then covers the five facts a technical reviewer needs: no battery, works with no signal, rewritable by any phone, voice for people who cannot read a screen, and the two-code note. The last sentence is honest about AI help.",
"Your Role in the Field":"It answers 'what do you bring to the cohort and what do you take' directly, uses Mozilla's own phrase once ('an argument you can hold in your hand'), and ends on the offer no other applicant can make in an interview.",
"What's Next?":"It answers sustainability (the studio pays for the library and the free pieces), keeps Fellowship money visibly separate from sales, and names exactly who has to say yes, which the form asks for.",
"External Support":"Short, true, and the one place the father-of-four fact appears.",
"Builder Profile (links)":"The first link is described so that a reviewer knows what they get for the click.",
"AI and Translation Disclosure (how used)":"Unchanged. It is specific, it matches the Technical field, and it turns the weakness into the reason for the plan.",
}
def strict(t): return len(re.findall(r"[A-Za-z0-9’']+",t))
o=[]
o.append("""# Mozilla Fellowship 2027/28 Letter of Intent, Option C, version 12

Track II (Independent Fellow). Primary Issue Area: Creative Advocacy. Deadline: Thursday 17 December 2026, 11:59 PM Pacific (1:59 AM Friday Central).

## What was wrong with version 11, plainly

You said the letter did not do what you asked. You were right, and this is where it fell short.

1. **The hidden wearables were one scene, and the scene was a picture frame.** The thing you are actually submitting, a chip hidden in something a person wears that carries what they need to get free, appeared in no title, no one-liner and no opening. A reviewer could finish version 11 and describe your project as "rewritable NFC tags".
2. **"Built and ready" was diluted.** The Summary opened on 2022 and a calling. The Milestones read like a year of building. The call says "Show us the thing".
3. **The one-liner spent a third of its words on the Fellows page.** That page is proof. It is a reason to believe you, and it belongs after the idea.
4. **The potential was implied by a list of scenes and never stated.**
5. **The page gave each Fellow three short lines.** It looked like a list, and a list does not show care.

## What version 12 does about each

1. The title, the role line, the one-liner, the first paragraph of the Summary, the first scene of Impact, the first line of Disruption and the first line of Technical are now about the hidden wearable.
2. The Summary opens "It is built." Traction opens "Everything is built and live." Milestones opens "Everything already exists."
3. The one-liner is now: what it is, who needs it most, and how far it reaches.
4. The potential is stated outright ("its uses have no end", "anyone can program one for anything", "Everyone, because each owner programs their piece"), and the page has a whole section for it.
5. The page was rebuilt. See the last section of this document.

## How this fits what Mozilla asks for

| What the call asks | Where the letter answers |
|---|---|
| "speculative objects that make an argument you can hold in your hand" | The whole project. The phrase is used once, in Role. |
| "a record of making people pay attention" | Over a thousand pieces carried, the uninvited Fellows page, the joke in Experience. |
| "turn a stunt into a campaign" | The Fellows page is the stunt. Shelters, MozFest and the open kit are the campaign. |
| Agency | "Technology that answers to you", and the question "who does it answer to?" |
| Commons | Free library, open kit, open encryption code, "I'd rather be copied". |
| Economic conditions, bridges over moats | Cheapest sticker, no purchase from you, other makers may sell their own. |
| "Show us the thing. Tell us who uses it and how you know." | Summary line one, Traction, and the link. |
| "designed with a community" | Paid survivors, shelter workers and psychologists with a veto; pieces programmed with the people who wear them. |
| Wants the cohort, and the funds | The cohort passage, a piece for every Fellow, the portable studio, Role. |
| Who holds power, who must say yes | What's Next names both. |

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
3. **Check four words against your bench.** The Summary says "pendants and bracelets". If the finished pieces are something else, name what they are. The page says "pendant, bracelet, keychain, wax seal".
4. **Read every field aloud and change any sentence you wouldn't say.** Mozilla requires your own voice, and the disclosure says you did this.
5. **Replace `[TikTok]`** in the Builder Profile with your link, or delete that line.
6. **Check "None" is true** in External Support. If you applied to the Freyd program or any other, name it.
7. **Paste, check and submit.** Compare the form's counter with the counts here, check the 😅 survives, and save a copy of what you submit. The Summary is the tightest field: if the form counts it over 200, delete "Yes, that's the real address."

## Statements the letter now makes that you make true

- **The two-code note.** The Summary, Technical and the page all say a wrong code opens a decoy. The page that does this is on branch `claude/kind-bohr-13zjap` at `workshop/nfcguide/seal.html` and was not deployed when I last checked. Publish it, and seal a real note and a decoy onto one chip. This is the most important item after the upload, because a security-minded reviewer will ask to see it.
- **"Nobody can tell they are there."** Check one finished piece: the chip should not be visible through the resin in daylight.
- **"Readable with no signal."** Program one tag with plain words and read it in airplane mode. A small chip holds a few hundred characters, so keep a safety note short or use a larger chip.
- **A tap that plays a voice.** Program one.
- **Five hundred pieces to shelters.** This is a promise for months 4-6. It needs no action tonight.
- **The Decoder menu** still says "310 tactics" in one place. The letter says 335.
- **Add the CC BY-SA line** to the Decoder and the NFC guide.
- **Ask the psychologist** if you may quote "could save lives".

## Fallback lines

| If this isn't done | Change |
|---|---|
| The encryption page won't be live soon | Summary: "a sealed note that shows a decoy to the wrong code" becomes "a note only her code opens". Technical: "My encryption page seals" becomes "I am finishing an encryption page that seals" |
| Tracking can't be removed soon | Public benefit: delete "Every page I publish runs with no tracking and no cookies." |
| The psychologist says no | Delete the last sentence of Traction |
| The emoji breaks | "I hope you aren't narcissists. (Kidding. Mostly.)" |

## What I cannot promise

Nobody can prove a letter is the best possible one. What I can say is what was checked: every field is under its limit, there are no em dashes and none of the words you banned, every claim is either true today or on the list above for you to make true, and each box has a stated reason. The three real risks left are these.

1. **A reviewer may worry that a hidden tag could endanger someone.** The letter answers this three times (the security expert's veto, the shelter workers, the guide to when hiding is the wrong answer) and the page answers it in its own card. Do not cut those to save words.
2. **The letter makes a personal joke about narcissists.** You asked for it and it is yours. It will delight some reviewers and unsettle a few.
3. **The page claims to know each Fellow's project.** It uses only what Mozilla published, and it says no Fellow endorsed it. If you know a detail is wrong, change it before you upload.

## The page

`docs/mozilla/foshizzlemozilla/index.html` is one file with nothing loaded from anywhere else. In order:

1. **Hero.** "Hidden in plain sight." A piece and a phone screen, with a "Rewrite it" button that changes what the piece holds each time it is pressed.
2. **Video slot.** Shows `intro.mp4` if you upload it beside the page, and removes itself if you don't.
3. **Hidden.** A dark section: what the piece looks like, what it carries, the two codes, how it changes, who shapes it, and when hiding is the wrong answer.
4. **Built.** How it works in three steps, and six numbers.
5. **Potential.** Eighteen uses, ending on "Yours".
6. **Fellows.** Ten full panels: what they are building, the piece, the moment it is for, why it helps the work, and a phone screen showing what a tap would open.
7. **Mozilla.** Four ideas, each with what happens and why it matters.
8. **Library.** All fifteen books and three tools, linked.
""")
open('docs/mozilla/MOZILLA-LOI-OPTION-C-FINAL.md','w').write("\n".join(o))
