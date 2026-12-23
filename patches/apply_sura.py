import sys, urllib.request

P = "patches/apply_sura.py"
try:
    cur = open(P, encoding="utf-8").read()
except FileNotFoundError:
    cur = ""
if "_hold = " in cur and "Тепловая карта" in cur:
    src = cur
else:
    url = "https://raw.githubusercontent.com/vana30421-cpu/sura/81a9443f13c968567b9f22a094658cbf44d08d99/patches/apply_sura.py"
    src = urllib.request.urlopen(url).read().decode("utf-8")
    hold = '<div class="map-hint">Перетаскивайте узлы. Двойной клик — редактировать. Кружок на ветке — свернуть или развернуть. Тяните пустое место, чтобы двигать карту. Ctrl + колесо — масштаб.</div>'
    _hold = "_hold = " + repr(hold)
    _hnew = "_hnew = _hold + " + repr('<div class="map-hint" style="margin-top:4px">Тепловая карта — приоритетность • Курсор на ветке — сфокусироваться</div>')
    insert = "\n" + _hold + "\n" + _hnew + "\nif _hold in s:\n    s = s.replace(_hold, _hnew, 1)\nelse:\n    print('MISSING: map hint', file=sys.stderr)\n"
    needle = "open(path, 'w', encoding='utf-8').write(s)\nprint(\"done\")"
    if needle not in src:
        raise SystemExit("needle not found")
    src = src.replace(needle, insert + needle, 1)
    open(P, "w", encoding="utf-8").write(src)

sys.argv = [P] + sys.argv[1:]
exec(compile(src, P, "exec"))
