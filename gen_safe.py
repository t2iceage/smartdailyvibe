#!/usr/bin/env python3
"""Generate images one by one, saving responses to files first to avoid pipe issues."""
import subprocess, json, base64, os, sys, time

API_URL = "https://dawclaudecode.com/v1/images/generations"
API_KEY = "sk-MM5nIB6r6V6OzwTLYhnhcgA1e8ay3AOJFFedOqcSgcQT3ZzU"
OUTPUT_DIR = "E:/openclaw-agent-team"

MASTER = (
    '[UI/UX Consistency Constraint] '
    'Theme: "SmartDailyVibe" Editorial Tech-Lifestyle. '
    'Colors: warm linen white #F9F8F6 background, deep forest green #25523B accents/CTAs, pure white #FFFFFF cards. '
    'Typography: serif headlines Playfair Display, sans-serif body Inter/Geist. '
    'Component Style: Navigation floating glassmorphism pill-shaped bar. '
    'Cards 24px rounded corners, thin light-grey borders, minimal soft shadows. '
    'Warm-toned lifestyle photography with natural lighting.'
)

tasks = [
    ("v3-hero", "Split-screen hero section. Left: bold serif headline, body text, forest green #25523B CTA button. Right: warm lifestyle workspace photo with organic wavy background shapes. Background #F9F8F6."),
    ("v3-cards", "Grid of 3 feature article cards side by side. Each: white bg, 24px rounded corners, thin light-grey border, minimal shadow. Warm lifestyle photo on top, green pill category tag, serif headline, sans-serif body text."),
    ("v3-article-card", "Single large article preview card. White bg, 24px rounded corners, thin border. Banner lifestyle image, 'Technology' green #25523B pill tag, serif headline, author avatar row with name, reading time."),
    ("v3-category-grid", "3x2 category card grid. Each: warm lifestyle photo background, white serif category name overlay. Green accent tags. Categories: Technology, Design, Lifestyle, Travel, Food, Wellness. Background #F9F8F6."),
    ("v3-footer", "Clean editorial footer. Dark forest green #25523B bg, white text. 4-column: logo, Quick Links, Categories, Social icons. Copyright bottom bar. Subscribe outline button."),
    ("v3-mobile-menu", "Mobile navigation overlay. Full-screen soft white bg #F9F8F6. Close X top right. Large serif menu: Home, Articles, Categories, About. Green newsletter CTA at bottom."),
    ("v3-page-article", "Full article page layout. Floating glass nav, large hero image, serif title with drop cap, author row, body paragraphs. Sidebar on right. Forest green pull quote. Background #F9F8F6."),
    ("v3-page-category", "Category listing page. 'Technology' serif title with green underline. Filter pills. 2-column article cards grid. Floating nav. Green numbered pagination. Background #F9F8F6."),
    ("v3-page-about", "About page asymmetrical layout. Left: warm workspace photo. Right: serif 'Our Story' headline, body text, signature. Green accent divider. Glassmorphism nav. Background #F9F8F6."),
    ("v3-page-product-review", "Product review page. Hero product image with 5 green stars. Serif title. Pros box green border vs cons grey border. Review body. 'Buy Now' green CTA. Background #F9F8F6."),
]

def gen_safe(name, subject):
    prompt = MASTER + " Subject: " + subject
    tmp = os.path.join(OUTPUT_DIR, f"_resp_{name}.json")
    full_prompt = json.dumps({"model": "gpt-image-2", "prompt": prompt, "n": 1, "size": "1024x1024"})

    print(f"[{name}] Sending request...")
    r = subprocess.run([
        "curl", "-s", "--max-time", "300",
        API_URL,
        "-H", f"Authorization: Bearer {API_KEY}",
        "-H", "Content-Type: application/json",
        "-d", full_prompt
    ], capture_output=True, timeout=350)

    raw_bytes = r.stdout
    # Save raw response for debugging (first 50KB)
    with open(tmp, "wb") as f:
        f.write(raw_bytes[:50000])

    try:
        data = json.loads(raw_bytes.decode("utf-8"))
        if "data" in data and len(data["data"]) > 0:
            b64 = data["data"][0]["b64_json"]
            img = base64.b64decode(b64)
            path = os.path.join(OUTPUT_DIR, f"{name}.png")
            with open(path, "wb") as f:
                f.write(img)
            print(f"[{name}] OK ({len(img)} bytes)")
            return True
        else:
            print(f"[{name}] Unexpected: {json.dumps(data)[:200]}")
            return False
    except Exception as e:
        print(f"[{name}] Parse error: {e}")
        print(f"[{name}] Raw bytes length: {len(raw_bytes)}")
        print(f"[{name}] Raw starts: {raw_bytes[:200]}")
        # Also check stderr
        print(f"[{name}] Stderr: {r.stderr[:500] if r.stderr else 'none'}")
        return False

# Generate only missing ones
existing = {f.replace(".png","") for f in os.listdir(OUTPUT_DIR) if f.startswith("v3-") and f.endswith(".png")}
print(f"Already have: {existing}")

for name, subject in tasks:
    if name in existing:
        print(f"[{name}] Already exists, skipping")
        continue
    ok = gen_safe(name, subject)
    if not ok:
        print(f"[{name}] Failed, retrying once after 10s...")
        time.sleep(10)
        ok = gen_safe(name, subject)
    time.sleep(5)

print("\n=== FINAL ===")
for f in sorted(os.listdir(OUTPUT_DIR)):
    if f.startswith("v3-") and f.endswith(".png"):
        sz = os.path.getsize(os.path.join(OUTPUT_DIR, f))
        print(f"  {f}: {sz} bytes")
