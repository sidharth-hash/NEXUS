from pathlib import Path
import sys

target = Path(sys.argv[1] if len(sys.argv) > 1 else "app/src/main/assets/index.html")
html = target.read_text(encoding="utf-8")

css = r"""
/* NEXUS 2.0: emerald + midnight glass visual system */
:root{--bg:#040b09;--panel:#091511;--panel2:#0d1d17;--line:#153b2e;--text:#effff8;--muted:#91afa2;--accent:#16e6a2;--accent2:#00b889;--green:#35e6ae;--yellow:#ffc76a;--red:#ff8585;--radius:19px;--shadow:0 16px 42px #0009}
body{background:radial-gradient(ellipse at 12% -8%,#0b755044,transparent 38%),radial-gradient(ellipse at 100% 0%,#00b88922,transparent 36%),linear-gradient(145deg,#030806,#06110d 55%,#030806);background-attachment:fixed}
.sidebar{background:linear-gradient(180deg,#07140fef,#050d0bf2);border-right-color:#164331;box-shadow:10px 0 40px #0003}
.logo{background:linear-gradient(135deg,#50ffc1,#00a978);color:#03120c;box-shadow:0 0 24px #16e6a255}
.brand strong{letter-spacing:2.6px}.brand small{color:#8bb5a3}
.navlabel{color:#638d7b}.navbtn{color:#a7c3b5}.navbtn:hover,.navbtn.active{background:linear-gradient(100deg,#0d4935aa,#0b241b);color:#effff8}.navbtn.active{box-shadow:inset 3px 0 var(--accent),0 0 22px #00b88912}.navbtn .ico{color:#57d9aa}
.storage,.card{background:linear-gradient(145deg,#0d2018ed,#08140fee);border-color:#174633;box-shadow:0 12px 34px #0006,inset 0 1px #ffffff08}
.card{backdrop-filter:blur(14px);transition:transform .18s ease,border-color .18s ease,box-shadow .18s ease}.card:hover{border-color:#1e8a60;box-shadow:0 18px 42px #0008,0 0 24px #00b88912}
.btn,.iconbtn{background:#0b1b14;border-color:#1a4b36}.btn.primary{background:linear-gradient(110deg,#48efb3,#09bd83);color:#03130c;border-color:#36e5a8;box-shadow:0 7px 22px #00c98b2b}.btn.primary:hover{filter:brightness(1.08);transform:translateY(-1px)}
.eyebrow{color:#48eab0}.statvalue{color:#f1fff8}.statfoot,.muted{color:#91afa2}
.task{background:linear-gradient(120deg,#0d2119,#091710);border-color:#174633}.task input[type=checkbox],.switch{accent-color:var(--accent)}
.progress{background:#173328}.progress span{background:linear-gradient(90deg,#00b982,#55f2ba);box-shadow:0 0 12px #16e6a255}
.pill{background:#103b2a;color:#b8f8dc}.pill.low{background:#103b2a;color:#aaf4d3}
.quick input,.field input,.field select,.field textarea,.search{background:#06110c;border-color:#194331;color:var(--text)}
.quick input:focus,.field input:focus,.field select:focus,.field textarea:focus,.search:focus{border-color:#27e5a4;box-shadow:0 0 0 3px #16e6a21c}
.tab{background:#091811;border-color:#174633;color:#9db9aa}.tab.active{background:linear-gradient(110deg,#0d593e,#0b3829);color:#eafff5;border-color:#25b981}
.chart{border-bottom-color:#1b4b38}.chartbar{background:linear-gradient(180deg,#5cf3bd,#078c60);box-shadow:0 0 15px #14d99a2b}.chartbar.green{background:linear-gradient(180deg,#72ffd0,#079a68);box-shadow:0 0 18px #16e6a233}.chartcol b{color:#c9f8e2}
.day{background:#091811;border-color:#174633}.day.today{border-color:#23d99b;background:#0b3022}.dot,.labeldot{background:var(--accent)}.labelchip{background:#091811;border-color:#174633}
.modal{background:linear-gradient(145deg,#102219,#08140e);border-color:#1b6548}.modalback{background:#020805e8}.toast{background:#caffea;color:#052116}
.focuscircle{border-color:#174b37;border-top-color:var(--accent);box-shadow:0 0 28px #16e6a225,inset 0 0 22px #16e6a20b}
.empty{border-color:#20513c}.footer{color:#638575}
@media(prefers-reduced-motion:no-preference){.navbtn,.btn,.tab,.iconbtn{transition:all .18s ease}.chartbar{animation:nexusRise .55s ease both}@keyframes nexusRise{from{transform:scaleY(.25);transform-origin:bottom;opacity:.4}to{transform:scaleY(1);opacity:1}}}
"""

if "NEXUS 2.0: emerald + midnight glass visual system" not in html:
    html = html.replace("</style>", css + "\n</style>", 1)

html = html.replace('<meta name="theme-color" content="#10131b">','<meta name="theme-color" content="#040b09">')
html = html.replace(
    '<select id="accentSelect"><option value="#82aaff">Blue</option><option value="#9c8cff">Violet</option><option value="#65d6a5">Mint</option><option value="#f2c879">Amber</option></select>',
    '<select id="accentSelect"><option value="#16e6a2">Emerald Green</option><option value="#a78bfa">Royal Purple</option><option value="#22b8ff">Neon Blue</option><option value="#f5ad42">Amber Orange</option><option value="#f472b6">Rose Pink</option></select>'
)
html = html.replace("settings:{accent:'#82aaff',name:'',dailyCapacity:240}", "settings:{accent:'#16e6a2',name:'',dailyCapacity:240}")
old = "data.settings={...defaults.settings,...(data.settings||{})};data.notes="
new = "data.settings={...defaults.settings,...(data.settings||{})};const legacyThemes={'#82aaff':'#22b8ff','#9c8cff':'#a78bfa','#65d6a5':'#16e6a2','#f2c879':'#f5ad42'};data.settings.accent=legacyThemes[data.settings.accent]||data.settings.accent;data.notes="
html = html.replace(old, new, 1)
theme_fn = "function applyTheme(accent){const themes={'#16e6a2':['#16e6a2','#00b889','#35e6ae'],'#a78bfa':['#a78bfa','#7c3aed','#c4b5fd'],'#22b8ff':['#22b8ff','#087fc4','#72d5ff'],'#f5ad42':['#f5ad42','#d97706','#ffd08a'],'#f472b6':['#f472b6','#db2777','#f9a8d4']};const t=themes[accent]||themes['#16e6a2'];document.documentElement.style.setProperty('--accent',t[0]);document.documentElement.style.setProperty('--accent2',t[1]);document.documentElement.style.setProperty('--green',t[2])}\n"
if "function applyTheme(accent)" not in html:
    html = html.replace("function renderAll(){", theme_fn + "function renderAll(){", 1)
html = html.replace("document.documentElement.style.setProperty('--accent',data.settings.accent||'#82aaff')", "applyTheme(data.settings.accent||'#16e6a2')")
html = html.replace("data.settings.accent=$('accentSelect').value;save();toast('Preferences saved')", "data.settings.accent=$('accentSelect').value;applyTheme(data.settings.accent);save();toast('Preferences saved')")
target.write_text(html, encoding="utf-8")
print(f"Applied NEXUS emerald theme to {target}")
