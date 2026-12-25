# THE THIN LINE TV: rules for the agent

Short vertical cartoon news (1080x1920, 30 fps, 35-60 s) for Reels, YouTube Shorts, X and Facebook.
Exact colours, proportions, voices and pose lists are in `anchors.json`.

## The anchors (never redesign, recolour, rename or swap voices)
- DASH, host, sarcasm 4/5. Deadpan. His one hair sparks when news breaks.
- DOT, fact-checker, sarcasm 2/5. Kind, exact. Stamps TRUE or FALSE.
- TARA, correspondent, sarcasm 5/5. Unimpressed. Usually gets the last line.
- JIN, breaking news, sarcasm 1/5. Shouts, bounces, means it.
- OMAR, explainer, sarcasm 3/5. Calm, tea in hand, ends on a dad joke.
Jokes come from personality, never from ethnicity, religion or accent.

## Use the supplied art
- For full animation use `engine/kit.py`: `person(ctx, x, y, scale, t, 'tara', look=, mouth=, mood=, brow=, lh=, rh=, held=)`. Origin is the hip. Do not regenerate the anchors with an image model: they will drift.

## Every episode
1. Starts with the same 3.35 s intro: spark draws the sofa in one line, the crew drops in, logo slams. Provided by show.py.
2. Opens and closes on the sofa. Stories happen in other sets.
3. The yellow thin line (#FFC91F, ink outline) runs through the scenes, and cuts are whip-pans with sparks.
4. One attention hook in the first 5 s: an object the viewer must follow through every scene, with a payoff at the end that proves the story's point.
5. First time an anchor speaks: name card with sarcasm meter.
6. Something changes on screen every 2-3 s (zoom, stamp, gag). Captions of 1-4 words at y=1465, in the speaker's colour. Keep key art between y=220 and y=1500.
7. Ends with a comment prompt, FOLLOW and a sources card.

## News rules
- Real, current stories only. Confirm each fact with two reputable outlets or one primary source. X/Twitter is for spotting stories, never the only source.
- Show a source tag on screen for each fact. Say "Reuters reports" or "says" when something is not confirmed.
- No invented quotes, no caricatures of real people, no jokes about victims.
- Never post automatically. The owner reviews every video first.


## First run on a new computer
Run `python start.py`. Continue only when it prints READY. If it stops, fix the installation, never the engine.

## This folder
- When the owner asks for today's videos, follow `DAILY.md` step by step.
- `engine/` characters, studio, voices, timing, sound, rendering. `examples/` three finished episodes to learn from. `history.json` stories already done.
- New episodes: `python new.py <slug> [ufo|ev|mistletoe]` makes `episodes/<slug>`. Change only `script.py` and `scenes.py` there, plus timings in `vo/words.json`.

## Everything must stay the same
- Do not edit `engine/`, `fonts/` or `anchors.json`. Do not rewrite the engine in another language or framework.
- The voices are Kokoro voices fixed in `engine/ep.py`: Dash am_michael, Dot af_heart, Tara bf_emma, Jin am_puck, Omar bm_george. Never use another voice service, a cloned voice or the system voice.
- Never use an image or video generator for the anchors, sets, props or scenes.
- `verify.py` (where present) proves this machine draws and speaks the same as the original. Run it once after setup, and again if anything looks or sounds off.
