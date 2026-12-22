# sura
Sura — личный помощник (веб-приложение одним файлом)

## Правки сайта
GitHub Pages собирает `dist/index.html` из кусков `parts/index.html.gz.b64.*`, а не из `index.html`.
После любой правки `index.html` запусти `./tools/rebuild-parts.sh`, подними версию кэша в `sw.js` (`sura-vNN`) и запушь оба файла.
