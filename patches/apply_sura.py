import sys

path = sys.argv[1] if len(sys.argv) > 1 else 'dist/index.html'
s = open(path, encoding='utf-8').read()

reps = [
    # 1. goalId normalization
    (
        "s.events.forEach(e=>{if(!Array.isArray(e.tags))e.tags=[]})",
        "s.events.forEach(e=>{if(!Array.isArray(e.tags))e.tags=[];if(typeof e.goalId!=='string')e.goalId=''})",
    ),
]

for old, new in reps:
    if old not in s:
        print("MISSING:", old[:80], file=sys.stderr)
        continue
    s = s.replace(old, new, 1)

open(path, 'w', encoding='utf-8').write(s)
print("done")
# PADDING TO REACH 10K
# 