# grokthumb-wp-post — daily blog writer for grokthumbnails.com/blog

Pushing a new file to `posts/` on `main` makes GitHub Actions **publish it live** on
WordPress (`scripts/publish.py`, default; set repo variable `WP_STATUS=draft` to switch back). There is no human
review step, so every fact must be verified before pushing.

## Daily routine
1. Take the first unchecked topic in `topics.md`.
2. Research it on the web **before writing**. Prefer YouTube Help / YouTube Creators /
   Google official pages. YouTube specs change (e.g. 2026 thumbnail limits are 50 MB on
   desktop, 3840×2160 recommended, Shorts 9:16) — never state a number from memory.
3. Write `posts/YYYY-MM-DD-<slug>.md` with the front matter below.
4. Tick the topic in `topics.md`: `- [x] Title — YYYY-MM-DD`.
5. Commit both files and push to `main`. One post per day; never touch older posts unless asked.

## Front matter
```yaml
---
title: "Clear, specific title (50–65 chars)"
slug: short-keyword-slug
excerpt: "Meta description, 140–160 chars, says what the reader gets."
categories: [YouTube Thumbnails]   # or: YouTube Growth, Creator Tools
tags: [3-6 lowercase tags]
---
```

## Quality bar (AdSense "low-value content" is why this repo exists)
- 1,000–1,600 words of genuinely useful, original help. Answer the question in the first
  two paragraphs; no filler intros ("In today's digital world…").
- Concrete steps, real numbers (sourced), examples, a short FAQ (3–4 questions) at the end.
- First-hand angle: explain *why*, common mistakes, what to do when it doesn't work.
- No copied text from other sites; paraphrase and link to the official source.
- No made-up statistics, studies, quotes or personal anecdotes.
- No keyword stuffing; use the main phrase naturally in title, first paragraph, one H2.
- Markdown only: `##`/`###` headings (no `#` H1 — WordPress adds the title), lists, tables ok.
- Link 2–3 relevant GrokThumbnails tools/guides naturally (not as an ad block):
  - Downloader: https://grokthumbnails.com/
  - Preview Tester: https://grokthumbnails.com/youtube-thumbnail-preview/
  - Resizer & Compressor: https://grokthumbnails.com/youtube-thumbnail-resizer/
  - Safe Zone Checker: https://grokthumbnails.com/youtube-thumbnail-safe-zone-checker/
  - Color Palette & Contrast: https://grokthumbnails.com/thumbnail-color-palette-extractor/
  - A/B Compare: https://grokthumbnails.com/youtube-thumbnail-ab-test/
  - Banner Size Checker: https://grokthumbnails.com/youtube-banner-size-checker/
  - Guides: /guides/youtube-thumbnail-size/, /guides/youtube-thumbnail-best-practices/,
    /guides/how-to-download-youtube-thumbnail/
- Link earlier blog posts where relevant by slug: `[anchor text](post:the-slug)` (slugs are in
  `published.json` and each post's front matter). The publisher turns these into real links.
- End with a "Sources" list of the official pages used.
- English, plain and friendly, short paragraphs.
