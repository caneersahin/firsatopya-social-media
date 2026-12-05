#!/usr/bin/env python3
"""İçerik üretici.

  python3 tools/render.py carousel content/2026-12-01-bitenler.json   -> out/<slug>-1.jpg ...
  python3 tools/render.py reel     content/2026-12-03-kategori.json   -> out/<slug>.mp4 (müzikli) + out/<slug>-cover.jpg
  python3 tools/render.py cover    content/2026-12-03-kategori.json   -> out/<slug>-cover.jpg (sadece kapak)

Reels kapağı (templates/cover.html): profil ızgarasında görünen resim. Videonun ilk COVER_SECONDS saniyesi de bu kapaktır;
Instagram ayrı kapak verilmezse ilk kareyi kullanır (eskiden ilk kare boş mavi arka plandı).

JSON alanları için README.md'ye bakın. Gereken: google-chrome, ffmpeg, pip: playwright numpy scipy soundfile
"""
import asyncio, json, os, subprocess, sys, tempfile
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out"
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
COVER_SECONDS = 0.5


async def page_for(p, template, data, w, h):
    b = await p.chromium.launch(executable_path=CHROME) if Path(CHROME).exists() else await p.chromium.launch()
    pg = await b.new_page(viewport={"width": w, "height": h})
    await pg.add_init_script("window.DATA = " + json.dumps(data, ensure_ascii=False) + ";")
    await pg.goto((ROOT / "templates" / template).as_uri())
    await pg.evaluate("document.fonts.ready")
    await pg.wait_for_timeout(300)
    return b, pg


async def carousel(data):
    OUT.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b, pg = await page_for(p, "carousel.html", data, 1080, 1350)
        slides = await pg.query_selector_all(".slide")
        files = []
        for i, s in enumerate(slides, 1):
            f = OUT / f"{data['slug']}-{i}.jpg"
            await s.screenshot(path=str(f), type="jpeg", quality=92)
            files.append(f)
        await b.close()
    print("\n".join(str(f) for f in files))


async def cover(data):
    OUT.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b, pg = await page_for(p, "cover.html", data, 1080, 1920)
        f = OUT / f"{data['slug']}-cover.jpg"
        await pg.screenshot(path=str(f), type="jpeg", quality=92)
        await b.close()
    print(f)
    return f


def run(*a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


async def reel(data):
    OUT.mkdir(exist_ok=True)
    fps = 30
    tmp = Path(tempfile.mkdtemp())
    cover_jpg = (await cover(data)).read_bytes()
    lead = int(round(COVER_SECONDS * fps))
    async with async_playwright() as p:
        b, pg = await page_for(p, "reel.html", data, 1080, 1920)
        dur = await pg.evaluate("window.DURATION")
        n = int(round(dur * fps))
        parts = []
        for si, (a, z) in enumerate([(0, n // 3), (n // 3, 2 * n // 3), (2 * n // 3, n)]):
            part = tmp / f"p{si}.mp4"; tmpf = tmp / f"p{si}.tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps),
                                   "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                                   "-pix_fmt", "yuv420p", "-r", str(fps), str(tmpf)], stdin=subprocess.PIPE)
            if si == 0:
                for _ in range(lead):  # ilk kareler kapak: Instagram ızgarada bunu gösterir
                    ff.stdin.write(cover_jpg)
            for i in range(a, z):
                await pg.evaluate(f"render({i / fps})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() != 0:
                sys.exit("ffmpeg hata")
            tmpf.rename(part); parts.append(part)
        await b.close()
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{x}'\n" for x in parts))
    run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(tmp / "v.mp4"))
    seed = int(data.get("music_seed", abs(hash(data["slug"])) % 10000))
    run(sys.executable, str(ROOT / "tools" / "music.py"), str(dur + lead / fps), str(seed), str(tmp / "m.wav"))
    run("ffmpeg", "-y", "-i", str(tmp / "m.wav"), "-af",
        "acompressor=threshold=-18dB:ratio=3:attack=10:release=150,loudnorm=I=-15:TP=-1.5", "-ar", "44100", str(tmp / "mn.wav"))
    out = OUT / f"{data['slug']}.mp4"
    run("ffmpeg", "-y", "-i", str(tmp / "v.mp4"), "-i", str(tmp / "mn.wav"), "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out))
    print(out)


if __name__ == "__main__":
    kind, path = sys.argv[1], sys.argv[2]
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    asyncio.run({"carousel": carousel, "reel": reel, "cover": cover}[kind](data))
