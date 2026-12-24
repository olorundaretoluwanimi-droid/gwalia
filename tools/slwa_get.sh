#!/bin/bash
# slwa_get.sh <list>: for each b-number, read the purl record page for its image ids, fetch each as .jpg -> raw/slwa/<b>_<n>.jpg (max 6)
while IFS=$'\t' read -r b t; do
  [ -z "$b" ] && continue
  ls raw/slwa/${b}_* >/dev/null 2>&1 && continue
  ids=$(curl -sL -m 60 -A "Mozilla/5.0" "https://purl.slwa.wa.gov.au/slwa_$b" | grep -o "slwa_${b}_[0-9a-z]*" | sort -u | head -6)
  [ -z "$ids" ] && ids="slwa_${b}_1"
  for id in $ids; do
    n=${id##*_}; f=raw/slwa/${b}_$n.jpg
    code=$(curl -sL -m 60 -A "Mozilla/5.0" -o "$f" -w "%{http_code}" "https://purl.slwa.wa.gov.au/$id.jpg")
    if [ "$code" != 200 ] || ! file "$f" | grep -q JPEG; then rm -f "$f"; echo "miss $id"; fi
  done
done < "$1"
