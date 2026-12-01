#!/usr/bin/env bash
# Scarica le icone vere delle app per il dock finto (App Store + dashboard-icons). Le icone NON vanno in git (marchi di terzi).
set -e
cd "$(dirname "$0")" && mkdir -p icons && cd icons
for pair in 425073498:procreate 6448311069:chatgpt 6473753684:claude 1232780281:notion; do
  id=${pair%%:*}; n=${pair##*:}
  url=$(curl -s "https://itunes.apple.com/lookup?id=$id&country=it" | python3 -c "import sys,json;print(json.load(sys.stdin)['results'][0]['artworkUrl512'])")
  curl -s -o "$n.jpg" "${url/512x512bb/1024x1024bb}"
done
for n in google-chrome:chrome safari:safari terminal:terminal; do
  curl -s -o "${n##*:}.png" "https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/${n%%:*}.png"
done
ls -la
