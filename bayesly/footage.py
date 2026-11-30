"""One place that finds the story's real footage, shared by Reels and carousel video slides.

Order: clips embedded in the article / on the company's own pages -> clips from the home phone
(footage_handoff) -> a local YouTube search (only off CI: YouTube refuses GitHub's servers).
The result is cached in the record (record["clips"]) for the rest of the run.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from bayesly.source_video import Clip, SourceVideo


def gather_footage(json_path: Path, record: dict, settings) -> SourceVideo | None:
    cached = record.get("clips") or []
    if cached and all(Path(c["path"]).exists() for c in cached):
        return SourceVideo([Clip(Path(c["path"]), c.get("credit", ""), float(c.get("duration") or 0), float(c.get("start") or 0))
                            for c in cached])
    from bayesly.engage import company_of
    from bayesly.source_video import find_footage, find_source_video, footage_terms, story_terms
    d = record.get("draft") or {}
    head = d.get("headline") or record["source"].get("title", "")
    company = company_of(f"{head} {d.get('topic_tag', '')}")
    real = find_source_video(record["source"]["url"], json_path.with_suffix(".src.mp4"),
                             company=company, terms=story_terms(head, company))
    if not real:
        from bayesly.footage_handoff import MediaRepo, fetch_clips
        repo = os.getenv("MEDIA_GITHUB_REPO", "").strip()
        if repo:
            real = fetch_clips(MediaRepo(repo, os.getenv("MEDIA_GITHUB_TOKEN", "")), record["id"], json_path.parent)
    in_ci = os.getenv("GITHUB_ACTIONS") == "true"
    if not real and not in_ci and (d.get("footage_query") or "").strip():
        fq = d["footage_query"].strip()
        judge = None
        if settings.gemini_api_key:
            from bayesly.cli import make_generator
            judge = make_generator(settings).utility().generate
        real = find_footage(fq, footage_terms(fq), json_path.with_suffix(".src.mp4"), judge=judge, headline=head)
    record["clips"] = [{"path": str(c.path), "credit": c.credit, "duration": c.duration, "start": c.start}
                       for c in (real.clips if real else [])]
    record["clips_credit"] = real.credit if real else ""
    json_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    return real
