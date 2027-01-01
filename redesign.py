"""Approved Dec 26 2026 redesign transform, applied by build.py."""
import re

def apply(html):

    # --- strip machine names/specs/photos (hard rule) ---
    html = html.replace('assets/machine-e1.jpg','assets/gallery/tumbler-summer-vibes.jpg')
    html = html.replace('alt="eufyMake E1 UV printer"','alt="Custom UV-printed tumbler"')
    html = html.replace('assets/machine-p1s.jpg','assets/crystal/crystal-acrylic-edge-lit.jpg')
    html = html.replace('alt="Bambu Lab P1S 3D printer"','alt="Custom made piece"')
    html = html.replace('Printed on our Bambu Lab — ','')
    html = html.replace('assets/gallery/e1-printing-tumbler.jpg','assets/gallery/tumbler-man-of-faith.jpg')
    html = html.replace('alt="Tumbler being UV printed on the eufyMake E1"','alt="Custom printed tumbler"')
    # spec prefixes in captions
    html = re.sub(r'<span>(?:\d+W [^<·]*· )', '<span>', html)
    html = re.sub(r'<span>(?:\d+W [^<]*|CO2 / Diode|CO2 · [^<]*|Diode|UV / [^<]*|UV / Fiber / MOPA)</span>', '', html)
    html = re.sub(r'on our eufyMake E1,? ?', '', html)
    html = re.sub(r'with the UV laser', 'with precision laser engraving', html)
    html = re.sub(r'cut and engraved on our [^,.]*, ', 'cut and engraved, ', html)
    html = html.replace('55W CO2 and 20W diode galvo lasers, ','precision lasers, ')
    html = html.replace('55W CO2 and 20W diode galvo lasers','precision lasers')
    html = re.sub(r'eufyMake community \(Katniss_e\)', 'the maker community', html)
    html = re.sub(r'eufyMake E1\.?', 'our studio.', html)
    html = re.sub(r'eufyMake E1', 'our studio', html)

    html = re.sub(r' · CO2 / Diode</span>', '</span>', html)
    html = re.sub(r'<span>CO2 / Diode</span>', '', html)
    # --- fonts ---
    html = html.replace(
     "family=Playfair+Display:wght@600;700&family=Inter:wght@400;500;600;700",
     "family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Inter:wght@400;500;600;700;800")
    html = html.replace("<title>JakinsCraft — Custom UV-Printed Gear | Toronto</title>",
     "<title>JakinsCraft — Laser Engraving, UV Printing, 3D Printing | Toronto</title>")

    CSS = r'''
    :root{--bg:#fbf8f2;--panel:#fff;--panel2:#f4ecdd;--ink:#211631;--text:#2a2138;--muted:#6d6478;
    --accent:#7e22ce;--accent2:#9333ea;--gold:#c9a227;--line:rgba(126,34,206,.16);
    --shadow:0 24px 60px -24px rgba(58,22,96,.35);--r:22px}
    *{margin:0;padding:0;box-sizing:border-box}
    html{scroll-behavior:smooth}
    body{background:var(--bg);color:var(--text);font-family:'Inter',system-ui,sans-serif;line-height:1.65;-webkit-font-smoothing:antialiased;overflow-x:hidden}
    h1,h2,h3,.serif{font-family:'Fraunces',Georgia,serif;font-weight:600;letter-spacing:-.01em}
    a{color:inherit}
    img{max-width:100%}
    .wrap{max-width:1180px;margin:0 auto;padding:0 24px}
    section{padding:96px 0}
    section[id],.card[id]{scroll-margin-top:96px}
    section:nth-of-type(even){background:linear-gradient(180deg,#fff,#fbf8f2)}
    .eyebrow{color:var(--accent);text-transform:uppercase;letter-spacing:.28em;font-size:.72rem;font-weight:800;margin-bottom:14px;display:flex;align-items:center;gap:12px}
    .eyebrow::before{content:"";width:34px;height:2px;background:var(--gold)}
    h2.sec{font-size:clamp(2rem,4.6vw,3.1rem);line-height:1.08;margin-bottom:14px;color:var(--ink)}
    .sub{color:var(--muted);max-width:660px;margin-bottom:40px;font-size:1.05rem}
    .accent-rule{display:none!important}
    /* nav */
    nav{position:sticky;top:0;z-index:60;background:rgba(251,248,242,.88);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
    .nav-in{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:6px 18px;padding:12px 24px 8px;max-width:1440px;margin:0 auto}
    .brand{display:flex;align-items:center;gap:11px;text-decoration:none;font-weight:700;flex:none}
    .brand img{width:42px;height:42px;border-radius:12px;box-shadow:0 6px 18px rgba(126,34,206,.25)}
    .brand span{font-family:'Fraunces',serif;font-size:1.35rem}
    .brand span em{color:var(--accent);font-style:normal}
    .nav-links{display:flex;align-items:center;gap:4px;padding:4px 2px}
    .nav-links>a,.nav-drop>button{text-decoration:none;color:var(--muted);white-space:nowrap;padding:8px 13px;border:0;background:none;border-radius:999px;font-family:inherit;font-size:.95rem;font-weight:600;line-height:1.2;cursor:pointer;transition:.2s}
    .nav-links>a:hover,.nav-drop>button:hover{color:#fff;background:var(--accent)}
    .nav-drop{position:relative}
    .drop-menu{display:none;position:absolute;top:calc(100% + 8px);left:0;min-width:230px;padding:8px;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 18px 45px rgba(58,22,96,.18)}
    .nav-drop:hover .drop-menu,.nav-drop:focus-within .drop-menu{display:block}
    .drop-menu a{display:block;text-decoration:none;color:var(--muted);white-space:nowrap;padding:9px 12px;border-radius:10px;font-size:.9rem;font-weight:600}
    .drop-menu a:hover{color:#fff;background:var(--accent)}
    .nav-links>a.nav-cta{flex:none;background:var(--accent);color:#fff!important;font-family:inherit;font-size:.95rem;font-weight:600}
    .nav-cta:hover{background:var(--accent)}
    /* hero */
    .hero{position:relative;padding:84px 0 0;overflow:hidden;background:
     radial-gradient(900px 480px at 85% -10%,rgba(147,51,234,.20),transparent 60%),
     radial-gradient(700px 420px at -10% 30%,rgba(201,162,39,.16),transparent 60%),var(--bg)}
    .hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:center}
    .hero .kicker{display:inline-flex;gap:8px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 15px;font-size:.8rem;font-weight:700;color:var(--accent);box-shadow:0 8px 24px rgba(58,22,96,.08)}
    .hero h1{font-size:clamp(2.9rem,6.4vw,4.9rem);line-height:1.02;color:var(--ink);margin:22px 0 20px}
    .hero h1 em{font-style:italic;color:var(--accent)}
    .hero h1 .gold{color:var(--gold)}
    .tag{color:var(--muted);font-size:1.14rem;max-width:540px;margin-bottom:34px}
    .cta-row{display:flex;gap:14px;flex-wrap:wrap}
    .btn{display:inline-block;padding:16px 32px;border-radius:999px;font-weight:700;text-decoration:none;font-size:1rem;transition:.22s;border:1px solid transparent}
    .btn:hover{transform:translateY(-2px)}
    .btn-accent{background:linear-gradient(135deg,var(--accent),var(--accent2));color:#fff;box-shadow:0 16px 36px -12px rgba(126,34,206,.65)}
    .btn-ghost{border-color:rgba(33,22,49,.22);color:var(--ink);background:rgba(255,255,255,.6)}
    .btn-ghost:hover{border-color:var(--accent);color:var(--accent)}
    .badges{display:flex;gap:9px;flex-wrap:wrap;margin-top:34px}
    .badge{font-size:.8rem;font-weight:600;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:7px 14px;background:rgba(255,255,255,.75)}
    .hero-art{position:relative;min-height:520px}
    .hero-art img{position:absolute;object-fit:cover;border-radius:26px;box-shadow:var(--shadow);border:6px solid #fff}
    .hero-art .a1{width:62%;height:74%;right:0;top:0;z-index:2}
    .hero-art .a2{width:48%;height:52%;left:0;bottom:6%;z-index:3}
    .hero-art .a3{width:40%;height:38%;right:6%;bottom:0;z-index:4}
    .hero-logo{position:absolute;left:2%;top:2%;width:170px;z-index:5;background:rgba(255,255,255,.92);border-radius:20px;padding:12px;box-shadow:var(--shadow)}
    .hero-logo img{position:static;width:100%;height:auto;border:0;box-shadow:none;border-radius:0}
    .marquee{position:fixed;left:0;right:0;bottom:0;z-index:70;background:var(--ink);color:#f3ead9;overflow:hidden;padding:12px 0}body{padding-bottom:52px}
    .marquee-track{display:flex;gap:48px;white-space:nowrap;font-family:'Fraunces',serif;font-size:1.05rem;letter-spacing:.06em;animation:scroll 30s linear infinite;width:max-content}
    .marquee b{color:var(--gold);font-weight:600}
    @keyframes scroll{to{transform:translateX(-50%)}}
    @media(prefers-reduced-motion:reduce){.marquee-track{animation:none}}
    /* how */
    .how{padding:84px 0 8px}
    .how-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
    .how-card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:30px;transition:.25s}
    .how-card:hover{transform:translateY(-5px);box-shadow:var(--shadow)}
    .how-num{font-family:'Fraunces',serif;font-size:2.4rem;color:var(--gold);line-height:1}
    .how-card h3{font-size:1.3rem;margin:12px 0 8px;color:var(--ink)}
    .how-card p{color:var(--muted);font-size:.96rem}
    /* cards */
    .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px}
    .card{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;transition:.28s cubic-bezier(.2,.7,.2,1)}
    .card:hover{transform:translateY(-7px);box-shadow:var(--shadow);border-color:rgba(126,34,206,.4)}
    .card .machine-photo{width:100%;height:230px;object-fit:cover;display:block;transition:transform .5s ease}
    .card:hover .machine-photo{transform:scale(1.04)}
    .card>*:not(img){margin-left:26px;margin-right:26px}
    .card h3{font-size:1.5rem;margin-top:22px;margin-bottom:9px;color:var(--ink)}
    .card h3 em{color:var(--accent);font-style:italic}
    .card p{color:var(--muted);font-size:.96rem;flex:1;margin-bottom:18px}
    .price{font-weight:800;color:var(--ink);font-size:1.12rem;margin-bottom:18px}
    .price small{display:block;color:var(--muted);font-weight:500;font-size:.85rem;margin-top:3px}
    .btn-wa{display:block;text-align:center;background:#177a44;color:#fff;padding:14px;border-radius:14px;font-weight:700;text-decoration:none;font-size:.96rem;margin-bottom:26px;transition:.2s}
    .btn-wa:hover{background:#0f6134;transform:translateY(-1px)}
    /* work tiles */
    .work-group{font-size:1.55rem;margin:48px 0 6px;color:var(--ink)}
    .work-note{color:var(--muted);margin-bottom:22px}
    .work-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(235px,1fr));gap:20px}
    .work-tile{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;transition:.25s}
    .work-tile:hover{transform:translateY(-5px);box-shadow:var(--shadow)}
    .work-tile img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;transition:transform .5s}
    .work-tile:hover img{transform:scale(1.05)}
    .work-tile.wide{grid-column:1/-1}
    .work-tile.wide img{aspect-ratio:21/8}
    .work-cap{padding:15px 17px 17px}
    .work-cap b{display:block;font-size:.98rem;color:var(--ink);margin-bottom:2px}
    .work-cap span{color:var(--muted);font-size:.82rem}
    .work-price{color:var(--accent);font-weight:800;font-size:1.05rem;margin-top:7px}
    /* quote */
    #quote{background:radial-gradient(800px 420px at 50% 0,rgba(147,51,234,.22),transparent 65%),var(--ink)}
    #quote h2.sec,#quote .sub{color:#fff}
    #quote .sub{color:rgba(255,255,255,.72)}
    #quote .eyebrow{justify-content:center;color:var(--gold)}
    #quote .panel{background:#fff;border-radius:28px;padding:38px;max-width:680px;margin:0 auto;box-shadow:0 40px 90px -30px rgba(0,0,0,.6)}
    .field{margin-bottom:18px}
    .field label{display:block;font-size:.85rem;font-weight:700;color:var(--ink);margin-bottom:8px}
    .field input,.field select,.field textarea{width:100%;background:#fbf8f2;border:1px solid var(--line);border-radius:13px;color:var(--text);padding:14px 15px;font-size:1rem;font-family:inherit;transition:.2s}
    .field input:focus,.field select:focus,.field textarea:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 4px rgba(147,51,234,.15);background:#fff}
    .field textarea{min-height:110px;resize:vertical}
    .row2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
    .hint{font-size:.85rem;color:var(--muted);margin-top:14px;text-align:center}
    .file-pick{display:block;text-align:center;background:#fbf8f2;border:1.5px dashed var(--accent);border-radius:13px;color:var(--accent);padding:15px;font-weight:700;cursor:pointer;transition:.2s}
    .file-pick:hover{background:rgba(147,51,234,.07)}
    .file-list{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
    .file-list:empty{display:none}
    .file-item{position:relative;display:flex}
    .file-thumb{width:64px;height:64px;object-fit:cover;border-radius:10px;border:1px solid var(--line)}
    .file-chip{display:flex;align-items:center;gap:6px;max-width:220px;background:#fbf8f2;border:1px solid var(--line);border-radius:10px;padding:8px 10px;font-size:.8rem;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
    .file-remove{position:absolute;top:-7px;right:-7px;width:20px;height:20px;border-radius:50%;border:1px solid var(--line);background:#fff;cursor:pointer;padding:0}
    .file-chip .file-remove{position:static;flex:none}
    .file-note{font-size:.83rem;color:var(--muted);margin:8px 0 0}
    .file-error{color:#c2570b}
    #q-file-reminder{display:none;color:var(--accent);font-weight:700}
    /* bulk + gallery */
    .bulk-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin-bottom:36px}
    .bulk-card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:30px;transition:.25s}
    .bulk-card:hover{transform:translateY(-5px);box-shadow:var(--shadow)}
    .bulk-card h3{font-size:1.3rem;margin-bottom:9px;color:var(--ink)}
    .bulk-card p{color:var(--muted)}
    .center{text-align:center}
    .gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px}
    .tile{aspect-ratio:1;border-radius:18px;overflow:hidden;border:1px solid var(--line)}
    .tile img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .55s ease}
    .tile:hover img{transform:scale(1.07)}
    /* footer */
    footer{background:var(--ink);color:rgba(255,255,255,.72);padding:64px 0 44px;text-align:center}
    footer .fbrand{font-family:'Fraunces',serif;font-size:2rem;color:#fff;margin-bottom:8px}
    footer .fbrand em{color:var(--gold);font-style:italic}
    footer .powered{margin-top:14px;font-size:.88rem}
    footer .powered b{color:var(--gold)}
    .foot-links{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:24px 0 6px}
    .foot-links a{text-decoration:none;border:1px solid rgba(255,255,255,.25);border-radius:999px;padding:8px 16px;font-size:.88rem;font-weight:600;transition:.2s}
    .foot-links a:hover{background:var(--accent);border-color:var(--accent);color:#fff}

    /* improvements: filter, slider, reviews, gallery order, whatsapp float */
    .hero-art .a1{width:68%;height:88%;right:4%;top:0;z-index:3}
    .hero-art .a2{width:42%;height:42%;left:0;bottom:4%;z-index:2}
    .hero-art .a3{width:34%;height:32%;right:0;bottom:0;z-index:4}
    .hero-feature{position:absolute;left:4%;top:42%;z-index:6;background:#fff;border:1px solid var(--line);border-radius:999px;padding:9px 16px;font-weight:800;color:var(--accent);text-decoration:none;box-shadow:var(--shadow);font-size:.9rem}
    .filter-bar{background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px;margin:0 0 26px;box-shadow:0 12px 34px -24px rgba(58,22,96,.35)}
    .filter-row{display:flex;gap:12px;flex-wrap:wrap;align-items:center}
    .filter-row input[type=search],.filter-row select{flex:1 1 210px;padding:13px 15px;border:1px solid var(--line);border-radius:13px;font:inherit;background:#fbf8f2;color:var(--text)}
    .filter-row select{flex:0 1 210px}
    .chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
    .chip{border:1px solid var(--line);background:#fbf8f2;color:var(--muted);border-radius:999px;padding:8px 15px;font:inherit;font-size:.9rem;font-weight:700;cursor:pointer}
    .chip.active,.chip:hover{background:var(--accent);color:#fff;border-color:var(--accent)}
    .filter-count{color:var(--muted);font-size:.9rem;margin-top:12px}
    .no-results{display:none;background:#fff;border:1px dashed var(--line);border-radius:18px;padding:28px;text-align:center;color:var(--muted)}
    .card[hidden]{display:none!important}
    .compare-wrap{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}
    .compare{position:relative;aspect-ratio:4/5;max-height:620px;width:100%;border-radius:26px;overflow:hidden;box-shadow:var(--shadow);border:6px solid #fff;background:#eee;touch-action:none}
    .compare img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
    .compare .after{clip-path:inset(0 0 0 var(--split,50%))}
    .compare-line{position:absolute;top:0;bottom:0;left:var(--split,50%);width:3px;background:#fff;transform:translateX(-50%);box-shadow:0 0 18px rgba(0,0,0,.45);z-index:3;pointer-events:none}
    .compare-handle{position:absolute;top:50%;left:var(--split,50%);transform:translate(-50%,-50%);z-index:4;width:46px;height:46px;border-radius:50%;background:#fff;color:var(--accent);display:grid;place-items:center;font-weight:900;box-shadow:var(--shadow);pointer-events:none}
    .compare input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;z-index:5;margin:0}
    .compare-label{position:absolute;top:14px;z-index:2;background:rgba(33,22,49,.78);color:#fff;border-radius:999px;padding:6px 13px;font-size:.82rem;font-weight:800;pointer-events:none}
    .compare-label.left{left:14px}.compare-label.right{right:14px}
    .trust-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px}
    .trust-card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:28px}
    .trust-card h3{color:var(--ink);margin-bottom:8px}.trust-card p{color:var(--muted)}
    .stars{color:var(--gold);letter-spacing:.18em;font-size:1.15rem}
    .tile{position:relative}
    .tile a{display:block;width:100%;height:100%;text-decoration:none}
    .tile-order{position:absolute;left:10px;right:10px;bottom:10px;background:rgba(33,22,49,.86);color:#fff;border-radius:999px;padding:8px 12px;text-align:center;font-size:.85rem;font-weight:800;opacity:0;transform:translateY(6px);transition:.22s}
    .tile:hover .tile-order,.tile:focus-within .tile-order{opacity:1;transform:none}
    @media(hover:none){.tile-order{opacity:1;transform:none}}
    .wa-float{position:fixed;right:18px;bottom:66px;z-index:80;display:flex;align-items:center;gap:9px;background:#177a44;color:#fff;text-decoration:none;font-weight:800;border-radius:999px;padding:13px 18px 13px 15px;box-shadow:0 16px 38px -12px rgba(0,0,0,.5);transition:.2s}
    .wa-float:hover{background:#0f6134;transform:translateY(-2px)}
    .wa-float svg{width:25px;height:25px;fill:#fff;flex:none}
    @media(max-width:900px){.compare-wrap{grid-template-columns:1fr}}
    @media(max-width:640px){.wa-float{right:12px;bottom:62px;padding:12px 15px}.hero-feature{top:auto;bottom:38%;left:2%}.filter-row select{flex:1 1 150px}}

    /* reveal */
    .reveal{opacity:0;transform:translateY(26px);transition:opacity .7s ease,transform .7s cubic-bezier(.2,.7,.2,1)}
    .reveal.in{opacity:1;transform:none}
    @media(prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none;transition:none}}
    @media(max-width:900px){.hero-grid{grid-template-columns:1fr;gap:44px}.hero-art{min-height:420px}.how-grid{grid-template-columns:1fr}}
    @media(max-width:640px){section{padding:64px 0}.nav-links>a:not(.nav-cta){display:none}.nav-links a.nav-cta{display:inline-block;background:var(--accent)}
     .hero{padding-top:52px}.hero-art{min-height:360px}.hero-logo{width:128px}
     .row2{grid-template-columns:1fr}#quote .panel{padding:26px 20px}.work-tile.wide img{aspect-ratio:16/9}}
    '''

    html = re.sub(r'<style>.*?</style>', '<style>'+CSS+'</style>', html, flags=re.S)

    # nav CTA
    html = html.replace('<a href="#quote">Get a Quote</a>', '<a class="nav-cta" href="#quote">Get a Quote</a>')

    # hero rebuild
    hero = '''<header class="hero" id="top">
      <div class="wrap hero-grid">
        <div>
          <span class="kicker">✦ Made to order in Toronto, Canada</span>
          <h1>Your photo, logo or idea, <em>made into</em> something <span class="gold">unforgettable.</span></h1>
          <p class="tag">Laser engraving, full-colour UV printing and 3D printing. Custom tumblers, crystal portraits, NFC and QR business pieces, gifts and branded gear, personalised with your photos, names and messages.</p>
          <div class="cta-row">
            <a class="btn btn-accent" href="#products">Shop Products</a>
            <a class="btn btn-ghost" href="#quote">Get a Custom Quote</a>
          </div>
          <div class="badges">
            <span class="badge">Toronto, Canada</span>
            <span class="badge">Full-colour UV printing</span>
            <span class="badge">NFC + QR smart products</span>
            <span class="badge">Laser engraving &amp; cutting</span>
          </div>
        </div>
        <div class="hero-art" aria-hidden="true">
          <div class="hero-logo"><img src="assets/logo-full.png?v=1" alt="JakinsCraft logo"></div>
          <a href="#stained-glass-acrylic" aria-label="Your Photo in Stained Glass acrylic, from 65 dollars"><img class="a1" src="assets/gallery/stained-glass-acrylic.jpg" alt="Your photo in stained glass on clear acrylic"></a><a class="hero-feature" href="#stained-glass-acrylic">Stained Glass Acrylic · From $65</a>
          <img class="a2" src="assets/gallery/toronto-vintage-tumbler.jpg" alt="">
          <img class="a3" src="assets/crystal/crystal-portrait-relief.jpg" alt="">
        </div>
      </div>
    </header>
      <div class="marquee" aria-hidden="true"><div class="marquee-track">
        <span>Laser Engraving</span><b>✦</b><span>UV Printing</span><b>✦</b><span>3D Printing</span><b>✦</b><span>Custom Tumblers</span><b>✦</b><span>Crystal Portraits</span><b>✦</b><span>NFC &amp; QR Business Pieces</span><b>✦</b><span>Personalised Gifts</span><b>✦</b>
        <span>Laser Engraving</span><b>✦</b><span>UV Printing</span><b>✦</b><span>3D Printing</span><b>✦</b><span>Custom Tumblers</span><b>✦</b><span>Crystal Portraits</span><b>✦</b><span>NFC &amp; QR Business Pieces</span><b>✦</b><span>Personalised Gifts</span><b>✦</b>
      </div></div>

    <section class="how" id="how">
      <div class="wrap">
        <div class="eyebrow">How it works</div>
        <h2 class="sec">From idea to in your hands</h2>
        <p class="sub">No account, no checkout. Your order opens right in WhatsApp.</p>
        <div class="how-grid">
          <div class="how-card"><div class="how-num">01</div><h3>Pick your piece</h3><p>Browse the products below, or bring your own idea. Every price shown is a starting price in Canadian dollars.</p></div>
          <div class="how-card"><div class="how-num">02</div><h3>Send your design</h3><p>Use the quote form to describe it and attach your photo, logo or artwork files, then send it to us on WhatsApp.</p></div>
          <div class="how-card"><div class="how-num">03</div><h3>We make it to order</h3><p>Your piece is engraved, printed or built in Toronto, personalised with your photos, names and messages.</p></div>
        </div>
      </div>
    </section>
    '''
    html = re.sub(r'<header class="hero" id="top">.*?</header>', hero, html, flags=re.S)

    # footer enrich (keep existing lines)
    html = html.replace('<div class="powered">Powered by <b>@jakinsCraft</b></div>',
     '''<div class="foot-links"><a href="#products">Products</a><a href="#laser-work">Laser Work</a><a href="#crystal-3d">3D Crystal</a><a href="#quote">Get a Quote</a><a href="#bulk">Bulk Orders</a><a href="#gallery">Gallery</a></div>
        <div>Laser Engraving · UV Printing · 3D Printing</div>
        <div class="powered">Powered by <b>@jakinsCraft</b></div>''')


    # --- improvements (no FAQ) ---
    wa_match = re.search(r'https://wa\.me/(\d+)', html)
    wa_num = wa_match.group(1) if wa_match else ''
    def wa_link(text):
        from urllib.parse import quote
        return 'https://wa.me/' + wa_num + '?text=' + quote(text)

    compare_reviews = """
<section id="stained-glass-compare">
  <div class="wrap compare-wrap">
    <div>
      <div class="eyebrow">Stained Glass Acrylic</div>
      <h2 class="sec">Drag to see artwork become acrylic</h2>
      <p class="sub">Slide between the stained glass artwork and the finished acrylic piece. Your photo is transformed into stained glass art, then mirrored and printed on the back of a 12 x 16 in, 1/4 in thick clear acrylic panel, so the front stays glossy and vibrant.</p>
      <p class="price">From $65<small>12 x 16 in acrylic panel, your photo included</small></p>
      <a class="btn btn-accent" href="#stained-glass-acrylic">See the product</a>
    </div>
    <div class="compare" id="compare" style="--split:50%">
      <img src="assets/gallery/stained-glass-artwork.jpg" alt="Stained glass artwork of a couple">
      <img class="after" src="assets/gallery/stained-glass-acrylic.jpg" alt="Finished stained glass acrylic panel">
      <span class="compare-label left">Artwork</span>
      <span class="compare-label right">Finished acrylic</span>
      <div class="compare-line"></div><div class="compare-handle" aria-hidden="true">&#8596;</div>
      <input type="range" min="0" max="100" value="50" aria-label="Compare stained glass artwork and finished acrylic">
    </div>
  </div>
</section>
<section id="reviews">
  <div class="wrap">
    <div class="eyebrow">Customer Reviews</div>
    <h2 class="sec">Reviews coming soon</h2>
    <p class="sub">We are collecting customer reviews for this section. Ordered from JakinsCraft? Send us your review and a photo of your piece, and with your permission we will feature it here.</p>
    <div class="trust-grid">
      <div class="trust-card"><div class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</div><h3>Share your experience</h3><p>Tell us what you ordered, how it turned out, and who it was for. Real customer words only, no made up reviews.</p></div>
      <div class="trust-card"><h3>Made to order in Toronto</h3><p>Every piece is personalised with your photo, logo, name or message, then made to order in Toronto, Canada.</p></div>
      <div class="trust-card"><h3>Order in one chat</h3><p>Pick a product, send your design on WhatsApp, and we will confirm the details with you before making it.</p></div>
    </div>
    <div class="center" style="margin-top:28px"><a class="btn btn-accent" href="WA_REVIEW_LINK">Send your review on WhatsApp</a></div>
  </div>
</section>
"""
    compare_reviews = compare_reviews.replace('WA_REVIEW_LINK', wa_link("Hi JakinsCraft! I'd like to leave a review for my order."))
    html = html.replace('<section id="quote">', compare_reviews + '\n<section id="quote">', 1)

    filter_ui = """
    <div class="filter-bar" role="search">
      <div class="filter-row">
        <input type="search" id="product-search" placeholder="Search products, e.g. tumbler, photo, business" aria-label="Search products">
        <select id="price-filter" aria-label="Filter by price">
          <option value="all">All prices</option><option value="under25">Under $25</option>
          <option value="25to50">$25 to $50</option><option value="over50">Over $50</option>
          <option value="custom">Custom quote</option>
        </select>
        <select id="price-sort" aria-label="Sort products">
          <option value="featured">Featured</option><option value="low">Price, low to high</option><option value="high">Price, high to low</option>
        </select>
      </div>
      <div class="chips" id="category-chips">
        <button type="button" class="chip active" data-cat="all">All</button>
        <button type="button" class="chip" data-cat="photo">Photo gifts</button>
        <button type="button" class="chip" data-cat="business">Business</button>
        <button type="button" class="chip" data-cat="tumbler">Tumblers</button>
        <button type="button" class="chip" data-cat="custom">Custom made</button>
      </div>
      <div class="filter-count" id="filter-count" aria-live="polite"></div>
    </div>
    <div class="no-results" id="no-results">No products match that search. Try another word, or message us on WhatsApp with your idea.</div>
"""
    html = html.replace('    <div class="cards">', filter_ui + '    <div class="cards" id="product-cards">', 1)

    wa_float = '<a class="wa-float" href="' + wa_link("Hi JakinsCraft! I have a question about a custom order.") + '" aria-label="Chat with JakinsCraft on WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C9.4 3 4 8.3 4 14.9c0 2.6.8 5 2.4 7.1L4 29l7.2-2.3c1.5.8 3.1 1.2 4.8 1.2 6.6 0 12-5.3 12-11.9S22.6 3 16 3zm0 21.7c-1.5 0-3-.4-4.3-1.2l-.3-.2-3.2 1 1-3.1-.2-.3c-.9-1.4-1.4-3-1.4-4.7C7.6 11.4 11.4 7.7 16 7.7s8.4 3.7 8.4 8.5-3.8 8.5-8.4 8.5zm4.6-6.3c-.3-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-2.3-1.1-3.8-2.5-4.9-4.4-.1-.2 0-.4.1-.5l.4-.5c.1-.2.2-.3.3-.5v-.4c0-.1-.6-1.5-.9-2-.2-.6-.5-.5-.6-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1 2.9 1.2 3.1c.1.2 2.1 3.2 5 4.5.7.3 1.2.5 1.7.6.7.2 1.3.2 1.8.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.3.1-1.4 0-.2-.2-.2-.5-.4z"/></svg><span>Chat</span></a>'
    html = html.replace('</body>', wa_float + '\n</body>', 1)

    improvements_js = r'''<script>
    (function(){
      var cats={'stained-glass-acrylic':'photo custom','nfc-pendant':'business custom','plate-card':'business custom','uv-printing':'custom business','qr-keychain':'business custom','3d-printing':'custom','laser-engraving':'custom business','nfc-qr-keychain':'business custom','teacher-tumbler':'tumbler photo custom','toronto-tumbler':'tumbler custom','gta-tumbler':'tumbler photo custom','sticker-cooler':'photo custom'};
      var cards=[].slice.call(document.querySelectorAll('#product-cards .card'));
      cards.forEach(function(c,i){c.dataset.order=i;c.dataset.cat=cats[c.id]||'custom';
        var m=(c.querySelector('.price')||{}).textContent||'';var n=m.match(/\$(\d+)/);
        c.dataset.price=n?parseInt(n[1],10):'';});
      var search=document.getElementById('product-search'),price=document.getElementById('price-filter'),
          sort=document.getElementById('price-sort'),count=document.getElementById('filter-count'),
          none=document.getElementById('no-results'),cat='all',box=document.getElementById('product-cards');
      function apply(){if(!box)return;var q=(search.value||'').toLowerCase().trim(),shown=0;
        var ordered=cards.slice();
        if(sort.value==='low')ordered.sort(function(a,b){return (a.dataset.price===''?9999:+a.dataset.price)-(b.dataset.price===''?9999:+b.dataset.price)});
        if(sort.value==='high')ordered.sort(function(a,b){return (b.dataset.price===''?-1:+b.dataset.price)-(a.dataset.price===''?-1:+a.dataset.price)});
        if(sort.value==='featured')ordered.sort(function(a,b){return a.dataset.order-b.dataset.order});
        ordered.forEach(function(c){box.appendChild(c);
          var okCat=cat==='all'||(' '+c.dataset.cat+' ').indexOf(' '+cat+' ')>-1;
          var okQ=!q||c.textContent.toLowerCase().indexOf(q)>-1;
          var p=c.dataset.price===''?null:+c.dataset.price,okP=true;
          if(price.value==='under25')okP=p!==null&&p<25;
          if(price.value==='25to50')okP=p!==null&&p>=25&&p<=50;
          if(price.value==='over50')okP=p!==null&&p>50;
          if(price.value==='custom')okP=p===null;
          var show=okCat&&okQ&&okP;c.hidden=!show;if(show)shown++;});
        count.textContent=shown+' product'+(shown===1?'':'s')+' shown';
        none.style.display=shown?'none':'block';}
      if(search){search.addEventListener('input',apply);price.addEventListener('change',apply);sort.addEventListener('change',apply);
        document.querySelectorAll('#category-chips .chip').forEach(function(ch){ch.addEventListener('click',function(){
          document.querySelectorAll('#category-chips .chip').forEach(function(x){x.classList.remove('active')});
          ch.classList.add('active');cat=ch.dataset.cat;apply();});});apply();}
      var cmp=document.getElementById('compare');
      if(cmp){var range=cmp.querySelector('input[type=range]');
        range.addEventListener('input',function(){cmp.style.setProperty('--split',range.value+'%')});}
      var wa=document.querySelector('.wa-float');
      if(wa){var base=wa.href.split('?')[0];
        document.querySelectorAll('.gal .tile').forEach(function(tile){
          var img=tile.querySelector('img');if(!img)return;
          var style=(img.alt||'this style').replace(/\s+/g,' ').trim();
          var a=document.createElement('a');
          a.href=base+'?text='+encodeURIComponent('Hi JakinsCraft! I saw this style in your gallery and I would like to order it: '+style);
          a.setAttribute('aria-label','Order this gallery style on WhatsApp: '+style);
          tile.insertBefore(a,img);a.appendChild(img);
          var cap=document.createElement('span');cap.className='tile-order';cap.textContent='Order this style';
          a.appendChild(cap);});}
    })();
    </script>
    </body>'''
    html = html.replace('</body>', improvements_js, 1)

    # reveal-on-scroll + preview banner
    html = html.replace('</body>', '''<script>
    (function(){var els=document.querySelectorAll('section .wrap > *, .card, .work-tile, .how-card, .bulk-card');
    els.forEach(function(e){e.classList.add('reveal')});
    if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return}
    var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.08});
    els.forEach(function(e){io.observe(e)});})();
    </script>
    </body>''')

    return html
