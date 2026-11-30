"""Media for story slides: every slide shows something real, like competitors' carousels (owner, 2026-11-30).

Order per slide: a video clip of the story (embedded in the article, from the company's own pages, or
found by the home phone) -> a picture from the article -> a crop of the article page screenshot.
Clips become VIDEO items in the Instagram/Threads carousel; images stay images.
"""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass
from urllib.parse import urljoin, urlsplit

log = logging.getLogger(__name__)

_IMG = re.compile(r"<img\b[^>]*>", re.I)
_ATTR = re.compile(r'(\w[\w-]*)\s*=\s*["\']([^"\']*)["\']')
_SKIP = re.compile(r"(logo|avatar|icon|sprite|badge|pixel|placeholder|spacer|emoji|author|profile|ads?[_/.-]|"
                   r"banner|newsletter|subscribe|gravatar|\.svg|\.gif|data:image)", re.I)


@dataclass
class SlideMedia:
    kind: str          # "video" | "image" | "shot"
    src: str           # local path (video/shot) or image URL
    credit: str = ""


def article_images(html: str, page_url: str, limit: int = 6) -> list[str]:
    """Big pictures inside the article (not logos, avatars or ads), in page order."""
    out: list[str] = []
    for tag in _IMG.findall(html or ""):
        attrs = {k.lower(): v for k, v in _ATTR.findall(tag)}
        src = attrs.get("src") or attrs.get("data-src") or ""
        srcset = attrs.get("srcset") or attrs.get("data-srcset") or ""
        if srcset:                                      # take the widest candidate
            cands = [c.strip().split() for c in srcset.split(",") if c.strip()]
            best = max(cands, key=lambda c: int(re.sub(r"\D", "", c[1]) or 0) if len(c) > 1 else 0, default=None)
            if best:
                src = best[0]
        if not src or _SKIP.search(src) or _SKIP.search(attrs.get("class", "") + attrs.get("alt", "")):
            continue
        w = int(re.sub(r"\D", "", attrs.get("width", "0")) or 0)
        if w and w < 500:
            continue
        url = urljoin(page_url, src)
        if urlsplit(url).scheme in {"http", "https"} and url not in out:
            out.append(url)
        if len(out) >= limit:
            break
    return out


def usable_images(urls: list[str], *, session=None, min_bytes: int = 25_000, limit: int = 5) -> list[str]:
    """Keep pictures that really load: an image content type and not tiny (hotlink blocks, 1x1 trackers
    and placeholders left an empty grey box on a slide, 2026-11-30)."""
    from bayesly import net
    ok = []
    for u in urls:
        try:
            r = net.request("GET", u, timeout=15, max_retries=0, session=session, stream=True)
            ctype = r.headers.get("Content-Type", "")
            size = int(r.headers.get("Content-Length") or 0) or len(r.content)
        except Exception:  # noqa: BLE001
            continue
        if ctype.startswith("image/") and size >= min_bytes and "svg" not in ctype:
            ok.append(u)
        if len(ok) >= limit:
            break
    return ok


def plan_media(n_slides: int, clips: list, images: list[str], shot: str | None, cover_image: str | None,
               credit: str = "") -> list[SlideMedia | None]:
    """One medium per story slide. Clips first (they are the most watchable), then article pictures
    not used on the cover, then the page screenshot (each slide shows a different part of it)."""
    pics = [i for i in images if i != cover_image]
    plan: list[SlideMedia | None] = []
    for i in range(n_slides):
        if i < len(clips):
            plan.append(SlideMedia("video", str(clips[i]), credit))
        elif pics:
            plan.append(SlideMedia("image", pics.pop(0)))
        elif shot:
            plan.append(SlideMedia("shot", shot))
        elif cover_image:
            plan.append(SlideMedia("image", cover_image))
        else:
            plan.append(None)
    return plan
