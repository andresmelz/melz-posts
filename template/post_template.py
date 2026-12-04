import sys
from playwright.sync_api import sync_playwright
BG="#121212";INK="#E6E7E9";SIL="#B9BEC5";WINE="#7A1F2E"
H="font-family:'Bodoni Moda';font-weight:600"
B="font-family:Inter;font-weight:800;text-transform:uppercase"
def wm(s): return f'<div style="display:flex;flex-direction:column;align-items:center;gap:{int(s*.12)}px"><div style="{H};font-size:{s}px;letter-spacing:{int(s*.06)}px;color:{INK};line-height:1">MELZ</div><div style="width:{int(s*.9)}px;height:{max(2,int(s*.03))}px;background:{WINE}"></div><div style="font-family:Inter;font-weight:500;font-size:{int(s*.16)}px;letter-spacing:{int(s*.07)}px;color:{SIL}">FAMILY RECORDS</div></div>'
LOGO='''<svg width="96" height="96" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#141414" stroke="#B9BEC5" stroke-width="1.5"/><circle cx="50" cy="50" r="38" fill="none" stroke="#333"/><circle cx="50" cy="50" r="30" fill="none" stroke="#333"/><circle cx="50" cy="50" r="19" fill="#7A1F2E"/><text x="50" y="57" text-anchor="middle" font-family="Bodoni Moda" font-weight="600" font-size="21" fill="#E6E7E9">M</text></svg>'''
def html(img,song,performed,lines,tag=""):
    tg=f'<div style="font-family:Inter;font-weight:700;font-size:24px;letter-spacing:8px;color:{INK};border:2px solid {WINE};background:rgba(122,31,46,.55);padding:10px 26px;border-radius:999px">{tag}</div>' if tag else ''
    ls="".join(f'<div style="{B};font-size:{sz}px;letter-spacing:1px;color:{c}">{t}</div>' for t,sz,c in lines)
    return f'''<html><head><style>@font-face{{font-family:'Bodoni Moda';src:url(file:///root/.fonts/BodoniModa-SemiBold.ttf);font-weight:600}}body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:{BG}">
<img src="file://{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.18);transform-origin:50% 0">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.12) 0%,rgba(0,0,0,.32) 40%,rgba(0,0,0,.38) 65%,rgba(0,0,0,.88) 90%)"></div>
<div style="position:absolute;left:70px;right:70px;top:300px;bottom:330px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:36px;text-align:center;color:{INK};text-shadow:0 2px 18px rgba(0,0,0,.85)">
{tg}<div style="display:flex;flex-direction:column;gap:10px"><div style="{H};font-size:78px;line-height:1.05">&#8216;{song}&#8217;</div><div style="{B};font-size:38px;line-height:1.2;letter-spacing:1px">PERFORMED BY<br>{performed}</div></div>
<div style="width:120px;height:3px;background:{WINE}"></div>
<div style="display:flex;flex-direction:column;gap:10px">{ls}</div></div>
<div style="position:absolute;left:0;right:0;bottom:60px;display:flex;flex-direction:column;align-items:center;gap:22px">{LOGO}{wm(44)}</div></div></body></html>'''
if __name__=="__main__":
    h=html("/home/claude/work/posts/cover_dqvd.png","DE QUÉ VALE DISCUTIR?","ANDRES MELZ, TANY &amp; WHITE WOLF",
      [("PRODUCED BY ANDRES MELZ &amp; JOSUE RIVERA",34,INK),("BASS &amp; GUITARS BY JOSUE RIVERA",28,SIL)])
    open("dqvd.html","w").write(h)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=b.new_page(viewport={"width":1080,"height":1350});pg.goto("file:///home/claude/work/posts/dqvd.html");pg.wait_for_timeout(800)
        pg.screenshot(path="/mnt/user-data/outputs/MFR_release_DeQueValeDiscutir_final.png");b.close()
