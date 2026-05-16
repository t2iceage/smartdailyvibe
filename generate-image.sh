#!/bin/bash
# Usage: generate-image.sh <filename> <prompt>
FILENAME="$1"
PROMPT="$2"
OUTPUT_DIR="E:/openclaw-agent-team"

RESPONSE=$(curl -s "https://dawclaudecode.com/v1/images/generations" \
  -H "Authorization: Bearer sk-MM5nIB6r6V6OzwTLYhnhcgA1e8ay3AOJFFedOqcSgcQT3ZzU" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"gpt-image-2\",
    \"prompt\": \"$PROMPT\",
    \"n\": 1,
    \"size\": \"1024x1024\"
  }")

echo "$RESPONSE" | python3 -c "
import sys, json, base64
data = json.load(sys.stdin)
b64 = data['data'][0]['b64_json']
img = base64.b64decode(b64)
with open('$OUTPUT_DIR/$FILENAME.png', 'wb') as f:
    f.write(img)
print('SAVED: $FILENAME.png')
"
