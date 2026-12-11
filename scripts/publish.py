#!/usr/bin/env python3
"""Publish Markdown posts from posts/ to WordPress via the REST API.

Each posts/*.md file has YAML front matter:

    ---
    title: "Post title"
    slug: post-slug
    excerpt: "Meta description, 140-160 chars"
    categories: [YouTube Thumbnails]
    tags: [shorts, thumbnails]
    status: draft            # optional, default from WP_STATUS env (draft)
    ---
    Markdown body...

New files are created in WordPress; files already in published.json are
updated in place (same post id), so editing a post in git re-syncs it.

Env: WP_URL (e.g. https://grokthumbnails.com/blog), WP_USER,
     WP_APP_PASSWORD, WP_STATUS (draft|publish|pending, default draft).
"""
import base64
import json
import re
import os
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import markdown
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSTS = ROOT / "posts"
STATE = ROOT / "published.json"

WP_URL = os.environ["WP_URL"].rstrip("/")
API = f"{WP_URL}/wp-json/wp/v2"
AUTH = base64.b64encode(
    f"{os.environ['WP_USER']}:{os.environ['WP_APP_PASSWORD'].replace(' ', '')}".encode()
).decode()
DEFAULT_STATUS = os.environ.get("WP_STATUS", "draft")


def wp(method, path, data=None, params=None):
    url = f"{API}/{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    body = json.dumps(data).encode() if data is not None else None
    for attempt in range(1, 5):
        req = urllib.request.Request(url, data=body, method=method)
        req.add_header("Authorization", f"Basic {AUTH}")
        req.add_header("Content-Type", "application/json")
        req.add_header("User-Agent", "grokthumb-wp-post/1.0")
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:800]
            if e.code < 500 and e.code != 429:
                sys.exit(f"WordPress API error {e.code} on {method} {path}: {msg}")
            err = f"HTTP {e.code}: {msg[:200]}"
        except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
            err = str(e)
        if attempt == 4:
            sys.exit(f"WordPress unreachable on {method} {path} after retries: {err}")
        wait = 10 * attempt
        print(f"  retry {attempt} in {wait}s ({err})")
        time.sleep(wait)


def term_ids(taxonomy, names):
    ids = []
    for name in names or []:
        found = wp("GET", taxonomy, params={"search": name, "per_page": 100})
        match = next((t for t in found if t["name"].lower() == name.lower()), None)
        if not match:
            match = wp("POST", taxonomy, {"name": name})
        ids.append(match["id"])
    return ids


def parse(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        sys.exit(f"{path.name}: missing front matter")
    _, fm, body = text.split("---", 2)
    meta = yaml.safe_load(fm) or {}
    for key in ("title", "slug"):
        if not meta.get(key):
            sys.exit(f"{path.name}: front matter needs '{key}'")
    html = markdown.markdown(body.strip(), extensions=["extra", "sane_lists", "toc"])
    return meta, html


def main():
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    me = wp("GET", "users/me", params={"context": "edit"})
    print(f"Authenticated as {me.get('name')} (roles: {me.get('roles')})")

    changed = False
    files = sorted(POSTS.glob("*.md"))
    # Pass 1 creates/updates posts; pass 2 re-sends the changed posts that use
    # (post:slug) links, so links to posts created later in pass 1 resolve.
    for attempt in (1, 2):
        pending = []
        for path in files:
            if publish_one(path, state, attempt):
                changed = True
                if attempt == 1 and LINK.search(path.read_text(encoding="utf-8")):
                    pending.append(path)
        files = pending
        if not files:
            break

    if not changed:
        print("Nothing new to publish.")

    # In publish mode, also publish any of our posts still sitting as drafts.
    if DEFAULT_STATUS == "publish":
        for name, entry in sorted(state.items()):
            post = wp("GET", f"posts/{entry['id']}", params={"context": "edit", "_fields": "id,status,link"})
            if post["status"] == "draft":
                post = wp("POST", f"posts/{entry['id']}", {"status": "publish"})
                entry["link"] = post["link"]
                save(state)
                print(f"Published #{post['id']} {post['link']}")


def save(state):
    STATE.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")


# In Markdown, link to another post by slug: [text](post:the-slug)
LINK = re.compile(r"\(post:([a-z0-9-]+)\)")
HREF = re.compile(r'href="post:([a-z0-9-]+)"')


def resolve_links(html, state):
    def sub(m):
        for entry in state.values():
            if entry.get("slug") == m.group(1):
                return f'href="{WP_URL}/?p={entry["id"]}"'
        return 'href="https://grokthumbnails.com/blog/"'
    return HREF.sub(sub, html)


def publish_one(path, state, attempt):
    if True:
        meta, html = parse(path)
        html = resolve_links(html, state)
        payload = {
            "title": meta["title"],
            "slug": meta["slug"],
            "content": html,
            "excerpt": meta.get("excerpt", ""),
            "categories": term_ids("categories", meta.get("categories")),
            "tags": term_ids("tags", meta.get("tags")),
        }
        entry = state.get(path.name)
        if entry:
            if attempt == 1 and entry.get("hash") == hash_of(path):
                return False
            # Don't change status of an existing post (you may have published it).
            post = wp("POST", f"posts/{entry['id']}", payload)
            print(f"Updated  #{post['id']} {post['status']:8} {meta['title']}")
        else:
            # Guard against duplicates if an earlier run created it but crashed.
            existing = wp("GET", "posts", params={"slug": meta["slug"], "status": "any",
                                                  "context": "edit", "_fields": "id"})
            if existing:
                post = wp("POST", f"posts/{existing[0]['id']}", payload)
                print(f"Matched  #{post['id']} {post['status']:8} {meta['title']}")
            else:
                payload["status"] = meta.get("status", DEFAULT_STATUS)
                post = wp("POST", "posts", payload)
                print(f"Created  #{post['id']} {post['status']:8} {meta['title']}")
        state[path.name] = {"id": post["id"], "link": post["link"],
                            "slug": meta["slug"], "hash": hash_of(path)}
        save(state)
        return True


def hash_of(path):
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


if __name__ == "__main__":
    main()
