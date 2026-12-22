import pathlib
p = pathlib.Path('index.html')
s = p.read_text(encoding='utf-8')

repls = [
 ("html+='<div class=\"map-hint\">Перетаскивайте узлы. Двойной клик — редактировать. Кружок на ветке — свернуть или развернуть. Тяните пустое место, чтобы двигать карту. Ctrl + колесо — масштаб.</div>';",
  "html+='<div class=\"map-hint\">Тепловая карта — приоритетность • Курсор на ветке — сфокусироваться</div>';"),
 ("<button data-k=\"project\" title=\"Добавить проект\">+ Проект</button><button data-k=\"task\" title=\"Добавить задачу\">+ Задача</button><button data-k=\"event\" title=\"Добавить событие\">+ Событие</button>",
  "<button data-k=\"project\" title=\"Добавить проект\">+</button><button data-k=\"task\" title=\"Добавить задачу\">+</button><button data-k=\"event\" title=\"Добавить событие\">+</button>"),
 ("(n.collapsed&&hc?'<div class=\"gcount\">Свёрнуто дочерних: '+hc+'</div>':'')",
  "(n.collapsed&&hc?'<div class=\"gcount\">+'+hc+'</div>':'')"),
 ("'pill muted\"> '+esc(g.project||'Без проекта')+'</span>'",
  "'pill muted\">📌 '+esc(g.project||'Без проекта')+'</span>'"),
 ("📁 ", "📌 "),
]

for old, new in repls:
    if old not in s:
        raise SystemExit("NOT FOUND: " + old[:60])
    s = s.replace(old, new, 1)

p.write_text(s, encoding='utf-8')
print("OK")
