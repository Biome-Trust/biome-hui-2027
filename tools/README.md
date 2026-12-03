# Editing the locked hui pages

`index.html` (the invitation with the RSVP form) and `programme/index.html` are password-locked. `v2/` only forwards to the home page (AES-GCM). They hold only encrypted text.
The password is in the invitation email. Never write it into this repo, because the repo is public.

Set it in your shell first: `export HUI_PASSWORD=...`

1. Keep the plain source page (without the form) as `src.html`. If you only have the published files, recover the home page with `python3 tools/lock.py --unlock index.html "$HUI_PASSWORD" > src-home.html` and edit that directly.
2. Edit `src.html`. Don't commit it (it's in .gitignore).
3. Build the home page (adds the RSVP form) and the programme from it:
   `python3 tools/build-v2.py src.html src-home.html ""`
   `python3 tools/build-programme.py src.html src-programme.html ../`
4. Lock both:
   `python3 tools/lock.py src-home.html index.html "$HUI_PASSWORD"`
   `python3 tools/lock.py src-programme.html programme/index.html "$HUI_PASSWORD" ../`

Needs `pip install cryptography`.
