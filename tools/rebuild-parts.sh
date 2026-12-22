#!/bin/bash
# Пересобрать parts/index.html.gz.b64.* из index.html.
# Без этого сайт на GitHub Pages остаётся старым: pages.yml собирает dist из parts.
set -euo pipefail
cd "$(dirname "$0")/.."
test -s index.html
rm -f parts/index.html.gz.b64.*
gzip -9 -c index.html | base64 -w0 | split -b 3000 -d -a 3 --additional-suffix= - parts/index.html.gz.b64.
n=$(ls parts/index.html.gz.b64.* | wc -l)
# проверка обратимости
cat parts/index.html.gz.b64.* | base64 -d | gunzip | cmp - index.html
echo "OK: parts пересобраны, кусков: $n, размер index.html: $(wc -c < index.html) байт"
