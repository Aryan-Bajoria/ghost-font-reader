# noise-text-reveal

Reads text that only exists in motion.

"Ghost Font" videos hide words in noise. Every paused frame is plain static, but the noise inside the letters moves differently from the noise around them, so a person can read the words while the video plays and a screenshot shows nothing. `reveal.py` turns about a second of such a video into one image with the letters outlined, in 23 lines of NumPy and OpenCV and no neural network.

| The video (pause it and the words are gone) | What `reveal.py` writes |
| --- | --- |
| ![Moving noise](docs/demo.gif) | ![Outlined letters](docs/outline.png) |

## How it works

1. Take the frames two at a time.
2. Measure how most of the noise moved between the two (phase correlation).
3. Undo that motion and subtract. The background cancels out, and whatever moved differently is left: the letters.
4. Do this from both frames' point of view and keep only where they agree, which removes the smear along the letter edges.
5. Add up 30 frames, blur, threshold (Otsu) and trace the edge.

Nothing is assumed about direction or speed, so the same code handles noise that scrolls opposite ways inside and outside the letters, letters that move over a frozen background, and regions that are re-randomised every frame.

## Run it

```bash
pip install numpy opencv-python
```

```bash
python make_demo.py "READ ME" demo.mp4
```

```bash
python reveal.py demo.mp4 outline.png
```

`make_demo.py` only exists so there is something to try it on; any video of this kind works.

## How well it works

- 12 real clips of the trend, taken from public GitHub repositories: all 12 messages are readable from the outline.
- 34 generated clips with known answers (different noise styles, speeds and directions, duplicated frames from screen recordings, rescaling and heavy compression): 32 solved. The two failures were built to break it: a shape that travels across the frame, and a background split into two motions.

## Limits

- It looks at the first 30 frames, and the text has to stay roughly in place for that long.
- It expects one dominant motion per pair of frames. Several independent background motions defeat it.
- The output is an outline for a person or a model to read. Reading it automatically (OCR or a vision model) is the next step and is not part of this script.
