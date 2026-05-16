import os

PAGES_DIR = "E:/openclaw-agent-team"

NAV = '''  <div class="nav-wrapper">
    <nav class="nav-bar">
      <a href="index.html" class="nav-logo">SmartDaily<span>Vibe</span></a>
      <div class="nav-links">
        <a href="index.html">Home</a>
        <a href="category.html">Smart Home</a>
        <a href="category.html">Lifestyle</a>
        <a href="category.html">Vibe Checked</a>
        <a href="about.html">About</a>
        <a href="index.html#newsletter" class="nav-cta"><svg viewBox="0 0 24 24"><path d="M22 2L11 13"/><path d="M22 2l-7 20-4-9-9-4 20-7z"/></svg> Newsletter</a>
      </div>
      <button class="nav-hamburger" aria-label="Menu"><span></span><span></span><span></span></button>
    </nav>
  </div>'''

FOOTER_HTML = '''  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <h3>SmartDailyVibe</h3>
          <p>Where thoughtful living meets smart technology.</p>
          <div class="footer-social">
            <a href="#" aria-label="X"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg></a>
            <a href="#" aria-label="Instagram"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="5"/><circle cx="17.5" cy="6.5" r="1.5" fill="currentColor" stroke="none"/></svg></a>
            <a href="#" aria-label="Pinterest"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.373 0 0 5.372 0 12c0 5.084 3.163 9.426 7.627 11.174-.105-.949-.2-2.405.042-3.441.218-.937 1.407-5.965 1.407-5.965s-.359-.719-.359-1.782c0-1.668.967-2.914 2.171-2.914 1.023 0 1.518.769 1.518 1.69 0 1.029-.655 2.568-.994 3.995-.283 1.194.599 2.169 1.777 2.169 2.133 0 3.772-2.249 3.772-5.495 0-2.873-2.064-4.882-5.012-4.882-3.414 0-5.418 2.561-5.418 5.207 0 1.031.397 2.138.893 2.738a.36.36 0 01.083.345l-.333 1.36c-.053.22-.174.267-.402.161-1.499-.698-2.436-2.889-2.436-4.649 0-3.785 2.75-7.262 7.929-7.262 4.163 0 7.398 2.967 7.398 6.931 0 4.136-2.607 7.464-6.227 7.464-1.216 0-2.359-.631-2.75-1.378l-.748 2.853c-.271 1.043-1.002 2.35-1.492 3.146C9.57 23.812 10.763 24 12 24c6.627 0 12-5.373 12-12 0-6.628-5.373-12-12-12z"/></svg></a>
          </div>
        </div>
        <div class="footer-col"><h4>Explore</h4><ul><li><a href="category.html">Smart Home</a></li><li><a href="category.html">Lifestyle</a></li><li><a href="category.html">Reviews</a></li><li><a href="about.html">About Us</a></li></ul></div>
        <div class="footer-col"><h4>Categories</h4><ul><li><a href="category.html">Security</a></li><li><a href="category.html">Desk Setup</a></li><li><a href="category.html">Kitchen</a></li><li><a href="category.html">Wellness</a></li></ul></div>
        <div class="footer-col"><h4>Support</h4><ul><li><a href="#">Contact</a></li><li><a href="#">Privacy Policy</a></li><li><a href="#">Terms of Use</a></li></ul></div>
      </div>
    </div>
    <div class="footer-disclaimer"><strong>Affiliate Disclosure:</strong> SmartDailyVibe.com is reader-supported. When you buy through links on our site, we may earn an affiliate commission.</div>
    <div class="footer-bottom"><span>&copy; 2026 SmartDailyVibe. All rights reserved.</span><span>Designed with intention — made in Canada</span></div>
  </footer>'''

# --- category.html ---
with open(os.path.join(PAGES_DIR, "category.html"), "w", encoding="utf-8") as f:
    f.write('''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Smart Home — SmartDailyVibe</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,600;1,700&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
:root{--vibe-bg:#FAF9F7;--vibe-surface:#FFF;--vibe-primary:#1F4C3B;--vibe-primary-hover:#15362A;--vibe-text-main:#1A1A1A;--vibe-text-muted:#6B6B6B;--vibe-text-light:#9C9C9C;--vibe-border:#E8E6E1;--vibe-radius-lg:20px;--vibe-radius-sm:8px;--vibe-radius-pill:9999px;--font-heading:'Playfair Display',Georgia,serif;--font-body:'Inter',-apple-system,BlinkMacSystemFont,sans-serif;--max-width:1200px;--transition:300ms cubic-bezier(0.4,0,0.2,1)}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-font-smoothing:antialiased}
body{font-family:var(--font-body);background:var(--vibe-bg);color:var(--vibe-text-main);line-height:1.6}
img{max-width:100%;height:auto;display:block}
a{text-decoration:none;color:inherit}
ul{list-style:none}
.container{max-width:var(--max-width);margin:0 auto;padding:0 24px}
.nav-wrapper{position:fixed;top:0;left:0;right:0;z-index:1000}
.nav-bar{display:flex;align-items:center;justify-content:space-between;padding:14px 36px;background:rgba(250,249,247,0.85);backdrop-filter:blur(24px) saturate(1.5);-webkit-backdrop-filter:blur(24px) saturate(1.5);border-bottom:1px solid rgba(0,0,0,0.04)}
.nav-logo{font-family:var(--font-heading);font-size:20px;font-weight:700;color:var(--vibe-text-main);letter-spacing:-0.3px}
.nav-logo span{color:var(--vibe-primary)}
.nav-links{display:flex;align-items:center;gap:28px}
.nav-links a{font-size:14px;font-weight:500;color:var(--vibe-text-muted);transition:color var(--transition);position:relative}
.nav-links a:hover{color:var(--vibe-text-main)}
.nav-links a::after{content:'';position:absolute;bottom:-4px;left:0;width:0;height:1.5px;background:var(--vibe-primary);transition:width var(--transition)}
.nav-links a:hover::after{width:100%}
.nav-cta{display:inline-flex;align-items:center;gap:6px;background:var(--vibe-primary);color:#fff!important;padding:8px 18px;border-radius:var(--vibe-radius-pill);font-size:13px;font-weight:500;transition:background var(--transition),transform var(--transition)}
.nav-cta:hover{background:var(--vibe-primary-hover);transform:translateY(-1px)}
.nav-cta::after{display:none!important}
.nav-cta svg{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.nav-hamburger{display:none;flex-direction:column;gap:5px;cursor:pointer;padding:4px;background:none;border:none}
.nav-hamburger span{display:block;width:22px;height:2px;background:var(--vibe-text-main);border-radius:2px}
.cat-page{padding-top:100px}
.cat-hdr{padding:48px 0 36px;text-align:center}
.cat-hdr h1{font-family:var(--font-heading);font-size:clamp(30px,3vw,42px);font-weight:700;margin-bottom:8px}
.cat-hdr .line{width:40px;height:3px;background:var(--vibe-primary);border-radius:2px;margin:12px auto 0}
.cat-pills{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-bottom:40px}
.pill{padding:7px 18px;border-radius:var(--vibe-radius-pill);font-size:13px;font-weight:500;cursor:pointer;transition:all var(--transition)}
.pill.active{background:var(--vibe-primary);color:#fff}
.pill:not(.active){background:var(--vibe-surface);border:1px solid var(--vibe-border);color:var(--vibe-text-muted)}
.pill:not(.active):hover{border-color:var(--vibe-primary);color:var(--vibe-primary)}
.cat-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:24px;padding-bottom:60px}
.cat-card{background:var(--vibe-surface);border-radius:var(--vibe-radius-lg);border:1px solid var(--vibe-border);overflow:hidden;transition:transform 0.4s ease,box-shadow 0.4s ease}
.cat-card:hover{transform:translateY(-4px);box-shadow:0 12px 32px rgba(0,0,0,0.06)}
.cat-card-img{height:200px;overflow:hidden}
.cat-card-img img{width:100%;height:100%;object-fit:cover;transition:transform 0.6s ease}
.cat-card:hover .cat-card-img img{transform:scale(1.04)}
.cat-card-body{padding:20px 22px 24px}
.cat-tag{display:inline-block;padding:3px 10px;background:rgba(31,76,59,0.08);border-radius:var(--vibe-radius-pill);font-size:10px;font-weight:600;text-transform:uppercase;letter-spacing:1px;color:var(--vibe-primary);margin-bottom:10px}
.cat-card-body h3{font-family:var(--font-heading);font-size:18px;font-weight:600;line-height:1.35;margin-bottom:8px}
.cat-card-body p{font-size:14px;color:var(--vibe-text-muted);line-height:1.6;margin-bottom:12px}
.cat-meta{font-size:12px;color:var(--vibe-text-light)}
.pag{display:flex;justify-content:center;gap:8px;padding-bottom:60px}
.pn{width:36px;height:36px;display:flex;align-items:center;justify-content:center;border-radius:50%;font-size:14px;font-weight:500;transition:all var(--transition);cursor:pointer}
.pn.active{background:var(--vibe-primary);color:#fff}
.pn:not(.active){color:var(--vibe-text-muted);border:1px solid var(--vibe-border)}
.pn:not(.active):hover{border-color:var(--vibe-primary);color:var(--vibe-primary)}
.site-footer{background:#F5F4F2;padding:52px 0 0}
.footer-grid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:48px;padding-bottom:36px}
.footer-brand h3{font-family:var(--font-heading);font-size:20px;font-weight:700;margin-bottom:12px;color:var(--vibe-primary)}
.footer-brand p{font-size:14px;line-height:1.7;color:var(--vibe-text-muted)}
.footer-col h4{font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:1.5px;margin-bottom:16px;color:var(--vibe-primary)}
.footer-col ul li{margin-bottom:9px}
.footer-col ul li a{font-size:14px;color:var(--vibe-text-muted);transition:color var(--transition)}
.footer-col ul li a:hover{color:var(--vibe-primary)}
.footer-social{display:flex;gap:10px;margin-top:16px}
.footer-social a{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border:1px solid var(--vibe-border);border-radius:50%;color:var(--vibe-text-muted);transition:all var(--transition)}
.footer-social a:hover{border-color:var(--vibe-primary);color:var(--vibe-primary);background:rgba(31,76,59,0.04)}
.footer-disclaimer{border-top:1px solid var(--vibe-border);padding:18px 24px;font-size:12px;color:var(--vibe-text-light);line-height:1.7;text-align:center;max-width:var(--max-width);margin:0 auto}
.footer-bottom{border-top:1px solid var(--vibe-border);padding:18px 24px;display:flex;justify-content:space-between;align-items:center;font-size:13px;color:var(--vibe-text-light);max-width:var(--max-width);margin:0 auto}
@media(max-width:768px){
  .nav-bar{padding:12px 20px}.nav-links{display:none}.nav-hamburger{display:flex}
  .cat-grid{grid-template-columns:1fr}
  .footer-grid{grid-template-columns:1fr;gap:28px}
  .site-footer{padding:36px 0 0}
  .footer-bottom{flex-direction:column;gap:6px;text-align:center}
}
</style>
</head>
<body>
''' + NAV + '''
<div class="cat-page">
  <div class="container">
    <div class="cat-hdr">
      <h1>Smart Home</h1>
      <p style="color:var(--vibe-text-muted);font-size:15px">Reviews, guides, and insights for the modern, connected home.</p>
      <div class="line"></div>
    </div>
    <div class="cat-pills">
      <span class="pill active">All</span>
      <span class="pill">Security</span>
      <span class="pill">Lighting</span>
      <span class="pill">Thermostats</span>
      <span class="pill">Voice Assistants</span>
    </div>
    <div class="cat-grid">
      <article class="cat-card">
        <div class="cat-card-img"><img src="https://images.unsplash.com/photo-1558002038-1055907df827?w=600&q=80&auto=format" alt="Security"></div>
        <div class="cat-card-body"><span class="cat-tag">Security</span><h3>2026 Best Smart Home Security Systems</h3><p>Comprehensive review of the top security systems that protect your home without compromising on design.</p><div class="cat-meta">By Alex Chen &bull; 6 min read</div></div>
      </article>
      <article class="cat-card">
        <div class="cat-card-img"><img src="https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=600&q=80&auto=format" alt="Home"></div>
        <div class="cat-card-body"><span class="cat-tag">Lighting</span><h3>Ambient Lighting: The Complete Guide</h3><p>How to choose smart bulbs, switches, and systems that create the perfect atmosphere for every room.</p><div class="cat-meta">By Maya Torres &bull; 8 min read</div></div>
      </article>
      <article class="cat-card">
        <div class="cat-card-img"><img src="https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?w=600&q=80&auto=format" alt="Kitchen"></div>
        <div class="cat-card-body"><span class="cat-tag">Kitchen</span><h3>12 Smart Kitchen Gadgets Worth Buying</h3><p>After months of testing, here are the smart kitchen tools that actually earn their place on your counter.</p><div class="cat-meta">By Dr. Sarah Kim &bull; 12 min read</div></div>
      </article>
      <article class="cat-card">
        <div class="cat-card-img"><img src="https://images.unsplash.com/photo-1558036117-15d82a90b9b1?w=600&q=80&auto=format" alt="Thermostat"></div>
        <div class="cat-card-body"><span class="cat-tag">Thermostats</span><h3>Best Smart Thermostats for Every Home</h3><p>From budget-friendly to premium, find the perfect thermostat that learns your schedule and saves energy.</p><div class="cat-meta">By Alex Chen &bull; 5 min read</div></div>
      </article>
    </div>
    <div class="pag"><span class="pn active">1</span><span class="pn">2</span><span class="pn">3</span></div>
  </div>
</div>
''' + FOOTER_HTML + '''
</body>
</html>''')
print("category.html written")

# --- about.html ---
with open(os.path.join(PAGES_DIR, "about.html"), "w", encoding="utf-8") as f:
    f.write('''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>About — SmartDailyVibe</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,600;1,700&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
:root{--vibe-bg:#FAF9F7;--vibe-surface:#FFF;--vibe-primary:#1F4C3B;--vibe-primary-hover:#15362A;--vibe-text-main:#1A1A1A;--vibe-text-muted:#6B6B6B;--vibe-text-light:#9C9C9C;--vibe-border:#E8E6E1;--vibe-radius-lg:20px;--vibe-radius-sm:8px;--vibe-radius-pill:9999px;--font-heading:'Playfair Display',Georgia,serif;--font-body:'Inter',-apple-system,BlinkMacSystemFont,sans-serif;--max-width:1200px;--transition:300ms cubic-bezier(0.4,0,0.2,1)}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-font-smoothing:antialiased}
body{font-family:var(--font-body);background:var(--vibe-bg);color:var(--vibe-text-main);line-height:1.6}
img{max-width:100%;height:auto;display:block}
a{text-decoration:none;color:inherit}
ul{list-style:none}
.container{max-width:var(--max-width);margin:0 auto;padding:0 24px}
.nav-wrapper{position:fixed;top:0;left:0;right:0;z-index:1000}
.nav-bar{display:flex;align-items:center;justify-content:space-between;padding:14px 36px;background:rgba(250,249,247,0.85);backdrop-filter:blur(24px) saturate(1.5);-webkit-backdrop-filter:blur(24px) saturate(1.5);border-bottom:1px solid rgba(0,0,0,0.04)}
.nav-logo{font-family:var(--font-heading);font-size:20px;font-weight:700;color:var(--vibe-text-main);letter-spacing:-0.3px}
.nav-logo span{color:var(--vibe-primary)}
.nav-links{display:flex;align-items:center;gap:28px}
.nav-links a{font-size:14px;font-weight:500;color:var(--vibe-text-muted);transition:color var(--transition);position:relative}
.nav-links a:hover{color:var(--vibe-text-main)}
.nav-links a::after{content:'';position:absolute;bottom:-4px;left:0;width:0;height:1.5px;background:var(--vibe-primary);transition:width var(--transition)}
.nav-links a:hover::after{width:100%}
.nav-cta{display:inline-flex;align-items:center;gap:6px;background:var(--vibe-primary);color:#fff!important;padding:8px 18px;border-radius:var(--vibe-radius-pill);font-size:13px;font-weight:500;transition:background var(--transition),transform var(--transition)}
.nav-cta:hover{background:var(--vibe-primary-hover);transform:translateY(-1px)}
.nav-cta::after{display:none!important}
.nav-cta svg{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.nav-hamburger{display:none;flex-direction:column;gap:5px;cursor:pointer;padding:4px;background:none;border:none}
.nav-hamburger span{display:block;width:22px;height:2px;background:var(--vibe-text-main);border-radius:2px}
.about-page{padding-top:80px}
.about-hero{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center;padding:60px 0}
.about-img{border-radius:var(--vibe-radius-lg);overflow:hidden;height:480px}
.about-img img{width:100%;height:100%;object-fit:cover}
.about-text h1{font-family:var(--font-heading);font-size:clamp(30px,3vw,44px);font-weight:700;line-height:1.2;margin-bottom:20px}
.about-text .accent{width:40px;height:3px;background:var(--vibe-primary);border-radius:2px;margin-bottom:20px}
.about-text p{font-size:16px;color:var(--vibe-text-muted);line-height:1.8;margin-bottom:16px}
.about-text .sig{font-family:var(--font-heading);font-style:italic;font-size:18px;color:var(--vibe-primary);margin-top:24px}
.values{padding:60px 0;background:var(--vibe-surface);text-align:center}
.values h2{font-family:var(--font-heading);font-size:32px;font-weight:600;margin-bottom:40px}
.vgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}
.vcard{padding:32px 24px}
.vcard .num{font-family:var(--font-heading);font-size:36px;font-weight:700;color:var(--vibe-primary);margin-bottom:12px}
.vcard h3{font-family:var(--font-heading);font-size:20px;font-weight:600;margin-bottom:10px}
.vcard p{font-size:14px;color:var(--vibe-text-muted);line-height:1.6}
.site-footer{background:#F5F4F2;padding:52px 0 0}
.footer-grid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:48px;padding-bottom:36px}
.footer-brand h3{font-family:var(--font-heading);font-size:20px;font-weight:700;margin-bottom:12px;color:var(--vibe-primary)}
.footer-brand p{font-size:14px;line-height:1.7;color:var(--vibe-text-muted)}
.footer-col h4{font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:1.5px;margin-bottom:16px;color:var(--vibe-primary)}
.footer-col ul li{margin-bottom:9px}
.footer-col ul li a{font-size:14px;color:var(--vibe-text-muted);transition:color var(--transition)}
.footer-col ul li a:hover{color:var(--vibe-primary)}
.footer-social{display:flex;gap:10px;margin-top:16px}
.footer-social a{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border:1px solid var(--vibe-border);border-radius:50%;color:var(--vibe-text-muted);transition:all var(--transition)}
.footer-social a:hover{border-color:var(--vibe-primary);color:var(--vibe-primary);background:rgba(31,76,59,0.04)}
.footer-disclaimer{border-top:1px solid var(--vibe-border);padding:18px 24px;font-size:12px;color:var(--vibe-text-light);line-height:1.7;text-align:center;max-width:var(--max-width);margin:0 auto}
.footer-bottom{border-top:1px solid var(--vibe-border);padding:18px 24px;display:flex;justify-content:space-between;align-items:center;font-size:13px;color:var(--vibe-text-light);max-width:var(--max-width);margin:0 auto}
@media(max-width:768px){
  .nav-bar{padding:12px 20px}.nav-links{display:none}.nav-hamburger{display:flex}
  .about-hero{grid-template-columns:1fr;padding:32px 0}
  .about-img{height:280px}
  .vgrid{grid-template-columns:1fr}
  .footer-grid{grid-template-columns:1fr;gap:28px}
  .site-footer{padding:36px 0 0}
  .footer-bottom{flex-direction:column;gap:6px;text-align:center}
}
</style>
</head>
<body>
''' + NAV + '''
<div class="about-page">
  <div class="container">
    <div class="about-hero">
      <div class="about-img"><img src="https://images.unsplash.com/photo-1497366216548-37526070297c?w=800&q=85&auto=format" alt="Workspace"></div>
      <div class="about-text">
        <h1>Our Story</h1>
        <div class="accent"></div>
        <p>SmartDailyVibe was born from a simple belief: technology should make life warmer, not colder. We started as a small team of writers and tech enthusiasts who were tired of reviews that felt like spec sheets.</p>
        <p>Every product we feature has been tested in real homes, by real people. We don't just measure performance — we consider how it feels to use something day after day.</p>
        <p>We're reader-supported and independently owned. Every review is our honest opinion, and we never accept payment for coverage.</p>
        <div class="sig">— The SmartDailyVibe Team</div>
      </div>
    </div>
  </div>
</div>
<section class="values">
  <div class="container">
    <h2>What We Stand For</h2>
    <div class="vgrid">
      <div class="vcard"><div class="num">01</div><h3>Honest Reviews</h3><p>We test everything ourselves and tell you what we really think. No paid placements.</p></div>
      <div class="vcard"><div class="num">02</div><h3>Warm Minimalism</h3><p>Technology should enhance your home, not dominate it. We believe in less stuff, better choices.</p></div>
      <div class="vcard"><div class="num">03</div><h3>Intentional Living</h3><p>Every recommendation serves a purpose. Fewer, better things for a more meaningful life.</p></div>
    </div>
  </div>
</section>
''' + FOOTER_HTML + '''
</body>
</html>''')
print("about.html written")

# --- product-review.html ---
with open(os.path.join(PAGES_DIR, "product-review.html"), "w", encoding="utf-8") as f:
    f.write('''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Review: Best Smart Home Security — SmartDailyVibe</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,600;1,700&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
:root{--vibe-bg:#FAF9F7;--vibe-surface:#FFF;--vibe-primary:#1F4C3B;--vibe-primary-hover:#15362A;--vibe-text-main:#1A1A1A;--vibe-text-muted:#6B6B6B;--vibe-text-light:#9C9C9C;--vibe-border:#E8E6E1;--vibe-radius-lg:20px;--vibe-radius-sm:8px;--vibe-radius-pill:9999px;--font-heading:'Playfair Display',Georgia,serif;--font-body:'Inter',-apple-system,BlinkMacSystemFont,sans-serif;--max-width:1200px;--transition:300ms cubic-bezier(0.4,0,0.2,1)}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-font-smoothing:antialiased}
body{font-family:var(--font-body);background:var(--vibe-bg);color:var(--vibe-text-main);line-height:1.6}
img{max-width:100%;height:auto;display:block}
a{text-decoration:none;color:inherit}
ul{list-style:none}
.container{max-width:var(--max-width);margin:0 auto;padding:0 24px}
.nav-wrapper{position:fixed;top:0;left:0;right:0;z-index:1000}
.nav-bar{display:flex;align-items:center;justify-content:space-between;padding:14px 36px;background:rgba(250,249,247,0.85);backdrop-filter:blur(24px) saturate(1.5);-webkit-backdrop-filter:blur(24px) saturate(1.5);border-bottom:1px solid rgba(0,0,0,0.04)}
.nav-logo{font-family:var(--font-heading);font-size:20px;font-weight:700;color:var(--vibe-text-main);letter-spacing:-0.3px}
.nav-logo span{color:var(--vibe-primary)}
.nav-links{display:flex;align-items:center;gap:28px}
.nav-links a{font-size:14px;font-weight:500;color:var(--vibe-text-muted);transition:color var(--transition);position:relative}
.nav-links a:hover{color:var(--vibe-text-main)}
.nav-links a::after{content:'';position:absolute;bottom:-4px;left:0;width:0;height:1.5px;background:var(--vibe-primary);transition:width var(--transition)}
.nav-links a:hover::after{width:100%}
.nav-cta{display:inline-flex;align-items:center;gap:6px;background:var(--vibe-primary);color:#fff!important;padding:8px 18px;border-radius:var(--vibe-radius-pill);font-size:13px;font-weight:500;transition:background var(--transition),transform var(--transition)}
.nav-cta:hover{background:var(--vibe-primary-hover);transform:translateY(-1px)}
.nav-cta::after{display:none!important}
.nav-cta svg{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.nav-hamburger{display:none;flex-direction:column;gap:5px;cursor:pointer;padding:4px;background:none;border:none}
.nav-hamburger span{display:block;width:22px;height:2px;background:var(--vibe-text-main);border-radius:2px}
.review-page{padding-top:80px}
.rev-hdr{padding:48px 0 32px;text-align:center}
.rev-hdr .tag{display:inline-block;padding:4px 14px;background:rgba(31,76,59,0.08);border-radius:var(--vibe-radius-pill);font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:1px;color:var(--vibe-primary);margin-bottom:16px}
.rev-hdr h1{font-family:var(--font-heading);font-size:clamp(26px,2.8vw,38px);font-weight:700;line-height:1.2;margin-bottom:12px}
.stars{display:flex;align-items:center;justify-content:center;gap:4px;margin-bottom:8px}
.stars svg{width:20px;height:20px;fill:var(--vibe-primary);stroke:var(--vibe-primary)}
.rev-hdr .sub{font-size:14px;color:var(--vibe-text-light)}
.rev-img{height:400px;border-radius:var(--vibe-radius-lg);overflow:hidden;margin-bottom:40px}
.rev-img img{width:100%;height:100%;object-fit:cover}
.rev-grid{display:grid;grid-template-columns:1fr 300px;gap:40px;padding-bottom:60px}
.rev-body{font-size:16px;line-height:1.8;color:var(--vibe-text-main)}
.rev-body p{margin-bottom:18px}
.rev-body h2{font-family:var(--font-heading);font-size:22px;font-weight:600;margin:36px 0 14px}
.pc{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:32px 0}
.pros,.cons{padding:24px;border-radius:var(--vibe-radius-lg);border:1px solid}
.pros{border-color:rgba(31,76,59,0.3);background:rgba(31,76,59,0.03)}
.cons{border-color:var(--vibe-border);background:var(--vibe-surface)}
.pros h3,.cons h3{font-family:var(--font-heading);font-size:18px;font-weight:600;margin-bottom:12px}
.pros ul li,.cons ul li{font-size:14px;margin-bottom:8px;padding-left:20px;position:relative;color:var(--vibe-text-muted)}
.pros ul li::before{content:'+';position:absolute;left:0;color:var(--vibe-primary);font-weight:600}
.cons ul li::before{content:'-';position:absolute;left:0;color:var(--vibe-text-light);font-weight:600}
.buy{display:inline-flex;align-items:center;gap:10px;background:var(--vibe-primary);color:#fff;padding:14px 32px;border-radius:var(--vibe-radius-sm);font-size:15px;font-weight:500;margin-top:24px;transition:background var(--transition)}
.buy:hover{background:var(--vibe-primary-hover)}
.specs{background:var(--vibe-surface);border-radius:var(--vibe-radius-lg);border:1px solid var(--vibe-border);padding:24px;position:sticky;top:100px}
.specs h3{font-family:var(--font-heading);font-size:17px;font-weight:600;margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid var(--vibe-border)}
.specs-row{font-size:12px;color:var(--vibe-text-light);margin-bottom:12px;display:flex;justify-content:space-between}
.specs-row span:last-child{color:var(--vibe-text-main);font-weight:500}
.buy-btn{display:block;width:100%;padding:12px;background:var(--vibe-primary);color:#fff;text-align:center;border-radius:var(--vibe-radius-sm);font-size:14px;font-weight:500;margin-top:16px}
.buy-btn:hover{background:var(--vibe-primary-hover)}
.site-footer{background:#F5F4F2;padding:52px 0 0}
.footer-grid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:48px;padding-bottom:36px}
.footer-brand h3{font-family:var(--font-heading);font-size:20px;font-weight:700;margin-bottom:12px;color:var(--vibe-primary)}
.footer-brand p{font-size:14px;line-height:1.7;color:var(--vibe-text-muted)}
.footer-col h4{font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:1.5px;margin-bottom:16px;color:var(--vibe-primary)}
.footer-col ul li{margin-bottom:9px}
.footer-col ul li a{font-size:14px;color:var(--vibe-text-muted);transition:color var(--transition)}
.footer-col ul li a:hover{color:var(--vibe-primary)}
.footer-social{display:flex;gap:10px;margin-top:16px}
.footer-social a{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border:1px solid var(--vibe-border);border-radius:50%;color:var(--vibe-text-muted);transition:all var(--transition)}
.footer-social a:hover{border-color:var(--vibe-primary);color:var(--vibe-primary);background:rgba(31,76,59,0.04)}
.footer-disclaimer{border-top:1px solid var(--vibe-border);padding:18px 24px;font-size:12px;color:var(--vibe-text-light);line-height:1.7;text-align:center;max-width:var(--max-width);margin:0 auto}
.footer-bottom{border-top:1px solid var(--vibe-border);padding:18px 24px;display:flex;justify-content:space-between;align-items:center;font-size:13px;color:var(--vibe-text-light);max-width:var(--max-width);margin:0 auto}
@media(max-width:768px){
  .nav-bar{padding:12px 20px}.nav-links{display:none}.nav-hamburger{display:flex}
  .rev-grid{grid-template-columns:1fr}
  .pc{grid-template-columns:1fr}
  .rev-img{height:240px}
  .footer-grid{grid-template-columns:1fr;gap:28px}
  .site-footer{padding:36px 0 0}
  .footer-bottom{flex-direction:column;gap:6px;text-align:center}
}
</style>
</head>
<body>
''' + NAV + '''
<div class="review-page">
  <div class="container">
    <div class="rev-hdr">
      <span class="tag">Security</span>
      <h1>2026 Best Smart Home Security Systems</h1>
      <div class="stars">
        <svg viewBox="0 0 24 24"><polygon points="12 2 15 9 22 9 16 14 18 21 12 17 6 21 8 14 2 9 9 9"/></svg>
        <svg viewBox="0 0 24 24"><polygon points="12 2 15 9 22 9 16 14 18 21 12 17 6 21 8 14 2 9 9 9"/></svg>
        <svg viewBox="0 0 24 24"><polygon points="12 2 15 9 22 9 16 14 18 21 12 17 6 21 8 14 2 9 9 9"/></svg>
        <svg viewBox="0 0 24 24"><polygon points="12 2 15 9 22 9 16 14 18 21 12 17 6 21 8 14 2 9 9 9"/></svg>
        <svg viewBox="0 0 24 24"><polygon points="12 2 15 9 22 9 16 14 18 21 12 17 6 21 8 14 2 9 9 9"/></svg>
      </div>
      <div class="sub">By Alex Chen &bull; May 20, 2024 &bull; 6 min read</div>
    </div>
    <div class="rev-img"><img src="https://images.unsplash.com/photo-1558002038-1055907df827?w=1200&q=85&auto=format" alt="Security system"></div>
    <div class="rev-grid">
      <div class="rev-body">
        <p>Your home should be your sanctuary. But in an age of package thefts and break-ins, keeping it secure has never been more complex — or more important.</p>
        <p>We spent two months testing 15 different smart security systems, from simple video doorbells to comprehensive multi-sensor setups. After evaluating ease of installation, reliability, app quality, and design, here are the ones that stood out.</p>
        <h2>Our Top Pick: The Balanced Protector</h2>
        <p>For most households, the ideal system combines a video doorbell, two outdoor cameras, and three entry sensors. The standout this year offers professional-grade monitoring without the subscription headaches.</p>
        <div class="pc">
          <div class="pros"><h3>Pros</h3><ul><li>Easy DIY installation</li><li>No long-term contracts</li><li>Excellent app experience</li><li>Sleek, minimalist design</li></ul></div>
          <div class="cons"><h3>Cons</h3><ul><li>Premium monthly subscription</li><li>Limited third-party integrations</li><li>No glass-break sensor yet</li></ul></div>
        </div>
        <p>Installation took under 30 minutes with just a drill and a screwdriver. The app guided us through every step. Within an hour, we had motion detection alerts streaming to our phones.</p>
        <a href="#" class="buy">Check Price<svg viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" fill="none" stroke-width="2.5"><path d="M5 12h14"/><path d="M12 5l7 7-7 7"/></svg></a>
      </div>
      <aside>
        <div class="specs">
          <h3>Key Specs</h3>
          <div class="specs-row"><span>Installation</span><span>DIY / 30 min</span></div>
          <div class="specs-row"><span>Monitoring</span><span>24/7 Pro</span></div>
          <div class="specs-row"><span>Subscription</span><span>$29/mo</span></div>
          <div class="specs-row"><span>Camera</span><span>4K HDR</span></div>
          <div class="specs-row"><span>Smart Home</span><span>Alexa, Google</span></div>
          <a href="#" class="buy-btn">Buy Now</a>
        </div>
      </aside>
    </div>
  </div>
</div>
''' + FOOTER_HTML + '''
</body>
</html>''')
print("product-review.html written")

print("\nALL PAGES CREATED SUCCESSFULLY")
