"""Render a draft into carousel images (1080x1350 PNG) using design/ templates.

build_slides()      pure: card -> list of slide HTML strings (tested)
build_page()        wraps slides into a full HTML page that loads design/bayesly.css/.js
render_record()     writes <base>.slides.html and screenshots each slide with a headless
                    browser (Playwright). Uses the installed Edge/Chrome when available,
                    so no browser download is needed on Windows.
"""

from __future__ import annotations

import json
import logging
import re
from html import escape, unescape
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from bayesly.cards import Card, build_card
from bayesly.config import ROOT
from bayesly.review import render_markdown

log = logging.getLogger(__name__)

DESIGN_DIR = ROOT / "design"
FONTS_URL = (
    "https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700;800;900"
    "&family=JetBrains+Mono:wght@500;700&family=Instrument+Serif:ital@0;1&display=swap"
)
PALETTES = {"lime", "blue"}
class RenderError(RuntimeError):
    pass


def e(text: Any) -> str:
    return escape(str(text), quote=True)


def source_label(record: dict[str, Any]) -> str:
    src = record["source"]
    if src["id"].startswith("arxiv"):
        return "preprint"
    return {"official_blog": "primary", "release_notes": "primary", "research": "research", "press": "press"}.get(
        src.get("kind", ""), "other"
    )


def domain(url: str) -> str:
    return urlsplit(url).netloc.removeprefix("www.") or url


def _headline_html(card: Card) -> str:
    """Headline with the highlight phrase coloured (no box): readable at feed size."""
    if not card.highlight:
        return e(card.headline)
    pre, _, post = card.headline.partition(card.highlight)
    return f'{e(pre)}<span class="key">{e(card.highlight)}</span>{e(post)}'


# ---------------------------------------------------------------------------------------------
# Simple design (docs/competitor-analysis.md). Owner update 2026-11-20: news + interesting facts
# only: no source line, no confidence chip, no "our take".
#   cover    source photo on top, big hook headline below   (photo-less fallback: text cover)
#   facts    "Key facts": 3-4 numbered facts (draft["facts"], else derived from the card)
#   ask      one question for the comments + follow
# ---------------------------------------------------------------------------------------------
DEFAULT_QUESTION = {
    "high": "Would you use this? Why or why not?",
    "medium": "Big deal or just hype? What do you think?",
    "low": "Real shift or noise? What would convince you?",
}


def _foot(left: str, right: str) -> str:
    return f'<div class="s-foot"><span>{e(left)}</span><span>{e(right)}</span></div>'


def _brand_row() -> str:
    # Logo only: the handle appears ONCE per image (in the footer, or the Follow pill on the last slide).
    return '<div class="s-brand"><div class="wordmark">bayesly<i></i></div></div>'


def slide_cover(card: Card, record: dict[str, Any], idx: int, total: int) -> str:
    src = record["source"]
    photo = record.get("cover_image")
    right = "Swipe →" if total > 1 else ""
    if photo:
        # The photo belongs to the source: a small credit stays (that is image licensing, not a source line).
        credit = f"Image: {domain(src['url'])}"     # the site the photo comes from (not the aggregator)
        return f"""
<article class="post s-cover" data-kind="cover" data-layout="photo">
  <img class="s-img" src="{e(photo)}" alt="">
  <div class="s-fade"></div>
  <div class="s-top"><div class="wordmark">bayesly<i></i></div><span class="pill">{e(card.category)}</span></div>
  <div class="s-credit">{e(credit)}</div>
  <h2 class="s-head" data-fit="420">{_headline_html(card)}</h2>
  {_foot("@bayesly.ai", right)}
</article>"""
    # No usable photo (text banners, papers, release notes): the headline is the picture.
    return f"""
<article class="post s-cover s-textcover" data-kind="cover" data-layout="text">
  <div class="s-mark" aria-hidden="true"></div>
  <div class="s-top"><div class="wordmark">bayesly<i></i></div><span class="pill">{e(card.category)}</span></div>
  <h2 class="s-head" data-fit="760">{_headline_html(card)}</h2>
  {_foot("@bayesly.ai", right)}
</article>"""


def key_facts(card: Card, record: dict[str, Any] | None = None) -> list[str]:
    """The model's "facts" (3-4 punchy lines). Older drafts: derive them from the card."""
    raw = ((record or {}).get("draft") or {}).get("facts") or []
    facts = [" ".join(str(f).split())[:110] for f in raw if str(f).strip()][:4]
    if facts:
        return facts
    rows = [card.now]
    if card.number:
        rows.append(f"{card.number.value} — {card.number.caption}")
    rows += [card.before and f"Before: {card.before}"] + list(card.evidence_for[:1])
    return [r for r in rows if r][:4]


def slide_facts(card: Card, record: dict[str, Any], idx: int, total: int) -> str:
    items = "".join(
        f'<li><span class="n">{i}</span><div><p class="v">{e(f)}</p></div></li>'
        for i, f in enumerate(key_facts(card, record), start=1)
    )
    return f"""
<article class="post s-text" data-kind="facts">
  {_brand_row()}
  <h3 class="s-h3">Key facts</h3>
  <ol class="s-list" data-fit="900">{items}</ol>
  {_foot("@bayesly.ai", f"{idx} / {total}")}
</article>"""


def question_for(card: Card, record: dict[str, Any]) -> str:
    q = ((record.get("draft") or {}).get("question") or "").strip()
    return q or DEFAULT_QUESTION.get(card.confidence, DEFAULT_QUESTION["medium"])


def slide_ask(card: Card, record: dict[str, Any], idx: int, total: int) -> str:
    return f"""
<article class="post s-take" data-kind="ask">
  {_brand_row()}
  <p class="s-kicker">Your call</p>
  <p class="s-question" data-fit="700">{e(question_for(card, record))}</p>
  <div class="s-ask"><p class="cta">Tell us in the comments ↓</p><span class="pill fill">Follow @bayesly.ai</span></div>
  {_foot("", f"{idx} / {total}")}
</article>"""


def story_slides(record: dict[str, Any]) -> list[dict[str, str]]:
    """The draft's 3-5 story beats (title + 1-2 sentences). Older drafts: their facts become beats."""
    d = record.get("draft") or {}
    beats = [{"title": str(b.get("title") or "").strip()[:60], "text": str(b.get("text") or "").strip()[:220]}
             for b in (d.get("slides") or []) if isinstance(b, dict) and (b.get("title") or b.get("text"))]
    if not beats:
        beats = [{"title": "", "text": str(f)} for f in (d.get("facts") or [])[:4]]
    return beats[:5]


def slide_story(beat: dict[str, str], media, idx: int, total: int, *, hole: bool = False) -> str:
    """One story beat: short title, 1-2 sentences, and a big media box (video, photo or page crop).
    hole=True leaves the box see-through: the video slide is composited under it by ffmpeg."""
    if media is None:
        box = ""
    elif hole:
        box = f'<div class="st-media hole"><div class="credit">{e(media.credit)}</div></div>'
    elif media.kind == "shot":
        offset = 18 + 22 * (idx % 3)                          # each slide shows another part of the page
        box = (f'<div class="st-media"><img src="{Path(media.src).as_uri()}" alt="" '
               f'style="object-position: 50% {offset}%"></div>')
    else:
        credit = f'<div class="credit">{e(media.credit or ("Image: " + domain(media.src)))}</div>' if media.kind == "image" else ""
        src = media.src if media.kind == "image" else Path(media.src).as_uri()
        box = (f'<div class="st-media"><img src="{e(src)}" alt="" '
               f'onerror="this.parentNode.classList.add(&quot;none&quot;)">{credit}</div>')
    title = f'<h3 class="st-title">{e(beat["title"])}</h3>' if beat.get("title") else ""
    cls = "post st" + (" st-hole" if hole else "") + ("" if media else " st-textonly")
    return f"""
<article class="{cls}" data-kind="story">
  {_brand_row()}<span class="st-count">{idx}/{total}</span>
  <div class="st-head" data-fit="{'330' if media else '900'}">{title}<p class="st-text">{e(beat["text"])}</p></div>
  {box}
</article>"""


def plan_slides(card: Card, record: dict[str, Any] | None = None) -> list[str]:
    kinds = ["cover"] + ["story"] * len(story_slides(record or {}))
    kinds.append("ask")
    return kinds


def build_slides(card: Card, record: dict[str, Any], media_plan=None, hole_at: int | None = None) -> list[str]:
    """All slides as HTML. media_plan: one SlideMedia (or None) per story beat. hole_at: render only
    story slide #hole_at (1-based within the post) with a see-through media box, for its video."""
    beats = story_slides(record)
    media_plan = media_plan or [None] * len(beats)
    total = 2 + len(beats)
    out = [slide_cover(card, record, 1, total)]
    for i, beat in enumerate(beats):
        out.append(slide_story(beat, media_plan[i], i + 2, total, hole=(hole_at == i + 2)))
    out.append(slide_ask(card, record, total, total))
    if hole_at:
        return [out[hole_at - 1]]
    return out


# ---- cover photo: the source's own og:image ------------------------------------------------
_OG_RE = [
    re.compile(r'<meta[^>]+property=["\']og:image(?::url)?["\'][^>]+content=["\']([^"\']+)', re.IGNORECASE),
    re.compile(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image(?::url)?["\']', re.IGNORECASE),
    re.compile(r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)', re.IGNORECASE),
]


def find_cover_image(url: str, *, timeout: float = 15, session: Any = None) -> str | None:
    """og:image of the source page, or None. Network errors mean "no photo", never a failure."""
    from bayesly import net

    if not url:
        return None
    try:
        html = net.request("GET", url, timeout=timeout, max_retries=1, session=session).text[:300_000]
    except Exception:  # noqa: BLE001 - a missing photo falls back to the text cover
        return None
    for rx in _OG_RE:
        m = rx.search(html)
        if m and m.group(1).startswith("https://"):
            return unescape(m.group(1))
    return None


def photo_allowed(source_id: str) -> bool:
    """Per-source switch in config/sources.yaml (cover_image: false for text-banner og:images)."""
    try:
        from bayesly.config import load_settings, load_sources
        for s in load_sources(load_settings().sources_path):
            if s.id == source_id:
                return s.cover_image
    except Exception:  # noqa: BLE001
        pass
    return not source_id.startswith(("arxiv", "gh-"))


def build_page(slides: list[str], palette: str = "lime") -> str:
    if palette not in PALETTES:
        raise RenderError(f"unknown palette {palette!r}; use one of {sorted(PALETTES)}")
    css = (DESIGN_DIR / "bayesly.css").as_uri()
    js = (DESIGN_DIR / "bayesly.js").as_uri()
    logo_js = (DESIGN_DIR / "logo.js").as_uri()
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Bayesly slides</title>
<link rel="stylesheet" href="{FONTS_URL}"><link rel="stylesheet" href="{css}">
<style>body{{background:transparent;margin:0}} .post{{margin:0}}</style></head>
<body data-palette="{palette}">
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<pattern id="dots-ink" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r="2.6" fill="#0d0d0e"/></pattern>
</defs></svg>
{"".join(slides)}
<script src="{logo_js}"></script>
<script src="{js}"></script>
</body></html>"""


def _launch(playwright):
    errors = []
    for channel in ("msedge", "chrome", None):
        try:
            return playwright.chromium.launch(channel=channel) if channel else playwright.chromium.launch()
        except Exception as exc:  # noqa: BLE001 - try the next browser
            errors.append(f"{channel or 'bundled chromium'}: {str(exc).splitlines()[0]}")
    raise RenderError("no browser for rendering. Install Edge/Chrome or run `playwright install chromium`.\n"
                      + "\n".join(errors))


def screenshot(page_path: Path, out_base: Path, timeout_ms: int = 30000) -> tuple[list[Path], list[str], list[Path]]:
    """Returns (png paths, warnings, jpeg paths). JPEGs are for Instagram (JPEG only) and X."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise RenderError('Playwright is not installed. Run: pip install -e ".[render]"') from exc

    paths: list[Path] = []
    jpegs: list[Path] = []
    warnings: list[str] = []
    with sync_playwright() as p:
        browser = _launch(p)
        try:
            page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
            page.goto(page_path.as_uri(), timeout=timeout_ms)
            page.wait_for_selector('body[data-ready="1"]', timeout=timeout_ms)
            if not page.evaluate("document.fonts.check('900 40px \"Inter Tight\"')"):
                warnings.append("Brand fonts did not load (offline?). Images use fallback fonts.")
            if page.locator("[data-overflow]").count():
                warnings.append("Some text was too long to fit a slide even after shrinking. Shorten it.")
            for i, post in enumerate(page.locator(".post").all(), start=1):
                path = out_base.with_name(f"{out_base.name}-{i:02d}.png")
                # Scroll first and let the compositor paint: capturing an off-screen slide right
                # away can return unpainted (white) tiles on pages with several big slides.
                post.scroll_into_view_if_needed(timeout=timeout_ms)
                page.wait_for_timeout(150)
                post.screenshot(path=str(path), timeout=timeout_ms)
                paths.append(path)
                jpg = path.with_suffix(".jpg")
                post.screenshot(path=str(jpg), type="jpeg", quality=92, timeout=timeout_ms)
                jpegs.append(jpg)
        finally:
            browser.close()
    return paths, warnings, jpegs


# ---- story slide media -------------------------------------------------------------------------
ST_BOX = (60, 500, 960, 720)        # x, y, w, h of the media box on a 1080x1350 story slide (see .st-media)


def media_for_slides(json_path: Path, record: dict[str, Any]):
    """Clips (story footage), article pictures and the page screenshot, one per story beat."""
    from bayesly.slide_media import SlideMedia, article_images, plan_media, usable_images
    clips, credit = [], ""
    try:
        from bayesly.config import load_settings
        from bayesly.footage import gather_footage
        found = gather_footage(json_path, record, load_settings())
        if found:
            clips, credit = [c.path for c in found.clips], found.credit
    except Exception as exc:  # noqa: BLE001 - footage is a bonus; pictures still work
        log.info("slide footage skipped", extra={"error": str(exc)[:160]})
    images = record.get("article_images")
    if images is None:
        from bayesly.source_video import _page
        url = record["source"]["url"]
        images = usable_images(article_images(_page(url), url)) if url else []
        record["article_images"] = images
    if len(clips) + len([i for i in images if i != record.get("cover_image")]) < len(story_slides(record))             and not (record.get("page_shot") and Path(record["page_shot"]).exists()):
        from bayesly.video import capture_article
        shot_path = json_path.with_suffix(".page.jpg")
        got = capture_article(record["source"]["url"], shot_path)
        record["page_shot"] = str(got) if got else None
    shot = record.get("page_shot") if record.get("page_shot") and Path(record["page_shot"]).exists() else None
    plan = plan_media(len(story_slides(record)), clips, images, shot, record.get("cover_image"), credit)
    record["slide_media"] = [m.__dict__ if m else None for m in plan]
    return plan


def video_slide(card: Card, record: dict[str, Any], plan, idx: int, clip: Path, base: Path, palette: str) -> Path:
    """Story slide #idx as an MP4: the clip plays inside the media box, the slide is drawn on top."""
    import subprocess
    from bayesly.video import _ffmpeg, _run_ffmpeg, black_bars
    page = base.with_name(f"{base.name}.slide{idx}.html")
    page.write_text(build_page(build_slides(card, record, plan, hole_at=idx), palette).replace(
        "<body ", '<body class="transparent" '), encoding="utf-8")
    overlay = base.with_name(f"{base.name}.slide{idx}.png")
    _screenshot_transparent(page, overlay)
    x, y, w, h = ST_BOX
    out = base.with_name(f"{base.name}-{idx:02d}.mp4")
    bars = black_bars(clip)
    secs = 8.0
    cmd = [_ffmpeg(), "-nostdin", "-y", "-loglevel", "error",
           "-f", "lavfi", "-i", "color=c=0x0d0d0e:s=1080x1350:r=30",
           "-stream_loop", "-1", "-i", str(clip), "-i", str(overlay),
           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
           "-filter_complex",
           f"[1:v]{bars}scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,fps=30[c];"
           f"[0:v][c]overlay={x}:{y}[b];[b][2:v]overlay=0:0[v]",
           "-map", "[v]", "-map", "3:a", "-t", f"{secs:.1f}", "-c:v", "libx264", "-pix_fmt", "yuv420p",
           "-preset", "veryfast", "-crf", "21", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(out)]
    done = _run_ffmpeg(cmd, timeout=180)
    if done.returncode != 0 or not out.exists():
        raise RenderError(f"ffmpeg (video slide) failed: {done.stderr.strip()[:200]}")
    return out


def _screenshot_transparent(page_path: Path, out: Path, timeout_ms: int = 30000) -> None:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = _launch(p)
        try:
            page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
            page.goto(page_path.as_uri(), timeout=timeout_ms)
            page.wait_for_selector('body[data-ready="1"]', timeout=timeout_ms)
            page.locator(".post").first.screenshot(path=str(out), omit_background=True, timeout=timeout_ms)
        finally:
            browser.close()


def render_record(json_path: Path, palette: str = "lime", force: bool = False) -> list[Path]:
    """Render one draft JSON into PNGs next to it. Updates the JSON and .md review files."""
    record = json.loads(json_path.read_text(encoding="utf-8"))
    if not record.get("draft"):
        raise RenderError(f"{json_path.name}: no parsed draft to render (was it --skip-llm?)")
    have = record.get("images") and record.get("images_jpg")
    if have and not force and all(Path(p).exists() for p in record["images"] + record["images_jpg"]):
        log.info("render skipped (images exist)", extra={"path": str(json_path)})
        return [Path(p) for p in record["images"]]

    card = build_card(record)
    if "cover_image" not in record:          # looked up once, then kept in the record
        src = record["source"]
        record["cover_image"] = find_cover_image(src["url"]) if photo_allowed(src.get("id", "")) else None
    plan = media_for_slides(json_path, record)
    base = json_path.with_suffix("")
    page_path = base.with_name(base.name + ".slides.html")
    page_path.write_text(build_page(build_slides(card, record, plan), palette), encoding="utf-8")
    images, warnings, jpegs = screenshot(page_path, base)
    record["slide_videos"] = {}
    for i, m in enumerate(plan):
        if m is not None and m.kind == "video":
            idx = i + 2                                       # slide number within the post
            try:
                record["slide_videos"][str(idx)] = str(video_slide(card, record, plan, idx, Path(m.src), base, palette))
            except RenderError as exc:                       # the still image of this slide stays
                warnings.append(f"video slide {idx}: {str(exc)[:120]}")

    record["images"] = [str(p) for p in images]
    record["images_jpg"] = [str(p) for p in jpegs]
    record["image_warnings"] = card.warnings + warnings
    record["palette"] = palette
    record["layout"] = "photo" if record.get("cover_image") else "text"
    json_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    json_path.with_suffix(".md").write_text(render_markdown(record), encoding="utf-8")
    log.info("rendered", extra={"path": str(json_path), "images": len(images), "warnings": len(record["image_warnings"])})
    return images
