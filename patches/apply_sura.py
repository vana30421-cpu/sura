import sys

path = sys.argv[1] if len(sys.argv) > 1 else 'dist/index.html'
s = open(path, encoding='utf-8').read()
original = s

reps = [
    (
        "s.events.forEach(e=>{if(!Array.isArray(e.tags))e.tags=[]})",
        "s.events.forEach(e=>{if(!Array.isArray(e.tags))e.tags=[];if(typeof e.goalId!=='string')e.goalId=''})",
    ),
    (
        "'<div style=\"font-size:13px;color:var(--muted)\">Пространство: '+esc(spaceName(e.space))+'</div>'+",
        "(e.goalId&&S.goals.find(x=>x.id===e.goalId)?'<div style=\"font-size:13px;color:var(--muted)\">📌 Закреплённая цель: '+esc(S.goals.find(x=>x.id===e.goalId).title)+'</div>':'')+\n'<div style=\"font-size:13px;color:var(--muted)\">Пространство: '+esc(spaceName(e.space))+'</div>'+",
    ),
    (
        "'<div class=\"field\"><label>Название</label><input name=\"title\" value=\"'+esc(e?e.title:'')+'\" required></div>'+",
        "'<div class=\"field\"><label>Цель — какую цель двигает</label><select name=\"goalId\"><option value=\"\">Без цели</option>'+S.goals.filter(g=>!g.space||g.space===S.currentSpace).sort((a,b)=>String(a.title||'').localeCompare(String(b.title||''),'ru')).map(g=>'<option value=\"'+g.id+'\"'+((e&&e.goalId===g.id)?' selected':'')+'>'+esc(g.title)+(g.project?' · '+esc(g.project):'')+'</option>').join('')+'</select><div class=\"set-desc\">Выбранная цель закрепляется за событием и показывается в карточке</div></div>'+\n'<div class=\"field\"><label>Название</label><input name=\"title\" value=\"'+esc(e?e.title:'')+'\" required></div>'+",
    ),
    (
        "notify:fv(f,'notify')};",
        "notify:fv(f,'notify'),goalId:fv(f,'goalId')||''};",
    ),
    (
        "i%2===0?'<span style=\"top:'+(i===0?2:-7)+'px\">'+hm(m)+'</span>':''",
        "i%2===0?'<span style=\"top:'+(i===0?2:-7)+'px\">'+hm(m)+'</span>':'<span style=\"top:-7px;font-size:9px;opacity:.65\">'+hm(m)+'</span>'",
    ),
]

for old, new in reps:
    if old not in s:
        print("MISSING:", old[:80], file=sys.stderr)
        sys.exit(1)
    s = s.replace(old, new, 1)

open(path, 'w', encoding='utf-8').write(s)
print("applied", len(reps), "replacements")
