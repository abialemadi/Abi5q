#!/usr/bin/env python3
import base64, pathlib, html

root = pathlib.Path(__file__).parent
photo = pathlib.Path.home() / "workspace/profile-images/user-profile-reference.jpg"
photo_uri = "data:image/jpeg;base64," + base64.b64encode(photo.read_bytes()).decode() if photo.exists() else ""

brands = ["Qatar Development Bank","Business Cloud Center","Qatar Foundation","Sphere","Factory One","AgriteQ","Mazzraty Qatar","Qatar Custom Show","Qatar Charity","Giftaty","Deebco","Eshhar Projects","Doha Driving Academy","Ehsan","Geely Qatar","Al Jazeera 360","Primary Health Care Corporation","Community College of Qatar","Lusail Plus","Al Aziziya Medical Center"]
highlights = ["Al Jazeera","Qatar Museums","Msheireb Museums","FIFA World Cup Qatar 2022","Aspetar","Ras Girtas Power","RKH Qitarat"]

services = [
 ("01","Event hosting (MC)","Official, entertainment and charity events: conferences, ceremonies and community initiatives. I run the room so your event feels effortless."),
 ("02","Content creator & brand ambassador","Content creator since 2020 and commercial actor for major companies: reels, ads, sponsored campaigns and product launches, delivered with a face audiences trust."),
 ("03","Acting","Commercial roles, short scenes and characters for campaigns that need a face people believe."),
 ("04","Training","My program “I Am The Stage”: public speaking and presence training. Posture, eye contact, voice and body language, built through live practice."),
]

works = [
 ("Campaign video","Qatar Development Bank","A campaign video for Qatar Development Bank.",["Finance","Advertising"],["https://www.instagram.com/reel/DXWl9-hsyw_/"]),
 ("Brand collaboration","Business Cloud Center","A brand collaboration with Business Cloud Center, across three reels.",["Advertising","Social"],["https://www.instagram.com/reel/Dfj77jpgyGF/","https://www.instagram.com/reel/Dfw7kvLAGub/","https://www.instagram.com/reel/Dge94vmsmMp/"]),
 ("On-location presenter","Lusail Plus","On-location presenting for Lusail Plus during the FIFA World Cup 2026.",["Presenting","Social"],["https://www.instagram.com/reel/Dachn91o0CH/"]),
 ("Car ad","Geely Qatar","A car ad for Geely Qatar.",["Automotive","Advertising"],["https://www.instagram.com/reel/DOvn8q3jc2y/"]),
 ("Ad film","Al Jazeera 360","An ad film for Al Jazeera 360.",["Media","Advertising"],["https://www.instagram.com/reel/DKAxrO9IiYK/"]),
 ("Hosting","Doha Driving Academy","Hosting for Doha Driving Academy.",["Education","Events"],["https://www.instagram.com/reel/Dc6La8MK5hN/","https://www.instagram.com/reel/DbfTERYKY3d/"]),
 ("Medical ad","Al Aziziya Medical Center","A medical ad for Al Aziziya Medical Center.",["Healthcare","Advertising"],["https://www.instagram.com/reel/C2nQZg2r5Jv/"]),
 ("Training","Qatar Charity","A training session with Qatar Charity.",["Public speaking"],[]),
 ("Social media","Primary Health Care Corporation","An advertising campaign for the Primary Health Care Corporation.",["Healthcare","Social"],["https://www.instagram.com/reel/DZ9hL6eIwA8/"]),
 ("Event hosting","Qatar Custom Show","Hosting at the Qatar Custom Show.",["Events","MC"],["https://www.instagram.com/reel/C3wEUwcrJtE/"]),
 ("Event hosting","Qatar Foundation","Hosting events for Qatar Foundation.",["Education","Events"],["https://www.instagram.com/reel/DQ5aL8qjM3F/"]),
 ("Advertising campaign","Sphere","An ad campaign for Sphere.",["Advertising"],["https://www.instagram.com/reel/DS2c8tCDf4M/"]),
 ("Event hosting","AgriteQ","Hosting AgriteQ, Qatar’s international agricultural exhibition.",["Agriculture","Events"],["https://www.instagram.com/reel/DWD9r8ejn2R/","https://www.instagram.com/reel/DWUfTg0Dg1r/"]),
 ("Presenting","Doha Events","Presenting at Doha events, on stage and on camera.",["Events","Presenting"],["https://www.instagram.com/reel/DY1Q5b3I7u1/"]),
 ("Social campaign","Ehsan","A social campaign with Ehsan.",["Social","Community"],["https://www.instagram.com/reel/DYs2c6WIiB4/","https://www.instagram.com/reel/DYc5l6EIb1y/"]),
 ("Hosting","Eshhar Projects","Hosting Eshhar Projects events.",["Events","MC"],["https://www.instagram.com/reel/DQdX9O_DqLg/"]),
 ("Advertising campaign","Giftaty","An ad campaign for Giftaty.",["Advertising"],["https://www.instagram.com/reel/DM4y7pHILmZ/"]),
 ("Event hosting","Community College of Qatar","Hosting events for the Community College of Qatar.",["Education","Events"],["https://www.instagram.com/reel/DSzVj1kDt0L/"]),
 ("Ramadan ad","Mazzraty","A cinematic Ramadan ad for Mazzraty.",["Advertising","Cinematic"],["https://www.instagram.com/reel/DViBd1cjZ6N/"]),
 ("Training program","I AM THE STAGE","My public speaking and presence program, delivered as live training sessions.",["Public speaking"],["https://www.instagram.com/reel/DVoP8sPjI3z/"]),
 ("Live hosting","LIVE EVENTS","Hosting official, entertainment and charity events live on stage.",["Events","MC"],[]),
]

def esc(s): return html.escape(s, quote=True)

brand_chips = "".join(f'<span class="brand">{esc(b)}</span>' for b in brands*2)
highlight_chips = "".join(f'<span class="chip">{esc(b)}</span>' for b in highlights)
service_cards = "".join(f'''
<article class="card service"><div class="num">{n}</div><h3>{esc(t)}</h3><p>{esc(d)}</p>
<a class="btn ghost" href="#book" data-service="{esc(t)}">Request this service</a></article>''' for n,t,d in services)

work_cards = ""
for i,(kicker,title,desc,tags,links) in enumerate(works,1):
    tag_html = "".join(f'<span class="tag">{esc(t)}</span>' for t in tags)
    if links:
        link_html = "".join(f'<a class="watch" href="{esc(u)}" target="_blank" rel="noopener">▶ Watch on Instagram{"" if len(links)==1 else f" {j}"}</a>' for j,u in enumerate(links,1))
    else:
        link_html = '<span class="watch muted">Live session</span>'
    work_cards += f'''
<article class="card work"><div class="work-top"><span class="kicker">{esc(kicker)}</span><span class="idx">{i:02d}</span></div>
<h3>{esc(title)}</h3><p>{esc(desc)}</p><div class="tags">{tag_html}</div><div class="links">{link_html}</div></article>'''

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Abdullah Al-Hemadi — Portfolio</title>
<meta name="description" content="Abdullah Al-Hemadi — MC, presenter, actor, content creator and trainer from Qatar. Portfolio and booking.">
<style>
:root{{--bg:#04101f;--bg2:#071627;--card:#0a1e33;--line:#1d3550;--gold:#d9b26a;--text:#fff;--muted:#b8c6d8}}
*{{box-sizing:border-box}} html{{scroll-behavior:smooth}}
body{{margin:0;background:radial-gradient(1000px 600px at 80% -10%,#12325a 0,transparent 60%),var(--bg);color:var(--text);font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;line-height:1.6}}
a{{color:inherit}} .wrap{{max-width:1100px;margin:0 auto;padding:0 20px}}
header{{position:sticky;top:0;z-index:10;background:rgba(4,16,31,.88);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}
.nav{{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 0}}
.logo{{display:flex;align-items:center;gap:10px;font-weight:800;text-decoration:none}}
.logo .mark{{width:40px;height:40px;border:2px solid var(--gold);border-radius:50%;display:grid;place-items:center;color:var(--gold);font-size:14px}}
nav.links{{display:flex;gap:18px;flex-wrap:wrap}} nav.links a{{color:var(--muted);text-decoration:none;font-size:14px}} nav.links a:hover{{color:var(--gold)}}
.hero{{padding:72px 0 48px;display:grid;grid-template-columns:1.4fr .8fr;gap:36px;align-items:center}}
.eyebrow{{color:var(--gold);letter-spacing:.22em;text-transform:uppercase;font-size:12px;font-weight:700}}
h1{{font-size:clamp(44px,8vw,84px);line-height:.98;margin:14px 0;text-transform:uppercase;letter-spacing:.01em}}
h2{{font-size:clamp(30px,5vw,48px);line-height:1.08;margin:10px 0 18px}}
.role{{color:var(--gold);font-weight:700;letter-spacing:.08em;text-transform:uppercase}}
.lead{{color:var(--muted);font-size:19px;max-width:560px}}
.btn{{display:inline-block;padding:13px 24px;border-radius:999px;background:var(--gold);color:#1a1206;font-weight:800;text-decoration:none;border:1px solid var(--gold)}}
.btn.ghost{{background:transparent;color:var(--gold)}} .btn:hover{{filter:brightness(1.08)}}
.cta{{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}}
.portrait{{justify-self:center;width:min(320px,80vw);aspect-ratio:1;border-radius:50%;border:3px solid var(--gold);padding:10px;background:radial-gradient(circle at 50% 35%,#2a4a73,#071627 70%)}}
.portrait img{{width:100%;height:100%;object-fit:cover;border-radius:50%;display:block}}
section{{padding:56px 0}} .marquee{{overflow:hidden;border-block:1px solid var(--line);padding:18px 0}}
.track{{display:flex;gap:14px;width:max-content;animation:scroll 42s linear infinite}}
@keyframes scroll{{to{{transform:translateX(-50%)}}}}
.brand{{white-space:nowrap;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:8px 16px;background:var(--bg2)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
.card{{background:linear-gradient(180deg,var(--card),var(--bg2));border:1px solid var(--line);border-radius:18px;padding:22px}}
.card h3{{margin:8px 0}} .card p{{color:var(--muted)}} .num{{color:var(--gold);font-weight:900;font-size:26px}}
.roles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin:24px 0}}
.chip,.tag{{display:inline-block;border:1px solid var(--line);color:var(--muted);border-radius:999px;padding:6px 12px;margin:0 6px 8px 0;font-size:13px}}
.work-top{{display:flex;justify-content:space-between;align-items:center}}
.kicker{{color:var(--gold);text-transform:uppercase;letter-spacing:.14em;font-size:11px;font-weight:800}} .idx{{color:var(--muted)}}
.watch{{display:inline-block;margin:10px 8px 0 0;color:var(--gold);font-weight:700;text-decoration:none}} .watch.muted{{color:var(--muted)}}
.social a{{text-decoration:none}} .social h3{{color:var(--gold)}}
form{{display:grid;gap:14px;max-width:640px}} label{{font-weight:700}}
input,select{{width:100%;padding:14px;border-radius:12px;border:1px solid var(--line);background:var(--bg2);color:var(--text);font:inherit}}
.preview{{background:var(--bg2);border:1px dashed var(--gold);border-radius:14px;padding:16px;color:var(--muted);white-space:pre-wrap}}
footer{{border-top:1px solid var(--line);padding:28px 0;color:var(--muted);display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}}
@media(max-width:760px){{.hero{{grid-template-columns:1fr;padding-top:44px}} nav.links{{display:none}}}}
</style>
</head>
<body>
<header><div class="wrap nav">
<a class="logo" href="#home"><span class="mark">AH</span> Abdullah Al-Hemadi</a>
<nav class="links"><a href="#about">About</a><a href="#services">Services</a><a href="#work">Work</a><a href="#follow">Follow</a><a href="#book">Book a service</a></nav>
</div></header>

<main id="home" class="wrap">
<div class="hero">
<div>
<div class="role">MC | Presenter | Actor | Content Creator | Trainer</div>
<h1>Abdullah<br>Al-Hemadi</h1>
<p class="lead">Event host (MC), commercial actor and presenter, content creator and trainer. From Qatar to the Gulf.</p>
<div class="cta"><a class="btn" href="#work">Watch my work</a><a class="btn ghost" href="#book">Contact me</a></div>
</div>
<div class="portrait"><img src="{photo_uri}" alt="Abdullah Al-Hemadi"></div>
</div>
</main>

<div class="marquee" aria-label="Worked with"><div class="track">{brand_chips}</div></div>

<main class="wrap">
<section id="about">
<div class="eyebrow">About</div>
<h2>16+ years of professional experience, from behind the scenes to the stage.</h2>
<p class="lead">I’m Abdullah Al-Hemadi, from Qatar. I currently work as a procurement officer in the energy sector.</p>
<div class="roles">
<article class="card"><div class="num">01</div><h3>Procurement Officer</h3><p>Energy sector — current</p></article>
<article class="card"><div class="num">02</div><h3>Content Creator &amp; Commercial Actor</h3><p>For major companies, since 2020</p></article>
<article class="card"><div class="num">03</div><h3>Event Host</h3><p>Official, entertainment and charity events</p></article>
<article class="card"><div class="num">04</div><h3>Brand Ambassador &amp; Public Relations Consultant</h3><p>Business Cloud Center</p></article>
</div>
<h3>Career highlights</h3><div>{highlight_chips}</div>
<h3>Education</h3>
<ul>
<li>Diploma in Business Administration — Community College of Qatar</li>
<li>Bachelor’s Degree in Business Management — University of Aberdeen</li>
<li>Master’s Degree in International Business Management — University of Aberdeen</li>
</ul>
</section>

<section id="services">
<div class="eyebrow">Services</div><h2>Four ways to work together.</h2>
<div class="grid">{service_cards}</div>
</section>

<section id="work">
<div class="eyebrow">Work</div><h2>See the presence before you book.</h2>
<div class="grid">{work_cards}</div>
</section>

<section id="follow">
<div class="eyebrow">Follow</div><h2>Where to find me every day.</h2>
<div class="grid social">
<a class="card" href="https://www.instagram.com/abi5q/" target="_blank" rel="noopener"><h3>Instagram</h3><p>Reels, ideas and purposeful social content</p><strong>@abi5q</strong></a>
<a class="card" href="https://www.snapchat.com/add/abi5q" target="_blank" rel="noopener"><h3>Snapchat</h3><p>Daily life and behind the scenes</p><strong>@abi5q</strong></a>
<a class="card" href="https://www.tiktok.com/@abi.5q" target="_blank" rel="noopener"><h3>TikTok</h3><p>Short clips and trends</p><strong>@abi.5q</strong></a>
</div>
</section>

<section id="book">
<div class="eyebrow">Book a service</div>
<h2>Got an event or a campaign? Let’s start.</h2>
<p class="lead">Pick a service, add a few details, and see your message ready below.</p>
<form id="booking">
<label>Which service do you need?
<select id="service">
<option>Event hosting (MC)</option>
<option>Content creator &amp; brand ambassador</option>
<option>Acting</option>
<option>Training</option>
</select></label>
<label>Your name <input id="name" type="text" autocomplete="name" placeholder="Your name"></label>
<label>Details (date, place, type of event) <input id="details" type="text" placeholder="Date, place, type of event"></label>
<div><strong>Message preview</strong><div class="preview" id="preview"></div></div>
<div class="cta">
<a class="btn" id="whatsapp" href="#" target="_blank" rel="noopener">Send request via WhatsApp</a>
<a class="btn ghost" href="https://www.instagram.com/abi5q/" target="_blank" rel="noopener">Or send via Instagram</a>
</div>
</form>
</section>
</main>

<footer><div class="wrap" style="display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;width:100%">
<span>Portfolio 2026</span><span>@abi5q · @abi.5q</span><span>© 2026 All rights reserved</span>
</div></footer>

<script>
const service=document.getElementById('service'),nameEl=document.getElementById('name'),details=document.getElementById('details'),
preview=document.getElementById('preview'),wa=document.getElementById('whatsapp');
function update(){{
  let msg="Hello Abdullah, I’d like to request a service: "+service.value;
  if(nameEl.value.trim()) msg+="\\nName: "+nameEl.value.trim();
  if(details.value.trim()) msg+="\\nDetails: "+details.value.trim();
  preview.textContent=msg;
  wa.href="https://wa.me/97455000321?text="+encodeURIComponent(msg);
}}
[service,nameEl,details].forEach(el=>el.addEventListener('input',update)); update();
document.querySelectorAll('[data-service]').forEach(a=>a.addEventListener('click',()=>{{
  const map={{"Event hosting (MC)":0,"Content creator & brand ambassador":1,"Acting":2,"Training":3}};
  if(a.dataset.service in map){{service.selectedIndex=map[a.dataset.service];update();}}
}}));
</script>
</body>
</html>
'''

(root / "index.html").write_text(page, encoding="utf-8")
(root / "README.md").write_text(
"# Abdullah Al-Hemadi — Portfolio\n\nPersonal portfolio and booking page for Abdullah Al-Hemadi (@abi5q): MC, presenter, actor, content creator and trainer from Qatar.\n\nSingle static page: open `index.html`, or publish with GitHub Pages (Settings → Pages → Deploy from branch → `main` / root).\n",
encoding="utf-8")
print("works", len(works), "brands", len(brands), "html_bytes", len(page.encode()))
