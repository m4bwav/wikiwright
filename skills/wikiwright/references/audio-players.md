# Sound and video players on GitHub pages

How to put playable audio (sound effects, voice lines, music) or short video into a README or a wiki page. Worked on m4bwav/sfxwright 2026-12-05: four players in README.md and wiki Home.md.

## What GitHub plays

- GitHub removes `<audio>` and `<iframe>`. An `.mp3` or `.wav` link only downloads.
- An inline player appears for **one kind of URL only**: `https://github.com/user-attachments/assets/<uuid>`, alone on its own line with a blank line before and after. Do not put it in `[text](url)` or a `<video>` tag.
- An `.mp4` committed to the repository is shown as a link, not a player. Upload it as an attachment instead.
- One uploaded URL works in the README and in the wiki: upload once, paste in both.
- Keep each file well under 10 MB. Short clips are a few hundred KB.

## 1. Make the MP4

**The video highlights each part as it plays** (owner rule, 2026-12-19). A still picture is not enough:
- Music or rhythm: draw the notes, chords, beats or steps as cells; light the cell that sounds and move a playhead across. Take the times from the same event list that rendered the audio, so picture and sound cannot drift.
- One sound effect or any waveform: draw the waveform, move a playhead across it in time and tint the part already played.
- Render the frames (PIL, matplotlib or the generator's own drawer) at 20-30 fps, then mux with the audio: `ffmpeg -framerate 25 -i f%05d.png -i x.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart x.mp4`. Check a frame from the middle shows the highlight past the start.

The static fallback below (logo over the waveform) is only for a README teaser where no event list exists. Renaming an audio file to `.mp4` does not work. Pad the end so short sounds are not cut off.

```bash
L=path/to/logo.png
for r in name1 name2; do
ffmpeg -v error -y -i $r.wav -loop 1 -i "$L" -filter_complex "[0:a]apad=pad_dur=0.7,asplit[a][w];[w]showwavespic=s=1280x240:colors=0x4fc3f7:split_channels=0[wav];color=c=0x111418:s=1280x720[bg];[1:v]scale=-1:400[lg];[bg][lg]overlay=(W-w)/2:30[t];[t][wav]overlay=0:460,format=yuv420p[v]" -map "[v]" -map "[a]" -c:v libx264 -tune stillimage -r 10 -c:a aac -b:a 192k -shortest -movflags +faststart demo-$r.mp4
done
```

Check one frame (`ffmpeg -ss 0.5 -i demo-x.mp4 -frames:v 1 f.png`) and the length (`ffprobe -show_entries format=duration`).

## 2. Upload

Use only sounds you may publish: your own procedural output, or files whose licence allows redistribution. Model output follows that model's licence. Keep private lab audio out of public repos.

Two routes work for an agent, both in the maintainer's signed-in browser (Claude in Chrome). Since 2026-12-19 the easier one is **any PR or issue conversation page** of the repository: `find` the hidden comment-box file input (`input[type=file]#fc-new_comment_field`), `file_upload` the MP4s (the files must sit in a folder shared with the browser session; up to 10 MB per call; URLs come back in the order given), read the URLs from `#new_comment_field`, clear the box and never post. The other is the **wiki page editor**, in the maintainer's signed-in browser (Claude in Chrome or another browser tool):

1. Open `https://github.com/OWNER/REPO/wiki/_new`. The wiki must exist; if it does not, see the first-page step in SKILL.md.
2. Find the file input (`#wiki-fileupload`, accepts `.mp4 .mov .webm` and images) and upload all clips to it (Claude in Chrome: `find` "file input", then `file_upload` on that ref).
3. Wait a few seconds, then read the textarea: one `user-attachments` URL per file.
4. Leave without saving (navigate away with force). The uploads stay.

Routes that failed:
- The new-issue form has no file input until a click, and the click opens a native file picker.
- Sending the bytes into the page as base64 works, but costs too many tokens above about 40 KB.
- The upload endpoint mentioned in blog posts (`uploads.github.com` with `gh auth token`) is not documented. Not tried.

Parallel uploads can come back in any order. Match each URL to its file by length. In the page:

```js
const v=document.createElement('video'); v.preload='metadata'; v.src='/user-attachments/assets/<uuid>';
await new Promise(r=>v.onloadedmetadata=r); v.duration
```

Two clips with the same length (musicwright 2026-12-05: two 28.7 s clips) cannot be told apart this way, and an in-page ranged `fetch` of the asset fails. Clear the textarea and upload each such clip alone; use that URL.

`curl` without a session gets a 9-byte reply, so it cannot check these URLs.

## 3. Place on the pages

```markdown
## Hear it

Short line on what the sounds are and how they were made.

**Explosion**: `command that made it`

https://github.com/user-attachments/assets/<uuid>
```

- README: a branch and a PR. In the wiki clone: commit and push.
- Check on the live page, every time: each attachment line must render a `<video` (a fresh asset 404s for anonymous HEAD until a page references it, then plays). `wikiwright.py check` flags `.mp3`/`.wav`/`.ogg` links, `<audio>`/`<video>` tags and MP4 links that are not attachments.
- Check: on the repo page, `document.querySelectorAll('article video').length`; for the wiki, fetch `/OWNER/REPO/wiki` and count `<video`.
