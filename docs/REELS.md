# How a reel gets made

This page explains how a phone clip of someone talking becomes a short vertical video people watch to the end.
The order below is the method behind a good one.

This repo holds the method and the helpers who know the craft, so you can follow the same order with whatever
editing app you already use. The step-by-step version is in [procedures/short-video.md](procedures/short-video.md).

The examples use Harbour & Pine, a made-up three-person furniture repair shop, and its owner, Dana.

## The order, and why it's the order

Most people open an editing app and start trimming. They end up with a tidy version of whatever happened to
get said. Here the story gets decided first, on paper, and the cutting comes after.

### 1. A filmed clip comes in

Someone films themselves talking on a phone. The messy version is welcome: false starts, long pauses, the same
line four times. Those repeats are useful, because they give you something to choose from.

Clean sound matters more than a nice camera. You can't rescue a line nobody can make out.

### 2. Every word gets written down

The clip becomes a word-for-word transcript with the time each word was said. "Word for word" includes the ums and
the half sentences, because that's how you find where one try ends and the next begins.

The recording stays the boss. If the transcript and the audio disagree, the audio wins.

### 3. The takes get sorted

People rarely nail a line the first time. For each line, every attempt gets lined up, and the job is to find the one
the speaker meant: complete, clear, and said like they believe it.

Some takes are out straight away. The speaker trips, looks off camera, or runs out of breath on the last word. A
line with a bit of life in it beats a perfect sentence said flatly. Sometimes the best one turned up early, when they
thought they were still warming up.

### 4. The story gets chosen

Before any cutting, the story is written in plain sentences:

- **The opening:** why should a stranger stop?
- **The problem:** what's going wrong for them?
- **The turn:** what do they find out?
- **The proof:** what shows it's true?
- **The payoff:** what did they stay for?
- **The close:** what now?

Each part has to point to a real line the person said. If nothing fits, the gap gets written down. Then you can
film one more line, or tell a smaller story. Nobody patches a hole with a line that almost works.

Say Dana filmed six minutes on wobbly chairs. The story might be "you've glued it, it came loose again, here's why,
here's what a proper repair looks like." Her lovely tangent about the workshop's old clamps is a different video.

### 5. The first few seconds get their own attention

The opening does two jobs: it stops the scroll, and it makes a promise the rest of the video has to keep.

Several versions get written and somebody who didn't write them scores them. "Today I want to talk about chair
repair" names a subject. "If you've glued that chair twice and it's still wobbling, this is why" names something
the viewer has already lived through.

The spoken line and the words on screen have to agree. And if the payoff never arrives, the hook goes in the bin,
however good it sounds.

To compare two openings, change only the opening. Change the music as well and you won't know which one did it.

### 6. The cut finds a rhythm

Now the timeline. Every cut should move the thought along. Cutting out each tiny pause makes a person look like a
glitch, and leaving every pause in loses the room.

A few principles:

- Cut between words, never through one.
- When two shots look nearly the same, change the framing a little so the cut looks like a choice.
- Let an important line breathe.
- Leave a short beat after the last word, so the ending lands and doesn't feel chopped off.
- Extra footage has to show something the words can't. Dana pulling a joint apart earns its place. A stock clip of a
  sunset doesn't.

### 7. Captions

Plenty of people watch with the sound off, so the captions carry the whole video for them.

- They match what was said, word for word.
- They come a few words at a time, broken where a person would naturally pause.
- They appear when the word is spoken.
- Only the words that matter get emphasis. Highlight everything and nothing stands out.
- They stay clear of the speaker's face and of the buttons each app puts over the video.

### 8. The cover

The cover is what people see on your profile, and it's tiny. It needs a clear face or object, eyes open, and very
few words. It gets judged at the size people will see it, because almost anything looks good full screen.

### 9. The checks

Some happen before the video is made, while a fix is still cheap:

- Does every part of the story point to a real line?
- Do the captions match the recording?
- Is every claim something the speaker said and can back up?
- Is there a private name, an address, or a child who shouldn't be in the shot?
- Are the music, fonts and clips licensed?

The rest happen on the finished file:

- Is the sound even and the picture clean?
- Does the text fit inside the frame on a phone?
- Does it hold up beside a named video you admire?

A failed check stops the video until it's fixed. Anything that needs a judgment call gets a written answer from
whoever owns it. "It's probably fine" isn't an answer.

### 10. A person watches it and says yes

Somebody plays it start to finish, on a phone, with the sound on, then again with it off. A video can pass every
measurement and still be someone saying unrelated sentences. It takes a person watching to catch that.

Then the owner says yes or asks for a change. You do the posting yourself, when you're happy.

## Checking a render

Step 9 says "check the finished file." Here's how, with free tools. They're [ffmpeg and ffprobe](https://ffmpeg.org)
(one download gives you both) and, for the captions, a transcription tool of your choice. The commands are written
for a file called `reel.mp4`. On Windows, run them in PowerShell or Git Bash from the folder the file is in.

| Check | Free tool | What you're looking for |
|---|---|---|
| Loudness | `ffmpeg` with `loudnorm` | About -14 LUFS for social, with peaks under -1 dBTP |
| Length, size and frame rate | `ffprobe` | The length you meant, 1080x1920, steady 30 fps, a file the app will accept |
| A look at the whole video | `ffmpeg` with `tile` | A contact sheet: no black frames, no odd jumps, the cover frame is the one you chose |
| Captions match the speech | A transcription tool and a word comparison | No differences you didn't mean |
| Safe areas | `ffmpeg` with `drawbox` | Nothing important under the zones each app covers |

### Loudness

Measure it first. This changes nothing and prints a summary:

```bash
ffmpeg -hide_banner -i reel.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=summary -f null -
```

Read the line `Input Integrated`. Around -14 LUFS is right for social. If it's well off, a quiet clip at -22 or a loud
one at -8, fix it into a new file and leave the original alone:

```bash
ffmpeg -i reel.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 192k reel-loud.mp4
```

The picture is copied untouched. Run the first command on `reel-loud.mp4` and `Input Integrated` should read close to
-14.0. Platforms apply their own loudness rules and these numbers drift between them, so treat -14 as a sensible
target, not a promise.

### Length, size and frame rate

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,codec_name -show_entries format=duration,size -of default=noprint_wrappers=1 reel.mp4
```

You should see something like this:

```txt
codec_name=h264
width=1080
height=1920
r_frame_rate=30/1
duration=8.000000
size=236096
```

Check the width and height are 1080 and 1920, the frame rate is what you shot (30/1, or 30000/1001 for 29.97), and the
duration is the one you meant. `size` is in bytes. If an app rejects the upload, the size is the first thing to check.

### A contact sheet

One picture of the whole video, so you can spot a black frame or a jump cut at a glance:

```bash
ffmpeg -i reel.mp4 -vf "fps=1/2,scale=270:-1,tile=5x3" -frames:v 1 sheet.png
```

That takes a frame every two seconds, shrinks each to 270 pixels wide and lays them out five across and three down.
For a 30-second reel, `fps=1/2` gives you 15 frames, which fills the grid. Change `fps=1/2` to `fps=1` for a short
clip. Open `sheet.png` and look at it the way you'd look at a phone screen.

### Captions against the speech

Rule one is that captions match what was said, word for word. Get a transcript of the finished video's audio, such as
with the free Whisper tool (`pip install -U openai-whisper`, which uses ffmpeg too):

```bash
whisper reel.mp4 --model small --language en --output_format txt
```

Put the caption text in a second plain file, `captions.txt`, then compare the two. Save this as `compare_words.py`:

```python
import difflib, re, sys

def words(path):
    return re.findall(r"[a-z0-9']+", open(path, encoding="utf-8").read().lower())

speech, captions = words(sys.argv[1]), words(sys.argv[2])
changes = [c for c in difflib.SequenceMatcher(None, speech, captions).get_opcodes() if c[0] != "equal"]
for kind, a1, a2, b1, b2 in changes:
    print(f"{kind}: said '{' '.join(speech[a1:a2])}' / captioned '{' '.join(captions[b1:b2])}'")
print(f"{len(changes)} difference(s)")
```

```bash
python compare_words.py reel.txt captions.txt
```

Each line is a place where the two disagree. Dana's reel might print
`replace: said 'you've' / captioned 'you have'`. Some of those are fine, and some are a wrong word. Read every one.
Transcription tools make mistakes of their own, so when the two disagree, listen to the audio. The recording wins.

### Safe areas

Every app puts buttons and a caption bar over the video. This draws red zones on one frame so you can see whether your
text sits underneath them:

```bash
ffmpeg -ss 3 -i reel.mp4 -frames:v 1 -vf "drawbox=x=0:y=0:w=1080:h=250:color=red@0.35:t=fill,drawbox=x=0:y=1440:w=1080:h=480:color=red@0.35:t=fill,drawbox=x=960:y=0:w=120:h=1920:color=red@0.35:t=fill" safe.png
```

`-ss 3` picks the frame three seconds in. The zones are a rough guide for a 1080x1920 video: the top 250 pixels, the
bottom 480 and the right-hand 120. Apps change their layouts, so check each platform's current guide for the real
numbers and edit the `drawbox` values. Pick a few frames where captions are showing. Anything that matters should
sit in the clear part.

None of this replaces step 10. A video can pass every number here and still not be worth watching.

## Who does what

| Part | Helper in this repo |
|---|---|
| What to film, and why | `content-strategist` |
| The opening and the post caption | `hook-copywriter` |
| Story, takes and rhythm | `short-form-video-editor` |
| Why people stay or leave | `retention-strategist`, with the `mrbeast-retention` skill |
| Caption placement and cover | `video-frame-designer` |
| Title cards and drawn graphics | `motion-visual-director` |
| Platform rules | `shorts-platform-specialist` |
| Claims, privacy and licences | `fact-checker` |
| The comparison with a named video | `gauntlet-critic` |
| The last check before you watch it | `reality-checker` |

## What it can't promise

Nobody can tell you in advance which video will take off. This method gets you one that's clear, honest and easy to
watch. The results come from making a few, reading the numbers honestly and changing one thing at a time.
