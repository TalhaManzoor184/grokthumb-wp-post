---
title: "How to Shrink a Thumbnail's File Size Without Losing Quality"
slug: shrink-thumbnail-file-size
excerpt: "Cut your YouTube thumbnail's file size without blur or blocky text: the right dimensions, export settings, metadata and PNG tricks, in the order that works."
categories: [YouTube Thumbnails]
tags: [file size, compression, export settings, thumbnail size, image quality]
---

To shrink a thumbnail's file size without visible quality loss, work in this order: export at the size YouTube actually recommends (not larger), pick the format that suits the image, use a high-but-not-maximum JPG quality, strip hidden metadata, and only then compress further while checking the result at 100% zoom. Each step removes data viewers can't see, so the picture still looks the same.

Before you start, check whether you need to shrink it at all. YouTube Help's [custom thumbnail page](https://support.google.com/youtube/answer/72431?hl=en) currently allows up to **50 MB** for video, Shorts and podcast thumbnails on desktop. On mobile the limit is 50 MB for video thumbnails but **10 MB for podcasts**. Most well-made thumbnails land far below either number. Shrinking still helps when a file uploads slowly on a weak connection, when you reuse the image on a website or social platform with tighter limits, or when your editor has produced a surprisingly huge file.

## Why thumbnail files get big in the first place

A few causes account for almost every oversized thumbnail:

- **Too many pixels.** Exporting a 6000-pixel-wide canvas when YouTube only recommends 3840 × 2160 adds file weight nobody will ever see.
- **The wrong format for the content.** A photo-heavy design saved as PNG can be many times larger than the same design as a good JPG.
- **Maximum quality settings.** The top few notches of a JPG quality slider add a lot of bytes for very little visible gain.
- **Hidden extras.** Camera data, editing history, colour profiles and thumbnails-within-the-thumbnail can ride along inside the file.
- **An unused transparency channel.** A PNG with an alpha channel stores extra data even when every pixel is fully opaque.

Fix these in order and you'll usually get a much smaller file before you touch any "compression" slider.

## Step 1: Export at the right dimensions

YouTube Help recommends a resolution of **3840 × 2160** for video thumbnails (16:9) and **2160 × 3840** for Shorts (9:16), with a minimum width of 640 pixels for videos. There's no benefit to going bigger than the recommended size, so if your canvas is larger, scale the export down to match.

Google's [web.dev guide to image performance](https://web.dev/learn/performance/image-performance) makes the same general point: an image is optimally sized when its pixel dimensions match the space it's shown in. Extra pixels are just extra bytes.

Two cautions:

- **Don't upscale a small image to hit 3840 × 2160.** Enlarging adds pixels but no detail, so you get a bigger file that looks soft. Export at your source's native size if it's smaller.
- **Keep the aspect ratio exact.** A thumbnail that's slightly off 16:9 can be cropped or letterboxed. Our [YouTube Thumbnail Resizer & Compressor](https://grokthumbnails.com/youtube-thumbnail-resizer/) resizes to the correct ratio and compresses in one pass.

For the full list of dimensions by format, see our [YouTube thumbnail size guide](https://grokthumbnails.com/guides/youtube-thumbnail-size/).

## Step 2: Choose the format that fits the image

YouTube accepts image formats "such as JPG or PNG," and the choice has a bigger effect on file size than almost any other setting:

- **JPG** uses lossy compression, which, as web.dev's [JPEG guide](https://web.dev/learn/images/jpeg) puts it, makes tiny, often unnoticeable changes to the image data. That's ideal for photos, video frames and soft gradients.
- **PNG** is lossless. It keeps every pixel exactly, which suits flat colours, bold text and logos, but it produces big files for photographic content.

If your thumbnail is mostly a face or a video frame with a short headline, a JPG will almost always be far smaller with no visible difference. We compare the two in detail in [JPG vs PNG for YouTube thumbnails](post:jpg-vs-png-youtube-thumbnail).

Stick to JPG or PNG for the upload itself. Newer web formats such as WebP and AVIF are great for websites, but they aren't among the formats YouTube Help names for thumbnails.

## Step 3: Set JPG quality high, but not at the maximum

Most editors show JPG compression as a quality number from 0 to 100. The scale isn't standardised, so the same number gives different results in different apps. A few principles hold everywhere:

- **The top of the slider is expensive.** Google's archived PageSpeed guidance on [optimizing images](https://developers.google.com/speed/docs/insights/OptimizeImages) suggested reducing JPG quality to 85 if it was higher, because above that point file size climbs quickly while the visual improvement is small. Treat that as a starting point, not a rule.
- **Step down and compare.** web.dev recommends experimenting with compression levels and always confirming the result still meets your standard, because there's no single setting that suits every image.
- **Watch the text first.** Fine edges around letters and outlines are where JPG artefacts appear first. If the headline still looks crisp at 100% zoom, the rest of the image will be fine.

A practical routine: export at your editor's highest setting, then at a few lower settings, and compare them side by side. Keep the smallest file you can't tell apart from the best one.

### Progressive JPG and chroma subsampling

Two more JPG options can trim bytes:

- **Progressive encoding.** web.dev calls progressive a sensible default for JPEGs and notes it almost always gives a smaller file than a "baseline" JPG, except for very small images. Look for "progressive" in your export dialog.
- **Chroma subsampling.** JPG can store colour information at a lower resolution than brightness, because our eyes are less sensitive to fine colour detail. Google's archived guidance recommended 4:2:0 subsampling to save space. The trade-off: thin, brightly coloured text (red on black is the classic case) can pick up fuzzy edges. If that happens, switch to a higher-fidelity subsampling option (often labelled 4:4:4 or "full colour"), or export that design as PNG.

## Step 4: Strip metadata and unused transparency

Images can carry data that never shows on screen: camera details, GPS location from an original photo, editing history and embedded previews. Removing it shrinks the file and also avoids publishing details you didn't mean to share. Most editors have an "export for web" or "remove metadata" option, and tools such as Squoosh and ImageOptim (both mentioned by web.dev) strip it as part of compression.

One exception: keep an **sRGB colour profile** if your editor offers it, or convert to sRGB before exporting, so colours don't shift between your screen and YouTube.

For PNGs, Google's archived guidance suggests removing the alpha (transparency) channel when every pixel is opaque. A thumbnail should be flattened onto a solid background anyway, so there's nothing to lose.

## Step 5: Shrink PNGs without switching formats

If your design really needs PNG, for instance a flat graphic with sharp text, you still have options:

- **Run it through a lossless optimiser.** These tools re-pack the same pixels more efficiently. The image is identical; only the file gets smaller.
- **Reduce the colour palette.** Flat designs often use far fewer colours than a full PNG can store. Palette-based ("8-bit" or "indexed") PNG export can cut the file dramatically. Check gradients and shadows afterwards, because too few colours shows up as visible banding.
- **Avoid noise and grain overlays.** Texture effects are hard for PNG to compress. If you love the grainy look, JPG handles it better.

## Common mistakes

- **Compressing a file that's already compressed.** Re-saving a JPG as a JPG over and over stacks artefacts each time. Always export from your original project file.
- **Judging quality zoomed out.** At small sizes almost any file looks fine. Inspect at 100% zoom, then check how it looks at real feed size.
- **Shrinking dimensions below the minimum.** Going under 640 pixels wide for a video thumbnail breaks YouTube's stated minimum.
- **Chasing tiny files for no reason.** With a 50 MB desktop limit, a clean 1–3 MB thumbnail is perfectly reasonable. Don't trade visible quality for bytes you didn't need to save.
- **Assuming a third-party tool always helps.** Google's archived guidance warns that some tools can make an already well-optimised image larger. Compare the before and after sizes.

## What to do when it still looks worse after compression

If text looks smudgy or colours look blotchy:

1. Go back to the original project, not the compressed file.
2. Raise the JPG quality a few steps, or turn off chroma subsampling.
3. If the design is mostly flat colour and text, try PNG instead.
4. Make sure you exported at the recommended size and didn't upscale.

Keep in mind that viewers see your thumbnail at many different sizes across phones, TVs and desktops. Starting from a clean, sharp file gives it the best chance of holding up everywhere. Before publishing, drop your final file into our [Thumbnail Preview Tester](https://grokthumbnails.com/youtube-thumbnail-preview/) to see how it holds up at the sizes people actually browse at.

## FAQ

### What's the maximum thumbnail file size YouTube allows?

According to YouTube Help, 50 MB for video, Shorts and podcast thumbnails on desktop. On mobile, the limit is 50 MB for video thumbnails and 10 MB for podcast thumbnails.

### Does a smaller file size improve click-through rate?

There's no evidence it does. What matters to viewers is whether the image looks clear and readable, not how many megabytes you uploaded.

### Which JPG quality setting should I use?

There's no universal number, because each editor scales quality differently. Start high, step down while comparing at 100% zoom, and keep the smallest file you can't tell apart from the best export.

### Can I upload a WebP thumbnail to make it smaller?

YouTube Help names formats such as JPG and PNG for custom thumbnails. To avoid upload problems, export to one of those. A well-tuned JPG is already small enough for YouTube's limits.

## Sources

- YouTube Help: [Add custom thumbnails on YouTube](https://support.google.com/youtube/answer/72431?hl=en)
- web.dev (Google): [Image formats: JPEG](https://web.dev/learn/images/jpeg)
- web.dev (Google): [Image performance](https://web.dev/learn/performance/image-performance)
- Google for Developers (archived PageSpeed Insights docs): [Optimize Images](https://developers.google.com/speed/docs/insights/OptimizeImages)
