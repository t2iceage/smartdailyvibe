#!/bin/bash
API_URL="https://dawclaudecode.com/v1/images/generations"
AUTH="Authorization: Bearer sk-MM5nIB6r6V6OzwTLYhnhcgA1e8ay3AOJFFedOqcSgcQT3ZzU"
DIR="E:/openclaw-agent-team"

gen() {
  local name="$1"
  local prompt="$2"
  echo "=== GENERATING: $name ==="
  local escaped
  escaped=$(python -c "import sys,json; print(json.dumps(sys.stdin.read().strip()))" <<< "$prompt")
  local resp
  resp=$(curl -s --max-time 180 "$API_URL" -H "$AUTH" -H "Content-Type: application/json" \
    -d "{\"model\": \"gpt-image-2\", \"prompt\": $escaped, \"n\": 1, \"size\": \"1024x1024\"}")
  local success
  success=$(python -c "
import sys, json, base64
try:
    data = json.loads(sys.stdin.read())
    if 'data' in data and len(data['data']) > 0:
        b64 = data['data'][0]['b64_json']
        img = base64.b64decode(b64)
        path = '$DIR/$name.png'
        with open(path, 'wb') as f: f.write(img)
        print(f'SAVED: {path} ({len(img)} bytes)')
    else:
        print('RETRY_NEEDED:' + json.dumps(data)[:200])
except Exception as e:
    print(f'RETRY_NEEDED: {e}')
" <<< "$resp")
  echo "  $success"
  if [[ "$success" == SAVED* ]]; then
    return 0
  else
    return 1
  fi
}

MASTER='Theme: "SmartDailyVibe" Editorial Tech-Lifestyle. Layout: asymmetrical split-screen with organic wavy background shapes. Colors: warm linen white #F9F8F6 background, deep forest green #25523B accents, pure white #FFFFFF cards. Typography: serif headlines Playfair Display, sans-serif body Inter/Geist. Components: floating glassmorphism pill nav, 24px card radius, thin light borders, minimal shadows, warm lifestyle photography.'

echo "=== ROUND 1: Missing components ==="
sleep 3

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"

  gen "v3-hero" "$MASTER Subject: Split-screen hero: left side bold serif headline 'Where Ideas Find Their Flow', body text, forest green #25523B CTA button. Right side warm lifestyle workspace photo, organic wavy background shapes. Background #F9F8F6." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-cards" "$MASTER Subject: Grid of 3 article cards side by side. White background, 24px rounded corners, thin light-grey border, minimal shadow. Each has warm lifestyle photo, green pill tag, serif headline, sans-serif body text." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-article-card" "$MASTER Subject: Single large article card. White bg, 24px radius, thin border. Warm lifestyle banner image, 'Technology' green pill tag #25523B, serif headline 'The Art of Digital Living', author row, reading time." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-category-grid" "$MASTER Subject: 3x2 grid of category cards. Each card: warm lifestyle photo background, white serif category name overlay. Forest green #25523B accent tags. Categories: Technology, Design, Lifestyle, Travel, Food, Wellness." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-footer" "$MASTER Subject: Clean editorial footer. Dark forest green #25523B bg, white text. 4-column: logo+description, Quick Links, Categories, Social icons. Bottom copyright bar. Subscribe outline button." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-mobile-menu" "$MASTER Subject: Mobile navigation overlay. Full-screen soft white bg #F9F8F6. Close X top right. Large serif menu: Home, Articles, Categories, About. Forest green newsletter CTA at bottom." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-page-article" "$MASTER Subject: Full article page. Floating glass nav on top, large hero image, serif article title with drop cap, author row, body text. Sidebar on right. Forest green pull quote. Background #F9F8F6." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-page-category" "$MASTER Subject: Category listing. 'Technology' serif page title with green underline. Filter pills row. 2-column article card grid. Floating nav on top. Green numbered pagination at bottom." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-page-about" "$MASTER Subject: About page asymmetrical layout. Left: warm lifestyle workspace photo. Right: serif 'Our Story' headline, body text, signature. Forest green accent divider. Glassmorphism nav bar." && break
  sleep 5
done

for i in 1 2 3; do
  echo ""
  echo "--- Attempt $i ---"
  gen "v3-page-product-review" "$MASTER Subject: Product review page. Product hero image with 5 green stars. Serif review title. Pros box green border vs cons box grey border. Review body text. Forest green 'Buy Now' CTA button." && break
  sleep 5
done

echo ""
echo "=== FINAL RESULT ==="
ls -la "$DIR"/v3-*.png
