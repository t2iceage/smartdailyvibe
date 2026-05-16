#!/bin/bash
# Generate all remaining component images sequentially using curl
API_URL="https://dawclaudecode.com/v1/images/generations"
AUTH="Authorization: Bearer sk-MM5nIB6r6V6OzwTLYhnhcgA1e8ay3AOJFFedOqcSgcQT3ZzU"
DIR="E:/openclaw-agent-team"

MASTER='Theme: "SmartDailyVibe" Editorial Tech-Lifestyle. Layout: asymmetrical split-screen with organic wavy background shapes. Colors: warm linen white #F9F8F6 background, deep forest green #25523B accents, pure white #FFFFFF cards. Typography: serif headlines Playfair Display, sans-serif body Inter/Geist. Components: floating glassmorphism pill nav, 24px card radius, thin light borders, minimal shadows, warm lifestyle photography.'

gen() {
  local name="$1"
  local prompt="$2"
  echo "=== GENERATING: $name ==="
  local escaped
  escaped=$(python -c "import sys,json; print(json.dumps(sys.stdin.read().strip()))" <<< "$MASTER Subject: $prompt")
  local resp
  resp=$(curl -s --max-time 180 "$API_URL" -H "$AUTH" -H "Content-Type: application/json" \
    -d "{\"model\": \"gpt-image-2\", \"prompt\": $escaped, \"n\": 1, \"size\": \"1024x1024\"}")
  python -c "
import sys, json, base64
try:
    data = json.loads(sys.stdin.read())
    if 'data' in data and len(data['data']) > 0:
        b64 = data['data'][0]['b64_json']
        img = base64.b64decode(b64)
        path = '$DIR/$name.png'
        with open(path, 'wb') as f: f.write(img)
        print(f'  SAVED: {path} ({len(img)} bytes)')
    else:
        print(f'  UNEXPECTED: {json.dumps(data)[:300]}')
except Exception as e:
    print(f'  ERROR: {e}')
    print(sys.stdin.read()[:300])
" <<< "$resp"
}

gen "v3-hero" \
  "Split-screen hero section: left side has bold serif headline 'Where Ideas Find Their Flow', descriptive body text, forest green #25523B CTA button. Right side has warm lifestyle workspace photo, organic wavy background shapes. Background #F9F8F6."

gen "v3-cards" \
  "Grid of 3 article feature cards side by side. Each card: pure white background, 24px rounded corners, thin light-grey border, minimal shadow. Each has warm lifestyle photo on top, green pill category tag, serif headline, muted sans-serif body text."

gen "v3-article-card" \
  "Single large article preview card. White background, 24px rounded corners, thin border. Top warm lifestyle banner image, then 'Technology' green pill tag #25523B, serif headline 'The Art of Digital Living', author avatar row with name, reading time. Editorial layout."

gen "v3-category-grid" \
  "3x2 grid of category cards. Each card has warm lifestyle photo background, overlaid with white serif category name. Forest green #25523B accent tags. Background #F9F8F6. Categories: Technology, Design, Lifestyle, Travel, Food, Wellness."

gen "v3-sidebar" \
  "Right sidebar component: 'About' widget with circular avatar and bio text, 'Popular Posts' vertical list with small square thumbnails and titles, 'Newsletter' signup input with forest green button. White cards with 24px radius. Background #F9F8F6."

gen "v3-footer" \
  "Clean editorial footer. Dark forest green #25523B background, white text. 4-column layout: logo with description, Quick Links, Categories, Social icons. Bottom bar with copyright. 'Subscribe' button in white outline. Warm minimal aesthetic."

gen "v3-mobile-menu" \
  "Mobile navigation overlay menu. Full-screen soft white background #F9F8F6. Close X button top right. Large serif menu items: Home, Articles, Categories, About. Forest green #25523B newsletter CTA button at bottom. Warm minimal editorial style."

gen "v3-category-tags" \
  "Horizontal row of category tag pills. Forest green #25523B filled pill for active category, light grey outlined pills for inactive ones. Tags: All, Technology, Design, Lifestyle, Travel. Clean sans-serif text. Background #F9F8F6."

gen "v3-page-article" \
  "Full single article page layout. Floating glass nav bar on top, large hero image below, article title in serif with drop cap first letter, author metadata row, body text paragraphs. Sidebar on right. Forest green pull quote block. Background #F9F8F6."

gen "v3-page-category" \
  "Category listing page. 'Technology' page title in large serif with forest green underline accent. Filter pills row. 2-column grid of article cards. Floating nav on top. Pagination at bottom with green numbered circles. Background #F9F8F6."

gen "v3-page-about" \
  "About page asymmetrical layout: left side has warm lifestyle workspace photo, right side has serif 'Our Story' headline, body text, signature. Forest green accent divider. Floating glassmorphism nav bar on top. Clean editorial feel."

gen "v3-page-product-review" \
  "Product review page: top has product hero image with 5 green rating stars. Serif review title. Pros box with green #25523B border and cons box with grey border side by side. Review body text. Forest green 'Buy Now' CTA button. Background #F9F8F6."

echo ""
echo "=== ALL IMAGES GENERATED ==="
ls -la "$DIR"/v3-*.png
