# ThoughtLight – automation playbook

Read this whole file before doing anything in a scheduled run. Owner: Thụ (speaks Vietnamese; every Telegram message to him is in Vietnamese). On-screen text and Facebook captions are in English for a US/EU audience.

## The page
- Facebook Page **ThoughtLight** (page id `1514135035106189`). Facebook Reels only – no YouTube titles/tags.
- Niche: faceless emotional stickman metaphor shorts – family love, true love, aging parents, siblings, sacrifice, motivation.

## Tools (Zapier MCP)
| What | selected_api | action / tool_name | key params |
|---|---|---|---|
| Telegram text | TelegramCLIAPI | send_message / telegram_send_message | chat_id `8183022275`, format `html` |
| Telegram preview | TelegramCLIAPI | send_photo / telegram_send_photo | photo = raw thumbnail URL, caption html |
| Read Thụ's Telegram replies | TelegramCLIAPI | new_message (read) | look only at messages from chat id 8183022275 |
| Post video | FacebookV2CLIAPI | page_video / facebook_pages_create_page_video | page `1514135035106189`, source = jsDelivr mp4 URL, description = caption |
| Post text | FacebookV2CLIAPI | page_stream (write) / facebook_pages_create_page_post | page `1514135035106189`, message; optional source = one thumbnail jpg URL |
Always call inspect_zapier_actions for the tool first to get the exact param schema.
Telegram cannot receive the video file itself; send the thumbnail with a link "▶️ Bấm đây xem video" to the jsDelivr URL.

## URLs
Videos live on branch `media` of github.com/thublackmedia-maker/thoughtlight-auto.
- Facebook / viewing: `https://cdn.jsdelivr.net/gh/thublackmedia-maker/thoughtlight-auto@media/<slug>.mp4`
- Thumbnail for Telegram: `https://raw.githubusercontent.com/thublackmedia-maker/thoughtlight-auto/media/<slug>.jpg`
- After pushing a new file to `media`, jsDelivr may cache the branch for a few minutes; if the URL 404s, use the commit-pinned form `@<commit-sha>/<slug>.mp4`.

## Daily schedule (Vietnam time, UTC+7)
- Production runs (afternoon): each makes ONE new video and adds it to the queue.
- ~20:45 Review run: choose tomorrow's 3 videos + 1 text post, write captions, send previews + daily report to Telegram.
- Posting runs: ~07:45, ~09:45 (US evening prime time) and ~00:45 (US lunch) post the next approved video; ~20:15 posts the day's text post.
- Before posting, read Thụ's Telegram replies since the preview. If he replied "dừng"/"stop" (for that item or everything), do not post it; mark it `held` and tell him. If he sent "sửa …", apply the edit (caption) or mark `held` if it needs a re-render. Otherwise post.
- Never post anything that was not previewed to Thụ in Telegram at least once.

## Queue – `state/queue.json` on branch `main`
List of items: `{"slug","title","type":"video"|"text","status":"ready"|"previewed"|"posted"|"held","caption","text","date","fb_post_id"}`.
Posting order: from 19 Dec 2026 onward, NEW videos made from researched ideas (`"source":"research"`) always go before library videos; within that, seasonal/timely first, then alternate themes (parent / sibling / love / motivation) – never two of the same theme in a row.
Always `git pull` before editing and push right after (`git -c push.negotiate=true push`). If a push is rejected, pull --rebase and retry once.

## Making a new video (production run)
1. `sh engine/setup.sh` once.
2. Take the first `todo` idea from `state/ideas.md` (researched from viral real-footage videos). If none are left, research first (WebSearch): real-footage love / family / motivation videos with millions of views on YouTube, TikTok/Douyin, Instagram, Facebook this month; add 5+ new ideas to ideas.md in the same format, then take the first. Take only the *pattern and emotion*, never copy a specific video or person.
3. Double-check the idea is NOT in `state/done.md` (no repeated setting, plot or metaphor).
4. Write `scenes/<mod>.py` + `scenes/<mod>aud.py` modelled on existing scenes (e.g. `bench.py`/`bnaudio.py`, `xmas.py`/`xmaudio.py`). Use `make_chunks(30.0, '<2-letter unique prefix>', 15.0)`.
5. Check stills before full render: `PYTHONPATH=engine:scenes python3 engine/still.py <mod> 1,6,12,18,24,28` and Read the images. Fix overlaps, unreadable text, characters off-screen.
6. Render: `sh engine/build.sh <mod> <prefix> <mod>aud "<Title>"` → `out/<slug>.mp4` and `.jpg`.
7. QA GATE (mandatory, see below). Only when it passes: commit the scene files to `main`, add the mp4+jpg to branch `media`, add the queue item (status `ready`), add the title to `state/done.md`.

### QA gate – a video is DONE only when all of this passes
A. Automatic: `python3 engine/qa.py out/<slug>.mp4` must exit 0 (format, 30 fps, 25–32 s, audio, loudness, no black gaps, no frozen picture, visible first second, <20 MB).
B. Visual review: Read `out/<slug>.sheet.jpg` (12 frames) and also stills at 0.5 s, the twist and the thesis at full size. Answer every line YES, writing the answers into `out/<slug>.qa.json` under "visual":
  1. Hook text on screen at 0.5 s, readable, top third.
  2. No text in the bottom 25 % of the frame; no text overlapping other text or a speech bubble.
  3. Every character fully inside the frame and readable at phone size; faces not covered by props.
  4. The story is understandable with sound off (setup → twist → payoff) from the sheet alone.
  5. No empty/dead frames, no glitches (missing limbs, objects floating, wrong-colour flashes).
  6. Ending has the thesis + CTA and it fits on screen.
  7. Original: nothing copied from a real video's people, names, words or from another creator.
C. If anything fails: fix and re-render (max 3 rounds). If it still fails, do NOT queue it; mark the idea `blocked` in ideas.md with the reason.
D. Add `"qa":"pass"` to the queue item. The review run must never preview a video whose queue item lacks `"qa":"pass"` (the 16 library videos made before 18 Dec are pre-approved and carry `"qa":"legacy"`).

### Quality standards (from Thụ – non-negotiable)
- 1080x1920, 30 s, full vertical frame used, characters can be small, harmonious composition.
- Readable with sound off: a question/hook on screen from the first second; big Anton captions in the top third, never in the bottom 25 % (FB UI).
- Real short-film structure: hook → build → twist → emotional payoff → one-line thesis + CTA ("Tag who…", "Call your…").
- Director mindset: props, poses, supporting characters, time jumps with year labels.
- No stage counters, no fake noise crowd/laugh sounds, no oversized visuals, nothing copied from competitors.
- Music: own chords via the soundfont (or public-domain melodies). Foley only from `ascore.foley`.

## Captions (FB)
Connected short prose in English, blank line only between key beats, 3–5 short paragraphs, ending with a tag/CTA question. 0–3 hashtags max. No external links.

## Daily text post
120–200 words, English. A tiny true-to-life story with a turn and a message (love, family, gratitude, perseverance), first line is a hook, last line asks a question that invites comments ("Who was this for you?"). No links, no engagement bait like "type YES".

## Report to Thụ (Telegram, Vietnamese, HTML)
📊 BÁO CÁO NGÀY dd/mm: what was posted today (title + time), queue size, tomorrow's plan with previews, new videos made, one note from trend research, and what he should do (e.g. send view counts, reply to comments). Never invent view numbers – only use numbers Thụ sends or that page_post_metrics returns.

## Not allowed
- No posting into Facebook Groups, no mass sharing, no fake accounts, no comment/like bots, no imitating human browser activity.
- No copying other creators' videos, characters or text.
