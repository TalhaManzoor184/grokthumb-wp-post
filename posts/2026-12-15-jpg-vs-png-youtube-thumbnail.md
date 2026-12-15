---
title: "JPG vs PNG for YouTube Thumbnails: Which to Export and When"
slug: jpg-vs-png-youtube-thumbnail
excerpt: "JPG or PNG for your YouTube thumbnail? Learn how each format handles text, photos and file size, and which one to export for a sharp, upload-ready image."
categories: [YouTube Thumbnails]
tags: [jpg, png, file format, export settings, thumbnail size]
---

For most YouTube thumbnails, **either JPG or PNG works**. YouTube Help says custom thumbnails can be uploaded "in image formats such as JPG or PNG," and the desktop upload limit is 50 MB, so the format alone won't get your thumbnail rejected. The real question is which one keeps your design looking sharp at a file size that uploads smoothly.

The short answer: export a **high-quality JPG** when your thumbnail is mostly a photo or video frame, and export a **PNG** when it's mostly flat colours, bold text, logos or screenshots, or when a JPG shows smudgy edges around your text. The rest of this guide explains why, how to choose in under a minute, and what to do when the exported file looks worse than your design.

## What YouTube actually accepts

Before comparing formats, it helps to know the limits you're working inside. According to YouTube Help's [custom thumbnail page](https://support.google.com/youtube/answer/72431?hl=en), a custom thumbnail should:

- Be uploaded in an image format such as JPG or PNG.
- Stay under **50 MB** for video, Shorts and podcast thumbnails on desktop (on mobile, the page lists 50 MB for video thumbnails and 10 MB for podcasts).
- Have a resolution of **3840 × 2160** for videos (2160 × 3840 for Shorts), with a minimum width of 640 pixels for videos.
- Use a **16:9** aspect ratio for regular videos (9:16 for Shorts, 1:1 for podcast playlists).

Older guides often quote a 2 MB limit and a 1280 × 720 size. Those numbers are out of date, and following them can push you into over-compressing a thumbnail that didn't need it. For the full set of dimensions, see our [YouTube thumbnail size guide](https://grokthumbnails.com/guides/youtube-thumbnail-size/).

## How JPG and PNG differ

Both formats store the same kind of picture, but they compress it in very different ways.

### JPG: lossy and built for photos

JPG uses **lossy** compression. As Google's [web.dev guide to JPEG](https://web.dev/learn/images/jpeg?hl=en) explains, it makes small, often unnoticeable changes to the image data so it can store it more efficiently. It works on small blocks of pixels, and when you compress too hard, the seams between those blocks start to show.

That trade-off is why JPG is excellent for photographs. Real-world images are full of soft gradients and fine texture, and small changes there are hard to see. MDN's [image format guide](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types) describes JPEG as particularly useful for photographs, but warns that lossy compression on content that needs sharpness, like diagrams or charts, can give unsatisfactory results.

Most editors expose JPG compression as a single quality setting, usually from 0 to 100. The scale isn't standard, so "80" in one app isn't the same as "80" in another.

### PNG: lossless and built for sharp edges

PNG uses **lossless** compression: the pixels you export are exactly the pixels you designed. Nothing is smoothed or approximated. MDN notes that PNG is preferred over JPEG when you need a more precise reproduction of the source image or when transparency is needed.

The catch is file size. Because PNG keeps every pixel, a thumbnail full of photographic detail can produce a much larger file than the same image saved as a good JPG. With a 4K canvas, that difference becomes noticeable, though it rarely approaches YouTube's 50 MB ceiling.

### Side by side

| | JPG | PNG |
|---|---|---|
| Compression | Lossy (some detail discarded) | Lossless (exact pixels kept) |
| Best for | Photos, video frames, gradients | Bold text, flat colour, logos, screenshots |
| Weak spot | Smudges around hard edges and text at low quality | Large files when the image is mostly photo |
| Transparency | Not supported | Supported |
| Typical file size | Smaller | Larger for photo-heavy images |

## Which one to export: a quick decision guide

Look at your finished thumbnail and ask what most of the frame is made of.

1. **Mostly a photo or a video still** (a face, a landscape, a game scene) with a few words on top: export **JPG at high quality** (around the top of your editor's scale). This is the most common thumbnail type, and JPG handles it well.
2. **Mostly flat design** (solid backgrounds, big outlined text, icons, a screenshot of an app or website): export **PNG**. These images compress well losslessly, and PNG avoids fuzzy halos around letters.
3. **A mix** (a face cut out over a solid colour with large text): try both. Export a high-quality JPG and a PNG, then compare them at 100% zoom around the text. If the JPG edges look clean, use it. If you see grey speckles or a coloured haze around letters, use the PNG.

Whichever you choose, export from the original design file, not from a previously exported thumbnail. Every time you re-save a JPG, it's compressed again, and the damage stacks up.

## Why transparency doesn't matter here

PNG's support for transparency is one of its best-known features, but it doesn't help a YouTube thumbnail. A thumbnail is shown as a full rectangle in the feed, so there's nothing for a transparent area to show through to. Exactly how YouTube fills transparent pixels isn't documented, so you could end up with an unexpected background colour.

Use transparency **inside your editor**, for cut-out faces, logos and stickers you layer onto the design. Then flatten everything onto a solid background before exporting. If you export a PNG, make sure the background layer is visible and fully opaque.

## Common mistakes (and how to fix them)

**Over-compressing a JPG to hit an old size limit.** If you're dragging the quality slider down to squeeze under 2 MB, stop. The current limit is far higher. Raise the quality and let the file be bigger.

**Exporting text-heavy designs as JPG at medium quality.** Small, high-contrast text on a flat background is where JPG artifacts are easiest to spot. Our post on [color contrast in thumbnails](post:thumbnail-color-contrast) explains why strong edges matter; JPG is hardest on exactly those edges.

**Exporting at the wrong size.** A beautiful PNG at 640 × 360 will still look soft on a big TV. Design and export at a 16:9 size, ideally the recommended 3840 × 2160, or at least 1920 × 1080 if your editor or computer struggles with 4K.

**Renaming a file instead of converting it.** Changing "thumbnail.webp" to "thumbnail.png" doesn't change the format inside. Re-export or convert the image properly in your editor.

## What to do when the upload looks blurry or blocky

If your thumbnail looks worse on YouTube than in your editor, work through these checks:

1. **Check the source size.** Open the exported file and confirm its pixel dimensions. If it's small, re-export at full size.
2. **Check the export quality.** If it's a JPG, re-export at a higher quality setting, or switch to PNG for text-heavy designs.
3. **Preview at real sizes.** A thumbnail is seen at many sizes, from a tiny phone row to a TV. Our [Thumbnail Preview Tester](https://grokthumbnails.com/youtube-thumbnail-preview/) shows your image in feed-style layouts so you can judge it at the sizes viewers actually see.
4. **Give it time.** YouTube Help notes that it may take time for thumbnail changes to appear on YouTube, so a fresh upload can briefly show the old image.
5. **Check upload errors separately.** If YouTube refuses the file entirely, the format is rarely the cause. See [every reason a custom thumbnail won't upload](post:cant-upload-custom-thumbnail-youtube) for fixes such as account verification and the daily limit.

If your file is unusually large, or you need a specific resolution, the [Thumbnail Resizer & Compressor](https://grokthumbnails.com/youtube-thumbnail-resizer/) can resize to 16:9 and compress without you having to reopen your design app.

## A simple export routine

Here's a routine that works for most creators:

1. Design at 3840 × 2160 (or 1920 × 1080) in a 16:9 canvas.
2. Flatten onto a solid background.
3. Export a high-quality JPG. Zoom to 100% and inspect the text edges.
4. If the edges look smudged, export a PNG instead.
5. Confirm the file is a real JPG or PNG and under 50 MB.
6. Preview it at small sizes, then upload.

It takes about a minute, and it removes the guesswork every time you publish.

## FAQ

### Does YouTube prefer JPG or PNG for thumbnails?

YouTube doesn't state a preference. Its Help page lists JPG and PNG as examples of accepted formats and sets the same size limits for both. Choose based on what your image contains, not on which format YouTube "likes."

### Will a PNG thumbnail get more clicks than a JPG?

There's no evidence that the format itself affects click-through rate. What matters is whether the image looks clear and readable. A clean JPG and a clean PNG of the same design look the same to viewers.

### Can I upload a transparent PNG as a thumbnail?

You can try, but there's no benefit, and how YouTube fills the transparent area isn't documented. Flatten your design onto a solid background before exporting so you control exactly what viewers see.

### What JPG quality setting should I use?

There's no universal number, because each editor scales quality differently. Start near the top of your editor's range, then check the text edges at 100% zoom. If they look clean, you're done. With a 50 MB limit, there's rarely a reason to go low.

## Sources

- YouTube Help: [Add custom thumbnails on YouTube](https://support.google.com/youtube/answer/72431?hl=en)
- web.dev (Google): [Image formats: JPEG](https://web.dev/learn/images/jpeg?hl=en)
- MDN Web Docs: [Image file type and format guide](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types)
