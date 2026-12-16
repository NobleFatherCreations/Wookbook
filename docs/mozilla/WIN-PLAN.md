# How we win: from Option C as drafted to what you submit

Written 2026-12-16. The letter of intent is due **Thursday 17 December, 11:59 PM Pacific**. Submit by **6 PM Pacific** at the latest, because forms fail on deadline night.

---

## 1. The honest picture first

**What actually happens to a letter of intent.** It's a screen. Mozilla takes about ten Fellows from what is likely thousands of letters, so most are cut on the Title, One-Liner and Summary, read in under a minute. The video only helps the reviewer who is already interested. **The letter has to win on its own words, and the video turns "interested" into "yes."** Anything that depends on a click is a bonus, not the base.

**Where Option C is strong:**
- **Nobody else will have built something for last year's Fellows.** It's the most distinctive move in the pile.
- **The voice is unmistakable.** "Cloud landlords" and "I hope you aren't narcissists" are what get repeated in a scoring meeting.
- **The body of work is real and finished**, which answers their biggest fear: whether you can deliver.

**Where it can lose. These are the real risks, ranked:**

1. **The project isn't crisp.** A reviewer finishing the Summary can't say in one sentence what Mozilla's $125,000 produces in twelve months. "Yours to Rewrite" is a value, not a deliverable. This is the most likely reason Option C gets cut, and it's fixable in one sentence.
2. **Three present-tense claims are false today:**
   - **"I already built one for each of last year's Fellows"**: true only once the pieces and videos exist.
   - **"tools that collect nothing"**: the Cloudflare analytics script is live on every page.
   - **"Researchers get 335 manipulation tactics, openly licensed" and "open to copy"**: I checked, and neither the Decoder nor the NFC guide carries any licence today. The books are CC BY-NC-ND, which is free to share but not "open" by Mozilla's standard.

   A privacy reviewer who opens developer tools finds the beacon in ten seconds, and that one find costs you the whole letter's credibility.
3. **The stunt speaks to insiders.** Creative Advocacy wants campaigns that move the *public*. Ten videos for last year's Fellows win Mozilla's attention, but they aren't a public campaign. The letter needs one line saying how this becomes public (MozFest badges are in Months 4-6, but they're thin).
4. **Track II says "senior-level."** You have no team or institution behind you. This can't be fixed by tomorrow. The letter's answer is the scale of finished work plus a credible team plan, and that's as strong as it gets.
5. **Humor is variance.** Some reviewers will love "I hope you aren't narcissists. 😅" and a few will dock it. My honest view: keep it. A letter that blends in loses more often than one that takes a swing, and this joke shows you've healed, which is exactly what a reviewer needs to believe before funding survivor work. But it must stay the *only* joke about the abuse.
6. **The roster is right; the ideas are offers.** Nobody on that page has agreed to anything. The scripts already say "here's how I'd apply it", so keep it that way and never imply endorsement.

---

## 2. Five letter edits before anything else (about 30 minutes; I can do them)

1. **Add the deliverable sentence to the Summary's last paragraph** (about +18 words, landing near 188/200): *"In twelve months: the books professionally reviewed, an open kit anyone can build from, and working pilots with the people I showed you."*
2. **Make "open" true or make the wording honest.** Either license the Decoder data and the NFC guide CC BY-SA tonight (the better option: then the commons claim is a fact today, and it's a page edit plus a deploy), or change both lines to future tense: "…will be openly licensed."
3. **"tools that collect nothing"**: true only if the analytics come off before you submit. If they don't, change it to "tools that need no account."
4. **One public-campaign line in Impact or Milestones:** *"Every object in those videos gets a free build guide, so anyone can make their own."* That turns an insider stunt into a public one, and it's the Creative Advocacy brief exactly.
5. **Set the One-Liner and Summary to "built" or "designed"** depending on how many Fellow videos are actually live at submission (see section 3).

---

## 3. Videos: what is realistic in about 30 hours

Ten one-minute videos plus an intro is about **four to six hours** of making and filming, if the objects are simple. Here's how to do it without breaking the deadline.

**Order of priority, by how much each one moves a reviewer and how fast it is to make:**

| # | Video | Object (fast version) | Why first |
|---|---|---|---|
| 1 | **Intro** | One pendant, rewritten three times | The only video most reviewers will open |
| 2 | **Valentina** | A sticker inside a notebook cover | The sealed note and decoy code are already built; most impressive per minute of effort |
| 3 | **Rose** | A notice laminated with a sticker inside | Elections plus "can't be stickered over" lands with anyone |
| 4 | **Rudy** | A wax-sealed card (you make wax seals) | Your own craft, his protocol |
| 5 | **Arghya** | A desk plate, or a card in a stand | It's already referenced in Impact ("a clerk's desk") |
| 6 | **Tazin** | Two printed cards | Closest to your own work |
| 7 | **delphine** | A press card and a sticker | Simple |
| 8 | **Ammara** | A sticker on a laptop | Simple |
| 9 | **Mathys** | An existing cast piece | Reuses your statues |
| 10 | **Violeta** | A sticker sewn under a fabric scrap | Simple, but film it with care |
| 11 | **Iara** | An auditor card; skip the memorial if time is short | Most sensitive. Do it right or later |

**The rule:** if fewer than all ten are done by **4 PM Pacific** on the 17th, use the "designed… I'm filming them now" fallback lines. The page goes live with the intro plus whatever is finished, and the others are marked "coming before the full application (12 March)". **A half-true "already built" loses; an honest "designed, five filmed" wins.**

**Filming:**
- Phone, vertical, natural light, one take each, your face and your hands.
- No script reading on camera: glance at the three beats (what it does, why it helps, the unique part) and speak.
- Imperfect and real beats polished. It's also proof it isn't AI-made.

---

## 4. Who does what

| Task | Who | When |
|---|---|---|
| The five letter edits above | Me | Tonight, on your word |
| Eleven demo pages (one per Fellow, one for the intro), self-contained, no analytics | Me | Tonight |
| The /foshizzlemozilla page: videos, the book library, tools, one line on limits | Me | Tonight, finished by morning |
| Compressing your phone videos (ffmpeg is installed here) to about 10 MB each so the page loads fast | Me | As each video arrives |
| Remove the Cloudflare analytics beacon site-wide | Me | **Needs your go-ahead (production deploy)** |
| Add CC BY-SA to the Decoder and NFC guide | Me | **Needs your go-ahead (production deploy)** |
| Deploy /foshizzlemozilla | Me | **Needs your go-ahead (production deploy)** |
| Program the tags, make the objects, film | You | Tonight and tomorrow morning |
| Message the psychologist: "May I quote 'could save lives' anonymously?" | You | **Tonight**, so they have a day to answer |
| Read the final letter aloud and change any word you wouldn't say | You | Tomorrow afternoon |
| Paste into the form and submit | You | **By 6 PM Pacific, 17 Dec** |

Every production step goes through `npm run deployed` before I call it live, per the project's own rule.

---

## 5. After you submit (where it's actually won)

If the letter gets you invited to the full application (due **12 March 2027**), the next three months decide it:
1. **Send each Fellow their video.** One short, warm email each, human-sent, no ask beyond "I made this for your project." If even two reply with interest, that's proof of cohort value nobody else will have. This is the strongest move in the whole plan, and it only works after the videos exist.
2. **Sign one psychologist** for paid review, and get one line from them for the application.
3. **Get one shelter and one harm-reduction organization** to say on the record they'd use the kit.
4. **Turn one Fellow idea into a real pilot** (the polling notice and the decoy notebook are the most buildable).
5. **Write the $25,000 budget:** review fees, the security review, materials and MozFest.
6. **Push The Loop v5 to the repo** and put Fractal² online, so every number in the letter has a live source.

---

## 6. What I'm not promising

Nobody can promise a win, and with roughly ten places, most excellent applicants won't get one. This plan maximizes the odds:
- a letter that wins on its words alone;
- a link that turns interest into conviction;
- nothing a sceptical reviewer can catch out;
- a voice nobody else has.

The two things most likely to sink it are both fixable tonight: **a project that can't be summed up in one sentence**, and **one false claim a privacy reviewer can check in ten seconds.**
