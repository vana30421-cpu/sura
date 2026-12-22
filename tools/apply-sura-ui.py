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
 ("class=\"pill muted\"> '+esc(g.project",
  "class=\"pill muted\">📌 '+esc(g.project"),
 ("📁 ", "📌 "),
 ("    <a class=\"nav-item\" data-route=\"analytics\" href=\"#/analytics\"><span class=\"nav-ico\" aria-hidden=\"true\"></span>Аналитика</a>\n    <a class=\"nav-item\" data-route=\"archive\" href=\"#/archive\"><span class=\"nav-ico\" aria-hidden=\"true\"></span>Архив</a>",
  "    <a class=\"nav-item\" data-route=\"archive\" href=\"#/archive\"><span class=\"nav-ico\" aria-hidden=\"true\"></span>Архив</a>"),
 ("   <div class=\"nav-section\">\n    <div class=\"space-item\" data-space=\"prima\"><span class=\"sdot\" style=\"background:#f472b6\"></span>Prisma</div>\n   </div>\n  </nav>",
  "  </nav>"),
]

def variants(new):
    return {new, new.replace("📌", " 📌"), new.replace(" 📌", "📌")}

for old, new in repls:
    if old in s:
        s = s.replace(old, new, 1)
    elif not any(v in s for v in variants(new)):
        raise SystemExit("NOT FOUND: " + repr(old[:80]))

p.write_text(s, encoding='utf-8')
print("OK")
