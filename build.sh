#!/bin/sh
# Rebuild README.md and its SVGs from readme.source.md: ./build.sh
set -e
cd "$(dirname "$0")"
npx --yes readme-aura@1.0.20 build -a assets

# readme-aura cannot set alt text, so add it here, in the order the blocks appear in the source.
i=0
while IFS= read -r alt; do
  sed -i -E \
    -e "s#!\[readme-aura-component-$i\]\(([^ ]+) \"[^\"]*\"\)#![$alt](\1)#" \
    -e "s#(readme-aura-component-$i-[0-9a-f]+\.svg\") width#\1 alt=\"$alt\" width#" README.md
  i=$((i + 1))
done <<'ALT'
Anubhav Bayard. Full stack, AI, open source. Scalable web, clean architecture, RAG.
About: Do the work. Do it well. Never stop growing. Learning system design. Open to collabs.
Stack: TypeScript, JavaScript, Python, React, Next.js, Tailwind, Node.js, Express, FastAPI, PostgreSQL, Supabase, Docker, Hugging Face, scikit-learn
Portfolio
X / Twitter
Instagram
Email
ALT
if grep -qE '!\[readme-aura|\.svg" width' README.md; then
  echo "A block has no alt text: add a line for it in build.sh" >&2
  exit 1
fi
