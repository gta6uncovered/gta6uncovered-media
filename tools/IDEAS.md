# GTA6 Uncovered: ideas backlog (rewritten by the daily learning task, keep under 250 lines; full history in git)

## Second-channel candidates (all scored in tools/OPTIONS.md; decision pending with Mohamed)
### A: Malayalam AI-character series "Pravasi Pappan" (Facebook first) - proposal in tools/PROPOSALS.md
- Proof: @naan_babybro AI toddlers 452.9K likes in 1 day; "Dino Mukk" 2.1M IG views; Kerala Police AI-crow 2M community.
- Stack: Claude script -> character stills -> image-to-video (Google Flow 50 credits/day free; paid APIs ~$55-80/mo) ->
  Sarvam Bulbul Malayalam TTS (~Rs 0.80/episode, confirmed 28 Nov) -> ffmpeg captions. Kokoro has no Malayalam.
- Money: FB Content Monetization (invite-only); Creator Fast Track $1,000/mo x3 at 100K followers elsewhere (milestone).
- Risks: AI labels, character consistency, low India/Gulf RPM.
### B: "GTA 6: The Real Cost" as its own channel -> leaning: keep it INSIDE the main channel (one channel compounds faster).
### C: GTA stream-clips page for paid clipping campaigns (separate accounts only)
- OpusClip connector + Pro $29/mo for Twitch; campaigns ~$0.66-1 per 1K views; 1M views/mo ~ $1,000. Never on GTA6 Uncovered.
### Research method (Scott Smith reel): find channels < 100K subs with 1M+ view videos in the last 60 days; copy the
  title TEMPLATE, never the content.

## Archive 26-28 Nov (condensed; full text in git history)
- Applied rules: FB = own-analysis only; TikTok <= 18 s; strongest video at Slot B; big-number/$ hook; 'OUR MATH' card on news.
- Still open: 'Who they were before GTA 6' series; free YT Data API stats script (needs Mohamed's key, 10K units/day free);
  Spanish GTA Shorts test (Kokoro ef_dora/em_alex); pre-draft PASS/FAIL checklist in engine.py; price/wallet series
  ("GTA 6 costs you $X per hour played").
- Tools noted: Kapwing Claude skills for YouTubers (/packaging, /upload-pack - port checklists, read only); AI Producer by
  OpusClip (only for C); YT Shorts originality rule 1 Oct 2026 (re-uploads/narration of on-screen action = not original).
- Scan winners seen before Mohamed sent them (filed wrongly as GTA hooks): ATM explainer 2.9M, AI animal story 2.4M,
  underground house 2.8M, e-waste gold 582K. See MISSES.md.

## Calendar
- 1B Followers Summit AI Film Award: SKIPPED 2026. Next edition ~late Sep 2027: start story Oct 2027.

## Mohamed's reels 29 Nov (condensed; formats now in OPTIONS.md)
- Vibedirector "Claude + Roblox = $517/day": OpenArt promo, kids audience, NOT for us. Useful: AI video via connectors
  (OpenArt MCP 40 trial credits; ImagineArt Imagine MCP now connected, credits-based).
- 3D "how it's built" construction explainers (Hidden Home biogas 207K / 14K shares; landslide 32.5K) -> option D.
  Blender headless works (pip bpy, Eevee 1080x1920 frame tested 29 Nov).
- Crayon/stickman business explainers (Crayon Capital: created 31 Mar 2025, 233-266K subs, 27-30 videos, avg 640-704K)
  and Ricks Clips true-story cartoons (15 Shorts = 167M) -> options E and I. crayon_sample.py draws it free.
- Kayan Pink "Part 3": numbered Parts pull viewers back; word-by-word captions. Music/politics: not our lane.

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

## Outliers 2026-11-30 (daily learning run, free web only; OutlierKit/Branzly numbers are their own estimates)
### O6 - SCORE 8/10 - NEW - Casual Finance (@CasuallyFinance) = narrated MONEY/housing "video essays", long-form
- Age ~1.3 yr (Jul 2025, Branzly), 433K subs, 32.9M views, 218 videos, avg ~151K/video, ~12:46 long, 87% long-form.
  Top: "The New American Housing Crisis Has Landed" 2.4M; "Brace For Impact." 2.0M; "The SpaceX IPO... It's Worse Than You
  Think" 1.7M. Stock footage + motion-graphic charts + VO. Est. $4-6K/mo ads, $6-19K incl. sponsors.
  https://outlierkit.com/channel/casuallyfinance (updated 7 Nov 2026); https://www.branzly.com/youtube-insights/fastest-growing-faceless-youtube-channels
- Make free? YES: charts/cards in PIL (prototype tools/samples/money_essay_sample_2026-11-30.png), Kokoro VO, no stock footage needed.
- RPM: finance/real-estate long-form $8-15 (highest of all our options). Fit 9/10: "Dubai's property boom: what it COSTS to build
  vs what you PAY" = Mohamed's QS edge no finance channel has. Risk: generic "stock footage + VO" = inauthentic-content target;
  ours must carry real QS rates and own charts. Overlaps option K (UAE rankings) -> could be K's long-form version.
### O7 - SCORE 6/10 - Explainer Chris (@explainerchris) = tech explainers, created Mar 2026, 69.5K subs, ~154K per recent
  upload (Branzly). Format not verified (Social Blade fetch failed). Re-check next run.
### O8 - SCORE 5/10 - Eero Alvar (tech, Mar 2026, 21.3K, ~104K/upload); Sora's Treehouse Study (education, Oct 2025, 28.5K,
  ~105K/upload); Ryoga (fitness, Aug 2026, 47.9K, ~949K/upload). Young and fast, formats unverified; low fit except education.
### O9 - SCORE 3/10 - RCO Animations stickman Shorts (13M subs, est. $3.4K/mo - Shorts pay little); unnamed AI-stickman
  channel "90K subs in 3 months" (affiliate promo, unverified). Proves stickman reach, not money. Covered by option E.
### Radar 2026-11-30 (tools & money, free reads)
- RISK (new): AI-channel demonetization wave. i10x (28 Nov) analysed 25 TeamYouTube replies: channels suspended for
  "inauthentic content" (template AI). Appeal 7 days if scheduled / 21 days if suspended; reapply after 90 days; YPP bar
  doubles 1 Feb 2027 (1K subs + 8K watch hours or 20M Shorts views/90 days).
  https://i10x.ai/news/youtube-demonetized-ai-channels-appeal-deadlines-2027-rules . Action: every second-channel video must
  carry own data + own visuals; no template slop; keep an appeal note ready.
- OpenMontage (free, open source, Python+Node): full research->script->scene plan->render pipeline for Claude; $0 test path.
  Fit MEDIUM-HIGH (could replace parts of our engine). Action: batch run reads repo (read only) when Mohamed picks a channel.
  Source: https://hyperautomationlabs.co/blog/free-claude-skills-video-3d-tested-hyperframes-remotion-blender-mcp (10 Nov).
  Same page: Blender MCP + "Anatomy" exploded-view diagrams skill (free) = fits option D cutaways.
- Connectors: HyperFrames (HeyGen), Stewdio, Motion still in directory, not installed; no new free analytics connector.
- Facebook: no new monetization change (Creator Fast Track unchanged). vidIQ balance 5 (renews 20 Dec), 0 spent today.

## Discovery 2026-12-01 (nightly scout, read-only, Browser 2)
Scanned: FB Reels feed 25 reels (feed is now on Mohamed's PERSONAL profile, Malayalam UI, not the Page), TikTok For You 22 videos.
Searches (8, FB video): "3d animation engineering", "crayon animation story", "cartoon true story", "AI story series",
"Google Flow AI video", "history explained animation", "faceless channel results", "how it works engineering".
TikTok search skipped (CAPTCHA 2 nights running, per MISSES.md). FB search again low-signal (old/unsorted); feeds gave the finds.
Process: JS reader on FB Reels (caption + counts) and TikTok (data-e2e like/comment/share-count) now works = 25 reels in ~3 min.

### Card 1 - SCORE 7/10 - NEW NICHE - "Learn Arabic" word/phrase cards for UAE expats -> "Dubai Site Arabic" (Malayalam + English)
- Proof: TikTok 3arabian "Would you enjoy learning Arabic through songs?" 14.7K likes / 205 comments / 2,971 shares (20% share
  ratio) in a Dubai-located For You feed. Language-learning cards are classic SAVE + SHARE bait (people send them to friends).
- Format: 15-30 s vertical. One word or phrase per card: big Arabic script, transliteration, meaning; voice says it twice; one
  example sentence. Series counter ("word 7 of 30") = binge + follow reason.
- Our version: "Dubai SITE Arabic" for Malayali/Indian site staff and engineers: hadeed (steel), ismint (cement), khurasana
  (concrete), sabbak (plumber), "yalla" ... + "Gulf Arabic for Malayalis" (Arabic -> Malayalam). UAE National Day (2 Dec) timing.
- Free? YES: PIL + raqm + Noto Arabic/Malayalam fonts (now in tools/fonts) + free TTS (Arabic voice needs checking).
- RPM: low-mid on Shorts, but HUGE underserved audience (~3.5M Indians in UAE, ~1M+ Malayalis) and a natural path to a paid PDF
  "300 site Arabic words" (digital product) = money that does not need YPP. Fit: VERY HIGH (Dubai + Malayali + site QS).
- Risk: translations must be right (Mohamed or an Arabic-speaking colleague checks each batch of 10). Not proof of 100K yet.
- Prototype: tools/samples/site_arabic_sample_2026-12-01.png (script: site_arabic_sample.py). DRAFT words.

### Card 2 - SCORE 6/10 - REINFORCES explainer engine (D) - "How It Works" 3D machine explainers (Build It US)
- Build It US "That tiny propeller on a helicopter's tail doesn't push it forward #HowItWorks #engineering" 14.5K / 172 / 791
  shares (5.5%) https://www.facebook.com/reel/1472615854970124 . Clean 3D, one fact-twist hook ("doesn't do what you think").
- Also: CiviL Engineers "Great building 3D animation video" 1.5K / 19 / 356 shares (23%, Dec 2025); LifeAda "Servo Motor Basics
  With 3D Animation" 2.6K / 66; reality collapsed (AI) "Why Don't Air Defense Bullets Fall on People Below?" 4.3K / 79.
- Free: YES (Blender/PIL). RPM mid-high. Fit HIGH. Hook pattern to steal: "That X on a Y doesn't do what you think".

### Card 3 - SCORE 6/10 - AI first-person "survival vlog" comedy series (zombie wall)
- TikTok "Oliver": "Found a wall high enough that the zombies can't reach us, so naturally we've started throwing eggs at their
  heads..." 245.8K likes / 652 comments / 35.3K shares (14%). AI-generated POV vlog, absurd-calm narrator, episodic.
- Free? partly (Google Flow free credits ~ a few clips/day). RPM low-mid (entertainment). Fit: medium -> could be a Pravasi
  Pappan episode type ("labour camp vs zombies"). Not checked: age, how many parts.

### Card 4 - SCORE 5/10 - Doodle "Part N" money/history story series (Doodlebug)
- "Part 2 | Everyone Called Him an Idiot He Got Richer Every Time" 8.9K / 164 / 146 (Aug); "Part 1 | History's Most Disturbing
  Experiments" 5.6K / 85 / 148 (Jul). Same lane as crayon card E. Crayon Capital is now posting on FB too ("The Orphan Who Built a
  Car Giant", BYD founder, 26 Nov, counts hidden) -> the crayon-business-story lane is getting crowded on FB.
- Free YES. Fit medium. "Part N" cliffhanger titles are the trick to copy.

### Card 5 - SCORE 5/10 - AI anime "discipline/control" quote edits (TGBL - The Growth Beyond Limits, FB, labelled AI content)
- 3 reels in one feed: 48.4K / 314 / 3.5K shares (7.2%); 6.2K / 52 / 608 (9.8%); 4.7K / 56 / 422 (9%). Consistent share ratio.
- Free partly (AI anime stills + PIL text + music). RPM low (motivation). Fit low. Watch only.

### Card 6 - SCORE 4/10 - Faceless hands-only recipes (biggest numbers tonight, not makeable with code)
- TikTok By Vita "Crispy Chicken Lettuce Wrap" 1.2M likes / 222.5K shares (18%); TagesRezept steak 3.5M / 328.5K shares (9%).
- Needs real filming in a kitchen -> "no" for code. Only if Mohamed wants "Kerala bachelor-room recipes in Dubai" filmed on phone.

### Skipped: Amparo Santos momlife 439.3K / 185.9K shares (42%, share-bait, no fit); Quran recitation 888.6K / 25.6K (not our lane);
  Afrobysara afro-house songs 222.8K / 8.1K (music); Hindi Ka Mabitin drama 29.1K / 1.9K (clip channel); movie clips (copyright);
  Richest Info "100 Famous People Ranked By IQ" (ranking-list format, counts hidden) -> try a "ranked" list once in the engine.

### Tool/meta radar
- Kallaway Marketing "turn Claude into an expert-level storyteller (paste in a set of videos...)"; Professor Glitch "AI employee";
  Isaac "#youtubeautomation still sleeping on this in 2026"; MarketerHub Google Flow prompts incl. "futuristic Dubai billboards,
  miniature worker scenes" 862 / 115 shares; Maneesh Tech "Forget Google Flow - 30-min AI video from text" (Hindi) 1,025 / 46.
- TikTok "1 Billion Followers Summit: submit your AI film by 5 December" (sponsored) = AI film contest, 4 days left. FYI only.

### GTA 6 hooks (separate list)
- Steal Build It US hook: "That tiny tail rotor on GTA helicopters doesn't push them forward - here's what it does".
- UAE National Day (2 Dec, Dubai TikTok 8.5K / 526): "GTA 6 map vs the UAE - how big is Leonida really?" (date-stamped facts).
- Ranked-list format: "Every GTA protagonist ranked by how long they'd last on a Dubai building site".
- Zombie-wall POV: "Vice City NPCs in GTA 6 when you throw eggs at them" (only with real trailer facts, no fake leaks).
