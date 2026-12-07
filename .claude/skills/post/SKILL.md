---
name: post
description: Add a post to Lately (the homepage feed) on valeriaconde.com. Use when Valeria types /post, or says "add this to lately", "post this", "new lately post", or sends a photo, video, song link or line of text with a date to put on the site.
argument-hint: <text|photo|video|song> <picture/video/spotify link or text> <date> [caption] [location]
---

# Add a post to Lately

Arguments, in order: **type** (text, photo, video, song), the **thing** (photo file(s), video file, Spotify link, or the words for a text post), **date**, then an optional **caption** and an optional **location**.
Read them flexibly ("dec 6", "yesterday", `caption: …`, `location: Bern`). If the type, the thing or the date is missing, ask for it. Don't ask about caption or location: when they aren't given, there are none.

Posts live in `src/content/lately/<folder>/index.md`, with their files beside it. Full reference with examples: `src/content/lately/README.md`. The schema is in `src/content.config.ts`.

## 1. Folder and date

- **Folder name**: short, lowercase, hyphens, from the caption or the subject (`phoebe`, `pasta-in-the-sun`). It becomes the post's address (`/lately/<folder>`), so check it isn't taken already.
- **Date**: `date: YYYY-MM-DD`. A date with no year is this year, unless that would put it in the future; then it's last year. Today's date is in your context.

## 2. Files

Pasted images in Claude Code come with a `source:` path; use that file. If an image or video has no path on disk, ask Valeria for the file.

- **Copy with a wildcard or Python, not a typed filename.** macOS screenshot names contain a narrow no-break space before "PM"/"AM" (`Screenshot 2026-12-07 at 3.19.09 PM.png`), so a typed path fails. `cp ~/Desktop/Screenshot\ 2026-12-07\ at\ 3.19.09*PM.png …` works. Check the copy succeeded before writing `index.md`, so a half-made post never lands.
- Give files plain names (`phoebe.png`, `pasta.jpg`, `pasta-2.jpg`). Keep the original format; big photos are fine because the build resizes them.
- **HEIC** photos: convert to JPG first (`sips -s format jpeg in.heic --out out.jpg`), since the build can't read HEIC.
- **Videos**: `.mp4`, `.mov`, `.webm` and `.m4v` work. If it's over ~20 MB, tell Valeria (the page gets slow) but still add it unless she says otherwise.
- Don't crop, filter or edit pictures unless asked.

## 3. Write index.md

Use only the fields the post needs, in this order: `date`, `title`, then `photos`, `video` or `spotify`, then `location`. The caption is the text below the second `---`.

**Photo** (one or more, the first one is the cover):
```md
---
date: 2026-12-06
photos:
  - ./phoebe.png
---

caption here, if there is one
```

**Video**:
```md
---
date: 2026-10-03
video: knitting.mp4
---
```

**Song**: the Spotify link goes in `spotify:` (drop `?si=…`). The folder needs only `index.md`; the song name, artist and cover come from Spotify at build time. If Valeria gives a song but no link, ask for the link (Share → Copy Song Link) rather than hunting for it. If she sends a screenshot of a song instead of a link and says to add the picture, that's a **photo** post.

**Text**: the words are the post.
```md
---
date: 2026-06-08
---

buenos dias a todos menos a joe el comerciante
```
A text post with a caption too: the words go in `title:` and the caption is the body. The card then shows the words big and the caption underneath:
```md
---
date: 2026-06-08
title: buenos dias a todos menos a joe el comerciante
---

this post is about trader joes
```

## Rules

- **Caption**: exactly as Valeria wrote it: same spelling, same lowercase, same punctuation. No caption given means no body text.
- **Location**: only when Valeria names one, written the way she wrote it (it links to Google Maps). Never take it from photo GPS or from what's in the picture.
- **Title**: only for text posts with a caption, as above, or when Valeria gives one.
- Don't write Spanish Valeria didn't give.
- Never put Valeria's email on the site.
- Don't commit or push. Valeria commits herself.

## 4. Check

Run `npm run build`, then confirm the post is on the homepage: `grep -o 'data-post="<folder>"' dist/index.html` (song posts link to Spotify instead, so grep for the Spotify link). If the build fails, fix it before replying.

## Reply

Short: what was added (type, date, caption or "no caption", location if any), where it is in the feed (e.g. "first post"), the folder (`src/content/lately/<folder>/`), and anything to check (a big video, a converted HEIC, a guessed year). Mention it's not committed.
