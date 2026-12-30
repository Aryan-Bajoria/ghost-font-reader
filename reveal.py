"""Outline text hidden in moving noise: python reveal.py <video> <outline.png>"""
import sys
import cv2
import numpy as np

FRAMES, BLUR = 30, 3  # frames to compare (about a second), smoothing radius in pixels


def read_frames(path, count):
    video = cv2.VideoCapture(path)
    frames = [video.read()[1] for _ in range(count)]
    return [np.float32(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)) for frame in frames if frame is not None]


def shift(image, dx, dy):
    return cv2.warpAffine(image, np.float32([[1, 0, dx], [0, 1, dy]]), image.shape[::-1])


def outline(frames):
    ahead = behind = 0
    for prev, curr in zip(frames, frames[1:]):
        (dx, dy), _ = cv2.phaseCorrelate(prev, curr)  # how most of the noise moved
        ahead += (shift(prev, dx, dy) - curr) ** 2  # what did not follow that motion, seen from the later frame
        behind += (prev - shift(curr, -dx, -dy)) ** 2  # and from the earlier one
    residual = cv2.GaussianBlur(np.minimum(ahead, behind), (0, 0), BLUR)  # the letters are where both agree
    residual = cv2.normalize(residual, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)
    letters = cv2.threshold(residual, 0, 255, cv2.THRESH_OTSU)[1]
    return 255 - cv2.morphologyEx(letters, cv2.MORPH_GRADIENT, None)


if __name__ == "__main__":
    cv2.imwrite(sys.argv[2], outline(read_frames(sys.argv[1], FRAMES)))
