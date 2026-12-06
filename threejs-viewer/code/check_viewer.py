#!/usr/bin/env python3
"""Serve viewer.html + a fixture GLB, load it headless at 1440px and 390px; fail on console errors,
missing model or horizontal scroll. Screenshots go to out/. usage: check_viewer.py [model.glb]"""
import functools, http.server, os, shutil, subprocess, sys, tempfile, threading
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp()
shutil.copy(os.path.join(HERE, "viewer.html"), tmp)
model = sys.argv[1] if len(sys.argv) > 1 else None
if model:
    shutil.copy(model, os.path.join(tmp, "model.glb"))
else:
    subprocess.check_call([sys.executable, os.path.join(HERE, "make_fixture_glb.py"), os.path.join(tmp, "model.glb")])
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=tmp)
H.log_message = lambda *a, **k: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = "http://127.0.0.1:%d/viewer.html?src=model.glb" % srv.server_port
os.makedirs("out", exist_ok=True)
errors = []
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for w, h in ((1440, 900), (390, 844)):
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(url)
        pg.wait_for_function("window.__viewerReady !== undefined", timeout=30000)
        ok = pg.evaluate("window.__viewerReady === true && window.__meshCount > 0")
        scroll = pg.evaluate("document.documentElement.scrollWidth > window.innerWidth")
        pg.screenshot(path="out/viewer-%d.png" % w)
        if not ok:
            errors.append("model not loaded at %dpx" % w)
        if scroll:
            errors.append("horizontal scroll at %dpx" % w)
    b.close()
srv.shutdown()
if errors:
    print("FAIL:", errors[:5]); sys.exit(1)
print("viewer ok")
