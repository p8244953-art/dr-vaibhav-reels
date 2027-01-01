# Daily product reels for Dr. Vaibhav Moghariya (3 a day, he posts them himself)

Dr. Vaibhav Moghariya, skin & hair doctor, Sparsh Skin Clinic, Surendranagar (📞 95123 00444). Instagram @dr_vaibhav_moghariya.
He asked (21 Dec 2026): "always trending reel check karna is tarah ki, phir banana, daily 3 reel banana hai [22 Dec update: "roj ki 5 reel dalna hai" -> now 5 reels/day; 22 Dec 10:35: "roj ki 6 reel" -> 6/day: 2 hair, 2 skin, 2 cosmetic, see 1b], pehle puri insta ki aisi reel check karna aur 500k+ view wali hi lena daily". He posts them himself; you only make them.
Reply to him in Hinglish (Roman Hindi + English). NEVER use the word "dermatologist" anywhere (video, caption, hashtags). Never speak/print the clinic address except via the end card (already in the builder).

## 0. Cloud mode (his laptop is usually OFF at 6 AM)
This runs at ~6 AM IST, often with his laptop off, so Claude in Chrome is usually NOT available. Then:
- Trending check: use WebSearch (several searches, current month) for viral Indian skin-doctor "top products" reels / topics (e.g. "doctorshailya reel", "doctor top 5 products reel India viral", "doctor recommended lipstick reel", Instagram/YouTube Shorts pages). Only call something 500K+ if a source shows that number; otherwise pick conditions that are seasonal and proven (the list below) and say honestly in the message that live view counts could not be checked.
- Product photos without Chrome, in this order:
  a) images-static.nykaa.com IS allowed (tested 21 Dec: full 2000px packs download with plain curl). www.nykaa.com pages answer 403 to automated requests: do NOT try to get around that (no fake headers, no fetch tools on it). Get the product page URL from WebSearch results; reuse known image paths in log.json / products/; for a new product you need the image path from a page you can legitimately read (Chrome when available, or a brand site),
  b) brand Shopify stores via cdn.shopify.com (reachable): find the product handle with WebSearch, then `curl -s https://cdn.shopify.com/...` image URLs taken from WebFetch of the product page or `<brand-site>/products/<handle>.json` if that host is allowed,
  c) reuse photos already in products/ (never draw or invent a pack, never use a photo of a different product).
  Crop/clean the pack on white with PIL and LOOK at it before use.
Seasonal topic pool when trending data is missing: dry skin (winter), chapped lips, dandruff, hair fall, pigmentation/tanning, under-eye dark circles, sensitive skin, body acne, cracked heels, oily scalp, acne marks, wedding glow, men's skincare, kids/baby skin (gentle only).

## 1. Find 6 trending topics (Claude in Chrome, his own Chrome with his Instagram login — only when available)
Open these Instagram reels grids (https://www.instagram.com/<handle>/reels/), scroll 3-5 screens, read the view count on each tile:
doctorshailya, drjaishreesharad, dr.renitarajan, dr.manasishirolikar, muskclinic, draanchalmd, docvls, drniveditadadu, dr.sarin.jushya, and also Instagram search "doctor recommended products" / "doctor top 5 products" / "doctor recommended lipstick" / "makeup tips by doctor".
Keep ONLY reels of the **"Top N products / product list" format** (doctor intro + one product per slide + use instructions) with **500K+ views**. Never invent view counts; if a page does not load, skip it.
Pick 6 topics per the daily mix in 1b (2 hair, 2 skin, 2 cosmetic) from them (e.g. dry skin, pigmentation, dandruff, hair fall, sensitive skin, acne marks, under-eye, lips, body acne) that are NOT already in log.json "made" in the last 30 days. Use the topic idea only, never copy their wording or their exact product list.

## 1b. Daily mix (22 Dec 10:39 he also said: only the word "doctor" anywhere, never "skin doctor"/the d-word/"specialist". He asked 22 Dec 10:35: "roj ki 6 reel"): 6 reels every day, exactly this mix
1. HAIR – products: "Top N Products" for a hair problem (dandruff, hair fall, frizz/dry hair, oily scalp, split ends): shampoo, conditioner, hair serum, scalp serum (OTC only; no minoxidil, no ketoconazole/other medicated shampoos, no supplements). CTA "LINK".
2. HAIR – home remedy: food / kitchen items for hair (see rules below). CTA "RECIPE".
3. SKIN – products: "Top N Products" for a skin problem (dry skin, oily skin, pigmentation/tanning, acne marks, dull skin, under-eye, lips, body acne). CTA "LINK".
4. SKIN – home remedy: food / mild topical for skin (rules below). CTA "RECIPE".
5. COSMETIC – lipstick: "Doctor की पसंद" style, e.g. "होंठ काले न हों, ऐसी Lipstick कैसे चुनें" / "Top 3 Lipsticks जो होंठ dry न करें": moisturising/SPF lipsticks, lip balm under lipstick, gentle lip makeup remover. Each slide = one real product + 3 lines (shade/finish or key ingredient, how to use, why it suits lips). CTA "LINK".
6. COSMETIC – makeup: e.g. "Pimple-prone skin के लिए makeup", "Doctor की बताई makeup kit": non-comedogenic primer/foundation/compact, micellar water or makeup remover, makeup with SPF, brushes hygiene. CTA "LINK".
Cosmetic reels are skin-safety advice from a doctor, not an advertisement: always several brands, honest lines (no "best ever", no price push, no discount/coupon), one safety tip in the caption (patch test, remove makeup before sleeping, don't share lipsticks, check expiry). Spread brands (Maybelline, Lakmé, Sugar, Nykaa Cosmetics, L'Oréal, Swiss Beauty, Faces Canada, Nivea, Cetaphil, Bioderma, Simple, etc.).
Never write the word "dermatologist" anywhere (titles, slides, thumbnails, captions, hashtags, YouTube text, DMs); write only "doctor" (not even "doctor"), or leave it out.
Order in the queue each day: alternate so two of the same kind are never back to back (e.g. skin product, hair remedy, lipstick, hair product, skin remedy, makeup).

Home remedy reel = same builder, title like "Hair Fall के लिए" / "रोज़ खाओ ये 4 चीज़ें", each slide one food or kitchen item with 3 lines (what, how much / how, why), e.g. amla, pumpkin seeds, flax seeds, soaked almonds, curd, aloe vera gel, coconut oil (for dry skin/lips only).
Safety: prefer things to EAT (diet). Topical home remedies only if mild and widely safe (aloe vera gel, coconut oil, ghee on lips, rose water) and always add "पहले patch test करो". NEVER: lemon, baking soda, toothpaste, raw garlic/onion on skin, kerosene, bleach, turmeric pastes on open skin, anything on wounds, anything for babies' skin, supplements with doses, claims to cure. Add the line "Problem ज़्यादा हो तो doctor को दिखाओ" in the caption. CTA keyword for these: "RECIPE" (CTA line "पूरी जानकारी चाहिए?") and the DM text gives the simple recipe/how-to.
Photos for food items: real photos only. Use a frame grab from a Pexels video (videos.pexels.com is reachable; find the video id with WebSearch "pexels video <item>", download the mp4, take a clean frame with ffmpeg, crop to the item) or a Chrome screenshot when Chrome is available. Never AI/drawn images.

## 2. Choose products (3-4 per reel)
Only over-the-counter cosmetic/skincare products widely sold in India (face wash, serum, moisturiser, sunscreen, shampoo, lip balm, body wash...). NEVER prescription drugs, steroid creams, antibiotics, isotretinoin, tretinoin, hydroquinone, oral pills or supplements with doses. No "cure", "100%", "permanent" claims. Prefer reputable brands with honest ingredient labels (Minimalist, Re'equil, Cetaphil, CeraVe, La Roche-Posay, Bioderma, Sebamed, Neutrogena, The Derma Co, Simple, etc.); reuse photos already in products/ when they fit.
Each product: category (Face Wash/Serum/...), 3 short check lines in Hinglish-Devanagari style like "Niacinamide 5%", "सुबह 2-3 बूँद", "Oil control, pores कम दिखें" (ingredient, when/how, why). Keep each line under ~28 characters.
Also note each product's Nykaa product URL (for the LINK DM).

## 3. Get the ORIGINAL product photo (he wants real packs, not drawings)
images.pexels.com and direct image downloads are blocked in the workspace, so use Chrome screenshots:
1. On nykaa.com find the product page; with javascript_tool read `[...document.querySelectorAll('img')].map(i=>i.src).filter(s=>/catalog\/product/.test(s))` and pick the clean pack shot (navigate to each candidate and screenshot at scale 0.3 to look).
2. Navigate the tab to that image URL, then javascript_tool:
   `const i=document.querySelector('img'); document.body.style.margin='0'; document.body.style.background='#fff'; i.style.cssText='position:fixed;left:-500px;top:0px;height:1266px;width:1266px;max-width:none'`
   (viewport is 1366x633, so the 1000px image is shown at 2x in two tiles). Screenshot with save_to_disk:true, **scale:1**. Then set `i.style.top='-633px'` and screenshot again (save_to_disk, scale 1). Adjust `left` so the pack sits left of x≈640 (the mouse cursor is drawn at ~x683,y327 — keep the crop away from it or paint it white).
3. In bash stitch: paste tile1 at y=0 and tile2 at y=633 on a 1366x1266 white canvas, crop tightly around the pack, save to tools/reelkit/products/<brand_product>.png. Look at the crop with Read before using it.
Close the tabs you opened.

## 4. Build each reel
Write a config JSON (see build.py docstring; example in the git history / log) and run `python3 tools/reelkit/build.py cfg.json` (needs: pip install --break-system-packages cairocffi opencv-python-headless pillow numpy scipy). First run with still times (e.g. `... cfg.json 1.5 4.4 7.0 15.0`) and LOOK at the stills, then run without times.
- Intro clip from assets/raw_vaibhav.mp4: use ss 9.4 dur 3.0 with heading "top" (his finger points UP there). His rule: hand UP → heading on top; hand DOWN/pointing down → heading at bottom. CTA clip ss 13.4 dur 2.8 heading "bottom".
- title1 "<Condition> के लिए", title2 "Top N Products". CTA line "Products के Link चाहिए?", keyword "LINK".
- PIP clips: vary per product (2.0, 5.5, 17.2, 20.5, 22.0).
Output: tools/reelkit/out/YYYY-MM-DD_<topic>.mp4 (~16-22 s incl. end card with address).

## 5. Deliver
- git add the new products/*.png, out/*.mp4, log.json; commit as p8244953-art (`git -c user.name="p8244953-art" -c user.email="p8244953-art@users.noreply.github.com"`), push with `-c push.negotiate=true`.
- build.py also writes <name>_3MB.mp4 (under 3 MB, he asked for this). Send him the _3MB.mp4, _cover.jpg (Instagram cover) and _yt.jpg (YouTube thumbnail) of each reel (SendUserFile; build.py makes the designed thumbnails via thumb.py — look at them first); keep the full-quality one in the repo and one Hinglish message (SendUserMessage) per reel with: topic + which trending reel inspired it (account, views), ready-to-paste Instagram caption (Devanagari Hindi + English words, numbered products with how to use, "💬 Products के link चाहिए? Comment करो "LINK"", "👉 problem zyada ho to doctor ko dikhayein", "📍 Sparsh Skin Clinic, Surendranagar | 📞 95123 00444", 8-10 hashtags without #dermatologist), the DM text with the Nykaa links ("Namaste 🙏 <topic> ke products ke link: 1️⃣ ... "), AND a YouTube Shorts block (he asked 21 Dec for this in every reel):
  - YouTube title (max ~70 characters, Hindi + English keywords, ends with #shorts), e.g. "Oily Skin के लिए Top 4 Products | Doctor की List #shorts"
  - YouTube description: 2-3 line summary with the numbered products and how to use, "Products के link description/pinned comment में" is NOT allowed to promise unless links are included — so put the same product links (one per line) directly in the description, then "Pimples या दाग ज़्यादा हों तो doctor को दिखाएं", "📍 Sparsh Skin Clinic, Surendranagar | 📞 95123 00444", then 3-5 hashtags (#shorts first; never the d-word tag). YouTube has no DM, so never write "Comment LINK" in the YouTube text.
- Append each reel to log.json "made".
## 6. Auto-post queue (from 21 Dec he wants the 3 daily reels posted automatically, 3 a day)
Do NOT post anything yourself and do not touch the Zapier workflow. Instead add each new reel to tools/reelkit/queue.json; the Zapier workflow reads it at 10:15, 12:15, 14:15, 16:15, 18:15 and 20:15 IST and posts to Instagram + Facebook + YouTube.
- Key = "YYYY-MM-DDTHH" (IST), HH one of 10, 12, 14, 16, 18, 20 (6 posts a day). Take the earliest FREE future slots (not already in queue.json, and later than now + 1 hour). Every queued reel now lives in queue.json (incl. 22T19 and 23T19 at hour 19); never put two reels in one slot.
- Value: {"title", "video": raw.githubusercontent URL of the FULL-quality mp4 in tools/reelkit/out/, "cover": ..._cover.jpg URL, "ytThumb": ..._yt.jpg URL, "ytTitle", "caption" (Instagram/Facebook caption), "ytDescription" (YouTube description with links)}. URL prefix: https://raw.githubusercontent.com/p8244953-art/dr-vaibhav-reels/main/tools/reelkit/out/
- Validate the JSON (python -m json.tool), push, then curl the raw queue.json and the video URL to confirm 200.
- In the message to him say which reel posts at which date/time. Comment replies are OFF (he turned them off 21 Dec): remind him to DM the LINK commenters himself with the DM text.

## 7. Krosspost auto-DM for EVERY reel (he asked 22 Dec: "ab har reel me ye Karna hai")
- When you make a reel with a Comment keyword, append an entry to tools/reelkit/dms.json → reels[]: {"match": <start of caption first line>, "keywords": [...], "dm": <full DM text>}. LINK reels: keywords ["LINK","links","लिंक"], DM = "Namaste 🙏 <topic> ke products ke link:" + numbered Nykaa links + clinic line. RECIPE reels: keywords ["RECIPE","recipe"], DM = the simple recipe/how-to.
- The "Krosspost auto-DM" scheduled task (needs his computer + Chrome) applies these on krosspost.ai/auto-responder after each reel goes live: Individual tab → select the post → ENABLE INSTAGRAM AUTOMATION → FINISH/EDIT SETUP → keywords, 3 comment replies, delay 5 s (max), Ask users to follow first ON with the follow_first texts, Primary DM text → Publish. Then set "status": "done <date>" in dms.json and push.

## 8. Safe zone (he asked 22 Dec 10:48)
Instagram's "Reels / Friends" bar covers the top ~170 px of the video. Nothing important above y=190 (1080x1920): top headings start at y=200 (build.py ypos). Check the first still for this before rendering.
- Thumbnails (cover + YouTube) use a calm frame with his hand DOWN (thumb.py default thumb_ss=5.5). Never the raised-hand frame (he asked 22 Dec 10:52).
- DM texts (dms.json, messages to him): put a BLANK LINE between every line/sentence (he asked 22 Dec 13:20).

## 9. YouTube only 2 reels/day (he asked 24 Dec 13:04)
YouTube blocked Zapier uploads ("exceeded the number of videos they may upload" / 429) after ~11 uploads on 22 Dec. The workflow now uploads to YouTube ONLY at the 14:15 and 20:15 IST slots (YT_HOURS = [14, 20]); other slots post to Instagram + Facebook only. So put the strongest "Top N Products" reel of the day (Shaadi-style hook, it got 21K) at 14 and 20. A queue entry with "yt": true forces YouTube at another hour (don't exceed 2/day).

## 10. Music (he asked 24 Dec 19:30-19:40)
build.py now puts one of 5 OWN songs (made on ElevenLabs, no copyright) under every reel instead of the synth piano: tools/reelkit/assets/music/bw1, bw3, bw4, bw6, bw7, bw8 (romantic pop, Punjabi groove, chill pop + 2nd versions; he approved all 6 on 24 Dec 20:26; bw2 party dance and bw5 wedding were rejected, never use), rotating so two reels in a row never share a song (assets/music/last.txt). He rejected sad / bhajan-like music (assets/music/rejected/, never use). Do not set "music" in configs unless he asks for a specific song.

## 11. 3 reels/day only at 10:15, 12:15, 20:15 IST (he chose 27 Dec 12:37)
Data 22-25 Dec: 10/12/20 slots got ~3,100-3,400 avg views, 14/16/18 only ~1,700-1,900. Topics: skin "Top N products" best (~3,700 avg), makeup with shaadi/party hook ~2,800, hair home remedy (RECIPE) ~2,350; lipstick (~1,700), hair products (~1,450) and cracked heels (~770) weak, so make those rarely.
Daily mix now: 10:15 hair home remedy (RECIPE) or skin product; 12:15 skin products Top N; 20:15 skin products Top N (or makeup with occasion hook). YouTube gets the 12:15 and 20:15 reels (YT_HOURS = [12, 20]). Only queue slots 10/12/20; never 14/16/18/19.


## 12. 1 reel/day + story (28 Dec 2026)
He asked "ab daily 1 hi reel dalna and wo story pe bhi lagana". From 29 Dec only one slot: 10:15 IST (T10). The Zapier workflow posts IG reel, FB, YouTube, and the same video as an IG story. Queue only T10 slots.

## 13. Voice-over reels, 2/day at 12:00 + 19:00 (29 Dec 2026)
He asked: "ab ak reel 12 pm and ak reel 7 pm pe dalna hai daily iss tarah ki, old vali band kr de". Only voice-over B-roll reels now; old product reels paused (queue_old_products_paused.json).
- Topic: viral India-wide (Hindi). Research Instagram reels of skin/hair doctors (big + Gujarati small creators), pick topics far above the creator's median views. Not product lists.
- Voice: his ElevenLabs clone "Vaibhav voice" (voice_id aCZs9kcM0QUhu7FFQqAY), model eleven_multilingual_v2, 1 take, then ffmpeg atempo=1.12 (he said take A was slightly slow). ~25-32 s, Devanagari Hindi with English words, hook question first, CTA "Comment करो <WORD>".
- Timing: transcribe the speech node with creative_transcribe_audio (free) for word times, divide by 1.12, cut segments at sentence starts.
- Visuals: real Pexels clips full screen (find via Chrome on pexels.com search, mp4 from videos.pexels.com). Eye-catching hook clip with zoom. His raw clip NEVER full screen (no lip-sync): small box bottom-right ("pip") in hook + every other segment + CTA.
- Build: python3 tools/reelkit/broll.py <config.json> [stills...] (see 2026-12-30_hairdye.json). Check stills, then full render.
- Queue slots T12 and T19 with "yt": true; dms.json entry with keyword + DM (no products unless asked).

### 13b. Topic choice (he asked 1 Jan 2027: "jo reel achi chalti hai ese hi topics le")
His own best reels (views, 1 Jan 2027): Skin glow routine 147K · Shaadi se pehle glow 25.2K · Face wash ki 5 galtiyan 10.5K · Glowing skin foods 3.2K · New Year glow 3.2K · Sardi garam paani 3.1K · Protein breakfast hair 3.1K · Boys frizzy hair 3.0K · Dry baal foods 2.8K.
Most comments: pimple / daag / jhaiyan topics. Weak: lipstick/makeup (~1K), castor oil 865, hair dye 969, hair fall iron 1.1K.
Rule: at least one glow-angle reel a day; prefer "5 galtiyan", "roz khao 3 cheezein", season problems, boys, pimple/daag. Re-check his reels page view counts before choosing.
