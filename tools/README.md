# Editing the locked hui pages

`index.html` and `v2/index.html` are password-locked (AES-GCM). They hold only encrypted text.
The password is in the invitation email. Never write it into this repo, because the repo is public.

Set it in your shell first: `export HUI_PASSWORD=...`

1. Recover the plain page: `python3 tools/lock.py --unlock index.html "$HUI_PASSWORD" > src.html`
2. Edit `src.html`. Don't commit it (it's in .gitignore).
3. Rebuild v2 from it: `python3 tools/build-v2.py src.html src-v2.html ../`
4. Lock both:
   `python3 tools/lock.py src.html index.html "$HUI_PASSWORD"`
   `python3 tools/lock.py src-v2.html v2/index.html "$HUI_PASSWORD" ../`

Needs `pip install cryptography`.
