#!/usr/bin/env python3
"""Render the Mold Race v2 Three.js scene frame-by-frame (Playwright) and encode to MP4 (ffmpeg).

Usage:
  render.py                     full 300-frame render -> /private/tmp/mold_race_v2.mp4
  render.py --stills 0.5,3,5.5  render only those times -> /private/tmp/mold_race_v2_stills/
  render.py --determinism       render t=5.0 twice and compare bytes
Requires: playwright (+ chromium), ffmpeg (system or imageio-ffmpeg). Three.js loads from unpkg.
"""
import functools, hashlib, http.server, pathlib, shutil, subprocess, sys, threading
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
FRAMES = pathlib.Path("/private/tmp/mold_race_v2_frames")
STILLS = pathlib.Path("/private/tmp/mold_race_v2_stills")
OUT = pathlib.Path("/private/tmp/mold_race_v2.mp4")
FPS, SECS = 30, 10
N = FPS * SECS
GL_ARGS = ["--use-angle=metal", "--enable-gpu-rasterization", "--ignore-gpu-blocklist"]


def ffmpeg_exe():
    p = shutil.which("ffmpeg")
    if p:
        return p
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def serve():
    # ES modules cannot load over file://, so serve the scene dir on an ephemeral port
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(HERE))
    handler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def open_page(p, url):
    b = p.chromium.launch(args=GL_ARGS)
    pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    pg.on("console", lambda m: m.type in ("error", "warning") and print("console:", m.text, file=sys.stderr))
    pg.on("pageerror", lambda e: print("pageerror:", e, file=sys.stderr))
    pg.goto(url, wait_until="networkidle")
    pg.evaluate("window.__ready")
    print("gl:", pg.evaluate("""() => { const g = document.querySelector('canvas').getContext('webgl2');
        const e = g.getExtension('WEBGL_debug_renderer_info'); return e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : '?'; }"""))
    return b, pg


def shot(pg, t, path):
    pg.evaluate("t => window.setTime(t)", t)
    pg.screenshot(path=str(path), type="png")


def main():
    srv = serve()
    url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"
    with sync_playwright() as p:
        b, pg = open_page(p, url)
        if "--stills" in sys.argv:
            times = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
            STILLS.mkdir(parents=True, exist_ok=True)
            for t in times:
                shot(pg, t, STILLS / f"t{t:05.2f}.png")
            print("stills ->", STILLS)
        elif "--determinism" in sys.argv:
            hs = []
            for t in (5.0, 2.0, 5.0):
                f = STILLS / "_det.png"; STILLS.mkdir(parents=True, exist_ok=True)
                shot(pg, t, f); hs.append(hashlib.sha256(f.read_bytes()).hexdigest()[:16])
            print("hashes t=5,2,5:", hs, "IDENTICAL" if hs[0] == hs[2] else "DIFFER")
        else:
            if FRAMES.exists():
                shutil.rmtree(FRAMES)
            FRAMES.mkdir(parents=True)
            for i in range(N):
                shot(pg, i / FPS, FRAMES / f"frame_{i + 1:04d}.png")
        b.close()
    srv.shutdown()
    if "--stills" in sys.argv or "--determinism" in sys.argv:
        return
    subprocess.run([ffmpeg_exe(), "-y", "-hide_banner", "-loglevel", "error", "-framerate", str(FPS),
                    "-i", str(FRAMES / "frame_%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-movflags", "+faststart", str(OUT)], check=True)
    print(f"frames={len(list(FRAMES.glob('frame_*.png')))} mp4={OUT} bytes={OUT.stat().st_size}")


if __name__ == "__main__":
    main()
