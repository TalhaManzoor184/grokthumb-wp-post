---
title: "The Timestamp Overlay Problem: Keep Text Out of the Corner"
slug: thumbnail-timestamp-overlay
excerpt: "YouTube covers the bottom-right of most thumbnails with the video length. Learn what gets hidden, how to check your design, and where to put text instead."
categories: [YouTube Thumbnails]
tags: [thumbnail design, timestamp, safe zone, thumbnail text]
---

YouTube places a small dark badge with the video's length in the **bottom-right corner** of most thumbnails. Anything you put there (a number, a price, the last word of your text, a product, part of a face) can end up hidden behind it. That's the **timestamp overlay problem**, and it's one of the easiest thumbnail mistakes to avoid once you know about it.

The short fix: treat the bottom-right corner as a no-go area for anything important, keep the bottom edge clear of key details too, and check the finished thumbnail with the overlays drawn on top before you upload. The rest of this guide explains why it happens, what else can cover your design, and what to do if you've already uploaded a thumbnail with the problem.

## Why YouTube covers part of your thumbnail

Your thumbnail isn't shown on its own. In the feed, search results and the suggested videos list, YouTube draws interface elements on top of it. The two that matter most:

- **The duration badge.** The video length sits in the bottom-right corner. It's there on nearly every regular video, so you should always plan around it.
- **The progress bar.** According to YouTube Help's [Video progress bar](https://support.google.com/youtube/answer/7174115?hl=en) page, when someone leaves a video without finishing it, "a bar under the video thumbnail shows you where you left off." This appears for signed-in viewers on TV, computer and the YouTube mobile apps. It runs along the bottom edge, so anything thin along the very bottom of your image can disappear for returning viewers.

Neither of these is part of your image file. You can't remove them, and you can't see them in your editor. That's exactly why they catch so many creators out: the thumbnail looks perfect on your screen and broken in the feed.

There can be other overlays too, such as hover icons or previews on desktop and status labels on live streams. Their exact look changes between devices and app updates, so the reliable habit is to keep all the edges calm and the important parts toward the middle.

## What actually goes wrong

Most timestamp problems fall into a few patterns:

1. **The last word of the text gets cut.** Text is usually read left to right and often ends near the right edge. If it also sits low, the final word lands under the badge. "I TRIED IT FOR 30 DAYS" can turn into "I TRIED IT FOR 30 D…" (or worse, the number is hidden entirely).
2. **Numbers and prices are hidden.** Creators often put a "before/after" number, a score or a price in a corner. In the bottom-right, the badge covers it, and because the badge itself is a number, viewers may confuse the two.
3. **A key object is half covered.** A product, a phone screen or a game item placed low on the right side loses the detail that makes it recognisable.
4. **Arrows point at nothing.** An arrow pointing to something in the bottom-right corner ends up pointing at the duration.
5. **Logos and watermarks vanish.** Many creators put a channel logo in a corner out of habit. In the bottom-right it's simply covered, and it adds clutter everywhere else. YouTube already shows your channel name next to the video, so a logo is rarely needed at all.

## Where to put text and key elements instead

Think of the thumbnail as a 16:9 frame (YouTube's [custom thumbnail guidance](https://support.google.com/youtube/answer/72431?hl=en) recommends a 16:9 aspect ratio for videos) and divide it roughly into thirds:

| Area | Good for | Notes |
|---|---|---|
| Top-left / top-centre | Main text | Read first in left-to-right languages, and away from the duration badge |
| Centre | Face or main subject | Survives cropping and small sizes best |
| Left side, any height | Supporting text or a second subject | Clear of the duration badge |
| Bottom edge | Background only | The progress bar can cover a thin strip |
| Bottom-right corner | Nothing important | Covered by the video length |

A few practical rules we use:

- **Text goes high, subjects go central.** Put the words in the top half and the face or object in the middle or on the left.
- **If text must be on the right, keep it high.** The top-right is generally safer than the bottom-right.
- **Leave breathing room.** Don't push text right up to any edge. Besides overlays, very small thumbnails make edge details hard to see anyway.
- **Keep the bottom-right "boring".** Use plain background, a shadow or blurred scenery there, so whatever covers it doesn't hide anything.

As a rough rule of thumb (not an official YouTube measurement), if you keep the bottom-right quarter of the image free of text and key details, you'll be safe across devices even as the badge style changes.

## How to check your thumbnail before uploading

1. **Overlay the danger zones.** Open your design in the [Safe Zone Checker](https://grokthumbnails.com/youtube-thumbnail-safe-zone-checker/) to see the areas that overlays tend to cover. If any text or key detail sits there, move it.
2. **Preview it in a realistic feed.** The [Thumbnail Preview Tester](https://grokthumbnails.com/youtube-thumbnail-preview/) shows your thumbnail at the sizes viewers actually see, next to other videos. This catches both overlay problems and text that's simply too small.
3. **Look at it tiny.** Zoom out until the thumbnail is the size of a phone feed result. If the important part is near the bottom-right, you'll notice the badge would sit right on top of it.
4. **Export at the right size.** YouTube's help page recommends 3840 × 2160 pixels for video thumbnails, with a minimum width of 640 pixels, in JPG or PNG under the 50 MB limit. Our [Resizer & Compressor](https://grokthumbnails.com/youtube-thumbnail-resizer/) can resize and compress an image to fit. Overlays sit on top of the image at a fixed position in the player layout, so exporting at a different size won't move them out of the way.

## Shorts and vertical videos are different

Shorts thumbnails are vertical. YouTube's help page lists 9:16 as the aspect ratio for Shorts thumbnails, with a recommended resolution of 2160 × 3840 pixels. The Shorts feed uses its own layout, with different elements over the image, so don't simply copy your horizontal "safe zone" rules across. Keep text toward the upper middle and check how it looks in the Shorts feed on your phone.

There's another catch: YouTube says that vertical videos with **16:9** custom thumbnails will be replaced by an auto-generated **4:5** thumbnail on the home, explore and subscription pages. Your custom thumbnail still appears on the watch feed, watch history and non-mobile platforms. If your vertical video uses a 16:9 thumbnail, the cropped version may cut off text near the sides, on top of any overlay issue. We cover this in detail in [how to add a custom thumbnail to YouTube Shorts](post:custom-thumbnail-youtube-shorts).

## Already uploaded a thumbnail with text under the timestamp?

You don't need to re-upload the video. Fix the image and replace the thumbnail:

1. Move the text or key element out of the bottom-right in your design file (this is why keeping layered source files is worth it).
2. Re-export and check it with the Safe Zone Checker.
3. In YouTube Studio, open the video's details and upload the new thumbnail, then save.

If YouTube won't accept the new file, see our guide to [fixing custom thumbnail upload problems](post:cant-upload-custom-thumbnail-youtube). And if you change thumbnails often, note that there's a daily limit on custom thumbnail changes; we explain it in [Daily custom thumbnail limit reached](post:daily-custom-thumbnail-limit-reached).

Not sure whether the fix made a difference? Test the old and new layout side by side with YouTube's own experiment feature, described in [YouTube thumbnail A/B testing](post:youtube-thumbnail-ab-testing).

## Common mistakes to avoid

- **Designing only at full size.** On a big monitor, the bottom-right corner looks like plenty of space. In the feed, much of it is taken by the badge.
- **Centring text on the bottom edge.** Bottom-centre text isn't covered by the duration, but it can be covered by the progress bar for returning viewers and often gets lost against busy backgrounds.
- **Copying a template blindly.** Some templates ignore overlays. Check any template with the overlays on before you use it.

## Frequently asked questions

### Can I hide the timestamp on my thumbnail?

No. The video length badge is part of YouTube's interface, not your image, and creators can't turn it off. Plan your design around it instead.

### Is the duration always in the bottom-right corner?

On standard YouTube video thumbnails in the feed, search and suggested videos, yes. Layouts can vary by device and change with app updates, so check how your thumbnail looks on a phone and on a computer.

### Does the progress bar affect every viewer?

No. YouTube shows it only for viewers who started the video and left before the end, and only when they're signed in. It still matters, because those returning viewers are often the ones most likely to click again.

### How much of the thumbnail should I keep clear?

YouTube doesn't publish an exact size for the overlays. A safe habit is to keep the bottom-right corner and a thin strip along the bottom free of text and key details, then confirm with a preview tool before uploading.

## Sources

- [Add custom thumbnails on YouTube – YouTube Help](https://support.google.com/youtube/answer/72431?hl=en)
- [Video progress bar – YouTube Help](https://support.google.com/youtube/answer/7174115?hl=en)
