# THE THIN LINE TV

![The five anchors](brand/cast-sheet.png)

A cartoon news channel made entirely in code. Real, checked news stories become 35 to 50 second vertical videos (1080x1920) with five recurring anchors, the same intro and a different attention hook every time.

No image or video generator is used. Python draws every frame, synthesises the music and speaks the lines with fixed Kokoro voices, so the show looks and sounds the same on every computer.

## Set up

Needs Python 3.10 to 3.14 and about 1 GB of free space. ffmpeg is fetched if you don't have it.

```
git clone https://github.com/Anurag123rk/thin-line-tv
cd thin-line-tv
python start.py
```

`start.py` installs the packages, downloads the voice model (about 350 MB) and checks this computer against the original. Wait for **VERIFIED: same voices, same pictures** and **READY**. Use `python3` on Mac and Linux.

## Use it with an AI agent

Works with any agent that can run commands and edit files, such as Claude Code, Antigravity, Codex or Cursor. Paste this:

```
Clone https://github.com/Anurag123rk/thin-line-tv and open the folder. Read AGENTS.md. Run "python start.py" and
show me the result. Fix setup problems only: never change engine/, the voices or
the drawings. When it says READY, follow DAILY.md to make today's three videos
and put them in output/.
```

A chat-only assistant that cannot run code can't render the videos. It can still write a story in the format of `examples/ufo/script.py` for an agent to build.

## Make a video by hand

```
python new.py my-story ufo        # new episode, starting from an example
cd episodes/my-story
python vo.py                      # record the voices
python align.py                   # time the captions to the speech
python check.py stills            # look at the drawings first
python build.py                   # writes episode.mp4
python check.py final             # length, loudness, transcript
```

Write the lines in `script.py` and the drawings in `scenes.py`.

## What is where

| Path | What it is |
|---|---|
| `AGENTS.md` | Rules of the show: cast, style, news standards |
| `DAILY.md` | Step-by-step playbook for three videos a day |
| `engine/` | Characters, studio, voices, captions, sound, rendering |
| `examples/` | Three finished episodes to learn from |
| `anchors.json` | Exact colours, looks and voices |
| `history.json` | Stories already covered |
| `brand/` | Logo, banners, poster, pose sheet |
| `reference/` | What `verify.py` compares against |

## If something goes wrong

- **Fonts not available:** run `python setup.py` again. On Windows, if it still stops, select the three files in `fonts/`, right-click and choose Install.
- **NOT THE SAME:** open `episodes/_verify/diff_*.png`. The original is on the left and your computer is on the right.
- **Voice file rejected:** the download was incomplete. Run `python setup.py` again.

## News rules

True stories only, each confirmed by two independent outlets or one primary source, with sources on screen. No invented quotes, no caricatures of real people. A person reviews every video before it is posted.

## Credits

Voices: [Kokoro](https://github.com/thewh1teagle/kokoro-onnx). Speech timing: [faster-whisper](https://github.com/SYSTRAN/faster-whisper). Fonts: Bowlby One, Baloo 2 and Patrick Hand under the SIL Open Font License (see `fonts/`).
