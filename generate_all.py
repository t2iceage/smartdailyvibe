import requests, base64, json, sys, os

API_URL = "https://dawclaudecode.com/v1/images/generations"
API_KEY = "sk-MM5nIB6r6V6OzwTLYhnhcgA1e8ay3AOJFFedOqcSgcQT3ZzU"
OUTPUT_DIR = "E:/openclaw-agent-team"

def generate(filename, prompt, size="1024x1024"):
    print(f"[START] {filename}")
    resp = requests.post(API_URL, headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }, json={
        "model": "gpt-image-2",
        "prompt": prompt,
        "n": 1,
        "size": size
    }, timeout=120)
    data = resp.json()
    b64 = data["data"][0]["b64_json"]
    img = base64.b64decode(b64)
    path = os.path.join(OUTPUT_DIR, f"{filename}.png")
    with open(path, "wb") as f:
        f.write(img)
    print(f"[DONE] {filename}.png ({len(img)} bytes)")
    return path

MASTER_PREFIX = """\
[UI/UX Consistency Constraint]
Theme: "SmartDailyVibe" Editorial Tech-Lifestyle.
Layout Logic: Use asymmetrical split-screen Hero sections with organic, wavy background shapes.
Color Palette: Primary background is a soft, warm linen white (#F9F8F6). Accents and CTA buttons are deep forest green (#25523B). Card backgrounds are pure white (#FFFFFF).
Typography: Headlines use elegant, high-contrast Serif (Playfair Display style). Navigation and body text use clean, airy Sans-serif (Inter/Geist style).
Component Style: Navigation is a floating glassmorphism pill-shaped bar with a "Newsletter" button in forest green. Cards have 24px rounded corners, very thin light-grey borders, and minimal soft shadows. Imagery uses high-quality, warm-toned lifestyle photography with natural lighting.
"""

tasks = [
    ("v3-nav", MASTER_PREFIX + "Subject: Design a floating glassmorphism pill-shaped navigation bar with a 'Newsletter' CTA button in forest green (#25523B), dark logo text, and menu items: Home, Articles, Categories, About. Soft white background (#F9F8F6)."),

    ("v3-hero", MASTER_PREFIX + "Subject: Design an asymmetrical split-screen Hero section. Left side has a bold serif headline 'Where Ideas Find Their Flow', descriptive body text in sans-serif, and a forest green CTA button. Right side has a warm-toned lifestyle photo with organic wavy background shapes. Background #F9F8F6."),

    ("v3-cards", MASTER_PREFIX + "Subject: Design a feature cards grid showing 3 article cards side by side. Each card has pure white background, 24px rounded corners, thin light-grey border, minimal shadow. Each card has a warm lifestyle photo on top, then a category tag, a serif headline, and muted body text."),

    ("v3-article-card", MASTER_PREFIX + "Subject: Design a single large article preview card. White background, 24px rounded corners, thin border. Top has a warm lifestyle banner image, below shows: 'Technology' green pill tag, serif headline 'The Art of Digital Living', author avatar row, reading time. Clean editorial layout."),

    ("v3-category-grid", MASTER_PREFIX + "Subject: Design a category grid page layout. 3x2 grid of category cards, each with a warm lifestyle photo background, overlaid with a serif category name in white. Forest green (#25523B) accent tags. Background #F9F8F6."),

    ("v3-sidebar", MASTER_PREFIX + "Subject: Design a right sidebar component. Contains: 'About' widget with avatar and bio, 'Popular Posts' list with small thumbnails, 'Newsletter' signup with forest green button. White cards with 24px radius. Background #F9F8F6."),

    ("v3-footer", MASTER_PREFIX + "Subject: Design a clean editorial footer. Dark forest green (#25523B) background with white text. 4-column layout: logo+description, quick links, categories, social icons. Bottom bar with copyright. 'Subscribe' button in white outline style."),

    ("v3-mobile-menu", MASTER_PREFIX + "Subject: Design a mobile navigation overlay menu. Full-screen with soft white background. Close button top right. Menu items in large serif font: Home, Articles, Categories, About. Forest green newsletter CTA button at bottom. Warm minimal aesthetic."),

    ("v3-search", MASTER_PREFIX + "Subject: Design a search component. A floating search bar with large rounded input field (24px radius), forest green search icon on left, placeholder text 'Search articles...', and a subtle shadow. Background #F9F8F6. Clean minimal design."),

    ("v3-category-tags", MASTER_PREFIX + "Subject: Design category tag pills in a horizontal row. Forest green (#25523B) filled pill for active category, light grey outlined pills for inactive. Tags: All, Technology, Design, Lifestyle, Travel. Clean sans-serif text. Background #F9F8F6."),

    ("v3-page-article", MASTER_PREFIX + "Subject: Design a full single article page. Top has floating nav bar, then a large hero image, article title in serif, author metadata, body text in clean serif paragraphs with drop cap first letter. Sidebar on right. Forest green pull quote. Background #F9F8F6."),

    ("v3-page-category", MASTER_PREFIX + "Subject: Design a category listing page. Page title 'Technology' in large serif with green underline accent. Filter pills row. Grid of article cards (2-column). Floating nav on top. Pagination at bottom with green numbered circles. Background #F9F8F6."),

    ("v3-page-about", MASTER_PREFIX + "Subject: Design an About page. Left-right asymmetrical layout. Left has warm lifestyle photo of a workspace. Right has serif 'Our Story' headline, body text, and signature. Forest green accent elements. Floating nav on top. Clean editorial feel."),

    ("v3-page-product-review", MASTER_PREFIX + "Subject: Design a product review page. Top has product hero image with rating stars in forest green. Review title in serif, pros/cons boxes (green for pros, light grey for cons), review body text, and a 'Buy Now' forest green CTA button. Background #F9F8F6."),
]

if __name__ == "__main__":
    import concurrent.futures
    target = sys.argv[1] if len(sys.argv) > 1 else None

    to_run = [t for t in tasks if target is None or target in t[0]]
    print(f"Generating {len(to_run)} images...")

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(generate, f, p): f for f, p in to_run}
        for future in concurrent.futures.as_completed(futures):
            try:
                future.result()
            except Exception as e:
                print(f"[ERROR] {futures[future]}: {e}")

    print("ALL DONE")
