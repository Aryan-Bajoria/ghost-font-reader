"""Make a test clip whose text exists only in how the noise moves: python make_demo.py "READ ME" demo.mp4"""
import sys
import cv2
import numpy as np

WIDTH, HEIGHT, FRAMES, SPEED = 640, 360, 60, 2
FONT, SCALE, THICKNESS = cv2.FONT_HERSHEY_DUPLEX, 3.5, 9

text, path = sys.argv[1], sys.argv[2]
inside, outside = np.random.default_rng(0).integers(0, 2, (2, HEIGHT, WIDTH), np.uint8) * 255
(text_width, text_height), _ = cv2.getTextSize(text, FONT, SCALE, THICKNESS)
letters = np.zeros((HEIGHT, WIDTH), np.uint8)
cv2.putText(letters, text, ((WIDTH - text_width) // 2, (HEIGHT + text_height) // 2), FONT, SCALE, 255, THICKNESS)

video = cv2.VideoWriter(path, cv2.VideoWriter_fourcc(*"mp4v"), 30, (WIDTH, HEIGHT), isColor=False)
for t in range(FRAMES):  # noise inside the letters scrolls down, noise outside scrolls up
    video.write(np.where(letters, np.roll(inside, SPEED * t, 0), np.roll(outside, -SPEED * t, 0)))
video.release()
