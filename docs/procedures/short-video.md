# Short video

Turns a filmed clip of someone talking into a finished vertical video. [REELS.md](../REELS.md) explains the thinking
behind each step.

This uses your own editing app. My reel-making code isn't part of this repo.

## Trigger

A new clip lands in your footage folder and you know what it's meant to be about.

## What you need

- The original clip. One that's been sent through a chat app has often lost quality
- An editing app, or an editing tool connected to Claude
- Your brand's fonts and colours
- A yes from everyone who can be recognised in it
- **Named bar:** one video in the same style that you watched to the end
- **Stop here if:** you can't hear the speaker clearly. Film it again.

## Steps

1. **Write down every word.** Your editing app's transcript feature, or `short-form-video-editor` if you have a transcription tool installed
   - Makes: the word-for-word text with times, including the false starts.
   - Check: pick three spots and listen. Does the text match the sound?

2. **Choose the story.** `short-form-video-editor`
   - Makes: the story in plain sentences, with a real quoted line for each part and a list of gaps.
   - Check: is every part backed by a line somebody said? A part with no line gets filmed or dropped.

3. **Pick the takes.** `short-form-video-editor`
   - Makes: the chosen take for each line and a short reason for it.
   - Check: play only the chosen takes, in order, with your eyes shut. Does it make sense?

4. **Write the opening.** `hook-copywriter`, with the `mrbeast-retention` skill
   - Makes: at least three openings, with words for the voice and words for the screen.
   - Check: does it score 8 or more out of 10 on the `hook-ladder`, scored blind by `gauntlet-critic`? Can you point to
     the moment the video keeps its promise?

5. **Check claims and safety.** `fact-checker`
   - Makes: each claim traced to the recording, plus a list of anything private or unlicensed.
   - Check: is it `CLEARED`? A `REFUSED` line comes out before anyone edits.

6. **Cut it.** You in your editing app, or Claude through a connected one, following the cut list from `short-form-video-editor`
   - Makes: the first full version.
   - Check: watch it with sound. Is any word clipped? Does the ending get a beat to land?

7. **Add captions and a cover.** `video-frame-designer` for size, placement and the cover frame
   - Makes: the captioned version and the cover.
   - Check: do the captions match the audio word for word? Can you read the cover when it's the size of a stamp?

8. **Compare it blind.** `gauntlet-critic`
   - Makes: a verdict against the named bar, and the one biggest gap.
   - Check: does ours win? If not, fix that gap and compare once more.

9. **Watch the finished file.** `reality-checker`, then you
   - Makes: a written verdict from a full viewing on a phone-sized screen.
   - Check: with the sound off, can you still follow it?

## If a check fails

Story problems go back to step 2, because trimming can't fix a story. Everything else goes back to its own step. If the
opening won't reach 8 after three rounds, check whether the footage has a strong enough line in it.

## Your yes

- The finished video, after you've watched all of it. Keep this one for good.
- Posting. You do it yourself.

## Done means

- [ ] A person watched the final file to the end, sound on and sound off
- [ ] Captions match the recording
- [ ] Claims are cleared, and the music, fonts and clips are licensed
- [ ] The cover reads at thumbnail size
- [ ] The video, cover and post caption are saved together

## Run log

| Run | What it was for | What went wrong | What changed here |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
