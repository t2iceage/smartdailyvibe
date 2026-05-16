#!/bin/bash
# Generate one image using curl and save as PNG
FILENAME="$1"
PROMPT="$2"
SIZE="${3:-1024x1024}"
OUTPUT_DIR="E:/openclaw-agent-team"

echo "[START] $FILENAME"

# Escape the prompt for JSON
ESCAPED=$(echo "$PROMPT" | python -c "import sys,json; print(json.dumps(sys.stdin.read().strip()))")

RESPONSE=$(curl -s --max-time 120 "https://dawclaudecode.com/v1/images/generations" \
  -H "Authorization: Bearer sk-MM5nIB6r6V6OzwTLYhnhcgA1e8ay3AOJFFedOqcSgcQT3ZzU" \
  -H "Content-Type: application/json" \
  -d "{\"model\": \"gpt-image-2\", \"prompt\": $ESCAPED, \"n\": 1, \"size\": \"$SIZE\"}")

# Extract b64_json and save
echo "$RESPONSE" | python -c "
import sys, json, base64
data = json.load(sys.stdin)
if 'data' in data and len(data['data']) > 0:
    b64 = data['data'][0]['b64_json']
    img = base64.b64decode(b64)
    path = '$OUTPUT_DIR/$FILENAME.png'
    with open(path, 'wb') as f:
        f.write(img)
    print(f'SAVED: $FILENAME.png ({len(img)} bytes)')
else:
    print(f'ERROR: unexpected response format')
    print(json.dumps(data, indent=2)[:500])
"
