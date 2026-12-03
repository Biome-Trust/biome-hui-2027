# Password-lock a page for GitHub Pages.
# The page is encrypted (AES-GCM, key from PBKDF2-SHA256), so the published file
# holds only ciphertext until the visitor enters the password.
#
#   python3 tools/lock.py SRC.html OUT.html PASSWORD [ASSET_PREFIX]
#   python3 tools/lock.py --unlock LOCKED.html PASSWORD > SRC.html   (recover the plain page)
#
# The password is normalised (trimmed, upper-cased), so capitalisation doesn't matter.
# Never write the password into this repo: it is public.
import sys, os, base64, json, re, hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ITER = 250_000

def key(pw, salt):
    return hashlib.pbkdf2_hmac('sha256', pw.strip().upper().encode(), salt, ITER, 32)

if sys.argv[1] == '--unlock':
    s = open(sys.argv[2]).read()
    d = json.loads(re.search(r'<script id="hui-lock-data" type="application/json">(.*?)</script>', s, re.S).group(1))
    b = lambda x: base64.b64decode(x)
    sys.stdout.write(AESGCM(key(sys.argv[3], b(d['s']))).decrypt(b(d['i']), b(d['c']), None).decode())
    sys.exit()

src, out, pw = sys.argv[1], sys.argv[2], sys.argv[3]
pre = sys.argv[4] if len(sys.argv) > 4 else ''
plain = open(src).read().encode()
salt, iv = os.urandom(16), os.urandom(12)
ct = AESGCM(key(pw, salt)).encrypt(iv, plain, None)
e = lambda x: base64.b64encode(x).decode()
data = json.dumps({'s': e(salt), 'i': e(iv), 'c': e(ct), 'n': ITER})

page = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Biome Hui 2027 - Growing a Regenerative Future</title>
<link rel="icon" href="PRE/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
@font-face{font-family:"Tiempos Headline";src:url("PRE/fonts/tiempos-headline-roman.woff2") format("woff2");font-style:normal;font-display:swap}
@font-face{font-family:"Tiempos Headline";src:url("PRE/fonts/tiempos-headline-italic.woff2") format("woff2");font-style:italic;font-display:swap}
*{box-sizing:border-box}
html,body{margin:0;height:100%;background:#1b3a2d}
.lock{position:relative;min-height:100svh;display:flex;align-items:center;justify-content:center;padding:32px 20px;color:#fff;font:400 16px/1.5 Inter,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased;text-align:center}
.lock-bg{position:absolute;inset:0;background:#1b3a2d url("PRE/img/hui-hero.jpg") center 62%/cover no-repeat}
.lock-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,28,16,.55),rgba(15,28,16,.72))}
.lock-in{position:relative;width:100%;max-width:520px}
.mark{width:150px;height:auto;display:block;margin:0 auto 40px}
h1{font:400 clamp(34px,6vw,58px)/1.02 "Tiempos Headline",Georgia,serif;margin:0 0 18px;letter-spacing:-.01em}
h1 em{font-style:italic}
.sub{font-weight:500;font-size:12.5px;letter-spacing:.2em;text-transform:uppercase;color:#dfe7dd;margin:0 0 40px}
form{display:flex;gap:10px;max-width:420px;margin:0 auto}
label{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
input{flex:1;min-width:0;font:500 16px/1 Inter,Arial,sans-serif;letter-spacing:.08em;color:#fff;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.45);border-radius:999px;padding:16px 22px;outline:none;transition:border-color .2s,background .2s}
input::placeholder{color:rgba(255,255,255,.7);letter-spacing:.02em}
input:focus{border-color:#fff;background:rgba(255,255,255,.16)}
button{flex:0 0 auto;font:600 15px/1 Inter,Arial,sans-serif;color:#244B3A;background:#fff;border:0;border-radius:999px;padding:16px 28px;cursor:pointer;transition:background .2s}
button:hover{background:#EAF2EC}
button:disabled{opacity:.7;cursor:default}
.msg{min-height:1.5em;margin:16px 0 0;font-size:14.5px;color:#dfe7dd}
.msg.err{color:#f3c9b8}
.help{margin:28px 0 0;font-size:13.5px;line-height:1.7;color:rgba(255,255,255,.7)}
.help a{color:#fff}
.shake{animation:shake .4s}
@keyframes shake{20%,60%{transform:translateX(-6px)}40%,80%{transform:translateX(6px)}}
@media (max-width:420px){form{flex-direction:column}button{width:100%}}
@media (prefers-reduced-motion:reduce){.shake{animation:none}}
</style>
</head>
<body>
<main class="lock">
  <div class="lock-bg" aria-hidden="true"></div>
  <div class="lock-in">
    <img class="mark" src="PRE/img/biome-logo-white.png" alt="Biome Trust" width="555" height="196">
    <h1><em>Growing a</em><br>Regenerative Future</h1>
    <p class="sub">Biome Hui · 23–26 Feb 2027</p>
    <form id="lock-form" autocomplete="off">
      <label for="pw">Password</label>
      <input id="pw" type="password" placeholder="Enter the password" autocapitalize="characters" spellcheck="false" required autofocus>
      <button type="submit">Enter</button>
    </form>
    <p class="msg" id="msg" role="status" aria-live="polite"></p>
    <p class="help">The password is in your invitation email.<br>Need help? <a href="mailto:events@biometrust.earth">events@biometrust.earth</a></p>
  </div>
</main>
<script id="hui-lock-data" type="application/json">DATA</script>
<script>
(()=>{
  const D=JSON.parse(document.getElementById('hui-lock-data').textContent);
  const b=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
  const KEY='hui27-pass';
  async function open(pw){
    const base=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw.trim().toUpperCase()),'PBKDF2',false,['deriveKey']);
    const k=await crypto.subtle.deriveKey({name:'PBKDF2',salt:b(D.s),iterations:D.n,hash:'SHA-256'},base,{name:'AES-GCM',length:256},false,['decrypt']);
    const html=new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:b(D.i)},k,b(D.c)));
    try{sessionStorage.setItem(KEY,pw)}catch(e){}
    document.open();document.write(html);document.close();
    if(location.hash){const go=()=>{const el=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(el)el.scrollIntoView()};setTimeout(go,60);setTimeout(go,600)}
  }
  const f=document.getElementById('lock-form'),i=document.getElementById('pw'),m=document.getElementById('msg'),btn=f.querySelector('button');
  let saved=null;try{saved=sessionStorage.getItem(KEY)}catch(e){}
  if(saved){open(saved).catch(()=>{try{sessionStorage.removeItem(KEY)}catch(e){}})}
  f.addEventListener('submit',async e=>{
    e.preventDefault();btn.disabled=true;m.className='msg';m.textContent='Opening…';
    try{await open(i.value)}catch(err){
      btn.disabled=false;m.className='msg err';m.textContent="That password isn't right. Please try again.";
      f.classList.remove('shake');void f.offsetWidth;f.classList.add('shake');i.select();
    }
  });
})();
</script>
</body>
</html>
'''.replace('PRE/', pre).replace('DATA', data)
open(out, 'w').write(page)
print('locked', out, len(page), 'bytes')
