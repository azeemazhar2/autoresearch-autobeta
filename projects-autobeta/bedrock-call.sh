#!/bin/bash
# bedrock-call.sh — Call Bedrock converse API
# Usage: echo "prompt" | ./bedrock-call.sh <model-id> [max-tokens]
MODEL="${1:-us.anthropic.claude-sonnet-4-6}"
MAX_TOKENS="${2:-8192}"

PROMPT=$(cat | jq -Rs .)

aws bedrock-runtime converse \
  --model-id "$MODEL" \
  --region us-east-1 \
  --messages "[{\"role\":\"user\",\"content\":[{\"text\":$PROMPT}]}]" \
  --inference-config "{\"maxTokens\":$MAX_TOKENS}" \
  --output json 2>&1 | jq -r '.output.message.content[0].text' 2>/dev/null
