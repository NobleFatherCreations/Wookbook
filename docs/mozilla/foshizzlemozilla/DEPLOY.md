# How /foshizzlemozilla is served

- **Page site:** Netlify site `noble-mozilla-ideas` (id `ff56c575-a3dd-4d0c-b193-25a8cfcbc21b`), one file, `index.html`. Deploy `6b24a9def773debde4588ffd` (18 Dec 2026, personal notes version). Live at https://noble-mozilla-ideas.netlify.app/ and byte-identical to `index.html` here.
- **Address on the main domain:** needs two lines in the hub's `_redirects` (`hub/catalogue-redesign._redirects` in the Books repo), then a hub deploy:

```
/foshizzlemozilla      https://noble-mozilla-ideas.netlify.app/        200
/foshizzlemozilla/*    https://noble-mozilla-ideas.netlify.app/:splat  200
```

- **Rebuild the page:** `python3 docs/mozilla/foshizzlemozilla/build-page.py`, then redeploy the one file to the page site.
- **Video:** set `VIDEO = True` in `build-page.py` once `intro.mp4` is uploaded beside `index.html`.
- **Warning for any hub deploy:** the hub deploy replaces the whole site. Whoever deploys the hub next must keep the two lines above in `_redirects`, or the address stops working. The hub staging used was commit `08a9e4dc2` of branch `claude/laughing-lamport-n1mgkw`, with `catalogue-redesign.html` as `index.html` and `catalogue-redesign._redirects` as `_redirects`. All 158 other files matched the live site byte for byte.

Hub deployed 2026-12-18: deploy 6b24b3e43007fd52f9faa2e5 (previous 6b24a37d77b0b02d2cdac9ce). /foshizzlemozilla now proxies noble-mozilla-ideas.netlify.app.

Hub redeployed 2026-12-18 21:3x PT as 6b24c0f0e8f48b5e3c39fea2 after the other session deployed hub v23 (6b24ba99) WITHOUT the /foshizzlemozilla lines (the address 404ed). Staged from Books branch claude/laughing-lamport-n1mgkw hub/ plus the two lines. ANY future hub deploy from that branch must include these two rules in hub/catalogue-redesign._redirects or the address breaks again. Page site deploy: 6b24c0d49966ac9f318747d0.

Page + both films deployed 2026-12-18 22:5x PT: deploy 6b24d560f9261932cc36534d (intro.mp4, demo.mp4, posters). Main domain /foshizzlemozilla serves it.

FINAL deploy 2026-12-18 PT: 6b24d5ca8cb66eb935a19456. Files sit at the page site ROOT (the hub strips /foshizzlemozilla before proxying), plus a site-level _redirects rule /foshizzlemozilla/* -> /:splat so the same absolute URLs work on noble-mozilla-ideas.netlify.app. Film URLs in the page are absolute (/foshizzlemozilla/intro.mp4): relative ones 404 at the clean path. A deploy folder needs: index.html, intro.mp4, demo.mp4, poster-intro.jpg, poster-demo.jpg, _redirects (one line: /foshizzlemozilla/*  /:splat  200).
