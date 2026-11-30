# GTA6 Uncovered: ideas backlog (appended by the daily learning task, keep under 200 lines)

## Second channel (proposal due Monday 30 Nov batch)

### Candidate A: Malayalam AI-character story series (Facebook Reels first)
- Examples: @naan_babybro "Greedy brother Part 1" (AI toddlers, Malayalam/Tamil): 452.9K likes, 12.5K comments in 1 day (Mohamed, 24 Nov).
  "Dino Mukk" (Storytellers Union, dir. Gokul Pillai): AI Malayalam short, 2.1M organic Instagram views, 2,500+ AI images,
  7-8 days production (https://animationxpress.com/?p=1625247). Kerala Police AI-crow reels built a 2M Instagram community (Onmanorama, Aug 2026).
- Production (fully automatic): script in Malayalam (Claude) -> character stills (consistent character sheet) -> image-to-video
  -> Malayalam TTS -> ffmpeg captions. Image-to-video prices (Aug-Sep 2026): Pruna P-Video $0.02/s 720p (draft), LTX-2.3 Fast
  $0.06/s 1080p with audio, Wan 3.0 $0.083/s 720p, Kling 3.0 Std $0.084/s, Hailuo 2.3 $0.28 per 6 s
  (https://invideo.io/blog/ai-video-model-pricing, https://aireiter.com/blog/cheapest-image-to-video-api).
  A 30 s episode (6 x 5 s) = ~$1.80 on LTX-2.3 Fast, ~$0.60 draft tier; x1.5 for retries. 1 episode/day = ~$55-80/month.
  No free API tier found; Kling web plan gives 66 free credits/day (manual, not automatic).
- Money from UAE: Facebook Content Monetization (invite-only, performance-based; program grew from <3M to 12M participants,
  https://nextbillion.net/news/creators-are-cashing-in-on-a-facebook-renaissance/). Meta paid ~$3B to creators in 2025, ~60% from Reels.
- Risks: AI labels required; Meta reduces reach for unoriginal/reposted content; Malayalam TTS quality must be checked;
  character consistency across episodes; vendor earnings claims (theprint BrandIt) are sponsored and unverified.
- TODO before 30 Nov: find 3 more Malayalam AI series pages with view counts.
- 28 Nov: Malayalam TTS CONFIRMED: Sarvam Bulbul v3 Malayalam page, voices incl. Shubh, Shreya, Manan, Ishita, Manglish
  code-switching, Rs 20 per 10K chars, free trial, no card (https://www.sarvam.ai/apis/text-to-speech/malayalam).
  A 30 s episode (~400 chars) = ~Rs 0.80. TTS cost is negligible; image-to-video (~$55-80/month) is the real cost.
- 26 Nov: TTS cost: Sarvam Bulbul v4 Flash INR 2 per 1,000 chars (v3 INR 3), INR 100 free credits on signup
  (https://docs.sarvam.ai/api-reference-docs/getting-started/pricing). A 30 s Malayalam script (~400 chars) = ~INR 0.80. Malayalam
  support not stated on the pricing page: confirm on the Bulbul model page before proposing. Kokoro has no Malayalam.
- 26 Nov: PRO for A: Meta's originality rule (Mar 2026) rewards fully original content; an AI story series we write ourselves is
  100% original, unlike trailer-based GTA clips. Market signal: ManoramaMAX launched "Khushi", a 100-min Malayalam AI-animated
  kids' film, 14 Nov 2026 (https://www.onmanorama.com/entertainment/entertainment-news/2026/11/18/manoramamax-launches-khushi-jungle-adventure.html).
- 26 Nov: Creator Fast Track (Meta) pays $1,000/month guaranteed for 3 months to creators with 100k+ followers on TikTok/YT/IG
  (https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/). Not reachable now; it is a
  milestone to aim at: 100k TikTok followers unlocks FB money without waiting for an invite.

### Candidate B: pure "GTA 6: The Real Cost" channel (English, long-form + Shorts)
- Proof of demand: "Could you afford Vice City as a law-abiding citizen?" (https://www.gameshub.com/news/features/gta-6-vice-city-lifestyle-cost-2872949/),
  "Buying everything Rockstar is selling for GTA 6 costs $1,700" (https://www.gtaboom.com/buying-everything-rockstar-is-selling-for-gta-6-will-cost-you-1700),
  Mark Tilbury "GTA 6 saves you $5,000" went viral (beebom, Insider Gaming).
- Pro: long-form earns watch hours toward the doubled YPP bar; personal-finance angle has far higher RPM than gaming.
- Con: could just be our main channel's long-form slot instead of a new channel (one channel compounds faster). Leaning: B goes INTO the main channel.

## From Mohamed's reels, 26 Nov 2026
### Second-channel candidate C: GTA 6 stream-clips page for paid clipping campaigns (strong)
- Reel (Faceless Launchpad): OpusClip now plugs into Claude, so you can paste a GTA 6 launch-stream link, get ranked vertical clips with captions and titles, and queue them. It claims a clips channel got 1.6M views on one clip in its first day (unverified).
- Why it fits: this unblocks the BIG Content Rewards pools we skipped on 23 Nov because we couldn't download Twitch: Reach GTA 6 $20K pool, Kai Cenat $10K pool, Lacy $12.5K, Lauren Hamden $1.50/1K, AsianJeff. Those pay ~$1-2 per 1K views with no follower minimum and no in-app sound, so it is fully automatic, and it pays UAE creators (unlike TikTok).
- Tool: the OpusClip connector exists in the Claude directory (not installed). Twitch import needs OpusClip Pro at $29/month (300 source minutes, about 5 h of stream); Starter at $15 covers YouTube links only.
- Must run on SEPARATE new clip accounts (TikTok + YouTube Shorts; Facebook Page optional). Never put stream clips on GTA6 Uncovered, or the reused-content risk kills its monetization. Account sign-ups are Mohamed's.
- Math: 1M clip views/month at about $1/1K = about $1,000. Campaign budgets cap and move fast, so check live budgets before each batch.
### Research method upgrade (Scott Smith reel, 804 reactions)
- Find ANOMALIES: channels under 100K subs with videos at 1M+ views in the last 60 days. That proves the topic and packaging, not channel size.
- Dissect their top 10 recent videos: core topic, title template, emotional trigger. Then generate our titles on the same proven template (never copy content).
- Apply in the daily hunt (vidiq_outliers on Sundays; vidiq_youtube_search + views/subs ratio on other days).

## Archive 26-28 Nov (condensed 29 Nov; full text in git history)
- Applied rules: FB = own-analysis only; TikTok <= 18 s; strongest video at Slot B; big-number/$ hook; 'OUR MATH' card on news.
- Still open: 'Who they were before GTA 6' series; hashtag-free titles A/B; Spanish GTA Shorts test; free YT Data API stats script (needs key).
- Scan winners seen (any niche): ATM how-it-works AI explainer 2.9M likes; AI animal story 2.4M; secret underground house 2.8M;
  e-waste gold 582K likes/68K shares; Claude/Google-Flow video tutorials (Hindi/Urdu). All later confirmed by Mohamed's reels (see MISSES).
- GTA hooks backlog: 6 rare free cars; police AI explainer; GTA 6 vs 5 upgrade; mobile-scam debunk; PC/DLSS truth; secret hideout Real Cost.
- Candidate C clips math: FindClout 18 Nov 12 campaigns, median $1/1k (realised ~$0.66); OpusClip Pro $29; Windsor free = FB stats route.

## Radar 2026-11-28
- Kapwing "7 Best Claude Skills for YouTubers" (18 Nov, free ZIPs): /outliers (uses vidIQ), /youtube-script-researcher,
  /footage-check, /kai-rough-cut, /packaging (25-point title+thumbnail check), /upload-pack (SEO, chapters, SRT, pinned
  comment), /community-post; bonus /make-it-global (translate + dub). Source:
  https://www.kapwing.com/resources/best-claude-skills-for-youtubers/ . Real: yes, SKILL.md files; some need Kapwing or
  vidIQ credits. Cost: $0 to read. Fit: HIGH for /packaging + /upload-pack logic (we can copy the checklists into our own
  pipeline, no credits); /make-it-global = cheap route to Spanish/Portuguese GTA Shorts later. Action: next batch run
  downloads the ZIP into scratch, reads it (third-party code: read only, never run), ports the packaging checklist.
- "AI Producer by OpusClip" connector is in the Claude directory (separate from the OpusClip clips connector): AI editing
  tools build_captions, find_broll, enhance_voice, frame_speaker. Fit: MEDIUM; our engine already does captions/B-roll.
  Only matters for Candidate C. No action until C is approved.
- YouTube Shorts originality (1 Oct 2026, TeamYouTube "Prioritizing original content on Shorts"): re-uploads with nothing
  added get less reach and are excluded from the Shorts Creator Pool; template edits and voice-over describing on-screen
  action are not "original" (https://ppc.land/re-uploaded-shorts-lose-reach-as-youtube-favours-original-clips/). Fit:
  direct risk to our trailer-narration Shorts. Action: own-analysis share to >= 1 in 2 by 10 Dec (see ALERTS).
- Free stats route: YouTube Data API v3 = 10,000 quota units/day free, videos.list costs 1 unit
  (https://developers.google.com/youtube/v3/determine_quota_cost). One API key (Mohamed, Google Cloud console, 5 min)
  replaces all paid vidIQ stats calls. Windsor.ai free plan still the FB route (directory: "Windsor.ai for Social Media").
- Content Rewards discover page: blocked again (2nd day). OpusClip's own article (updated 22 Nov): payouts only after review
  (~72 h) and a minimum view threshold, bot score on every submission, payout trouble in non-Stripe countries
  (https://www.opus.pro/blog/content-rewards). UAE is a Stripe country, so payout should work; verify in Whop settings.
- No new Facebook monetization changes found this week; YPP 2027 doubling (1 Feb) unchanged.

## 2026-11-28 ideas
1. Pre-draft checklist in RUNBOOK (length <= 18 s, strongest video at Slot B, title has number/$/twist, own-analysis
   flag). Source: 012/013 shipped at 21 s and RC at Slot C despite written lessons. Automate: engine.py prints PASS/FAIL;
   batch refuses to draft a FAIL. Impact: stops repeating known mistakes.
2. "Add-value" Short format for news: every news Short gets one own-made comparison card (e.g. "30 FPS = 33 ms per frame vs
   17 ms at 60", or a cost-per-hour sum) so the video is analysis, not narration. Source: YT 1 Oct originality
   rule. Automate: CARDS template "OUR MATH". Impact: protects Shorts reach and the channel's YPP review.
3. Price/wallet series in the 011 shape: "GTA 6 costs you $X per hour played", "Ultimate Edition: $20 for what?",
   "Series S owners: the $X upgrade question". Source: 011 = 57/h, 012 = 30/h + best engagement. Impact: our best
   repeatable hook family; FB-safe when it is our own math.
4. Free stats pipeline: a 30-line script calling YouTube Data API videos.list for all our IDs, run by every learning task
   at 0 credits. Needs the API key. Impact: saves ~150 credits/month for discovery calls.
5. Spanish GTA Shorts (second-language test) with the same engine: Kokoro has Spanish voices; GTA audience in LatAm/Spain
   is large and competition lower. Source: Kapwing /make-it-global idea. Automate: translate LINES, ef_dora/em_alex voice.
   Impact: a second, cheap reach channel; propose after the 30 Nov decision.


## Calendar
- 1B Followers Summit AI Film Award: SKIPPED 2026 (Mohamed, 29 Nov). Next edition likely opens ~late Sep 2027: start story in Oct 2027. Rules 2027 ed.: 5-7 min, 70% Dreamina Seedance, 16:9 1080p, EN subs, 5 themes.

## 2026-11-29 reel from Mohamed: Vibedirector.AI "Claude + Roblox = $517/day"
- Method shown: find a viral Roblox story-Shorts channel (R6Rants, ~1M+ views per Short), add OpenArt as a custom connector in Claude,
  let Claude "vibe direct" Roblox-style story videos (up to 5 min). Shows someone's "Estimated revenue $3,308" screenshot.
- Verdict: OpenArt promo; $517/day unverified. Roblox story audience = kids -> "made for kids" (low RPM, no comments);
  cloning a channel = inauthentic-content risk. NOT for us as-is.
- USEFUL PART: AI video generation can run INSIDE Claude via connectors -> automatable AI scenes for our own series.
  - OpenArt MCP (https://mcp.openart.ai/mcp): free to connect, 40 trial credits, then paid; models Kling 3, Seedance 2.5, Gemini Omni Flash.
  - ImagineArt "Imagine MCP": free tier 100 credits/day, no card (per Artlist comparison, Nov 2026) -> test for the Malayalam character series.
  Action: include in 30 Nov proposal; Mohamed adds the custom connector + signs in (his account).

## 2026-11-29 4 reels from Mohamed = ONE pattern: 3D "how it's built / how it works" construction explainers
| Reel | Reactions / comments / shares |
|---|---|
| Hidden Home "What a hole in your yard can become: a biogas plant" (#Engineering #HowItWorks #Construction) | 207K / 571 / 14K |
| Jian Zhang, pipe/water-pressure device explainer (one big word per beat: ELECTRICITY, BUT, SHAKES) | 46.5K / 195 / 3.2K |
| Ashen Throne "How engineers stop landslides from destroying your home" (#3danimation) | 32.5K / 136 / 3K |
| Off the Bill, slatted goat floor on four posts (DIY build) | 699 / 35 / 45 |
Format: clean 3D cutaway (house + soil section), slow build-up step by step, one big word on screen at a time, calm voice,
"YOUR home/yard" framing, satisfying reveal. Shares are huge (7% of reactions) = people send it to family.
FIT: perfect for Mohamed (civil/QS). Original 3D = Facebook-originality-safe; engineering/education pays better than gaming.
HOW WE MAKE IT (tested 29 Nov): Blender runs headless in our workspace (pip bpy 5.3, Eevee renders a 1080x1920 frame) ->
fully scripted, free. Quality gap: needs CC0 assets (Poly Haven / Kenney) + fast engine (Workbench/low-sample Eevee) for speed.
Alternative/complement: AI video connector (ImagineArt free 100 credits/day, OpenArt) for "3D construction animation" clips.
-> New candidate D for the 30 Nov proposal: English "How it's built" 3D construction explainer page (Facebook + YouTube Shorts),
   plus "Real Cost" numbers on each build (our edge: quantity x rate = cost).

## 2026-11-29 3 more reels from Mohamed: hand-drawn / cartoon EXPLAINER channels made with Claude
- "Get Rich With Me": AI animation channel, Ricks Clips style, shows real Studio stats (50.8K views, 2:59 avg view duration,
  851 shares, 1.5K likes), "Drop SKILL" CTA (107 comments). Second reel: Roblox "2000 vs 2026" comparison Shorts.
- Ricks Clips (@RicksClips3000): true-story-with-a-twist 2D cartoon Shorts; 15 newest Shorts = 167M views; format took off Oct 2026
  (https://www.revid.ai/true-story-cartoon-shorts).
- Trywithmark "Create viral stickman videos using Claude": shows Crayon Capital, crayon/stickman BUSINESS stories (JP Morgan,
  Steve Jobs, Anthropic, TSMC, Nvidia, Ozempic, Petrodollar...). Crayon Capital: created 31 Mar 2025, 233K subs, ~17M views,
  only 27 videos (Social Blade); OutlierKit: 258K subs, 19.2M views, 30 videos, avg 640K views/video.
- Why it matters: LONG-FORM + business/finance = high RPM (animation storytelling ~$3-7 RPM, finance higher) + watch hours for YPP.
- WE CAN MAKE IT 100% FREE WITH CODE (tested 29 Nov): tools/samples/crayon_sample.py draws crayon stickmen, buildings and
  $ numbers with PIL; our engine already does voice (Kokoro) + timing. No AI video credits needed.
- -> Candidate E for the 30 Nov proposal (my lead): "crayon stickman" explainers of how famous things were BUILT and what they
  REALLY COST (Burj Khalifa, Palm Jumeirah, Panama Canal, Channel Tunnel, Hoover Dam...), long-form 8-12 min + Shorts cut-downs,
  English, YouTube first + Facebook. Combines Crayon Capital's proven format with Mohamed's QS edge (quantity x rate = cost).

## 2026-11-29 TikTok from Mohamed: Kayan Pink "Part 3 Cry Fi Justice" (live performance of her own song)
- 1 day old: 36.8K likes, 1,361 comments, 3,259 saves, 1,287 shares. Live clip + big word-by-word lyric captions (CapCut), "Part 3".
- Lessons we can use: (1) numbered PARTS make people go back for Part 1/2 and wait for Part 4; (2) saves (9% of likes) come
  from emotional, quotable lines; (3) captions word-by-word. Topic is political/music: not our lane, we stay non-political.

## Discovery 2026-11-29 (nightly scout, read-only, Browser 2)
Scanned: FB Reels feed 26 reels (Page account), TikTok For You ~12 videos (many LIVE items skipped).
Searches: FB video "how it's built", "3D animation engineering", "crayon animation story", "business story animation";
TikTok "how it's built animation" (OK). TikTok "stickman explained" + "AI story series" -> slider CAPTCHA, skipped (not solved).
Process lesson: FB video search returns old, unsorted posts (2011-2021 mostly) = low signal. TikTok search is the best
format radar (shows views + date) but CAPTCHAs after ~2 queries -> do TikTok search FIRST next run, max 2 terms.
Note: TikTok search/feed numbers below are VIEWS (search grid) or likes/comments/saves/shares (feed); FB = reactions/comments/shares.

### Card 1 - SCORE 9/10 - 3D isometric "How a patch of dirt becomes X" / "Where does the water go" cutaways
- Niche: construction / infrastructure explainers. Format: clean low-poly isometric 3D, soil cross-section, step-by-step build,
  one big word on screen per beat, calm VO, 30-60 s, "in YOUR backyard" framing.
- Proof (TikTok search "how it's built animation"): voltrex44 "How Engineers Built The Vessel at Hudson Yards" 1.8M views;
  Outdoor.998 "How do you drive a 50-ton steel pile into the ground?" 1.3M (16 Oct); Hidden By Design "Where does the water go
  when your street floods?" 489K (26 Oct); The Building Box "glass bottom bridge over a canyon in your backyard" 287K (11 Nov),
  "patch of dirt -> farm" 22K, "pond -> oasis" 54K; Danny Diaries "How to build a balcony" 195K (6 Nov); You Build Different
  "strip of dirt -> airport" 53K. FB feed: BuildTangle "What if you built a water tower for your house?" 11K reactions / 650
  shares (5.9%); Ashen Throne "How did ancient China build a canal through a mountain?" 15.5K.
- KEY: many of these channels are weeks old (Oct-Nov 2026) and already at 100K-1.8M = format is exploding now, not saturated yet.
- Make it free? YES (Blender bpy headless tested 29 Nov; PIL isometric frame tested tonight: tools/samples/cutaway_sample.py).
- RPM: education/engineering, est. $4-8 long-form, Shorts low; FB in-stream better than gaming.
- Fit: 10/10 (civil/QS; Dubai angle: storm drains after the 2024 floods, Palm, Metro, desalination; "OUR MATH" cost card).
- Prototype: tools/samples/cutaway_sample_2026-11-29.png ("Where does the water GO when a Dubai street floods?").
  The AED/m figure on it is a placeholder for Mohamed to set from real rates.

### Card 2 - SCORE 7/10 - "Most expensive ___ in UAE" wealth / real-estate hook
- TikTok FYP: amir.kadiev "The most expensive thing in the world" (#uae #AbuDhabi #realestate): 317K likes, 1.9K comments,
  37.3K saves (12%), 16.9K shares (5.3%). Talking/real-footage creator; faceless version = ranking frames + our cost math.
- Make it free? PARTLY (rankings/charts/isometric free; real photos are copyright -> use our own renders/maps).
- RPM: real estate/finance high ($8-15 long-form). Fit: 9/10 (Dubai QS: "what it costs to BUILD vs what it SELLS for").
- Prototype: tools/samples/dubai_cost_ranking_sample_2026-11-29.png (values are TBC placeholders).

### Card 3 - SCORE 6/10 - AI "impossible build" clips (Build in Seconds)
- TikTok FYP: "They built a tiny flying house... and took it over the water!" 58.5K likes, 4.5K saves, 6.8K shares (11.6%).
- Format: 10-20 s AI-generated build fantasy, no VO, caption hook. Free? PARTLY (needs AI video credits). RPM low; fit 6.

### Card 4 - SCORE 5/10 - AI DIY/farming hacks with affiliate link
- FB: ร้านรอบบ้าน (labelled "AI content") "Raise shrimp in a canvas box" 131K reactions / 791 comments / 3.6K shares,
  caption carries a Shopee affiliate link. Money is affiliate, not ads. Free? PARTLY (AI video). Fit low (no UAE affiliate set up).
- Related: Ghibli ASMR Cravings (AI Ghibli-style cooking ASMR) 85.2K reactions / 327 shares. Free? partly. Fit 3.

### Card 5 - SCORE 6/10 - Kids animation "printing money" (Kbaby Designs)
- FB: "Who woulda thought these kids videos would be PRINTING" #youtubeautomation 2.3K reactions / 978 comments / 430 shares (19%).
- Made-for-kids = low RPM + no comments; skip unless nothing else works.

### Tool/meta radar (not formats, but free pipelines to test)
- ReachMora: "free open-source app researched, wrote, animated and edited a full cartoon video by itself, $0" = OpenCode +
  free MiMo V2.6 Flash model + ReachMora skill. Worth a test vs our PIL crayon engine.
- vidIQ "5 most profitable faceless niches 2026" 4.9K reactions / 678 shares (13.8%) - niche-list content shares well.
- Mr. Union "Claude can create animated Reels using code" 6.2K views; Emerge AI "15 lakh views/day infographics with 1 Claude
  command"; Chukwuma Nwokeji "Claude Code + YouTube" 9.6K / 880 shares. Claude-video tutorials keep surfacing = Mohamed's
  own "how I automate it" channel is a later option (Malayalam).
- Other big but not-for-us: The Daily Show politics 173K-267K; Cat Lovers of Bangladesh 274K/13K shares; cooking ASMR
  (Tomahawk 231K likes/18K shares; Cook In Nature 137K) = real footage.

### GTA 6 hooks (separate list)
- Hotline Nights "Nah for real, what did I even do" #gta6 #alligator -> the trailer alligator/Florida-Man memes still pull;
  hook idea: "Every Florida Man moment in the GTA 6 trailers, ranked".
- Infinity Gaming Gamezone #gta6 reel 73K reactions (generic hype edit) -> hype edits still work on FB; we stay with numbers.
- 3D-cutaway crossover: "How Rockstar would BUILD Vice City's Leonida Keys bridge" isometric explainer (uses Card 1 engine).

## Outliers 2026-11-29 (daily learning run, free web only; OutlierKit numbers are its own estimates)
### O1 - SCORE 8/10 - NEW - Geo Map Animations (@GeoMapAnimations) = faceless MAP explainers, long-form
- Age ~0.3 yr (~Aug 2026), 26.6K subs, 12.2M views, 93 videos, avg 131K/video, ~7 uploads/week, ~10:42 long.
  Titles: "Where in the World is [X] BANNED? (2026 Map)", "Who Really LOVES and HATES [country]", "What if [continent] had a Battle Royale".
  Est. $2-3K/mo ads (OutlierKit). https://outlierkit.com/channel/geomapanimations
- Make free? YES: Natural Earth via npm world-atlas + PIL (tested tonight: tools/samples/map_sample.py, 0 credits). Kokoro VO.
- RPM est. $4-8 long-form (geography/education). Fit 8/10: "Where is building CHEAPER than Dubai?", "Which countries Malayalis
  work in (map)", "Every mega-project in the Gulf, mapped", GTA crossover "Every real place in Vice City on a real map".
- Risk: high cadence (7/wk) is the engine of that channel; YT inauthentic rule needs our own data/script, not template slop.
### O2 - SCORE 7/10 - NEW - Animated History (@AnimatedHistoryy) = hand-drawn history, "[NO AI]" in titles
- Age ~1.1 yr, 100K subs, 12.5M views, only 21 videos, avg 593K/video, 11-35 min, est. $4-5K/mo ads.
  https://outlierkit.com/channel/animatedhistoryy . Sister format: Genius History (2 yr, 41K subs, avg 235K) "ENTIRE History of [Country] in N min";
  Historically (1.4M subs, 394M views, "ENTIRE History of ROME" 8M).
- Make free? PARTLY: our crayon engine + map engine can draw it; "[NO AI]" is their selling point -> ours = "drawn by code, voiced by us".
- Fit 7/10: "The ENTIRE history of Dubai / Kerala / the UAE in 12 minutes" = Mohamed's home ground; merges with Candidate E (crayon) + O1 (maps).
### O3 - SCORE 6/10 - Buildenza (AI construction timelapse Shorts) - NOT new (reinforces Discovery Card 1)
- First upload 27 Mar 2026; claims 8.0M views from 5 Shorts, 17K subs by 17 Apr (own promo page, unverified, sells a guide).
  https://itsbuildenza.pages.dev/about . 100% AI video -> needs credits; our Blender/PIL cutaway is the free version.
### O4 - SCORE 4/10 - The Paint Explainer (MS-Paint dark history, 3.3 yr, 2.0M subs, avg 1.9M) - too old for "new outlier", proves
  crude-drawing explainers scale (top: "What dying on every planet would be like" 12M). Morbid topics: low fit.
### O5 - SCORE 3/10 - Stickman 616 (Marvel lore, 19K subs, avg 242K) - IP-dependent; skip. My Craft Animation (Minecraft, 3.6M) - kids; skip.
### Radar 2026-11-29 (tools & money, free reads)
- Imagine_MCP (ImagineArt) is NOW CONNECTED in our sessions: has /explain skill ("infographic, diagram, explainer video"), generate_video,
  generate_speech, captions. Credits-based (prior note: free 100/day). Action: batch may test 1 explainer clip ONLY with Mohamed's OK; never this run.
- HyperFrames by HeyGen (HTML -> video) is in the connector directory (compose, render_video) + open-source skill on GitHub
  (https://github.com/heygen-com/hyperframes). Fit: MEDIUM, overlaps our Remotion pipeline (tested 29 Nov). No action.
- Stewdio (motion graphics by description) new in directory. Fit LOW-MEDIUM. No action.
- YouTube "inauthentic content" rule (renamed from repetitious, Jul 2026) unchanged this week (https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/).
- Facebook: no new global monetization change found; Nigeria-specific rule changes (9 Nov). Creator Fast Track unchanged.
- TikTok median views by visual origin (revid index, 15 Sep 2026): AI-generated 151.7K, animation 121.3K, real-shot 67.3K
  (https://www.revid.ai/blog/best-faceless-youtube-channels) -> animation/AI visuals outperform real footage on TikTok.

## Discovery 2026-11-30 (nightly scout, read-only, Browser 2)
Scanned: TikTok For You 19 videos (likes/comments/saves/shares), FB Reels feed 25 reels (reactions/comments/shares).
Searches (8): TikTok "how it's built 3d animation" -> slider CAPTCHA on the FIRST query (2nd night running; not solved, skipped).
FB video: "stickman explained", "ancient engineering animation", "business story animation", "money explained",
"Malayalam AI video", "Dubai construction explained", "how it's built" (Reels tab too), "GTA 6 trailer 3".
Process lesson: FB "Reels results" tab gives the same old unsorted list -> FB search stays low-signal; the Reels FEED gave the best finds.
Feeds tonight were thin (ads, movie clips); no reel >= 100K except movie/talk-show clips. Cards below qualify mostly on SHARE RATIO.

### Card 1 - SCORE 8/10 - NEW ANGLE - "Ancient engineering that still works" isometric/diorama explainers (+ our QS cost card)
- Niche: ancient tech / engineering history. Format: AI diorama or clean isometric 3D, slow camera, calm VO, 45-90 s,
  hook = "X-year-old system that still beats modern Y". Captions: one line on screen.
- Proof: Forgotten Roots.Official "2,500-year-old aquaculture system ... more protein per sq ft than cattle ranching, under $600"
  13.9K reactions / 259 comments / 2.7K shares (19% share ratio) https://www.facebook.com/reel/998042819689821 ;
  Lazy.Motion "Why these 1,300 year old rice terraces never run dry" (isometric, 1 word on screen) 13.7K / 25 / 307
  https://www.facebook.com/reel/1698887348555978 ; Mystiq Box "Ancient Genius Water Lift" (3D, Apr). Ages not visible in the feed.
- Free? YES for the isometric version (PIL/Blender, same code as the 29 Nov cutaway). Diorama realism = AI credits (partly).
- RPM: mid-high (education/engineering/history). Long-form possible (compilations "10 ancient systems").
- Fit: VERY HIGH. UAE has its own: Al Ain aflaj (UNESCO), wind towers (barjeel), coral-stone houses, Hili tombs. QS twist:
  "what it would cost to build today". Merges with D (cutaways) + maps into ONE "explainer engine".
- Prototype: tools/samples/falaj_sample_2026-11-30.png (cost numbers are PLACEHOLDERS).

### Card 2 - SCORE 8/10 - REINFORCES Card 1 of 29 Nov - Dubai mega-project "construction explained"
- Gyaanprocess "Building The World's Tallest Tower: Burj Khalifa Construction Explained" 109.8K reactions / 150 / 1.4K shares,
  posted 18 Aug 2026 (3.5 months), landscape, AI desert-to-tower visuals. Found via FB search "Dubai construction explained".
- Same lane: SohilAil Sayyad "Dubai Skyline Mega Tower Explained | AI construction timelapse" (May, low numbers).
- Free? partly (isometric yes; photoreal timelapse = AI credits). RPM mid-high. Fit: MAX (Mohamed builds in Dubai).
- Series idea: Burj Khalifa piles, Palm Jumeirah sand, Museum of the Future steel skin, Dubai Metro viaduct, Etihad Rail.

### Card 3 - SCORE 6/10 - Hand-drawn PENCIL stickman self-improvement explainers (landscape) - "Simple, actually"
- "The PERFECT Daily Routine for Self-Improvement (You're Doing It Wrong!)" 11.2K / 37 / 1.6K shares (14%)
  https://www.facebook.com/reel/1806077490658864 . Cream paper, pencil stickmen, arrows, handwritten labels.
- Known style (crayon card E) in a NEW niche (habits/self-improvement, high share). Free: YES (PIL, like crayon_sample.py).
- RPM mid. Fit: medium (not his expertise). Also seen: "Mindset Unlocked - science of habits" (433).

### Card 4 - SCORE 6/10 - Excel shortcut / Excel-app screen tips (save magnets)
- TikTok "MS Tips" (Windows screen-record shortcut) 5.3K likes / 68 / 3,077 SAVES (58%) / 313 shares (5.9%);
  FB "Excel For Freelancers - POS system built in Excel" 695 / 22 / 113.
- Free: YES (screen capture / PIL). RPM HIGH (software/finance/business). Fit HIGH: "Excel tricks for Quantity Surveyors"
  (BOQ, rate analysis, measurement sheets) = his real skill, evergreen, faceless. Low virality proof tonight -> watch.

### Card 5 - SCORE 5/10 - "X vs Y" stickman rapid-fire (Stickman Explains: "ABS vs CBS, tube vs tubeless" 5K / 4 / 36, Jun)
- Free YES. Fit: "Villa vs apartment", "precast vs cast-in-situ", "QS vs civil engineer". Low proof.

### Card 6 - SCORE 4/10 - TikTok lolbrit6 "UK celebrities / royals" 5.8K likes / 4,938 SHARES (86%!) - format not checked
  (feed only). Share-bait anomaly worth one look next run. Low fit.

### Skipped (>= 5% shares but not makeable / not ours): SoulRed_Audi car ambient-light affiliate (TikTok 195K likes, 14.3K shares,
  discount code = product affiliate, needs a car); X-BEE movie clips (FB 66K / 8.4K shares, copyright); Jian Zhang farming
  footage (FB 63.3K / 6K shares, real footage); Netflix / Daily Show clips; LEON ASMR outdoor cooking (TikTok 8.9K / 812).

### Tool/meta radar (comment-gated "Claude makes faceless videos" posts keep appearing in OUR feed = the niche is crowding)
- ReachMora "Make Viral AI Shorts for FREE with Claude Code (Free Shorts Kit)"; Trywithmark "Viral stickman videos using
  Claude + Clippie AI" (418 / 121 comments); Digital Maker AI "34 simple stickman videos. 295,000 subscribers. No face";
  Viral Mentors "Top 5 AI plugins for Claude Code". Signal: stickman + Claude pipelines are being sold as a course -> move fast
  or differentiate (our QS/Dubai angle is the moat).

### GTA 6 hooks (separate list)
- Search "GTA 6 trailer 3": only leak-bait (ANON LIVE "Trailer 3 is close" 681 / 46 shares; WesNemo "HUGE LEAK"). Hook: honest
  "Trailer 3: what we actually know (no leaks)" with date-stamped facts.
- Borrow tonight's winning hook pattern: "Why Vice City's canals never flood" (Lazy.Motion "never run dry") and
  "What it would cost to build [GTA 6 landmark] in real Dubai" (Burj explainer 109.8K + our QS cost card).
- "GTA 6 - Robberies, Cop Chases & Shootouts #6" compilation (673) = gameplay-compilation bait; skip.
