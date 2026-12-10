#!/usr/bin/env bash
# Download CIC-MalMem-2022 (Obfuscated-MalMem2022.csv) into data/.
# Official source: https://www.unb.ca/cic/datasets/malmem-2022.html (Canadian Institute for Cybersecurity).
# If the official server is unavailable, this falls back to a public GitHub mirror of the same file.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data
DEST=data/Obfuscated-MalMem2022.csv
EXPECTED=624ecb6c9229cf62bd3b8f65d23a2b132760e6bada458aa46eee134a313840c4
URLS=(
  "http://cicresearch.ca/CICDataset/CICMalMem2022/Dataset/Obfuscated-MalMem2022.csv"
  "https://raw.githubusercontent.com/Adnane017/Detecting_new_obfuscated_malware_variants/main/Obfuscated-MalMem2022.csv"
)
for u in "${URLS[@]}"; do
  echo "Trying $u"
  if curl -fsSL "$u" -o "$DEST.tmp"; then
    got=$(sha256sum "$DEST.tmp" | cut -d' ' -f1)
    if [ "$got" = "$EXPECTED" ]; then mv "$DEST.tmp" "$DEST"; echo "OK: $DEST"; exit 0; fi
    echo "Checksum mismatch ($got); trying next source"
  fi
done
rm -f "$DEST.tmp"; echo "Download failed. Get the file manually (see data/README.md)."; exit 1
