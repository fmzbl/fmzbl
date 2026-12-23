"""Prepare WebP views of the sketchbook without changing any source photo.

Run python3 tools/scan.py [--sheet /tmp/contact.jpg] with numpy and opencv-python.
No content synthesis. All crops and deskew angles are fixed, in page coordinates.
"""
import argparse
from pathlib import Path
import cv2 as cv
import numpy as np

BASE = Path(__file__).resolve().parents[1] / 'assets'
OUT = BASE / 'scans'

# Percent of the source frame. Edge-to-edge paint or ink gets the full frame.
# Rotation is only used where the principal axes of a drawing help align it.
CROP = {
    1: (6, 24, 67, 59, -9), 2: (13, 7, 73, 55, 2),
    3: (7, 13, 73, 50, -2), 4: (3, 20, 58, 64, 0),
    5: (23, 0, 100, 90, 0), 6: (12, 0, 98, 83, 0),
    7: (6, 6, 78, 97, 0), 8: (10, 17, 96, 84, 0),
    10: (15, 25, 97, 83, 0), 11: (11, 12, 93, 68, 0),
    12: (15, 10, 88, 81, 0), 13: (3, 14, 86, 77, -2),
    14: (19, 13, 76, 85, -2), 15: (10, 21, 85, 73, 2),
    16: (14, 10, 87, 73, 0), 17: (0, 4, 100, 98, 0),
    18: (12, 23, 97, 70, 0), 19: (12, 16, 92, 69, 0),
    20: (9, 7, 87, 65, 0), 21: (0, 0, 99, 100, 0),
    24: (0, 8, 91, 91, 0), 25: (5, 14, 98, 87, 0),
    35: (0, 0, 100, 99.5, 0)
}


def crop(source, i):
    l, t, r, b, angle = CROP.get(i, (0, 0, 100, 100, 0))
    h, w = source.shape[:2]
    x, y, x2, y2 = (round(z * length / 100)
                    for z, length in zip((l, t, r, b), (w, h, w, h)))
    if angle:
        rot = cv.getRotationMatrix2D(((x+x2)/2, (y+y2)/2), angle, 1)
        source = cv.warpAffine(source, rot, (w,h), flags=cv.INTER_CUBIC)
    return source[y:y2, x:x2]


def illumination(im, i):
    # Sample the brightest part of each block and fit a smooth surface to
    # unpainted paper, iteratively rejecting ink, paint and cast shadows.
    small = cv.resize(im, (360, 408), interpolation=cv.INTER_AREA).astype('float32')
    blocks = small.reshape(17,24,15,24,3).transpose(0,2,1,3,4).reshape(-1,576,3)
    brightness = blocks.mean(axis=2)
    idx = np.argsort(brightness, axis=1)[:,455:535]
    samples = np.take_along_axis(blocks, idx[:,:,None], axis=1).mean(axis=1)

    def basis(h, w):
        y, x = np.mgrid[-1:1:complex(h), -1:1:complex(w)]
        return np.column_stack([z.ravel() for z in
                                [x*0+1, x, y, x*y, x*x, y*y]])
    matrix = basis(17, 15)
    if i in (31,34):  # limited exposed canvas for a spatial model
        return np.array([228, 239, 248] if i==31 else [215, 235, 250], np.float32)
    eligible = ((samples.mean(axis=1) > np.percentile(samples.mean(axis=1), 90)-57)
                & (np.ptp(samples,axis=1)<53))
    active = eligible.copy()
    for limit in [24, 14, 9, 7]:
        coef = np.linalg.lstsq(matrix[active], samples[active], rcond=None)[0]
        active = eligible & (np.abs(samples - matrix @ coef).mean(axis=1) < limit)
    field = (basis(84, 72) @ coef).reshape(84, 72, 3)
    return cv.resize(field.astype('float32'), im.shape[1::-1], interpolation=cv.INTER_CUBIC)


def correct(i):
    src = BASE / 'pieces' / (str(i) + ('.jpg' if i == 35 else '.jpeg'))
    img = crop(cv.imread(str(src)), i)
    factor = min(1, 1920 / max(img.shape[:2]))
    if factor < 1:
        img = cv.resize(img, None, fx=factor, fy=factor, interpolation=cv.INTER_AREA)
    balanced = img / illumination(img, i)
    if i <= 30:
        # Gentle toe on thin ballpoint lines, less contrast on dense brushwork.
        gain = 1.64 if i <= 8 or i in (20, 22, 23) else (1.09 if i >= 26 else 1.26)
        density = np.clip(1-balanced, 0, 1)
        if i <= 8 or i == 25:
            density *= .18 + .82*np.clip((density.max(axis=2, keepdims=True)-.031)/.11, 0, 1)
        if i == 17:
            # Correct the soft shadow in the lower-right margin, away from ink.
            h, w = density.shape[:2]
            y,x = np.ogrid[:h,:w]
            corner = np.clip((x/w-.7)*3.3,0,1) * np.clip((y/h-.84)*6.2,0,1)
            density *= (1 - np.sqrt(corner))[:,:,None]
        if 9 <= i <= 24 or 27 <= i <= 28:
            # Suppress low-contrast reverse-page show-through. Paint, colored
            # marks and ink vary continuously, never threshold to pure black.
            weight = np.clip((density.max(axis=2,keepdims=True)-.035)/.24, 0, 1)
            if i in (11, 13, 14, 15, 16, 17, 18, 20, 27, 28):
                weight = np.clip((density.max(axis=2,keepdims=True)-.09)/.24, 0, 1)
                density *= .10 + .9*weight**2
            else:
                density *= .26 + .74*weight
        out = 255 * (1-density)**gain
    else:
        # Keep hues from the pigments. Leave fine weave and impasto visible.
        out = 246 * balanced
    return np.clip(out+.5,0,255).astype('uint8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sheet', type=Path)
    args = parser.parse_args()
    cv.setNumThreads(1)
    OUT.mkdir(exist_ok=True)
    sheet = np.full((5*298,7*227,3),207,np.uint8)
    for i in range(1,36):
        image = correct(i)
        target = OUT / f'{i}.webp'
        if not cv.imwrite(str(target), image, [cv.IMWRITE_WEBP_QUALITY, 90]):
            raise OSError(target)
        if args.sheet:
            image=cv.imread(str(target))
            ratio=min(215/image.shape[1],264/image.shape[0])
            thumb=cv.resize(image,None,fx=ratio,fy=ratio,interpolation=cv.INTER_AREA)
            h,w=thumb.shape[:2]
            y,x=divmod(i-1,7)
            top=y*298+(268-h)//2
            left=x*227+(227-w)//2
            sheet[top:top+h,left:left+w]=thumb
            cv.putText(sheet,str(i),(x*227+100,y*298+288),cv.FONT_HERSHEY_SIMPLEX,.52,(0,0,0),1,cv.LINE_AA)
    if args.sheet and not cv.imwrite(str(args.sheet),sheet,[cv.IMWRITE_JPEG_QUALITY,95]):
        raise OSError(args.sheet)


if __name__ == '__main__':
    main()
