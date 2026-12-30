# Discovery system (fixed 29 Nov 2026 after Mohamed: "all these ideas came from the videos I shared")

## Root cause (found by reading our own logs)
1. We SAW the winners but filed them as "GTA hooks". Nightly scan 27 Nov saw "How Do ATMs Know What to Do?" (AI explainer,
   2.9M likes) and an AI animal story (2.4M); 28 Nov saw "secret underground house" (2.8M), Claude video-editing tutorials,
   e-waste gold (582K). Every one was turned into "a GTA angle" instead of asking "is this a better business than GTA?"
   = tunnel vision. The scan's own instructions asked only for hooks for the GTA batch.
2. Our searches were GTA/Claude keywords only, so we only looked where we already were.
3. The Page's feed is 4 days old; Mohamed's personal feed is trained by years of his taste, so it shows formats ours doesn't.
4. Nobody owned "act on it": findings went into IDEAS.md and waited for the 30 Nov proposal. No proof, no alert.
5. No scoreboard: we never measured whether he found things before us.

## The fix (permanent)
A. NICHE-AGNOSTIC SCAN. Nightly scan logs every reel/video with >= 100K reactions OR shares >= 5% of reactions, in ANY niche,
   as a FORMAT card: niche, format, hook, numbers, age, "can we make it free with code/AI? (yes/partly/no)", est. RPM, fit with
   Mohamed (QS/civil, Malayalam, Dubai). GTA hooks are a separate, second list.
B. WIDER EYES. Search terms rotate across: explainer, how it works, how it's built, animation, stickman, cartoon story,
   3D animation, satisfying, business story, money, AI story, Malayalam, Dubai, engineering. Plus the For You / Reels feeds. Added 1 Dec: learn Arabic, Gulf Arabic Malayalam, "how it works" one-fact twist. Added 3 Dec: "scam explained", "industry secrets", "psychology of pricing".  Added 19 Dec: "dark history animation", "bizarre history", "true story too strange". Added 21 Dec: "with vs without construction", "same load", "construction mistake animation". Added 23 Dec: "psychology explained stickman", "where did your last name come from", "family name history".  Added 25 Dec: "business vs job", "where your money goes", "pixel art explained". Added 29 Dec: "people in 1894", "before air conditioning", "previously in".
   The Page and TikTok accounts follow/watch broad educational-animation creators only via WATCHING (never follow/like).
C. OUTLIER CHANNEL HUNT (learning run, free): WebFetch public OutlierKit / Social Blade pages and WebSearch for
   "faceless channel" + "subscribers" growth stories; find channels < 18 months old with avg >= 100K views/video.
   Best sources so far: branzly.com/youtube-insights/fastest-growing-faceless-youtube-channels (dated, created dates),
   outlierkit.com/channel/<handle> (age, avg views, earnings est.), taletok.io/blog/best-faceless-youtube-channels (created dates,
   counts), creatordb.app/creatorstats/<handle> (last-60-day views = is the lane saturating?), glockmedia.com monthly "faceless niches breaking out" (NexLev data, dated), revid.ai/<format> pages (counts + dates), outlierkit.com/resources/sleep-ambient-niche-audit + sleep channel pages (added 5 Dec). Social Blade fetches often fail. Added 14 Dec: WebSearch "vidiq youtube-stats channel <format words> 2026 joined" then open the
   channel's /videos page (titles + dates + views for every recent upload) = fastest way to find channels < 3 months old.
   Added 16 Dec: COPY-WAVE search = search one story's exact title; 10+ separate uploads of it = a format being copied now. YouTube pages return
   no views here, so the night scout confirms views in Chrome before any score above 7.
   Added 18 Dec: vuela.ai/ai-youtube-channels (weekly, dated, channel ages + peak views; AI-made niches only, no titles) - use it to pick channels to open.
   "Who they copied" beats "best niches" lists.
   Added 26 Dec: gen.pro/blog "top trending faceless niches <month>" (dated, small-channel 100K screens) and everygen.ai blog (named channels + 7-day views).
   Generic "fastest growing faceless" searches now return only known channels: skip them; open vuela top names in Chrome instead.
   Added 28 Dec: vidpickr.com/blog/faceless-youtube-channels-growing-now (dated, < 6-month channels with views/DAY and speed-up multiple; gave 8 new names on 27 Dec).
   Added 30 Dec: digitalmaker.ai/fastest-growing-faceless-channels (updated daily-ish: 50 channels, subs + 30-DAY views + style tag; 17 names new to logs on 30 Dec).
   Sort it by 30-day views / subs: a small channel with a big 30-day number = open it. No ages: confirm the age on OutlierKit/vidIQ before scoring.
D. SCORE + ESCALATE. Each format card gets a score (views proof x can-make-free x RPM x fit). Score >= 7/10 -> ALERTS.md top
   + a free PROTOTYPE frame/clip made within 24 h (like tools/samples/crayon_sample.py) -> shown in the next 12:15 check-in.
E. SCOREBOARD tools/MISSES.md: every link Mohamed sends is checked against our logs: "seen before him?" yes/no.
   Target: 0 misses per week. Each miss -> one new search term or source added the same day.

## F. Long-form + money-mechanics hunt (added 2 Dec 2026 after 6 misses)
Every nightly scan and daily learning run MUST also log, as format cards:
1. Long-form faceless outliers: 8-20 min videos with simple/code-drawable visuals (stick figures, maps, cutaways) and views >> subscribers (e.g. Ink Explainer: ~1M views/video, 44.7K subs, 12 videos). Search terms to rotate: "ancient humans explained", "how did people survive", "history explained animation", "engineering explained animation", "documentary made with Claude/AI".
2. Money mechanics, not just formats: comment-keyword -> DM funnels ("Comment TEAM"), free-guide lead magnets, services sold from content, sponsorships, paid clipping. Note how each one makes money.
3. AI-workflow creators (Claude Code / Remotion / GSAP / Three.js) showing NEW capabilities we can copy the same day.
4. Malayalam / Arabic creators using AI (low-competition languages).
Score each with the usual 0-10; anything >= 7 goes to ALERTS.md with a free prototype.
