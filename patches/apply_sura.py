import sys

path = sys.argv[1] if len(sys.argv) > 1 else 'dist/index.html'
s = open(path, encoding='utf-8').read()

reps = [
    # 1. goalId normalization
    (
        "s.events.forEach(e=>{if(!Array.isArray(e.tags))e.tags=[]})",
        "s.events.forEach(e=>{if(!Array.isArray(e.tags))e.tags=[];if(typeof e.goalId!=='string')e.goalId=''})",
    ),
    # 2. pinned goal in event card
    (
        "'<div style=\"font-size:13px;color:var(--muted)\">Пространство: '+esc(spaceName(e.space))+'</div>'+",
        "(e.goalId&&S.goals.find(x=>x.id===e.goalId)?'<div style=\"font-size:13px;color:var(--muted)\">📌 Закреплённая цель: '+esc(S.goals.find(x=>x.id===e.goalId).title)+'</div>':'')+\n'<div style=\"font-size:13px;color:var(--muted)\">Пространство: '+esc(spaceName(e.space))+'</div>'+",
    ),
    # 3. goal select in event edit modal
    (
        "'<div class=\"field\"><label>Название</label><input name=\"title\" value=\"'+esc(e?e.title:'')+'\" required></div>'+",
        "'<div class=\"field\"><label>Цель — какую цель двигает</label><select name=\"goalId\"><option value=\"\">Без цели</option>'+S.goals.filter(g=>!g.space||g.space===S.currentSpace).sort((a,b)=>String(a.title||'').localeCompare(String(b.title||''),'ru')).map(g=>'<option value=\"'+g.id+'\"'+((e&&e.goalId===g.id)?' selected':'')+'>'+esc(g.title)+(g.project?' · '+esc(g.project):'')+'</option>').join('')+'</select><div class=\"set-desc\">Выбранная цель закрепляется за событием и показывается в карточке</div></div>'+\n'<div class=\"field\"><label>Название</label><input name=\"title\" value=\"'+esc(e?e.title:'')+'\" required></div>'+",
    ),
    # 4. goalId in event data
    (
        "notify:fv(f,'notify')};",
        "notify:fv(f,'notify'),goalId:fv(f,'goalId')||''};",
    ),
    # 5. 30-min calendar labels
    (
        "i%2===0?'<span style=\"top:'+(i===0?2:-7)+'px\">'+hm(m)+'</span>':''",
        "i%2===0?'<span style=\"top:'+(i===0?2:-7)+'px\">'+hm(m)+'</span>':'<span style=\"top:-7px;font-size:9px;opacity:.65\">'+hm(m)+'</span>'",
    ),
    # 6. sidebar nav icons
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Главная", "<span class=\"nav-ico\" aria-hidden=\"true\">🏠</span>Главная"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Лента", "<span class=\"nav-ico\" aria-hidden=\"true\">📰</span>Лента"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Аналитика", "<span class=\"nav-ico\" aria-hidden=\"true\">📊</span>Аналитика"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Архив", "<span class=\"nav-ico\" aria-hidden=\"true\">🗄️</span>Архив"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Карта целей", "<span class=\"nav-ico\" aria-hidden=\"true\">🗺️</span>Карта целей"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Канбан-доски", "<span class=\"nav-ico\" aria-hidden=\"true\">📋</span>Канбан-доски"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Календарь", "<span class=\"nav-ico\" aria-hidden=\"true\">📅</span>Календарь"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Задачи и события", "<span class=\"nav-ico\" aria-hidden=\"true\">✅</span>Задачи и события"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Запросы на события", "<span class=\"nav-ico\" aria-hidden=\"true\">📩</span>Запросы на события"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Привычки", "<span class=\"nav-ico\" aria-hidden=\"true\">🔥</span>Привычки"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Управление тагмами", "<span class=\"nav-ico\" aria-hidden=\"true\">🏷️</span>Управление тагмами"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Тепловая карта", "<span class=\"nav-ico\" aria-hidden=\"true\">🌡️</span>Тепловая карта"),
    ("<span class=\"nav-ico\" aria-hidden=\"true\"></span>Недельный обзор", "<span class=\"nav-ico\" aria-hidden=\"true\">📈</span>Недельный обзор"),
    # 7. topbar right cluster (before topbar-space)
    (
        '<div class="topbar-space" id="topSpace"></div>',
        '<div style="display:flex;align-items:center;gap:6px;margin-left:auto"><button class="icon-btn" id="themeBtn" aria-label="Тема">🌙</button><button class="icon-btn" aria-label="Часы">🕐</button><button class="icon-btn" aria-label="Уведомления">🔔</button><button class="icon-btn" aria-label="Сеть">🌐</button><button class="icon-btn" aria-label="Браузер">🧭</button></div>\n <div class="topbar-space" id="topSpace"></div>',
    ),
]

for old, new in reps:
    if old not in s:
        print("MISSING:", old[:80], file=sys.stderr)
        # don't exit; continue
        continue
    s = s.replace(old, new, 1)

# wire theme toggle (append before closing body? instead inject script after menuBtn handler line)
needle = "document.getElementById('menuBtn').addEventListener('click',()=>{document.getElementById('sidebar').classList.add('open');document.getElementById('overlay').classList.add('show')});"
addition = needle + "\nconst _themeBtn=document.getElementById('themeBtn');if(_themeBtn)_themeBtn.addEventListener('click',()=>{document.body.classList.toggle('light');_themeBtn.textContent=document.body.classList.contains('light')?'☀️':'🌙'});"
if needle in s:
    s = s.replace(needle, addition, 1)

open(path, 'w', encoding='utf-8').write(s)
print("done")
