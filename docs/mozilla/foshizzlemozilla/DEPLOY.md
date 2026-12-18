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
