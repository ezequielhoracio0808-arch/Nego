#!/bin/sh
# Arma la web autónoma del catálogo en docs/ (la que publica GitHub Pages).
# Uso: sh catalogo/armar-web.sh  (desde la raíz del repo)
set -e
cd "$(dirname "$0")/.."
rm -rf docs && mkdir -p docs
cp -r catalogo/fotos catalogo/productos.js catalogo/thumb.jpg catalogo/logo-v2.webp docs/
URL="https://ezequielhoracio0808-arch.github.io/Nego/"
DESC="Perfumes árabes, de diseñador y nicho, body splash Victoria's Secret, audio y accesorios. Pedí por WhatsApp."
{
cat <<HTML
<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="$DESC">
<meta property="og:type" content="website">
<meta property="og:title" content="Premium Store · Catálogo">
<meta property="og:description" content="$DESC">
<meta property="og:image" content="${URL}thumb.jpg">
<meta property="og:url" content="$URL">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="logo-v2.webp">
<link rel="apple-touch-icon" href="logo-v2.webp">
HTML
grep -v 'rel="artifact-thumbnail"\|name="claude:' catalogo/index.html | sed 's#<title>[^<]*</title>#<title>Premium Store · Catálogo</title>#'
echo '</html>'
} > docs/index.html
touch docs/.nojekyll
echo "Web armada en docs/ ($(ls docs/fotos | wc -l) fotos)"
