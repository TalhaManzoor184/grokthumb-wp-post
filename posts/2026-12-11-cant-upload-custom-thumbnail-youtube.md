---
title: "Can't Upload a Custom Thumbnail on YouTube? 9 Causes and Fixes"
slug: cant-upload-custom-thumbnail-youtube
excerpt: "Custom thumbnail button missing, upload failing or not saving? Work through the 9 real causes, from verification to file size, and fix it in minutes."
categories: [YouTube Thumbnails]
tags: [custom thumbnail, youtube studio, troubleshooting, youtube errors]
---

When you can't upload a custom thumbnail on YouTube, the cause is almost always one of a handful of things: the channel isn't verified, the file doesn't meet the requirements, a daily limit or strike is in the way, or the thumbnail did save but hasn't shown up yet.

The fastest way to fix it is to match the *symptom* to the cause. Below, problems are grouped by what you actually see in YouTube Studio, with the fix for each.

## First, identify your symptom

| What you see | Most likely cause | Jump to |
|---|---|---|
| No "Upload file" option, only auto-generated frames | Channel not verified | Cause 1 |
| Option is there but greyed out or missing on a Short | Wrong place or device | Cause 2 |
| "Daily custom thumbnail limit reached" | Daily limit | Cause 3 |
| Upload spins, fails or shows an error | File problem or browser issue | Causes 4–6 |
| Thumbnail removed or blocked | Policy or strike | Cause 7 |
| Saved, but the old thumbnail still shows | Caching / processing | Cause 8 |
| Can't edit someone else's channel | Channel permissions | Cause 9 |

## Cause 1: Your channel isn't verified

Custom thumbnails need a verified account. Without verification, YouTube only lets you pick from auto-generated frames.

**Fix:**
1. On a computer, open YouTube Studio.
2. Go to **Settings → Channel → Feature eligibility**.
3. Under **Intermediate features**, click **Verify phone number** and enter the code YouTube sends by text or voice call.

Phone verification unlocks intermediate features, which include custom thumbnails. Go back to your video and the **Upload file** option should now appear. If it doesn't straight away, sign out and back in, or reload Studio.

## Cause 2: You're looking in the wrong place (common with Shorts)

Regular videos and Shorts are listed separately in Studio. For Shorts, open **Content → Shorts** (the tab at the top), then edit the Short. YouTube currently documents Shorts thumbnails as a **YouTube Studio on a computer** feature, so the phone app may not show it.

Full steps are in our guide to [adding a custom thumbnail to YouTube Shorts](post:custom-thumbnail-youtube-shorts).

## Cause 3: You hit the daily limit

If you see "Daily custom thumbnail limit reached", your channel has used up its thumbnail uploads for the day. YouTube's fix is to wait 24 hours. Channels with advanced features get a higher daily allowance than phone-verified channels, and strikes reduce it.

We cover this in detail in [Daily custom thumbnail limit reached: what to do](post:daily-custom-thumbnail-limit-reached).

## Cause 4: The file format isn't supported

YouTube's current Help page lists **JPG and PNG** for custom thumbnails. Problems often come from:

- **WebP or HEIC files.** Phones and some design tools export these by default. Re-export as JPG or PNG.
- **Renamed files.** Changing `image.webp` to `image.jpg` doesn't convert it. Open it in an editor and export it properly.
- **Animated GIFs.** Even where GIFs are accepted, only a still image is used. Export a single frame as JPG or PNG instead.

## Cause 5: The file is too large or the wrong shape

Current recommendations from YouTube Help:

- **Video thumbnails:** 16:9, 3840 × 2160 px recommended, minimum 640 px wide.
- **Shorts thumbnails:** 9:16, 2160 × 3840 px recommended, minimum 640 px tall.
- **File size:** up to **50 MB** when uploading from a computer. Limits on mobile can differ, so if an upload fails on your phone, try from a computer.

You don't need 4K. A 1920 × 1080 (or 1280 × 720) JPG is sharp enough for most videos and uploads quickly. If your file is huge or an odd size, run it through the [Thumbnail Resizer & Compressor](https://grokthumbnails.com/youtube-thumbnail-resizer/) to get a clean 16:9 JPG.

A less obvious file problem: **CMYK colour mode**. Images saved for print (from Photoshop or InDesign) sometimes use CMYK, which can fail or show odd colours online. Re-export in **RGB / sRGB**.

## Cause 6: Browser or connection trouble

If the file is fine but the upload hangs:

1. Try a private/incognito window. This rules out extensions such as ad blockers, privacy tools or "YouTube enhancer" add-ons, which sometimes interfere with Studio.
2. Try a different browser (Chrome, Edge, Firefox, Safari).
3. Clear Studio's cache and cookies, or simply sign out and in again.
4. Check your connection. A flaky upload can fail silently on large images. Smaller files help here too.

## Cause 7: A policy issue or Community Guidelines strike

All thumbnails must follow YouTube's Community Guidelines. Thumbnails with nudity or sexual content, hate speech, violence or other harmful content can be removed and can lead to a strike. Repeat issues can take away custom thumbnail access for **30 days**, and strikes reduce how many custom thumbnails you can upload. Copyright strikes can also affect eligibility.

**Fix:** check your email and YouTube Studio for strike notices. If you think a decision was wrong, you can appeal; if the appeal succeeds and you haven't replaced the thumbnail, YouTube may restore it. Going forward, avoid images that could read as graphic, sexual or misleading, even as a joke.

## Cause 8: It saved, but you're seeing the old thumbnail

This is the most common "it didn't work" report that actually did work. YouTube notes that thumbnail changes can take time to appear. Thumbnails are cached in browsers and the app.

**Fix:** check the video in a private browser window or on another device. If Studio shows the new image, the change has saved and will appear everywhere shortly.

Also note: for **vertical videos**, YouTube may replace a 16:9 custom thumbnail with an auto-generated 4:5 one on the Home, Explore and Subscriptions pages. That's expected behaviour, not a failed upload. Use a 9:16 thumbnail for vertical content.

## Cause 9: You don't have the right channel permissions

If you're managing a channel for someone else, your access role matters. Viewer-type roles can see content but can't change it. Ask the channel owner to give you a role that allows editing (such as Editor or Manager) in **Settings → Permissions**.

## A quick pre-upload checklist

Most failed uploads can be avoided with 30 seconds of checking:

- [ ] Channel phone-verified (Feature eligibility shows Intermediate *Enabled*)
- [ ] JPG or PNG, RGB colour, not a renamed WebP/HEIC
- [ ] 16:9 for videos, 9:16 for Shorts, at least 640 px on the short side
- [ ] Reasonable file size (a few MB is plenty)
- [ ] Nothing that could break Community Guidelines
- [ ] Previewed at feed size, with nothing under the timestamp ([Safe Zone Checker](https://grokthumbnails.com/youtube-thumbnail-safe-zone-checker/))

## Frequently asked questions

**Why is there no option to upload a custom thumbnail on YouTube?**
Usually because the channel isn't phone-verified. Verify in Studio under Settings → Channel → Feature eligibility, then reload.

**Do I need 1,000 subscribers to upload custom thumbnails?**
No. Custom thumbnails depend on verification, not subscriber count.

**Why does my thumbnail look blurry after uploading?**
Usually because the source image was small and got stretched, or heavily compressed. Start from at least 1280 × 720 px and export at good JPG quality.

**Can I change a thumbnail on the YouTube mobile app?**
For regular videos YouTube supports thumbnail editing on mobile, but Shorts thumbnails are currently documented for YouTube Studio on a computer. If something fails on your phone, try from a computer.

## Sources

- YouTube Help: [Add video thumbnails on YouTube](https://support.google.com/youtube/answer/72431)
- YouTube Help: [Get access to intermediate and advanced features](https://support.google.com/youtube/answer/9891124)
- YouTube Help: [Learn about feature access for YouTube Creators](https://support.google.com/youtube/answer/9890437)
