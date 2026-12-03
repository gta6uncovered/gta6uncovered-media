# HIDDEN BUILD — runbook (second channel, chosen by Mohamed 30 Nov 2026)
One channel, 3 series: HOW IT'S BUILT (D: modern 3D cutaways + "what it costs"), ANCIENT ENGINEERING (H: falaj, wind towers,
aqueducts... + cost to build today when a real rate exists), HISTORY OF PLACES (G: "Dubai/Kerala/a city in 60 s", later long-form).
Language: English. Platforms: YouTube (Shorts first, long-form later), Facebook Page, TikTok — NEW accounts Mohamed creates.
## Pipeline (all free)
1. Topic + facts: WebSearch, >=2 sources, numbers only with a source; costs = quantity x rate, labelled "estimate".
2. Visuals: Imagine MCP (free plan 100 credits/day = 4 images at 25 credits; model imagine-art-2.0, 9:16). Prompt style:
   "Clean 3D cutaway illustration for an engineering explainer ... stylized Blender render, no text, vertical".
   Download from https://asset.imagine.art/processed/<uuid> (allowed domain) into hiddenbuild/assets/.
3. Script: hiddenbuild/scripts/<id>.py (SERIES, IMAGES, SOURCE, BEATS with text/cap/frm/to/head/card). 30-45 s, 6-8 beats.
   Hook beat 1 with big head text; last beat = question + "Comment <WORD>".
4. Render: python3 hiddenbuild/engine/hb.py hiddenbuild/scripts/<id>.py (Kokoro bm_george voice, camera moves, word captions,
   cost/fact cards, source line). Check out/<id>_sheet.png before posting.
5. Post: push mp4 to videos/hb/, vidiq_video_upload (free), one draft per video with HB accounts (once connected). Never publish
   without Mohamed's "approve" (batches like GTA).
## Rules
- Label "AI visuals" on screen and in descriptions; never imply an AI image is a real photo.
- No copyrighted characters/logos; no real-person likeness.
- Never claim Mohamed personally verified numbers; costs are "estimate" with sources.
- Zero-credit rule for vidIQ (posting is free). Imagine: max 4 images/day; reuse each image for several beats.
## Episode IDs
d### How It's Built · h### Ancient Engineering · g### History of Places. Pilots: d001 roof tank, h001 falaj, g001 Dubai.

## Accounts (created 2 Dec 2026)
- YouTube: Hidden Build @HiddenBuildHQ, channel UCM-zODnF2MMNoiQxYPX6UuQ (Brand Account under the GTA Google login gta6uncovered.yt; switch via youtube.com/channel_switcher, always switch back to GTA6 Uncovered after).
- Facebook Page: Hidden Build, id 61597201526845 (category Education, under Mohamed's personal profile).
- TikTok: to be created by Mohamed in the phone app (Add account) - TikTok web can't hold 2 accounts without logging GTA out.
- Banner rebuilt so all text sits in YouTube's 1546x423 mobile safe area.
- Posting route (2 Dec): vidIQ YouTube link failed twice (free plan = 1 channel), so Hidden Build is uploaded via YouTube Studio + Meta Business Suite in Chrome 2b9644b4 after "approve". Daily maker task trig_01B8TTKuDq59VCnafGyAuJap (14:37 UAE) only renders + queues.
- Upload size: Chrome upload cap 3.8 MB -> `ffmpeg -i in.mp4 -c:v libx264 -preset slow -b:v <kbps> -pass 1/2 -passlogfile ...` with kbps = 3.5*8*1024*1024/duration/1000 - 64; audio aac 64k.
- PSYCHOLOGY (2 Dec): read tools/PSYCHOLOGY.md CURRENT RULES before every script. Narration ~180 wpm (SPEED 1.18). Long-form engine: hiddenbuild/engine/lf.py (16:9, code-drawn, unlimited).
- Long-form upload: file >3.8 MB, so Mohamed drags the mp4 into YouTube Studio's upload box; Claude fills details + schedules.
- YouTube descriptions reject '<' and '>' characters (d002 error, 3 Dec).
