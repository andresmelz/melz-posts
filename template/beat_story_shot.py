import sys,urllib.parse
from playwright.sync_api import sync_playwright
out,title,genre,meta=sys.argv[1:5]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file:///home/claude/beatstory/story.html?"+urllib.parse.urlencode({"title":title,"genre":genre,"meta":meta}));pg.wait_for_timeout(800)
    pg.screenshot(path=out);b.close()
