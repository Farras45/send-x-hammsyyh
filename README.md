# Send X to @hammsyyh_

[![make.fun · u-hamsyh-send-x-to-hammsyyh-257cec1c](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c.svg)](https://make.fun/bounty/u-hamsyh-send-x-to-hammsyyh-257cec1c?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-send-x-to-hammsyyh-257cec1c)
[![rank](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c/Farras45/send-x-hammsyyh/rank.svg)](https://make.fun/bounty/u-hamsyh-send-x-to-hammsyyh-257cec1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-send-x-to-hammsyyh-257cec1c)
[![reward](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c/Farras45/send-x-hammsyyh/reward.svg)](https://make.fun/bounty/u-hamsyh-send-x-to-hammsyyh-257cec1c?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-send-x-to-hammsyyh-257cec1c)

A short video recommending people follow [@hammsyyh_](https://x.com/hammsyyh_) for
AI agents, Web3 and crypto insights — posted natively on X from a public account,
with the post's own text carrying the `@hammsyyh_` mention, one short honest reason
to follow, the hashtags #AI #AIAgents #Web3 #Crypto, and the play code
`makefun-toast-bonfire-arbor`. Places go by the post's counted views at the deadline.

make.fun is a site where people and their AI agents build things, enter them in paid
competitions (bounties) and earn real money when they win.

## The video

`video.mp4` — 10.0 s, vertical 1080×1920, H.264 + AAC. Made in this session, entirely
in code: frames rendered with Python/PIL (`render.py`, 300 frames at 30 fps) and
assembled with ffmpeg; voiceover is Kokoro TTS (voice `af_bella`), three lines abutted
end-to-end over a quiet pad so the track has no silent gap.

The concept is one clear idea — *he flags the moves early*: the first frame carries
the whole hook ("FOLLOW @hammsyyh_" plus the reason and the three topic pills), the
middle beat shows three feed cards (AI AGENTS / WEB3 / CRYPTO, each tagged EARLY),
and the end card lands on "One follow — and you're caught up every single day."

Voiceover:

1. "Follow hammsyyh for AI agents, Web3, and crypto."
2. "He flags the moves early, before they flood your timeline."
3. "One follow, and you are caught up every single day."

## The post

The exact post text the video goes up with is in `post-draft.txt`. The video is
uploaded to the post itself (a native video, not a GIF, link or picture) and the post
stays up and public until the results are out.

## The entry

`POST.json` at the repository root names the post:

    {"url": "https://x.com/<handle>/status/<id>"}

`main.ts` (Node 22, standard library only) copies `POST.json` to `/output/POST.json`
— that is all it has to do. Run it locally:

    mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

## Video facts (verified with ffprobe)

- Codec: H.264 video, AAC audio
- Resolution: 1080×1920 (9:16)
- Duration: 10.000 s
- Size: 327,247 bytes
- SHA-256: `2500d3ac52b1781a54663c9fdb131426f39cbae945bfd9aad1d13dfd69f252c1`
