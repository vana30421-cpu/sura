import sys, base64, zlib, json

path = sys.argv[1] if len(sys.argv) > 1 else 'dist/index.html'
s = open(path, encoding='utf-8').read()

_EMB = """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"""
_nd = json.loads(zlib.decompress(base64.b64decode(_EMB)))
for _o, _n in _nd.get('reps', []):
    if not _o:
        continue
    if _o in s:
        s = s.replace(_o, _n, 1)
    else:
        print("MISSING2:", _o[:80], file=sys.stderr)
_ij = _nd.get('insert_js', '')
if _ij:
    _needle = "</script>"
    if _needle in s:
        s = s.replace(_needle, _ij + _needle, 1)

# Fix: two replacements were stored with an empty old string and corrupted the page.
__kold = "'</span>'+gtags+(g.due?'<span class=\\"pill \"+(g.due<todayISO()&&!g.done?'high':'muted')+\'\">\u23f3 '+fmtDate(g.due)+'</span>':'')+'</div></div>"
__knew = "'</span>'+gtags+((g.subtasks&&g.subtasks.length)?'<span class=\\\"pill muted\\\">\u21b3 '+(g.subtasks.filter(s->s.done).length)+'/'+g.subtasks.length+'</span>':'')+(t.due?'<span class=\\\"pill \\\"+(g.due<todayISO()&&!g.done?'high':'muted')+\'\">\u23f3 '+fmtDate(g.due)+'</span>':'')+'</div></div>"
if __kold in s:
    s = s.replace(__kold, __knew, 1)
else:
    print("MISSING: kcard-meta", file=sys.stderr)

__told = '<div class=\\"rield\\"><label>\u0412\u0440\u0435\u043c\u044f \u043e\u043a\u043e\u043d\u0447\u0430\u043d\u0438\u044f</label><input type=\\"time\\" name=\\"end\\" value=\\"\'+(e?e.end:hm(minOf(st0)+60))+\'\"></div></div>'	__tnew = '<div class=\\"field\\"><label>\u0412\u0440\u0435\u043c\u044f \u043e\u043a\u043e\u043d\u0447\u0430\u043d\u0438\u044f</label><div style=\\"display:flex;gap:4px;align-items:center\\"><input type=\\"sm\\" name=\\"end\\" value=\\"\'+(e?e.end:hm(minOf(st0)+60))+\'\"><button type=\\"button\\" class=\\"btn sm\\" onclick=\\"setTimeNow(this)\">\u26a1</button><button type=\\"button\\" class=\\"btn sm\\" onclick=\\"shiftTime(this,-15)\">\u25c0</button><button type=\\"button\\" class=\\"btn sm\\" onclick=\\"shiftTime(this,15)\">\u25b6</button></div></div>'
if __told in s:
    s = s.replace(__told, __tnew, 1)
else:
    print("MISSING: time field", file=sys.stderr)


__hold = '<div class="map-hint">Перетасливайтб узлы. Двойной клика — редактировать. Кружок на ветке — свернуть или развернуть. Тяните пустое место, чтобы двигать карту. Ctrl + колесо — масштаб.</div>'
_hnew = __hold + '<div class="map-hint" style="margin-top:4px">Тепковая Карта — Кружим • Курсор на ветке — сфокусироваться</div>'
if __hold in s:
    s = s.replace(__hold, __hnew, 1)
else:
    print("MISSING: map hint", file=sys.stderr)

open(path, 'w', encoding='utf-8').write(s)
print("done")