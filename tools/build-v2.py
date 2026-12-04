# Build the v2 page (embedded RSVP form) from the live v1 index.html.
import sys, re
src, out, prefix = sys.argv[1], sys.argv[2], sys.argv[3]   # prefix: '' for its own repo, '../' for a /v2/ subfolder
s = open(src).read()
form = open(__import__('os').path.join(__import__('os').path.dirname(__file__),'rsvp-form.html')).read()

old = '''      <p class="one">Pick your days and request a room <br class="m-br">or travel support in the form.</p>
      <a class="btn" href="https://forms.gle/xUamDdzJriXFbtjb9">RSVP for the hui <span aria-hidden="true">→</span></a>
      <p class="email">Questions? <a href="mailto:events@biometrust.earth">events@biometrust.earth</a></p>
    </div>'''
assert old in s
s = s.replace(old, '''      <p class="one">Pick your days and request a room <br class="m-br">or travel support below.</p>
    </div>
    <div class="form-wrap reveal">
''' + form + '''    </div>
    <p class="email">Questions? <a href="mailto:events@biometrust.earth">events@biometrust.earth</a></p>''')

css = '''
/* v2: RSVP form on the page, posting straight into the Google Form */
.hui27 .form-wrap{max-width:920px;margin:clamp(32px,5vw,52px) auto 0;padding:0 max(5vw,20px)}
.hui27 .rsvp-form,.hui27 .rsvp-done{background:#fff;color:var(--ink);text-align:left;border-radius:14px;padding:clamp(24px,4vw,48px);box-shadow:0 18px 50px rgba(0,0,0,.18)}
.hui27 .rsvp-form{display:flex;flex-direction:column;gap:clamp(22px,3vw,30px)}
.hui27 .rsvp-band .rsvp-form p,.hui27 .rsvp-band .rsvp-done p{color:var(--ink);max-width:none;margin:0}
.hui27 .f{display:flex;flex-direction:column;gap:9px;border:0;margin:0;padding:0;min-width:0}
.hui27 .f-l{font:600 15px/1.4 var(--sans);color:#1a1a1a;padding:0}
.hui27 fieldset.f>legend.f-l{margin-bottom:16px}
.hui27 fieldset.f{gap:0}
.hui27 .f-l i{color:var(--tan);font-style:normal}
.hui27 .f-l em{font-style:normal;font-weight:400;color:#666}
.hui27 .f-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.hui27 .f-grid--2{grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.hui27 .rsvp-form input[type=text],.hui27 .rsvp-form input[type=email],.hui27 .rsvp-form input[type=tel],.hui27 .rsvp-form textarea{width:100%;font:400 16px/1.5 var(--sans);color:#1a1a1a;background:var(--card);border:1px solid #cfd8d1;border-radius:8px;padding:12px 14px;transition:border-color .2s,box-shadow .2s}
.hui27 .rsvp-form textarea{resize:vertical;min-height:96px}
.hui27 .rsvp-form input:focus,.hui27 .rsvp-form textarea:focus{outline:none;border-color:var(--green);box-shadow:0 0 0 3px rgba(36,75,58,.15);background:#fff}
.hui27 .rsvp-form .is-bad{border-color:#b5523b!important;box-shadow:0 0 0 3px rgba(181,82,59,.12)}
.hui27 .chips{display:flex;flex-wrap:wrap;gap:8px}
.hui27 .chips label{position:relative;cursor:pointer}
.hui27 .chips input{position:absolute;opacity:0;width:1px;height:1px}
.hui27 .chips span{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border:1px solid #cfd8d1;border-radius:999px;background:#fff;font:500 14.5px/1.3 var(--sans);color:#333;transition:background .15s,border-color .15s,color .15s}
.hui27 .chips label:hover span{border-color:var(--green)}
.hui27 .chips input:checked+span{background:var(--green);border-color:var(--green);color:#fff}
.hui27 .chips input:focus-visible+span{outline:3px solid var(--sage);outline-offset:2px}
.hui27 .chips--days{display:flex;flex-direction:column;gap:8px}
.hui27 .chips--days label{display:block}
.hui27 .chips--days span{display:flex;flex-direction:row;align-items:baseline;gap:18px;width:100%;border-radius:10px;padding:14px 18px;font-size:15.5px}
.hui27 .chips--days b{flex:0 0 96px}
.hui27 .chips--days b{font:600 11px/1.3 var(--sans);letter-spacing:.1em;white-space:nowrap;text-transform:uppercase;color:var(--tan)}
.hui27 .chips--days input:checked+span b{color:var(--sage)}
.hui27 .f-foot{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;padding-top:4px}
.hui27 .btn--submit{margin:0;border:0;cursor:pointer;background:var(--green);color:#fff!important}
.hui27 .btn--submit:hover{background:#1c3d2f}
.hui27 .btn--submit[disabled]{opacity:.6;cursor:default;transform:none}
.hui27 .rsvp-band .f-status{font-size:14.5px;color:#555}
.hui27 .rsvp-band .f-status.is-error{color:#b5523b}
.hui27 .rsvp-done h3{font:400 clamp(26px,3vw,34px)/1.2 var(--serif);color:var(--green);margin:10px 0 12px}
.hui27 .rsvp-done .label{color:var(--tan)}
.hui27 .rsvp-band>p.email{margin-top:28px}
.hui27 .sh-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.hui27 .sh{border:1px solid #dfe6e0;border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:16px;background:#fbfcfb}
.hui27 .rsvp-band .rsvp-form p.sh-h{font:600 15px/1.4 var(--sans);color:var(--green)}
.hui27 .sh-h em{display:block;font-style:normal;font-weight:400;font-size:14px;color:#666}
.hui27 .sh-f{border:0;margin:0;padding:0;min-width:0}
.hui27 .sh-l{font:600 11px/1.3 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--tan);padding:0;margin-bottom:10px}
.hui27 .chips--sm span{padding:8px 13px;font-size:14px}
.hui27 .sh .chips--days span{padding:11px 14px;gap:12px}
.hui27 .sh .chips--days b{flex:0 0 56px}
.hui27 .rsvp-band .rsvp-form p.f-help{font-size:14.5px;color:#555;margin-top:12px}
.hui27 .f-help a{color:var(--green)}
.hui27 .rsvp-form [hidden],.hui27 .rsvp-done[hidden]{display:none!important}
.hui27 .rsvp-done{margin-top:24px;outline:none}
.hui27 .btn--submit.is-done{opacity:1;background:var(--green)}
.hui27 .btn--submit.is-done span{font-size:15px}
.hui27 .rsvp-form :disabled{cursor:default}
.hui27 .rsvp-form input:disabled+span{opacity:.75}
@media (min-width:641px){.hui27 .valley{height:clamp(340px,52vh,560px)!important}}
@media (max-width:640px){.hui27 .sh-grid,.hui27 .f-grid,.hui27 .f-grid--2{grid-template-columns:minmax(0,1fr)}.hui27 .f-foot{flex-direction:column;justify-content:center;text-align:center}.hui27 .rsvp-band .form-wrap{padding:0 20px}}
'''
i = s.rindex('</style>'); s = s[:i] + css + s[i:]

js = r'''<script>
// RSVP form: posts straight into the Biome Hui 2027 Google Form, so responses land in the same sheet.
(()=>{
  const ACTION='https://docs.google.com/forms/d/e/1FAIpQLSe-UZGAdsUCbnJjNXzFVgyA9YkT7euV4qnuwx2iM6ISU4mfuQ/formResponse';
  const form=document.getElementById('rsvp-form'),done=document.getElementById('rsvp-done');
  if(!form)return;
  const status=form.querySelector('.f-status'),btn=form.querySelector('button[type=submit]');
  form.addEventListener('input',e=>e.target.classList.remove('is-bad'));
  // Let a tapped shuttle choice be tapped again to clear it.
  form.querySelectorAll('.sh input[type=radio]').forEach(r=>{r.addEventListener('pointerdown',()=>{r.dataset.was=r.checked?'1':''});r.addEventListener('click',()=>{if(r.dataset.was==='1'){r.checked=false;r.dataset.was=''}})});
  form.addEventListener('submit',async e=>{
    e.preventDefault();
    status.classList.remove('is-error');
    let bad=null;
    form.querySelectorAll('[required]').forEach(el=>{
      const ok=el.type==='email'?/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(el.value.trim()):el.value.trim()!=='';
      el.classList.toggle('is-bad',!ok); if(!ok&&!bad)bad=el;
    });
    if(bad){status.textContent='Please fill in your name, a valid email, your mobile number and an emergency contact.';status.classList.add('is-error');bad.focus();return}
    const body=new URLSearchParams();
    const fd=new FormData(form),g=k=>(fd.get(k)||'').trim();
    for(const [k,v] of fd){ if(k.startsWith('entry.')&&String(v).trim()!=='') body.append(k,String(v).trim()); }
    // Shuttle: each trip has its own date and time on the page; times go to the shuttle checkboxes, dates to the dates question.
    ['pu_time','do_time'].forEach(k=>{ if(g(k)) body.append('entry.293473509',g(k)); });
    const dates=[g('pu_date')&&'Pick-up: '+g('pu_date'),g('do_date')&&'Drop-off: '+g('do_date')].filter(Boolean).join(' | ');
    if(dates) body.append('entry.688485071',dates);
    if(g('travel_help')){ const n=g('entry.1860695815'); body.set('entry.1860695815','Needs other travel assistance.'+(n?' '+n:'')); }
    btn.disabled=true; status.textContent='Sending…';
    try{
      await fetch(ACTION,{method:'POST',mode:'no-cors',body});
      status.textContent='';
      btn.innerHTML='Submitted <span aria-hidden="true">✓</span>';
      btn.classList.add('is-done');
      form.querySelectorAll('input,textarea').forEach(el=>el.disabled=true);
      done.hidden=false; done.focus({preventScroll:true}); done.scrollIntoView({behavior:'smooth',block:'center'});
    }catch(err){
      status.textContent='Something went wrong. Please try again, or email events@biometrust.earth.';
      status.classList.add('is-error'); btn.disabled=false;
    }
  });
})();
</script>
'''
s = s.replace('</body>', js + '</body>')
s = s.replace("(()=>{const r=document.querySelector('.hui27 .rsvp-band'),v=document.querySelector('.hui27 .valley');if(!r||!v)return;const f=()=>v.style.setProperty('--rsvp-h',r.offsetHeight+'px');f();addEventListener('resize',f);addEventListener('load',f);})();\n", '')
if prefix:
    s = s.replace('href="programme/"', 'href="'+prefix+'programme/"')
    s = re.sub(r'''(["'(])(img/|fonts/|favicon\.ico)''', lambda m: m.group(1)+prefix+m.group(2), s)
open(out,'w').write(s)
print('built', out)
