#!/usr/bin/env python3
"""Render mold-race-film-render.html frame-by-frame (Playwright) and encode to MP4 (ffmpeg).

Usage: mold_race_film_render.py [--frames-only] [--keep]
Requires: playwright (+ chromium), ffmpeg (system or imageio-ffmpeg).
"""
import os, shutil, subprocess, sys, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE / "mold-race-film-render.html"
FRAMES = pathlib.Path("/private/tmp/mold_race_frames")
OUT = pathlib.Path("/private/tmp/mold_race.mp4")
FPS, SECS = 30, 10
N = FPS * SECS

def ffmpeg_exe():
    p = shutil.which("ffmpeg")
    if p:
        return p
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def main():
    if FRAMES.exists():
        shutil.rmtree(FRAMES)
    FRAMES.mkdir(parents=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        pg.goto(HTML.as_uri(), wait_until="networkidle")
        pg.evaluate("window.__ready")
        for i in range(N):
            pg.evaluate("t => window.setTime(t)", i / FPS)
            pg.screenshot(path=str(FRAMES / f"frame_{i+1:04d}.png"), type="png")
        b.close()
    if "--frames-only" in sys.argv:
        return
    subprocess.run([ffmpeg_exe(), "-y", "-hide_banner", "-loglevel", "error", "-framerate", str(FPS),
                    "-i", str(FRAMES / "frame_%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-movflags", "+faststart", str(OUT)], check=True)
    print(f"frames={len(list(FRAMES.glob('frame_*.png')))} mp4={OUT} bytes={OUT.stat().st_size}")

if __name__ == "__main__":
    main()
