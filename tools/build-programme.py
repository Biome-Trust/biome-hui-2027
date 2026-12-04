import re
# Build the programme page from the plain invitation page (reuses its head, styles, footer and scripts).
#   python3 tools/build-programme.py SRC_INDEX.html OUT.html PREFIX
# PREFIX is '../' when the page lives at /programme/.
import sys, re, html
src, out, pre = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src).read()

head = s[:s.index('<div class="hui27">')]
foot = s[s.index('<footer>'):]
head = head.replace('<title>', '<title>Programme | ', 1) if '<title>' in head else head

E = lambda t: html.escape(t, quote=False)

MEAL = {'Morning Practice', 'Breakfast', 'Lunch'}
days = [
  dict(id='mon', label='Mon 22 Feb', date='Monday 22 February', title='Arrival & Connection', sub=None, host=None,
       inquiry=None, people=None,
       rows=[('3:00pm','Arrival, accommodation check-in & informal connection',None),
             ('3:00pm','Afternoon tea on arrival',None),
             ('4:30pm','Welcome circle, karakia & introductions',None),
             ('5:30pm','Connecting with the whenua','Optional silent walk around Woodcote'),
             ('6:00pm','Farm-fresh welcome dinner',None),
             ('8:00pm','Optional fireside gathering, waiata & storytelling',None)],
       note='Intention: Arrive as people first, before gathering around our work.'),
  dict(id='tue', label='Tue 23 Feb', date='Tuesday 23 February', title='Land Regeneration',
       sub='Restoring Our Relationship with the Living World', host='Zeb',
       inquiry='What does it take to regenerate the health of our landscapes and the communities connected to them?',
       people='Land regeneration grantees, ecological practitioners, community stewards, kaupapa Māori initiatives, and interested partners.',
       rows=[('7:30am','Morning Practice',None),('8:30am','Breakfast',None),
             ('9:30am','Opening Circle & Listening Walks','What brought us to this work? What is the land teaching us?'),
             ('11:00am',"Land Stewards' Circle",'Sharing restoration journeys, practical learning, challenges, and opportunities for mutual support'),
             ('12:30pm','Lunch',None),
             ('2:00pm','Learning on the Whenua','Farm walks and experiential workshops exploring soil, biodiversity, waterways, food systems, and ecological stewardship'),
             ('3:30pm','Afternoon Tea & Reflection','Reflection invitation'),
             ('4:00pm','Rest & Weave','Unstructured time for rest, walks, and conversations'),
             ('6:00pm','Dinner','Te Whare Kai'),
             ('8:00pm','Fireside Gathering','Optional storytelling, waiata, and conversation')],
       note=None),
  dict(id='wed', label='Wed 24 Feb', date='Wednesday 24 February', title='Frontier Ecology',
       aka='(Measuring Regeneration)', sub='Recognising What Matters', host='Brian',
       inquiry='How might we better understand, measure, and communicate the regeneration of living systems?',
       people='MRV practitioners, land stewards, ecological researchers, technology innovators, nature-credit initiatives, and interested funders.',
       rows=[('7:30am','Morning Practice',None),('8:30am','Breakfast',None),
             ('9:30am','Opening Circle & Listening Walks','Reflections from the land regeneration day and connections across disciplines'),
             ('11:00am','The Emerging MRV Ecosystem','Sharing approaches, challenges, and opportunities across ecological monitoring, verification, and nature-credit initiatives'),
             ('12:30pm','Lunch',None),
             ('2:00pm','MRV in Practice','Field demonstrations exploring soil, biodiversity, water, carbon, and landscape monitoring at Mangaroa Farms'),
             ('3:30pm','Afternoon Tea & Reflection','Reflection invitation'),
             ('4:00pm','Rest & Weave / Optional Working Session','Connecting measurement, land stewardship, community knowledge, and regenerative finance'),
             ('6:00pm','Dinner',None),
             ('8:00pm','Evening Programme','Optional sound journey, breathwork, or informal conversations')],
       note='Potential contributors include Mangaroa Farms, Groundtruth, Silvi, Hypercerts, Ma Earth, and Aotearoa nature-credit initiatives.'),
  dict(id='thu', label='Thu 25 Feb', date='Thursday 25 February', title='Regenerative Finance',
       sub='Resourcing a Flourishing Future', host='Matthew',
       inquiry='How might financial systems and relationships better serve the regeneration of life?',
       people='Philanthropic funders, regenerative finance practitioners, Ma Earth collaborators, land projects, community leaders, and interested partners.',
       rows=[('7:30am','Morning Practice',None),('8:30am','Breakfast',None),
             ('9:30am','Opening Circle & Listening Walks','Connecting funders, practitioners, and grantees through shared inquiry'),
             ('11:00am','Regenerative Finance & Philanthropy','Exploring patient capital, trust, reciprocity, and funding beyond conventional grant cycles'),
             ('12:30pm','Lunch',None),
             ('2:00pm','Ma Earth: Next Campaign Opening & Collective Exploration','Introducing the Aotearoa campaign and funding pool, exploring its approach, and mapping opportunities for collaboration'),
             ('3:30pm','Afternoon Tea & Reflection','Reflection invitation'),
             ('4:00pm','From Funding to Reciprocity','Collaborative working groups exploring capital mobilisation, support for land projects, and storytelling to grow the wider movement'),
             ('6:00pm','Shared Harvest Dinner','Welcoming participants from across the four thematic communities'),
             ('8:00pm','The Living Weave','Celebration through stories, music, waiata, creative expression, and connection')],
       note="The afternoon provides dedicated space for Ma Earth's campaign and the relationships that could help bring it to life."),
  dict(id='fri', label='Fri 26 Feb', date='Friday 26 February', title='Regenerative Education & Beyond',
       sub='Becoming the Humans the Future Needs', host='Catlin',
       inquiry='How can we cultivate in ourselves and our youth the capacities, relationships, and ways of being needed for life to thrive across generations?',
       people='Educators, rangatahi, cultural practitioners, community leaders, human development practitioners, and interested partners.',
       rows=[('7:30am','Morning Practice',None),('8:30am','Breakfast',None),
             ('9:30am','Opening Circle & Listening Walks','What has life taught us that we wish we had learned earlier?'),
             ('11:00am','Growing the Humans the Future Needs','An intergenerational conversation about the capacities, relationships, and ways of being needed to thrive in an uncertain future'),
             ('12:30pm','Lunch',None),
             ('2:00pm','Regenerative Learning in Practice','Experiential offerings including nature journaling, theatre, and activities shared by participants'),
             ('3:30pm','Afternoon Tea & Reflection','Reflection invitation'),
             ('4:00pm','Weaving a Lifelong Learning Ecosystem','Mapping opportunities to support human growth across ages, communities, and settings, and connecting these to the wider Biome ecosystem'),
             ('5:00pm','Closing Circle & Karakia','Shared reflections, relationships to carry forward, and a gift of seeds'),
             ('6:00pm','Optional Farewell Dinner','For those staying or wishing to continue conversations')],
       note=None),
]

def link(t):
    t = E(t)
    t = t.replace('Ma Earth', '<a href="https://maearth.com" target="_blank" rel="noopener">Ma Earth</a>', 1)
    t = t.replace('Mangaroa Farms', '<a href="https://mangaroa.org" target="_blank" rel="noopener">Mangaroa Farms</a>', 1)
    return t

def day_html(d, i):
    rows = []
    for t, title, desc in d['rows']:
        light = title in MEAL or bool(re.search(r'\b(breakfast|lunch|dinner|tea)\b', title, re.I))
        rows.append(f'''          <li class="slot{' slot--light' if light else ''}"><span class="t">{E(t)}</span><div><p class="st">{E(title)}</p>{f'<p class="sd">{link(desc)}</p>' if desc else ''}</div></li>''')
    meta = []
    if d.get('host'): meta.append(f'<p class="meta"><span class="label">Host</span>{E(d["host"])}</p>')
    if d.get('inquiry'): meta.append(f'<p class="meta"><span class="label">Core inquiry</span>{E(d["inquiry"])}</p>')
    if d.get('people'): meta.append(f'<p class="meta"><span class="label">Participants</span>{link(d["people"])}</p>')
    aka = f' <span class="aka">{E(d["aka"])}</span>' if d.get('aka') else ''
    return f'''  <section class="day{' day--alt' if i % 2 else ''}" id="{d['id']}">
    <div class="wrap day-grid">
      <div class="day-head reveal">
        <p class="label">{E(d['date'])}</p>
        <h2 class="kia">{E(d['title'])}{aka}</h2>
        {f'<p class="day-sub">{E(d["sub"])}</p>' if d.get('sub') else ''}
        {''.join(meta)}
      </div>
      <div class="reveal">
        <ol class="slots">
{chr(10).join(rows)}
        </ol>
        {f'<p class="day-note">{link(d["note"])}</p>' if d.get('note') else ''}
      </div>
    </div>
  </section>'''

def pill(d):
    w, n, m = d['label'].split(' ')
    return f'<a href="#{d["id"]}"><span class="dw">{E(w)}</span> <span class="dn">{E(n)}</span><span class="dm"> {E(m)}</span></a>'
nav = ''.join(pill(d) for d in days)

css = '''<style>
/* programme page */
.hui27 .cover--short{min-height:86svh}
.hui27 .cover--short h1{font-size:clamp(47px,9.3vw,112px)}
@media (min-width:641px){.hui27 .cover--short .mark{position:relative;top:-6vh}}
.hui27 .cover--short .sub .d2{display:none}
.hui27 .cover--short .sub .loc{display:block}
.hui27 .cover--short .sub .d1{display:inline!important}
.hui27 .cover--short .sub span{display:inline}
.hui27 .cover--short .sub span.loc{display:block}
.hui27 .back{position:absolute;top:22px;left:max(5vw,20px);z-index:3;color:#fff;font:500 13px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;text-decoration:none!important;opacity:.85}
.hui27 .back:hover{opacity:1}
.hui27 .intro{padding:clamp(56px,9vh,110px) 0 clamp(40px,6vh,72px)}
.hui27 .intro .letter .lede{margin-bottom:0}
.hui27 .intro .label{margin-bottom:12px;color:var(--tan)}
.hui27 .intro-card .label{font:italic 400 clamp(23px,2.2vw,26.5px)/1.2 var(--serif);letter-spacing:0;text-transform:none;margin-bottom:0}
.hui27 .intro-card .label+p{margin-top:12px}
.hui27 .intro h2.kia{text-align:center}
.hui27 .intro-cards{align-items:stretch}
.hui27 .intro-card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:clamp(22px,3vw,34px)}
.hui27 .intro-card p.lede{font-size:clamp(16px,1.5vw,18px);line-height:1.6;max-width:none}
.hui27 .daynav{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.hui27 .daynav .wrap{display:flex;gap:8px;justify-content:center;overflow-x:auto;padding-top:12px;padding-bottom:12px;scrollbar-width:none}
.hui27 .daynav .wrap::-webkit-scrollbar{display:none}
.hui27 .daynav a{flex:0 0 auto;padding:13px 22px;border:1px solid #cfd8d1;border-radius:999px;font:600 13px/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:#333;text-decoration:none!important;transition:background .15s,color .15s,border-color .15s}
.hui27 .daynav a.on{background:var(--green);border-color:var(--green);color:#fff}
@media (hover:hover){.hui27 .daynav a:not(.on):hover{border-color:var(--green);color:var(--green)}}
.hui27 .daynav a{-webkit-tap-highlight-color:transparent}
.hui27 .day{padding:clamp(56px,9vh,104px) 0;scroll-margin-top:60px}
.hui27 .day--alt{background:var(--card)}
.hui27 .day-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:clamp(28px,6vw,88px);align-items:start}
.hui27 .day-head{position:sticky;top:96px}
.hui27 .day-head h2.kia{margin:6px 0 10px}
.hui27 .day-head .aka{display:block;font-size:.5em;font-style:italic;color:#555;margin-top:6px}
.hui27 .day-sub{font:italic 400 clamp(19px,1.9vw,22px)/1.35 var(--serif);color:var(--green);margin:0 0 22px}
.hui27 .meta{font-size:15.5px;line-height:1.55;color:#333;margin:0}
.hui27 .meta+.meta{margin-top:14px}
.hui27 .meta .label{display:block;margin-bottom:3px;font-size:11.5px}
.hui27 .slots{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}
.hui27 .slot{display:grid;grid-template-columns:84px minmax(0,1fr);gap:18px;padding:16px 0;border-bottom:1px solid var(--rule)}
.hui27 .slot .t{font:600 12.5px/1.9 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--tan);white-space:nowrap}
.hui27 .slot .st{font:400 clamp(19px,1.8vw,22px)/1.3 var(--serif);color:#1a1a1a;margin:0}
.hui27 .slot .sd{font-size:15.5px;line-height:1.55;color:#444;margin:4px 0 0;max-width:62ch}
.hui27 .slot--light .st{font:500 15px/1.9 var(--sans);color:#777}
.hui27 .slot--light .sd{font-size:14px;color:#8a8a8a;margin-top:0}
.hui27 .day-note{margin:20px 0 0;font:italic 400 17px/1.5 var(--serif);color:#555;max-width:62ch}
.hui27 .weave{background:var(--green);color:#fff;text-align:center;padding:clamp(64px,10vh,120px) 0}
.hui27 .weave h2{font:400 clamp(32px,4.4vw,50px)/1.1 var(--serif);color:#fff;margin:0 0 16px}
.hui27 .weave p{color:#dfe7dd;max-width:56ch;margin:0 auto}
.hui27 .weave p.quote{font:italic 400 clamp(20px,2.2vw,26px)/1.4 var(--serif);color:#fff;margin:clamp(40px,6vw,56px) auto 0;max-width:none;text-wrap:balance}
@media (max-width:760px){.hui27 .weave p.quote{max-width:30ch}.hui27 .weave .d-br{display:none}}
.hui27 .weave .btns{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:34px}
.hui27 .weave .btn{margin-top:0}
.hui27 .btn--ghost{background:transparent!important;color:#fff!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.6)}
.hui27 .btn--ghost:hover{box-shadow:inset 0 0 0 1px #fff}
@media (max-width:860px){.hui27 .day-grid{grid-template-columns:minmax(0,1fr)}.hui27 .day-head{position:static}.hui27 .daynav .wrap{justify-content:flex-start}}
@media (max-width:640px){
  .hui27 .day{scroll-margin-top:84px}
  .hui27 .daynav .wrap{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;padding:10px 12px;overflow:visible}
  .hui27 .daynav a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:58px;padding:8px 2px;border-radius:14px;letter-spacing:.08em}
  .hui27 .daynav .dw{font-size:11px}
  .hui27 .daynav .dn{font:400 21px/1 var(--serif);letter-spacing:0;text-transform:none}
  .hui27 .daynav .dm{display:none}
}
@media (max-width:640px){.hui27 .cover--short{min-height:100svh}.hui27 .cover--short h1{font-size:12.2vw}.hui27 .intro .wrap{padding:0 24px}.hui27 .intro h2.kia{padding:0 16px}.hui27 .slot{grid-template-columns:70px minmax(0,1fr);gap:12px}.hui27 .day{padding:48px 0}}
</style>
'''

body = f'''<div class="hui27">
  <header class="cover cover--short" id="cover">
    <a class="back" href="{pre}">← Invitation</a>
    <div class="cover-bg" style="--hero:url('{pre}img/hui-hero.jpg')"></div>
    <div class="cover-inner">
      <img class="mark" src="{pre}img/biome-logo-white.png" alt="Biome Trust" width="555" height="196">
      <h1><em>The</em><br>Programme</h1>
      <p class="sub"><span>Biome Hui</span><span class="dot d1" aria-hidden="true"> · </span><span>22–26 Feb 2027</span><span class="dot d2" aria-hidden="true"> · </span><span class="loc">Mangaroa Farms, NZ</span></p>
    </div>
    <a class="scroll-cue" href="#intro" aria-label="Scroll to the programme">
      <span>Scroll</span>
      <svg width="22" height="26" viewBox="0 0 22 26" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 3v18M4 14l7 7 7-7"/></svg>
    </a>
  </header>

  <section class="intro" id="intro">
    <div class="wrap">
      <h2 class="kia reveal">Growing a <br class="m-br">Regenerative Future</h2>
      <div class="letter intro-cards reveal">
        <div class="intro-card">
          <p class="label">Core inquiry</p>
          <p class="lede">How might we strengthen the relationships, knowledge, and resources needed for life to thrive across generations?</p>
        </div>
        <div class="intro-card">
          <p class="label">Our intention</p>
          <p class="lede">To deepen the weave among <a href="https://biometrust.earth" target="_blank" rel="noopener">Biome Trust</a> grantees and partners through shared learning, stronger relationships, and opportunities for reciprocal support and collaboration.</p>
        </div>
      </div>
    </div>
  </section>

  <nav class="daynav" aria-label="Days"><div class="wrap">{nav}</div></nav>

{chr(10).join(day_html(d, i) for i, d in enumerate(days))}

  <section class="weave" id="weave">
    <div class="wrap reveal">
      <p class="label" style="color:var(--sage)">Continuing the Weave</p>
      <h2>Throughout the hui</h2>
      <p>We will make space for deep listening, shared learning, informal conversations, and connections across the four themes.</p>
      <div class="btns">
        <a class="btn" href="{pre}">RSVP <span aria-hidden="true">→</span></a>
      </div>
      <p class="quote">Regeneration is not something any of us can accomplish alone.<br class="d-br"> It is something we grow together.</p>
    </div>
  </section>
</div>

'''

js = '''<script>
(()=>{
  const nav=document.querySelector('.hui27 .daynav .wrap'); if(!nav) return;
  const links=[...nav.querySelectorAll('a')];
  const secs=links.map(a=>document.querySelector(a.getAttribute('href')));
  let lock=false, t=null, cur=-1;
  const set=i=>{ if(i===cur) return; cur=i; links.forEach((l,k)=>l.classList.toggle('on',k===i));
    if(i>=0 && nav.scrollWidth>nav.clientWidth+2){ const l=links[i]; nav.scrollTo({left:l.offsetLeft-(nav.clientWidth-l.offsetWidth)/2,behavior:'smooth'}); } };
  const pick=()=>{ if(lock) return; const y=innerHeight*0.35; let i=-1;
    secs.forEach((s,k)=>{ if(s && s.getBoundingClientRect().top<=y) i=k; }); set(i); };
  links.forEach((a,k)=>a.addEventListener('click',()=>{ set(k); lock=true; clearTimeout(t);
    const done=()=>{ lock=false; removeEventListener('scrollend',done); };
    addEventListener('scrollend',done,{once:true}); t=setTimeout(done,1200); }));
  let raf=0; addEventListener('scroll',()=>{ if(raf) return; raf=requestAnimationFrame(()=>{ raf=0; pick(); }); },{passive:true});
  pick();
})();
</script>
'''

page = head + css + body + foot
page = page.replace('</body>', js + '</body>')
# asset paths from the main page (footer logo etc.)
if pre:
    page = re.sub(r'''(["'(])(img/|fonts/|favicon\.ico)''', lambda m: m.group(1)+pre+m.group(2), page)
# drop the valley-height script (no valley here)
page = page.replace("(()=>{const r=document.querySelector('.hui27 .rsvp-band'),v=document.querySelector('.hui27 .valley');if(!r||!v)return;const f=()=>v.style.setProperty('--rsvp-h',r.offsetHeight+'px');f();addEventListener('resize',f);addEventListener('load',f);})();\n", '')
open(out, 'w').write(page)
print('built', out)
