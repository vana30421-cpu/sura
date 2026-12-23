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
    (
        "e.color+(e.status==='done'?';opacity:.55':'')+(iso<todayISO()?';opacity:.45;filter:grayscale(.5)':'')",
        "e.color+(e.status==='done'?';opacity:.55':'')+(e.status==='thinking'?';opacity:.4;filter:grayscale(.3)':'')+(iso<todayISO()?';opacity:.45;filter:grayscale(.5)':'')",
    ),
    # 8. goalmap top toggle + buttons + question mark
    (
        "let html='<div class=\"page-head\"><div><h1 class=\"page-title\">Карта целей</h1><div class=\"page-sub\">Визуализируй свои цели</div></div><div style=\"display:flex;gap:8px;flex-wrap:wrap\"><button class=\"btn sm\" onclick=\"mapUndoDo()\"",
        "let html='<div style=\"display:flex;gap:6px;margin-bottom:8px\"><button class=\"btn sm primary\">Карта целей</button><button class=\"btn sm\" onclick=\"location.hash=\'#/budgets\'\">Бюджет жизни</button></div><div class=\"page-head\"><div><h1 class=\"page-title\">Карта целей <span title=\"Иерархическое дерево целей и проектов. Так строят путь к цели: мечта → цель → проект → задача. У каждого так.\" style=\"cursor:help;font-size:14px\">❓</span></h1><div class=\"page-sub\">Визуализируй свои цели</div></div><div style=\"display:flex;gap:8px;flex-wrap:wrap\"><button class=\"btn sm\" onclick=\"render()\" title=\"Обновить\">↻ Обновить</button><button class=\"btn sm\" onclick=\"mapQuickRoot()\" title=\"Заполнить примером\">✨ Заполнить примером</button><button class=\"btn sm\" onclick=\"collapseAllMap()\" title=\"Сжатая рука\">Сжатая рука</button><select class=\"input sm\" onchange=\"S.mapAlign=this.value;save();render()\" title=\"Выравнивание стрелок\"><option value=\"left\">Стрелки: влево</option><option value=\"center\">Стрелки: центр</option><option value=\"right\">Стрелки: вправо</option></select><button class=\"btn sm\" onclick=\"mapUndoDo()\"",
    ),
    # 10. kanban card color strip
    (
        "'<div class=\"kcard '+(g.done?'done':'')+'\" draggable=\"true\"",
        "'<div class=\"kcard '+(g.done?'done':'')+'\" style=\"border-left:4px solid '+(g.color||'#8b5cf6')+'\" draggable=\"true\"",
    ),
    # 11. event card: infra type + end date/time
    (
        "'<div style=\"font-size:13px;color:var(--muted)\">Пространство: '+esc(spaceName(e.space))+'</div>'+",
        "(e.etype&&Array.isArray(e.etype)&&e.etype.length?'<div style=\"font-size:13px;color:var(--muted)\">Инфраструктура: '+esc(e.etype.join(', '))+'</div>':'')+\n(e.endDate&&e.endDate!==e.date?'<div style=\"font-size:13px;color:var(--muted)\">Окончание: '+fmtDate(e.endDate)+' · '+esc(e.end||'')+'</div>':'')+\n'<div style=\"font-size:13px;color:var(--muted)\">Пространство: '+esc(spaceName(e.space))+'</div>'+",
    ),
    # 12. heatmap: filters + work hours
    (
        "let html='<div class=\"page-head\"><div><h1 class=\"page-title\">Тепловая карта</h1><div class=\"page-sub\">'+y+' год</div></div></div>';",
        "let html='<div class=\"page-head\"><div><h1 class=\"page-title\">Тепловая карта</h1><div class=\"page-sub\">'+y+' год</div></div><div style=\"display:flex;gap:8px;flex-wrap:wrap\"><select class=\"input sm\" onchange=\"S.heatmapWorkHours=this.value;save();render()\" title=\"Рабочие часы\"><option value=\"8\">Раб. часы: 8</option><option value=\"6\">6</option><option value=\"10\">10</option><option value=\"12\">12</option></select><select class=\"input sm\" onchange=\"S.heatmapFilter=this.value;save();render()\" title=\"Фильтр\"><option value=\"all\">Фильтр: все</option><option value=\"goals\">Цели</option><option value=\"habits\">Привычки</option><option value=\"events\">События</option></select></div></div>';",
    ),
    # 13. tasks/events: board-list toggle
    (
        "let html='<div class=\"page-head\"><div><h1 class=\"page-title\">Задачи и события</h1><div class=\"page-sub\">'+esc(curSpace().name)+'</div></div><button class=\"btn primary\" onclick=\"openEvent(null,\\\''+todayISO()+'\\\',\\\'09:00\\\')\">+ Событие</button></div>';",
        "let html='<div class=\"page-head\"><div><h1 class=\"page-title\">Задачи и события</h1><div class=\"page-sub\">'+esc(curSpace().name)+'</div></div><div style=\"display:flex;gap:8px\"><button class=\"btn sm '+( (S.eventsView||'list')==='list'?'primary':'')+\"' onclick=\"S.eventsView='list';save();render()\">Список</button><button class=\"btn sm '+( (S.eventsView||'list')==='board'?'primary':'')+\"' onclick=\"S.eventsView='board';save();render()\">Доска</button><button class=\"btn primary\" onclick=\"openEvent(null,\\\''+todayISO()+'\\\',\\\'09:00\\\')\">+ Событие</button></div></div>';",
    ),
    # 9. sidebar collapse button in brand
    (
        '<div class="brand"><div class="logo">S</div><div><div class="brand-name">Sura</div><div class="brand-sub">Ваш личный помощник</div></div></div>',
        '<div class="brand"><div class="logo">S</div><div><div class="brand-name">Sura</div><div class="brand-sub">Ваш личный помощник</div></div><button class="icon-btn" id="collapseBtn" aria-label="Скрыть панель" style="margin-left:auto">◀</button></div>',
    ),
]

for old, new in reps:
    if old not in s:
        print("MISSING:", old[:80], file=sys.stderr)
        # don't exit; continue
        continue
    s = s.replace(old, new, 1)

# wire theme toggle (append before closing body? instead inject script after menuBtn handler line)
# inject collapse CSS before </head>
needle_css = "</head>"
css = "<style>.sidebar.collapsed{width:64px;overflow:hidden}.sidebar.collapsed .brand-name,.sidebar.collapsed .brand-sub,.sidebar.collapsed .nav-label,.sidebar.collapsed .nav-item span:not(.nav-ico),.sidebar.collapsed .searchbox span,.sidebar.collapsed .searchbox kbd,.sidebar.collapsed .sidebar-foot .btn span{display:none}.sidebar.collapsed .nav-item{justify-content:center}</style>"
if needle_css in s:
    s = s.replace(needle_css, css + needle_css, 1)

needle = "document.getElementById('menuBtn').addEventListener('click',()=>{document.getElementById('sidebar').classList.add('open');document.getElementById('overlay').classList.add('show')});"
addition = needle + "\nconst _themeBtn=document.getElementById('themeBtn');if(_themeBtn)_themeBtn.addEventListener('click',()=>{document.body.classList.toggle('light');_themeBtn.textContent=document.body.classList.contains('light')?'☀️':'🌙'});"
addition2 = "\nconst _collapseBtn=document.getElementById('collapseBtn');if(_collapseBtn)_collapseBtn.addEventListener('click',()=>{const sb=document.getElementById('sidebar');sb.classList.toggle('collapsed');_collapseBtn.textContent=sb.classList.contains('collapsed')?'▶':'◀'});"
if needle in s:
    s = s.replace(needle, addition + addition2, 1)

open(path, 'w', encoding='utf-8').write(s)
print("done")
