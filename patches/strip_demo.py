import re, sys

def strip_demo_empty_state(s):
    start = s.find("function emptyState(){return {v:2")
    if start < 0:
        print("MISSING: emptyState demo", file=sys.stderr)
        return s
    end = s.find("\n return st;\n}\n", start)
    if end < 0:
        end = s.find("return st;\n}\n", start)
    if end < 0:
        print("MISSING: emptyState end", file=sys.stderr)
        return s
    end = s.find("}\n", end) + 2
    block = s[start:end]

    def clear_arrays(text):
        # replace st.NAME=[...]; with st.NAME=[];
        out = []
        i = 0
        while True:
            m = re.search(r"(st\.\w+)\s*=\s*\[", text[i:])
            if not m:
                out.append(text[i:])
                break
            a = i + m.start()
            b = i + m.end() - 1  # position of '['
            depth = 0
            j = b
            while j < len(text):
                c = text[j]
                if c == '[':
                    depth += 1
                elif c == ']':
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            out.append(text[i:a])
            out.append(m.group(1) + "=[]")
            i = j + 1
        return ''.join(out)

    nb = clear_arrays(block)
    # wallet transactions
    nb = re.sub(r"st\.wallet\s*=\s*\{tx:\[[\s\S]*?\]\}", "st.wallet={tx:[]}", nb)
    # profile
    nb = re.sub(r"profile:\{[^}]*\}", "profile:{name:'',role:'',emoji:''}", nb, count=1)
    # spaces: only focal
    nb = re.sub(r"spaces:\[[\s\S]*?\],profile", "spaces:[{id:'focal',name:'Focal',color:'#8b5cf6'}],profile", nb, count=1)
    # shared calendars from other people
    nb = re.sub(r"st\.sharedCals\s*=\s*\[[\s\S]*?\];", "st.sharedCals=[];", nb)
    nb = re.sub(r"tags:\[\{id:'t1'[\s\S]*?\}\]", 'tags:[]', nb)
    return s[:start] + nb + s[end:]



DEMO_FNS = ['seedDemo', 'kanbanSeedDemo', 'suxDemoContacts', 'suxDemoAssets',
            'suxDemoHealth', 'suxDemoVestnik', 'suxDemoComfort']

def disable_demo_functions(s):
    for name in DEMO_FNS:
        s2 = re.sub(r"function\s+" + name + r"\s*\([^)]*\)\s*\{", "function " + name + "(){return;", s, count=1)
        if s2 == s:
            print("MISSING: demo fn " + name, file=sys.stderr)
        s = s2
    return s


PERSONAL = ['Маргулан Сейсембай', 'margulan@gmail.com']

def strip_personal(s):
    for k in PERSONAL:
        s = s.replace(k, '')
    s = s.replace("if(!s.profile.name)s.profile.name='';", "if(!s.profile.name)s.profile.name='Вы';")
    return s
