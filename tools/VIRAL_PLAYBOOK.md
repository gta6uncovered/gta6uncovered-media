# Viral Playbook (research 29 Nov 2026)

Sources studied: 9 reels/videos Mohamed sent + Hackers pedia (YouTube, 113K subs, Malayalam AI/tech) + Claude-creator channels + 2026 hook/retention studies.

## What the viral ones had in common
| Video | Numbers | Format | Why it spread |
|---|---|---|---|
| "Desi Batman" (IG sujaljaiswar) | 1.6M likes, 12.7K comments in 2 days; episode ~10 of a series; brand tag E-Motorad | Cinematic AI action, famous idea dropped into an Indian village; phone-filmed-TV framing | Culture-clash novelty, dense details to rewatch, SERIES (fans ask for next part), brand money |
| AI talking dog (FB Wojtek Dmowski) | 157K reactions, 2.2K comments, 15K shares | Photoreal animal, lip-synced one-liners, punchline at end | Joke you send to a friend = shares |
| AI talking cat (FB Baran Robin, labelled "AI content") | 242K reactions, 5.7K comments, 14K shares | Same + big word-by-word yellow captions | AI label did NOT stop it; captions carry it with sound off |
| Faceless Launchpad "5 Claude connectors" | 375 likes, 152 comments, 59 shares | List (#1..#5), screen cards, "Comment CONNECT" | Comment-keyword CTA: comments = 40% of likes |
| "Claude is insane" (TikTok qafweb) | 12 s | Phone filming a monitor with a node workflow, no voice | Curiosity: viewers comment "what tool?" |
| Ian Schreiner coloring books | 642 likes | Money-flex hook "I made 30K last month" | Money + relatable "you don't need a part-time job" |
| Hackers pedia Sheru Bhai promo | 1M+ views; tutorial 130K | Malayalam AI talking character skit (GTA 6 sold-out joke) | Local language + trending character + comedy |

## Hackers pedia: the lessons
- His AI how-to videos: 130K-219K views each. His GTA 6 gameplay videos: 2.3K-4.4K. Same channel, same month.
  The topic (AI tools in Malayalam) wins, not the game.
- Wave right now: "edit videos with Claude" tutorials (Hackers pedia 219K, Raj Photo Editing 645K, Matt Loui 406K, Saurabh Saini 187K).
- Free Claude video skills he uses (GitHub): HyperFrames (heygen-com/hyperframes, motion graphics from HTML),
  Remotion skills (remotion-dev/skills), OneTake (one-shot camera move), Lemo-Opuscar (short-film styles),
  earshot (sound effects synced to video), Claude Animation Base (cartoon storytelling).
  Setup = FFmpeg + Node + Python + Whisper + yt-dlp (we already have most).
- Free AI-character pipeline (Sheru Bhai tutorial): character sheet image -> Claude writes scene-by-scene script + one
  prompt per clip -> Google Flow (Gemini Omni, 15 s clips, "Extend" keeps the character consistent) -> join.
  Gemini Omni speaks Malayalam well; Seedance/Kling/Minimax do not. Free tier ~2-3 videos/day; Google AI Pro gives
  1,000 credits/month.
- Pro tip from him: act the scene yourself, then swap the character (Higgsfield Genjutsu) -> perfect timing.

## Rules we adopt now (no approval needed)
1. Hook in 1 s: big number, money, or a "what-if" mash-up. No intros. Verb first.
2. Captions: big, word-by-word, highlighted word (works with sound off).
3. Last line resolves the first line -> loop -> rewatch.
4. Comment-keyword CTA on FB/TikTok ("Comment COST" -> we reply with the breakdown). Never promise external links.
5. Make SERIES with a recurring character/format ("Real Cost Part N") so fans wait for the next part.
6. Shareability test before posting: "Would someone send this to a friend?" If no, rewrite the punchline.
7. Never use copyrighted characters (Batman, Sheru Bhai etc.). Copy the STRUCTURE, invent our own character.

## Engine upgrade (next batch)
- Add word-by-word highlighted captions (Whisper timings already available from our voice step).
- Try Remotion/HyperFrames for motion graphics + earshot for SFX; keep FFmpeg fallback.

## Biggest strategic finding
The money-and-views gap is language + character, not more GTA uploads. A Malayalam AI-character comedy series
(own original character, Gulf/Kerala life jokes, GTA-6-style topical gags) on Facebook (monetization open in UAE)
+ YouTube Shorts is the strongest second channel. Needs Mohamed: decision on 30 Nov + Google sign-in for Google Flow.

8. Fake-fail hook (2 Dec 2026): open with something that looks wrong or amateur (they built it with NO cement? a pump-less canal?) plus a mocking caption; viewers stay to see it fail, then the reveal pays off. Drives comments.
9. Long-form counts: Shorts views don't count toward YouTube's 4,000 watch hours. Make 8-12 min faceless explainers (Ink Explainer model: simple code-drawn characters, ancient-human/engineering questions).
