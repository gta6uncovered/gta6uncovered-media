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

## Discovery 2026-11-29 (condensed 1 Dec; full text in git history)
- Card 1 (9/10) 3D isometric "how it's built" cutaways: voltrex44 Vessel 1.8M, Outdoor.998 pile driving 1.3M, Hidden By Design
  street flood 489K; many channels weeks old. Free: PIL/Blender (tools/samples/cutaway_sample.py). Fit 10/10 -> option D.
- Card 2 (7/10) "Most expensive ___ in UAE" (amir.kadiev 317K likes, 5.3% shares) -> dubai_cost_ranking_sample.py.
- Cards 3-5 (5-6/10): AI impossible builds (needs credits), AI DIY + affiliate, kids "printing money" (low RPM). Parked.
- Tools: ReachMora free cartoon pipeline (OpenCode + MiMo) worth a test vs PIL crayon; Claude-video tutorials keep surfacing.
- GTA hooks: Florida Man ranked; "How Rockstar would BUILD the Leonida Keys bridge" (cutaway engine).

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
### O3-O5 (3-6/10, condensed): Buildenza AI construction Shorts (needs credits; our cutaway = free version); The Paint
  Explainer (old, proves crude drawings scale); Stickman 616 / My Craft (IP/kids, skip).
### Radar 2026-11-29 (condensed): Imagine_MCP connected (credits; never without OK); HyperFrames + Stewdio in directory (no action);
  YT inauthentic rule unchanged; revid index: TikTok median AI 151.7K / animation 121.3K / real-shot 67.3K views.

## Discovery 2026-11-30 (condensed 2 Dec; full text in git history)
- Card 1 (8/10) ancient engineering that still works (Forgotten Roots 13.9K / 2.7K shares 19%; Lazy.Motion terraces 13.7K) -> option H,
  prototype tools/samples/falaj_sample_2026-11-30.png. Card 2 (8/10) Dubai mega-project explainers (Gyaanprocess Burj 109.8K) -> D / Hidden Build.
- Card 3 (6) pencil-stickman self-improvement (14% shares); Card 4 (6) Excel tips for QS (58% saves); Card 5 (5) "X vs Y" stickman;
  Card 6 (4) lolbrit6 royals 86% shares (unchecked). Skipped: car affiliate, movie clips, farming footage.
- Meta: comment-gated "Claude makes faceless stickman videos" courses are crowding the feed -> our QS/Dubai angle is the moat.
- GTA hooks: honest "Trailer 3: what we know"; "Why Vice City's canals never flood"; "cost to build [landmark] in real Dubai".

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

## Outliers 2026-12-01 (daily learning run, free web only; OutlierKit/Branzly/vidIQ numbers are their own estimates)
### O10 - SCORE 7/10 - NEW (ESCALATED) - Malayalam "how it's made / how it's built" explainers -> our version: QS explains Dubai builds in Malayalam
- Proof: factory digest Malayalam (@factorydigest): 661K subs, 223M views, 327 videos (~683K avg), Shorts 7-8M each ("how sparklers /
  Lays / pencils / shawarma are made"). NOT new (2021), but STALLED: 0 uploads in last 28 days, growth +18K/mo (Feb) -> +4K (Oct),
  still ~92K views/day on old videos = demand with no active supplier. vidIQ stats 19 Nov: https://vidiq.com/youtube-stats/channel/@factorydigest/index.md
- Our version: "ബുർജ് ഖലീഫയുടെ അടിത്തറ" style Shorts: Dubai/Kerala builds (Burj piles, Metro tunnels, Kochi Metro, Vizhinjam port,
  desalination) cut-away + Malayalam VO + one QS cost card. Same engine as D (cutaway) + Malayalam font already in tools/fonts.
- Free? YES visuals (PIL/Blender). VO: Sarvam Bulbul Malayalam ~Rs 0.80/ep (or Mohamed's own voice = strongest "authentic" signal).
- RPM: Malayalam low ($0.3-1 Shorts/long est.), BUT FB in-stream + Kerala/Gulf audience; Mohamed is the ideal narrator. Fit 10/10.
- Prototype: tools/samples/malayalam_howbuilt_sample_2026-12-01.png (Malayalam wording DRAFT, cost placeholder).
### O11 - SCORE 5/10 - NEW - Ryoga (@ryoga.training) = templated fitness tutorials, long-form (~5:39)
- Age ~0.2 yr (Aug 2026), 60.9K subs, 9.3M views, 10 videos, avg ~935K (one 7.1M hit: "How To Force Your Skinny Arms To Grow").
  Est. $3-4K/mo ads (OutlierKit, 30 Oct). Title formula "How To Force Your [X] To Grow" = steal the PATTERN for D:
  "How Dubai Forces Water Out of the Sea", "How Engineers Force a Tower to Stand on Sand". Fitness itself: no fit, skip.
  https://outlierkit.com/channel/ryoga-training ; Branzly list 6 Nov.
### O12 - SCORE 3/10 - Bandar Apna Dost (Indian AI monkey Shorts, 2.07B views, est. $4.25M/yr, Kapwing via IBTimes 30 Dec 2025) - old
  news, pure AI slop = exactly the type YouTube is purging now. Proof the Indian AI-character lane pays; also the risk (see A).
### Checked, nothing new: Branzly list (Codist, POV PC BUILD older than 18 months), becomeviral case studies (old channels), gen.pro Nov
  niches (no channel data), Rohit Milan Malayalam-film-as-anime (Midjourney + Seedance, Jul 2026, no numbers; Instagram only).
### Radar 2026-12-01 (tools & money, free reads)
- No new Claude video skill/connector this week beyond known HyperFrames, Stewdio, Remotion (plugin installed here), Picsart Media
  Studio + Motion (seen in registry today; both paid apps; no action).
- Google Flow: free tier still advertised (wavespeed pricing page 2026); unchanged for A.
- YouTube: AI "slop" purge continues (Google spam system: 130K channels terminated in 6 months, fstoppers; 16 AI channels / 35M subs
  removed, IBTimes UK). Nothing newer than our 30 Nov risk note. Rule = own data + own visuals + own voice.
- Facebook: no new global change; Creator Fast Track (Mar 2026) + "rewarding original creators" (Mar 2026) still the rules.
### GTA 6 hooks (separate list)
- "How Rockstar FORCED Vice City onto a swamp" (Ryoga title pattern + Florida geology, real facts only).


## Outliers 2026-12-02 (daily learning run, free web only; OutlierKit / taletok / Branzly / vidIQ numbers are their own estimates)
### O13 - SCORE 7/10 - NEW (ESCALATED) - "Ball-head 3D cartoon" explainer Shorts (Zack D Films family) -> Hidden Build "Why do builders...?"
- Zeck Felms: created Feb 2025, 1.22M subs, 1.05B views, 315 videos = ~3.3M avg/video. NYKentertain: Apr 2025, 871K subs, 1.53B views,
  401 videos = ~3.8M avg. (taletok.io list, counts taken 11 Oct 2026). Creator video "Viral cartoon Shorts using ONLY Claude": a 3D
  cartoon channel did ~75M views in 7 days, 22 of 40 Shorts > 1M (but only ~$0.13 per 1K on Shorts).
- Formula they all share: impossible claim -> escalation -> laugh beat -> "You see..." explanation -> last line flips the first.
  Look: ball head with drawn face, bean body, stick limbs, ONE big word on screen, camera always moving.
- Free? YES (PIL fake-3D shading today; Blender via pip bpy = upgrade, not installed yet). Same story engine as option I (Ricks Clips).
- RPM: LOW on YT Shorts; better on FB Reels and as a hook into Hidden Build long-forms. Fit: HIGH if every episode is a site fact
  ("Why Dubai pours concrete at 2 a.m.", "Why cranes never fall in a shamal", "Why Burj Khalifa sways").
- Prototype: tools/samples/ballhead_3d_sample_2026-12-02.png (facts DRAFT). Option I upgraded 6 -> 7 because it now plugs into Hidden Build.
### O14 - SCORE 6/10 - EverythingProfessor (Jan 2025, 677K subs, 53.7M views, 93 videos = ~577K avg) + Mack (May 2026, 89.5K, 103 videos,
  ~115K avg) = stickman explainers (taletok, 11 Oct counts). Confirms option E again; nothing new to build.
### O15 - SCORE 5/10 - Axen (@AxenCool) = "how did ancient humans..." stick-figure long-form (~8 min). OutlierKit (23 Jul): 0.2 yr, 11 videos,
  avg 443K, top 2.9M. BUT creatordb (1 Dec): best video of the last 60 days only 20K, 66K subs = the "ancient humans" lane (Ink Explainer,
  Mohamed 2 Dec) is saturating fast. Do not copy topic; copy the question-title pattern only ("What did X do all day before Y?").
### O16 - SCORE 4/10 - Mallu Explainer (Malayalam story/explainers, 2020, 1.73M subs, +10-20K/month, Oct 10M views, latest 204K in 3.7 days;
  vidIQ 2 Dec). Old channel, but proves Malayalam explainer demand is alive and growing (supports O10).
### Checked, nothing new: miraflow Apr 2026 list (old giants), Medieval Times Discovered (AI history, 2025, ~15M views, old news),
  Branzly list (same names as 30 Nov), Practical Engineering (old).
### Radar 2026-12-02 (tools & money, free reads)
- YouTube (eMarketer, undated 2026): besides the Feb 2027 entry bar (8K h or 20M Shorts/90 d), Shorts payouts reportedly need 10M qualified
  Shorts views per rolling 90 days to KEEP earning. If true, Shorts-only income is out of reach for us -> long-form (Hidden Build) + FB.
  Unverified effective date; check YouTube Help before acting.
- Claude video skills: Jack Roberts "Claude Video 2.0" free motion-graphics skill (27 Oct, optional Higgsfield connector = paid);
  HyperFrames (HeyGen) skills incl. "remotion-to-hyperframes"; Higgsfield skill for animated websites. No action: Remotion already covers it.
- Registry: Stewdio, Picsart Media Studio, Motion (paid); nothing new free. Facebook: no new rule since Mar 2026 (Fast Track, originality).

## Discovery 2026-12-03 (nightly scout, read-only, Browser 1, ~20 min)
Scanned: FB Reels feed 28 reels (personal profile, Malayalam UI), TikTok For You 22 videos (Dubai/UAE feed, Eid Al Etihad ads).
Searches (8 + 1, FB video): "how it's built", "construction explained", "stickman explained", "business story animation",
"AI animation channel", "Claude video", "Malayalam AI video", "satisfying build", + "GTA 6" (0 results with counts).
TikTok search skipped (CAPTCHA rule in MISSES.md). FB video search low-signal again (old/unsorted, mostly < 10K); feeds gave the finds.
Process note: reader functions must be re-defined after each navigate; one JS call per reel (read + next) is reliable, a long in-page loop is not.

### Card 1 - SCORE 7/10 - NEW (ESCALATED) - Sad ball-head "relatable feelings" cartoon reels -> "Pravasi feelings" (Gulf expat life)
- Proof: FB creator Oumy Sanctuary (286K followers): "How many people are smiling right now just to avoid explaining why they are
  crying?" 550K reactions / 7.2K comments / 68K shares; another (caption only an emoji) 772K / 9.8K / 86K shares. Share ratio 11-12%,
  each reel 2-3x the page's followers = the feed is pushing it. Age not shown on the reel page.
- Format: ONE still-ish 2D cartoon (ball head, big teary eyes, dark night room, phone glow), slow zoom, sad piano/lofi, 7-15 s.
  Caption = a feeling + a question to the viewer ("Be honest: ..."). No voice. People share it to say "this is me".
- Our version (original setting, not a copy): the pravasi (Gulf expat) life: labour-camp bunk, smiling on the video call so Amma
  doesn't worry, salary day = sending it all home, missing Onam/Eid, the last night before flying back. English line + Malayalam line.
  ~1M+ Malayalis in the UAE, ~3.5M Indians = a huge audience that shares this kind of thing on WhatsApp/FB.
- Free? YES (PIL frame + slow zoom in our engine, free music library). 1 reel = 1 frame + 1 line, 10 minutes each.
- RPM: low-mid (FB Reels / Shorts; emotional, not "advertiser premium"), but share-driven reach could feed Hidden Build / a Malayalam page.
- Fit: HIGH (Malayali, lives the Dubai expat life, can write the lines himself = authentic, not AI slop).
- Prototype: tools/samples/pravasi_feelings_sample_2026-12-03.png (Malayalam line DRAFT).
### Card 2 - SCORE 6/10 - AI realistic drama "riches reveal" stories with a DUBAI hook
- TikTok @tales.by.emmy5 "HER FAMILY REJECTED HER HUSBAND FOR COMING HOME POOR. THEN THE BANK MANAGER ARRIVED AND BOWED!" (he "returned
  from Dubai with nothing but a torn bag") 278K likes / 3.8K comments / 6.3K shares / 35.7K saves; labelled AI-generated, made with CapCut.
  Same family on FB: "Ai movie's" (AI label) "From underpaid head chef to owner of her ex-boss's venue" 44.6K / 2.5K shares;
  Elio & Naya AI couple "First week of marriage" 146.9K.
- Format: realistic AI video, 1-3 min, ALL-CAPS twist title, humiliation -> reveal -> justice. Free? PARTLY (Google Flow free tier,
  limited clips/day; our PIL engine cannot do photoreal). RPM mid on FB. Fit: MEDIUM-HIGH if told as "Gulf returnee" Malayali stories.
  Risk: the AI-slop purge; needs our own scripts + voice. Not escalated (cannot make free at quality).
### Card 3 - SCORE 6/10 - Stickman comedy stories (coloured stickmen, real backgrounds) - confirms option E/I
- FB Stickman Masti (144K followers): "THE TRAFFIC POLICE OFFICER SAVED HIS LIFE" 544K / 6.6K / 16K shares. 2D stickmen with clothes,
  photo-like city background, 1 joke per reel. Free? YES. Nothing new to build: our stickman engine covers it.
### Card 4 - SCORE 5/10 - Islamic anime stories, long (9 min)
- TikTok Qabas Anime "The Prophet Lut & The City Turned Upside Down | Islamic Anime Story" 139K likes / 11.3K shares / 21.6K saves, 9:09 long,
  hook subtitle "What would you do...". AI anime look. Huge UAE audience (Islamic reminders also 256K / 23.6K shares in the same feed).
  Free? PARTLY. Fit: low-medium (religious accuracy needs a scholar; not Mohamed's lane). Logged, not pursued.
### Card 5 - SCORE 5/10 - Civil-engineering AI explainers with very high share ratio (small but on-target)
- FB Arccell Construction (AI label) "Retaining Wall Foundation Explained" 6K / 635 shares (10.6%), Sep 2026. Engineers SHARE these
  to colleagues. Supports Hidden Build / option D; proof still small. FB "Stickman Explains" rapid-fire "X vs Y" (bike jargon) ~5K.
### Card 6 - SCORE 5/10 - Expert-talk clips with timestamped chapters (money mechanic: share/save bait for AI audiences)
- FB clips of Anthropic / AI-lab engineer talks re-posted with chapter timestamps (Viet Nguyen AI 4.5K / 1.4K shares = 31%;
  Phan Dong Giang 7.3K / 2.3K shares = 31%; Marktalksai 4.1K / 1.4K comments = comment-keyword funnel). Copyright risk for
  re-uploading other people's talks; our version = our own Claude workflow screen recordings + chapters. Not escalated.
### Card 7 - SCORE 4/10 - "Office CCTV" pet meme (biggest share ratio seen: 44%)
- TikTok qihuomx: phone filming an office CCTV screen of a dog lounging in an office chair next to an employee, 12 s: 7M likes /
  15.1K comments / 3.1M shares / 278K saves. "Send to your coworker" humour. Free? NO (real or AI video). Lesson only: workplace
  in-jokes get sent to colleagues -> site-office in-jokes for Hidden Build ("the QS on valuation day").
### Seen, not makeable / low fit: Hell's Kitchen clips (1.5M, 123K), fishing (5.8M / 267K shares), garden eating (CookingwithSammy
  1.8M / 314K shares), AI garden (Cheful 103K, AI label), scenery (Swiss 145K, sunset 451K, aurora 848K / 173K shares),
  car edits (BMW 1.1M, Supra 919K), poetry (182K), hotel view (310K / 10K shares).
  CAUTION: FB Hippodupac reel claims "Warren Buffett is dead" (10.6K / 907 shares) = UNVERIFIED; do not repeat it in any of our content.
### GTA 6 hooks (separate list)
- FB video search "GTA 6": nothing with counts tonight. TikTok feed: FiveM "realistic graphics" street clip (small).
- Hook: "Is this GTA 6 or real Miami?" side-by-side guess, answer at the end (fits PSYCHOLOGY rule "guess before I say it").
- Hook: "What a Vice City traffic ticket would really cost" (Stickman Masti traffic-cop story beat + our Real Cost math).
- Our "GTA 6: The Real Cost, Part 1" showed up in the Page's own For You feed (0 likes, own account view; not a signal).

## Discovery 2026-12-03 evening (nightly scout, read-only, Browser 1, ~20 min, 21:45 UAE)
Scanned: FB Reels feed 28 reels (Malayalam UI), TikTok For You 20 videos (the Page's feed: UAE National Day / ads heavy, low signal).
FB video searches (8 + GTA): "money explained animation", "3D animation engineering", "crayon animation story", "cartoon true story",
"AI story series" (read blocked by a tool privacy filter), "Google Flow AI video", "history explained animation", "Dubai construction", "GTA 6".
TikTok search skipped (CAPTCHA rule). FB search low-signal again (best 15.8K "Harmonica Gun 3D explained", Hidden Vault); the feed gave the finds.
Process note: FB "next reel" = click the down arrow at (1497,424); counts = aria-labels "ലൈക്ക്, N പ്രതികരണങ്ങൾ / Share, N shares".
TikTok: the arrow button is aria-label "Go to next video" (JS .click() works); only the active video renders counts.

### Card 1 - SCORE 7/10 - NEW (ESCALATED) - "Insider trick exposed" by a calm suited cartoon animal -> "The Quiet Camel" (Dubai property/construction tricks by a QS)
- Proof: FB Quiet Wolf (AI label, made with Higgsfield): "OIL CHANGE SCAM (3000 miles isn't true)" 60.3K reactions / 1.7K comments / 6.2K shares (10%);
  "evolve quietly until you're the wolf" 12.4K / 1.3K shares (10%); "Two years building the perfect product. Nobody bought it" 21.4K / 875.
  Same family: Hollow's Bar "They charge you more on purpose" (pricing-psychology podcast clip + cartoon-wolf reaction) 50.8K / 1.1K / 10K shares (20%).
  Three creators/reels in one 28-reel scroll = the feed is pushing this lane right now. Ages not shown.
- Format: black 9:16 frame, huge white title "<THING> SCAM", bracket subtitle "( 3000 miles isn't true )", a 16:9 cartoon panel of a calm,
  half-lidded animal in a pinstripe suit, white subtitle pills ("watch this"), deep calm voice, 30-60 s. Tone = "I'm telling you what they won't".
- Money mechanics: caption links a FREE GUIDE (lead magnet: "The 7 levers they use on all of us") + an AFFILIATE link (Higgsfield ?fpr=).
- Our version (original character, not the wolf): "The Quiet Camel", a QS in a suit + white hard hat exposing Dubai property / construction tricks:
  "sea view" = a sliver from one window; "service charge" creep; "free" DLD fee offers baked into price; snagging list before handover;
  variation orders = where contractors make profit; "luxury finishes" spec vs what is installed; plot-to-built-up ratio. Ends: "Comment CHECK and I'll send the checklist".
- Free? PARTLY-YES: static PIL character + slow zoom + blink + caption pills + free TTS in our engine (Higgsfield-quality motion is not free).
- RPM: MID-HIGH (real estate / money audience; Dubai property buyers are advertiser-premium). Lead magnet -> later a paid "snagging/buying checklist" PDF.
- Fit: VERY HIGH (QS insider knowledge = authority nobody else in this lane has; Dubai). Risk: never name a developer, say "trick" not "scam", facts checked.
- Prototype: tools/samples/insider_trick_sample_2026-12-03.png (+ .py).
### Card 2 - SCORE 6/10 - CAPABILITY RADAR: Claude Code AI-video skill packs (free open-weights) + comment-keyword funnels
- FB Abhishek: "Comment DIRECTOR": open-source Higgsfield inside Claude Code, 37 free skills, /video-director writes story, makes shots with FLUX / LTX / Wan,
  adds voice, music, captions, cuts a finished video. 112 reactions / 186 comments (comments > reactions = the funnel works). Guide on Notion.
- FB Faceless Launchpad: "Comment FERN": Higgsfield "Mannequin" skill: Claude Code makes full 3D faceless-channel videos with consistent characters. 34 / 24 comments.
- FB Viral Mentors: "Comment YOUTUBE": Claude does scripts, marks cuts, schedules via Postiz. 80 / 56 comments.
- Free? PARTLY: open-weights LTX/Wan need a GPU (our cloud box has none; Mohamed's PC GPU unknown). Worth a learning-run check of the repo. Not escalated.
### Card 3 - SCORE 6/10 - One-fact origin explainers (share bait) - confirms the "how it works one-fact twist" term
- FB Endel Nunez Liriano "Why do ships measure speed in knots? It started with a real rope full of knots, a sand timer..." 10.7K / 81 / 1.1K shares (10%).
- FB Learn Earn Japanese adze (Naguri) wood finish 3.9K / 74; Mildly Elsewhere "What if you dug a hole in a mountain?" (3D) 886. Hidden Build covers this.
### Card 4 - SCORE 5/10 - December "Wrapped" trend (seasonal, ~3 weeks of life)
- FB Roi In Marketing "Spotify has the best marketing in the world and your feed is proof"; Nikhil Promptcraft "ChatGPT WRAPPED is insane... Comment 2026" funnel.
- Use: "GTA 6 Wrapped: week 1 in numbers" card set (see GTA hooks) and "Dubai construction 2026 Wrapped" for Hidden Build. Free: YES (PIL cards).
### Card 5 - SCORE 4/10 - Money mechanic: low-ticket PDFs
- FB Brad Lea "A company did $4 million a month selling $7 PDFs of information anyone could find online" 2.2K / 225 / 273 shares (12%).
- Lesson: our free-guide lead magnet (Card 1) can later become a $7 "Dubai off-plan buyer's QS checklist". Needs Mohamed's yes before selling anything.
### Seen, not makeable / low fit
- TikTok: Sheikh Sudais recitation 1.5M / 35.9K shares / 137K saves; UAE National Day (Eid Al Etihad 55) air-show 35.3K and "Alhamdulillah for UAE" 32.6K;
  МультВайб cartoon-history trivia ("Tom and Jerry is 85 years old") 38K / 4.2K shares / 6.5K saves (cartoon trivia, copyright-heavy);
  It's Me Anis 2M likes / 22.8K shares (hashtags only); luxurysouq "Look rich or be wealthy?" 6.5K; 58-min 4K Downtown Dubai walk (Vista) 3.4K / 448 saves.
- FB: BuzzFeed UK movie quote 35.9K / 3.3K shares; Craig Valentine speech tip 16.3K / 590; Malayalam/Tamil cinema clips 10K; Malayalam WhatsApp-sales tip (KelvirnWong, AI) 2.2K.
### GTA 6 hooks (separate list)
- FB Skill Games "The GTA 6 mission that plays like a full movie" (locker-bag deal, buyer is a cop, hospital escape, motel night) - long mission recap posts are running.
- Hook: "GTA 6 WRAPPED: your first week in Vice City" (hours played, money, sales) - December Wrapped trend, PIL cards.
- Hook (Quiet-Camel style, ties to Real Cost): "The Vice City SEA VIEW trick: the $2M 'ocean view' condo in GTA 6 would really cost..."
- Our own "PS5 40M vs Xbox 13M" video appeared in the Page's TikTok For You (0 likes, own view; not a signal).
