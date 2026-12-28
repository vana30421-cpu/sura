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
_kold = "'</span>'+gtags+(g.due?'<span class=\"pill '+(g.due<todayISO()&&!g.done?'high':'muted')+'\">\u23f3 '+fmtDate(g.due)+'</span>':'')+'</div></div>"
_knew = "'</span>'+gtags+((g.subtasks&&g.subtasks.length)?'<span class=\"pill muted\">\u21b3 '+(g.subtasks.filter(s=>s.done).length)+'/'+g.subtasks.length+'</span>':'')+(g.due?'<span class=\"pill '+(g.due<todayISO()&&!g.done?'high':'muted')+'\">\u23f3 '+fmtDate(g.due)+'</span>':'')+'</div></div>"
if _kold in s:
    s = s.replace(_kold, _knew, 1)
else:
    print("MISSING: kcard-meta", file=sys.stderr)

_told = '<div class=\"field\"><label>\u0412\u0440\u0435\u043c\u044f \u043e\u043a\u043e\u043d\u0447\u0430\u043d\u0438\u044f</label><input type=\"time\" name=\"end\" value=\"\'+(e?e.end:hm(minOf(st0)+60))+\'\"></div></div>'
_tnew = '<div class=\"field\"><label>\u0412\u0440\u0435\u043c\u044f \u043e\u043a\u043e\u043d\u0447\u0430\u043d\u0438\u044f</label><div style=\"display:flex;gap:4px;align-items:center\"><input type=\"time\" name=\"end\" value=\"\'+(e?e.end:hm(minOf(st0)+60))+\'\"><button type=\"button\" class=\"btn sm\" onclick=\"setTimeNow(this)\">\u26a1</button><button type=\"button\" class=\"btn sm\" onclick=\"shiftTime(this,-15)\">\u25c0</button><button type=\"button\" class=\"btn sm\" onclick=\"shiftTime(this,15)\">\u25b6</button></div></div>'
if _told in s:
    s = s.replace(_told, _tnew, 1)
else:
    print("MISSING: time field", file=sys.stderr)


_g_old = "goals:[]"
_g_new = "goals:[{id:'g1',title:'Удалить пароли в Keychain и в Google',project:'Keizn',priority:'high',column:'planned',space:'focal',done:false,tags:[],due:'',subtasks:[],timeMin:0,created:Date.now()},{id:'g2',title:'Миграция Обсидиан Local Вобан/note',project:'Байкал',priority:'medium',column:'week',space:'focal',done:false,tags:[],due:'',subtasks:[],timeMin:0,created:Date.now()},{id:'g3',title:'Забрать видео всех силтов Алик',project:'Реформа АС',priority:'medium',column:'planned',space:'focal',done:false,tags:[],due:'',subtasks:[],timeMin:0,created:Date.now()},{id:'g4',title:'Доработать приложение и вывести в прод',project:'Капитал человек',priority:'high',column:'inprogress',space:'focal',done:false,tags:[],due:'',subtasks:[],timeMin:0,created:Date.now()}]"
if _g_old in s:
    s = s.replace(_g_old, _g_new, 1)
else:
    print("MISSING: goals seed", file=sys.stderr)

_e_old = "events:[]"
_e_new = "events:[{id:'e1',title:'Люди',date:todayISO(),start:'07:00',end:'08:00',color:'#8b5cf6',tags:[],status:'planned',space:'focal',description:'',allDay:false,repeat:'none',repeatUntil:'',project:'',assignees:'Вы',participants:'',endDate:todayISO(),tz:'Алматы (UTC+5)',place:'',notify:'По умолчанию',etype:['Тактическая']},{id:'e2',title:'Подготовка к слету ГИД',date:todayISO(),start:'09:00',end:'13:30',color:'#3b82f6',tags:[],status:'planned',space:'focal',description:'',allDay:false,repeat:'none',repeatUntil:'',project:'',assignees:'Вы',participants:'',endDate:todayISO(),tz:'Алматы (UTC+5)',place:'Котельники 1-й мкр, 2 этаж, офис 101',notify:'По умолчанию',etype:['Инфраструктура']},{id:'e3',title:'Обед и отдых',date:todayISO(),start:'13:30',end:'18:00',color:'#22c55e',tags:[],status:'planned',space:'focal',description:'',allDay:false,repeat:'none',repeatUntil:'',project:'',assignees:'Вы',participants:'',endDate:todayISO(),tz:'Алматы (UTC+5)',place:'',notify:'По умолчанию',etype:['Операционная']},{id:'e4',title:'Контекст Апель',date:todayISO(),start:'18:00',end:'19:00',color:'#ef4444',tags:[],status:'planned',space:'focal',description:'',allDay:false,repeat:'none',repeatUntil:'',project:'',assignees:'Вы',participants:'',endDate:todayISO(),tz:'Алматы (UTC+5)',place:'',notify:'По умолчанию',etype:['Создание и развитие систем']}]"
if _e_old in s:
    s = s.replace(_e_old, _e_new, 1)
else:
    print("MISSING: events seed", file=sys.stderr)

_l_old = "Цели — какую цель двигает"
_l_new = "Цели — сразу цель двигает"
if _l_old in s:
    s = s.replace(_l_old, _l_new, 1)
else:
    print("MISSING: event label", file=sys.stderr)

_st_old = "const STATUS={planned:'Запланировано',done:'Выполнено',canceled:'Отменено',thinking:'Раздумие'};"
_st_new = "const STATUS={planned:'Запланировано',confirmed:'Подтверждено',done:'Выполнено',canceled:'Отменено',thinking:'Раздумие'};"
if _st_old in s:
    s = s.replace(_st_old, _st_new, 1)
else:
    print("MISSING: status const", file=sys.stderr)

_d_old = "((e?e.status:'planned')===k?' selected':'')"
_d_new = "((e?e.status:'confirmed')===k?' selected':'')"
if _d_old in s:
    s = s.replace(_d_old, _d_new, 1)
else:
    print("MISSING: status default", file=sys.stderr)

_t_old = "budgets:[],tags:[]"
_t_new = "budgets:[],tags:[{id:'t1',name:'Keizn',color:'#facc15'},{id:'t2',name:'Байкал',color:'#22c55e'},{id:'t3',name:'Реформа АС',color:'#3b82f6'},{id:'t4',name:'Капитал человек',color:'#ef4444'}]"
if _t_old in s:
    s = s.replace(_t_old, _t_new, 1)
else:
    print("MISSING: tags seed", file=sys.stderr)

# Repair: one embedded replacement drops the escaped quotes and breaks the script.
_bad_q = "''+h.id+''"
_good_q = "\\''+h.id+'\\'"
if _bad_q in s:
    _n = s.count(_bad_q)
    s = s.replace(_bad_q, _good_q)
    print("FIXED: habit quoting x%d" % _n)

# Seed demo habits with history so the heatmap and habits screen are filled.
import datetime as _dt
_h_old = "habits:[]"
_defs = [("h1","\U0001F9D8","Медитация","07:00","07:15",[0,1,2,3,4,5,6]),
         ("h2","\U0001F4D6","Чтение","21:00","21:30",[0,1,2,3,4,5,6]),
         ("h3","\U0001F3C3","Зарядка","06:30","07:00",[0,1,2,3,4]),
         ("h4","\U0001F4A7","Вода 2л","09:00","21:00",[0,1,2,3,4,5,6]),
         ("h5","\U0001F4DD","Дневник","22:00","22:15",[0,1,2,3,4,5,6])]
_today = _dt.date.today()
_habits = []
for _hid,_emo,_name,_t1,_t2,_days in _defs:
    _hist = {}
    for _i in range(90):
        _d = _today - _dt.timedelta(days=_i)
        _iso = _d.isoformat()
        if _d.weekday() in _days:
            _r = (hash(_hid+_iso) % 10)
            if _r < 6:
                _hist[_iso] = "done"
            elif _r < 8:
                _hist[_iso] = "partial"
            elif _r == 8:
                _hist[_iso] = "fail"
    _habits.append({"id":_hid,"emoji":_emo,"name":_name,"time":_t1,"endTime":_t2,"days":_days,"space":"focal","history":_hist,"failNotes":{},"archived":False,"created":1700000000000})
_h_new = "habits:" + json.dumps(_habits, ensure_ascii=False)
if _h_old in s:
    s = s.replace(_h_old, _h_new, 1)
else:
    print("MISSING: habits seed", file=sys.stderr)

# Seed demo goal map so the screen is not empty.
_mn_old = "mapNodes:[]"
_nodes = [
 {"id":"m0","title":"Жизнь мечты","desc":"Свободная безопасная жизнь: смысл, любовь, потенциал.","x":80,"y":60,"parent":None,"color":"#f59e0b","icon":"","kind":"dream","star":True,"collapsed":False},
 {"id":"m1","title":"Семья","desc":"Близкие, тепло, поддержка.","x":340,"y":60,"parent":"m0","color":"#ec4899","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m11","title":"Дети","desc":"Время и внимание.","x":600,"y":40,"parent":"m1","color":"#ec4899","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m12","title":"Отношения","desc":"Разговоры, свидания.","x":600,"y":160,"parent":"m1","color":"#ec4899","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m2","title":"Здоровье","desc":"Энергия и выносливость.","x":340,"y":220,"parent":"m0","color":"#10b981","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m21","title":"Спорт","desc":"3 раза в неделю.","x":600,"y":200,"parent":"m2","color":"#10b981","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m22","title":"Сон","desc":"7-8 часов.","x":600,"y":320,"parent":"m2","color":"#10b981","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m3","title":"Карьера","desc":"Проекты и рост.","x":340,"y":380,"parent":"m0","color":"#3b82f6","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m31","title":"Sura","desc":"Развитие приложения.","x":600,"y":360,"parent":"m3","color":"#3b82f6","icon":"","kind":"project","star":True,"collapsed":False},
 {"id":"m32","title":"Бизнес","desc":"Новые направления.","x":600,"y":480,"parent":"m3","color":"#3b82f6","icon":"","kind":"project","star":False,"collapsed":False},
 {"id":"m4","title":"Финансы","desc":"Подушка и инвестиции.","x":340,"y":540,"parent":"m0","color":"#facc15","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m5","title":"Развитие","desc":"Обучение и навыки.","x":340,"y":660,"parent":"m0","color":"#8b5cf6","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m51","title":"Книги","desc":"Чтение по 30 мин.","x":600,"y":640,"parent":"m5","color":"#8b5cf6","icon":"","kind":"goal","star":False,"collapsed":False},
 {"id":"m52","title":"Навыки","desc":"Новые компетенции.","x":600,"y":760,"parent":"m5","color":"#8b5cf6","icon":"","kind":"goal","star":False,"collapsed":False},
]
_mn_new = "mapNodes:" + json.dumps(_nodes, ensure_ascii=False)
if _mn_old in s:
    s = s.replace(_mn_old, _mn_new, 1)
else:
    print("MISSING: mapNodes seed", file=sys.stderr)

# Seed demo budgets so the screen is not empty.
_b_old = "budgets:[]"
_budgets = [
 {"id":"b1","name":"Sura","category":"projects","hours":40,"used":26.5,"color":"#8b5cf6","space":"focal"},
 {"id":"b2","name":"Байкал","category":"projects","hours":20,"used":12,"color":"#22d3ee","space":"focal"},
 {"id":"b3","name":"Кайдзен","category":"tasks","hours":15,"used":9,"color":"#22c55e","space":"focal"},
 {"id":"b4","name":"Здоровье","category":"spheres","hours":10,"used":6,"color":"#10b981","space":"focal"},
 {"id":"b5","name":"Обучение","category":"products","hours":12,"used":5,"color":"#f59e0b","space":"focal"},
]
_b_new = "budgets:" + json.dumps(_budgets, ensure_ascii=False)
if _b_old in s:
    s = s.replace(_b_old, _b_new, 1)
else:
    print("MISSING: budgets seed", file=sys.stderr)

# Seed demo feed so the screen is not empty.
_f_old = "feed:[]"
_feed = [{"id": "f0", "ts": 1798168437491, "text": "Привычка выполнена: Медитация", "icon": "✅"}, {"id": "f1", "ts": 1798164837491, "text": "Добавлена цель: Доработать приложение и вывести в прод", "icon": "🎯"}, {"id": "f2", "ts": 1798161237491, "text": "Создано событие: Подготовка к слету ГИД", "icon": "📅"}, {"id": "f3", "ts": 1798157637491, "text": "Изменён тег: Keizn", "icon": "🏷"}, {"id": "f4", "ts": 1798154037491, "text": "Переключено пространство: Focal", "icon": "🗂"}]
_f_new = "feed:" + json.dumps(_feed, ensure_ascii=False)
if _f_old in s:
    s = s.replace(_f_old, _f_new, 1)
else:
    print("MISSING: feed seed", file=sys.stderr)

# Seed demo wallet transactions so the screen is not empty.
_w_old = "wallet:{tx:[]}"
_txs = [
 {"id": "w1", "type": "income", "amount": 150000, "category": "Зарплата", "date": "2026-12-05", "note": "Зарплата за ноябрь"},
 {"id": "w2", "type": "income", "amount": 35000, "category": "Фриланс", "date": "2026-12-12", "note": "Проект Sura"},
 {"id": "w3", "type": "income", "amount": 5000, "category": "Подарок", "date": "2026-12-20", "note": "День рождения"},
 {"id": "w4", "type": "income", "amount": 120000, "category": "Зарплата", "date": "2026-11-05", "note": "Зарплата за октябрь"},
 {"id": "w5", "type": "expense", "amount": 45000, "category": "Жильё", "date": "2026-12-01", "note": "Аренда квартиры"},
 {"id": "w6", "type": "expense", "amount": 12000, "category": "Еда", "date": "2026-12-03", "note": "Продукты"},
 {"id": "w7", "type": "expense", "amount": 3500, "category": "Транспорт", "date": "2026-12-05", "note": "Метро и автобус"},
 {"id": "w8", "type": "expense", "amount": 8000, "category": "Здоровье", "date": "2026-12-08", "note": "Аптека"},
 {"id": "w9", "type": "expense", "amount": 15000, "category": "Покупки", "date": "2026-12-10", "note": "Одежда"},
 {"id": "w10", "type": "expense", "amount": 6000, "category": "Развлечения", "date": "2026-12-14", "note": "Кино и кафе"},
 {"id": "w11", "type": "expense", "amount": 9000, "category": "Еда", "date": "2026-12-18", "note": "Ресторан"},
 {"id": "w12", "type": "expense", "amount": 2500, "category": "Транспорт", "date": "2026-12-22", "note": "Такси"},
 {"id": "w13", "type": "expense", "amount": 7000, "category": "Прочее", "date": "2026-12-24", "note": "Подарки"},
 {"id": "w14", "type": "expense", "amount": 40000, "category": "Жильё", "date": "2026-11-01", "note": "Аренда квартиры"},
 {"id": "w15", "type": "expense", "amount": 18000, "category": "Еда", "date": "2026-11-15", "note": "Продукты"}
]
_w_new = "wallet:" + json.dumps({"tx": _txs}, ensure_ascii=False)
if _w_old in s:
    s = s.replace(_w_old, _w_new, 1)
else:
    print("MISSING: wallet seed", file=sys.stderr)


# === 28.12.2026: убрать демо-данные из прода + новый ключ push ===
for _o, _n in [(_g_old, _g_new), (_e_old, _e_new), (_t_old, _t_new), (_h_old, _h_new),
               (_mn_old, _mn_new), (_b_old, _b_new), (_f_old, _f_new), (_w_old, _w_new)]:
    if _n in s:
        s = s.replace(_n, _o, 1)

_OLDPUSH = "const VAPID_PUBLIC_KEY='BJdXQsGMMvZmrpjtsG16SPuQSu2QRFApTtAxKBAShQCYYQyZY9QubmhD_azQKxY1c841W9S1b3pmTr9_aHaAaIU';"
_NEWPUSH = "const VAPID_PUBLIC_KEY='BKL6M0kzohVx5lYWd1kW6JvzpSU_vjLGKDgNzNR9qHjMnDWd7Uub9VqQGKCf6C3ZqtsFIE9-vXdmhzfIfzV1dJI';"
if _OLDPUSH in s:
    s = s.replace(_OLDPUSH, _NEWPUSH, 1)
else:
    print("MISSING: vapid key", file=sys.stderr)

_SRV_OLD = "function pushServer(){ return (S.settings&&S.settings.pushServer)||''; }"
_SRV_NEW = "function pushServer(){ return (S.settings&&S.settings.pushServer)||'https://sura-push.vana30421.workers.dev'; }"
if _SRV_OLD in s:
    s = s.replace(_SRV_OLD, _SRV_NEW, 1)
else:
    print("MISSING: push server", file=sys.stderr)

_AUTO_OLD = "window.save=function(){ if(typeof _origSave==='function') _origSave(); if(!navigator.onLine){ queueOfflineChange({type:'state',ts:Date.now()}); } else { pushSyncEvents(); } };"
_AUTO_NEW = _AUTO_OLD + "\nsetTimeout(function(){ try{ if(typeof Notification!=='undefined' && Notification.permission==='granted' && 'serviceWorker' in navigator && 'PushManager' in window){ pushSubscribe(); } }catch(e){} }, 2500);"
if _AUTO_OLD in s:
    s = s.replace(_AUTO_OLD, _AUTO_NEW, 1)
else:
    print("MISSING: push auto", file=sys.stderr)


# === 28.12.2026: вычистить демо-данные из emptyState (Маргулан, Айгерим, демо-цели) ===
try:
    sys.path.insert(0, 'patches')
    from strip_demo import strip_demo_empty_state
    s = strip_demo_empty_state(s)
    from strip_demo import disable_demo_functions
    s = disable_demo_functions(s)
    from strip_demo import strip_personal
    s = strip_personal(s)
except Exception as _e:
    print("strip_demo failed:", _e, file=sys.stderr)


# === 28.12.2026, 21:40: плюс создаёт событие на просматриваемый день; ловим ошибки рендера ===
_ADD_OLD = "openEvent(null,todayISO(),'09:00')"
_ADD_NEW = "openEvent(null,(S&&S.calDate)||todayISO(),'09:00')"
if _ADD_OLD in s:
    s = s.replace(_ADD_OLD, _ADD_NEW)
else:
    print("MISSING: plus date", file=sys.stderr)

_ERR_JS = "<script>window.addEventListener('error',function(ev){try{if(window.toast)toast('Ошибка: '+(ev.message||'сбой'));}catch(e){}});window.addEventListener('unhandledrejection',function(ev){try{if(window.toast)toast('Ошибка: '+((ev.reason&&ev.reason.message)||'сбой'));}catch(e){}});</script>"
if _ERR_JS not in s:
    s = s.replace("</body>", _ERR_JS + "</body>", 1)


# === 28.12.2026, 21:45: новый событие по умолчанию в Москве (UTC+3), часовой пояс не сбрасывается в пустой ===
_TZ_DEF_OLD = "(e?(e.tz||'Алматы (UTC+5)'):'Алматы (UTC+5)')"
_TZ_DEF_NEW = "(e?(e.tz||'Москва (UTC+3)'):'Москва (UTC+3)')"
if _TZ_DEF_OLD in s:
    s = s.replace(_TZ_DEF_OLD, _TZ_DEF_NEW)
else:
    print("MISSING: event tz default", file=sys.stderr)

_TZ_SAVE_OLD = "function setTz(v){S.settings.tz=v;"
_TZ_SAVE_NEW = "function setTz(v){if(!v){return}S.settings.tz=v;"
if _TZ_SAVE_OLD in s:
    s = s.replace(_TZ_SAVE_OLD, _TZ_SAVE_NEW, 1)
else:
    print("MISSING: setTz guard", file=sys.stderr)


# === 28.12.2026, 21:55: удаление события в окне редактирования; сохранение не падает молча; починка синтаксиса push ===
_PUSH_BAD = "JSON.stringify({subscription:sub,events:(S.events||[]).filter(e=>e.reminders&&e.reminders.length)}})"
_PUSH_OK  = "JSON.stringify({subscription:sub,events:(S.events||[]).filter(e=>e.reminders&&e.reminders.length)})})"
if _PUSH_BAD in s:
    s = s.replace(_PUSH_BAD, _PUSH_OK)
else:
    print("MISSING: push syntax", file=sys.stderr)

_DEL_OLD = "openModal({title:e?'Редактировать событие':'Новое событие',body,onSubmit:f=>{"
_DEL_NEW = "openModal({title:e?'Редактировать событие':'Новое событие',body:body+(e?'<div style=\"margin-top:12px\"><button type=\"button\" class=\"btn sm\" onclick=\"deleteEvent(\\''+e.id+'\\')\">Удалить событие</button></div>':''),onSubmit:f=>{"
if _DEL_OLD in s:
    s = s.replace(_DEL_OLD, _DEL_NEW, 1)
else:
    print("MISSING: modal delete anchor", file=sys.stderr)

_SV_OLD = "save();render();return true"
_SV_NEW = "try{save();}catch(err){toast('Не удалось сохранить: '+err.message);}render();return true"
n = s.count(_SV_OLD)
if n:
    s = s.replace(_SV_OLD, _SV_NEW)
else:
    print("MISSING: save render", file=sys.stderr)
print("save-render patched:", n, file=sys.stderr)


_PUSH2_BAD = "e.reminders.length)}}});"
_PUSH2_OK  = "e.reminders.length)})});"
if _PUSH2_BAD in s:
    s = s.replace(_PUSH2_BAD, _PUSH2_OK)
else:
    print("MISSING: push2 syntax", file=sys.stderr)

# === 28.12.2026, 21:58: событие сохранялось как «весь день» (00:00-23:59) из-за f.allDay; дата «плюса» = просматриваемый день ===
if "openEvent(null,todayISO()" in s:
    s = s.replace("openEvent(null,todayISO()", "openEvent(null,(S.calDate||todayISO())")
else:
    print("MISSING: plus date all", file=sys.stderr)

_AL_OLD = "allDay=!!f.allDay;"
_AL_NEW = "allDay=!!(f.allDay&&f.allDay.checked);"
if _AL_OLD in s:
    s = s.replace(_AL_OLD, _AL_NEW)
else:
    print("MISSING: allDay", file=sys.stderr)

_PN_OLD = "pinned:!!f.pinned"
_PN_NEW = "pinned:!!(f.pinned&&f.pinned.checked)"
if _PN_OLD in s:
    s = s.replace(_PN_OLD, _PN_NEW)
else:
    print("MISSING: pinned", file=sys.stderr)


# === 28.12.2026, 22:02: линия текущего времени поверх всех событий ===
_NL_OLD = ".nowline{position:absolute;left:0;right:0;height:2px;background:#f59e0b;z-index:5;pointer-events:none}"
_NL_NEW = ".nowline{position:absolute;left:0;right:0;height:2px;background:#f59e0b;z-index:9999;pointer-events:none;box-shadow:0 0 8px rgba(245,158,11,.9)} .nowline span{z-index:9999}"
if _NL_OLD in s:
    s = s.replace(_NL_OLD, _NL_NEW, 1)
else:
    print("MISSING: nowline css", file=sys.stderr)


# === 28.12.2026, 22:07: полоска текущего времени красная и всегда видна на колонке сегодня ===
_NL2_OLD = ".nowline{position:absolute;left:0;right:0;height:2px;background:#f59e0b;z-index:9999;pointer-events:none;box-shadow:0 0 8px rgba(245,158,11,.9)} .nowline span{z-index:9999}"
_NL2_NEW = ".nowline{position:absolute;left:0;right:0;height:3px;background:#ef4444;z-index:9999;pointer-events:none;box-shadow:0 0 10px rgba(239,68,68,.95)} .nowline span{z-index:9999;background:#ef4444;color:#fff;left:4px;top:-10px}"
if _NL2_OLD in s:
    s = s.replace(_NL2_OLD, _NL2_NEW, 1)
else:
    print("MISSING: nowline red", file=sys.stderr)

_NLC_OLD = "if(m>=0&&m<=1350){const line=document.createElement('div');line.className='nowline';line.style.top=m+'px';line.innerHTML='<span>'+hm(m)+'</span>';col.appendChild(line)}"
_NLC_NEW = "if(m>=0){const line=document.createElement('div');line.className='nowline';line.style.top=Math.min(m,1344)+'px';line.innerHTML='<span>'+hm(m)+'</span>';col.appendChild(line)}"
if _NLC_OLD in s:
    s = s.replace(_NLC_OLD, _NLC_NEW, 1)
else:
    print("MISSING: nowline cond", file=sys.stderr)


# === 28.12.2026, 22:10: перенос событий мышью без задержки; перенос из полосы «весь день» в сетку на cal-col ===
_A1 = "if(!calTaskDrag.active){if(calTaskDrag.holdTimer){clearTimeout(calTaskDrag.holdTimer);calTaskDrag.holdTimer=null;}calTaskDrag.cancelled=true;return;}"
_B1 = "if(!calTaskDrag.active){if(calTaskDrag.holdTimer){clearTimeout(calTaskDrag.holdTimer);calTaskDrag.holdTimer=null;}calTaskDrag.active=true;}"
if _A1 in s: s = s.replace(_A1, _B1)
else: print("MISSING: task active", file=sys.stderr)

_A2 = "if(!calDrag.active){if(calDrag.holdTimer){clearTimeout(calDrag.holdTimer);calDrag.holdTimer=null;}calDrag.cancelled=true;return;}"
_B2 = "if(!calDrag.active){if(calDrag.holdTimer){clearTimeout(calDrag.holdTimer);calDrag.holdTimer=null;}calDrag.active=true;}"
if _A2 in s: s = s.replace(_A2, _B2)
else: print("MISSING: drag active", file=sys.stderr)

_A3 = "document.querySelectorAll('.r62-col').forEach(c=>c.style.outline='');\n  const cols=Array.from(document.querySelectorAll('.r62-col'));"
_B3 = "document.querySelectorAll('.r62-col,.cal-col').forEach(c=>c.style.outline='');\n  const cols=Array.from(document.querySelectorAll('.r62-col,.cal-col'));"
if _A3 in s: s = s.replace(_A3, _B3)
else: print("MISSING: cols", file=sys.stderr)

_A4 = "const isR62=true;const pxPerMin=44/60;\n   const hEl=document.querySelector('.r62-hours');const first=hEl&&hEl.firstElementChild?hEl.firstElementChild.textContent:'';const mm=first.match(/(\\d{1,2}):/);const baseMin=mm?(+mm[1])*60:0;"
_B4 = "const isR62=col.classList.contains('r62-col');const pxPerMin=isR62?(44/60):1;\n   let baseMin=0;if(isR62){const hEl=document.querySelector('.r62-hours');const first=hEl&&hEl.firstElementChild?hEl.firstElementChild.textContent:'';const mm=first.match(/(\\d{1,2}):/);if(mm)baseMin=(+mm[1])*60;}"
if _A4 in s: s = s.replace(_A4, _B4)
else: print("MISSING: pxpermin", file=sys.stderr)


# === 28.12.2026, 22:14: красная полоска текущего времени в рабочем календаре r62 ===
_R62_OLD = "  });\n  h+='</div>';\n });\n h+='</div></div>';return h;\n}"
_R62_NEW = "  });\n  if(e(d)===tod()){var _nd=new Date();var _nm=_nd.getHours()*60+_nd.getMinutes();if(_nm>=minH*60&&_nm<=maxH*60){h+='<div class=\"nowline\" style=\"top:'+((_nm-minH*60)/60*44).toFixed(1)+'px\"><span>'+hm(_nm)+'</span></div>';}}\n  h+='</div>';\n });\n h+='</div></div>';return h;\n}"
if _R62_OLD in s: s = s.replace(_R62_OLD, _R62_NEW, 1)
else: print("MISSING: r62 nowline", file=sys.stderr)

open(path, 'w', encoding='utf-8').write(s)
print("done")


