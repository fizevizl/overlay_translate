import mss
import numpy as np 
from PIL import Image
from dataclasses import dataclass

@dataclass
class Screen:
    img: np.ndarray
    left: int
    top: int

def read_screen(sct, number):
    shot = sct.grab(sct.monitors[number])
    area = np.array(shot)
    cut_arr = area[:, :, :3]
    flipped_cut_arr = cut_arr[:, :, ::-1]
    return Screen(img=flipped_cut_arr, left=shot.left, top=shot.top)

if __name__ == "__main__":    
    with mss.MSS() as sct:
        for i,monitor in enumerate(sct.monitors):
            print(i, monitor)

        screen = read_screen(sct,i)

        Image.fromarray(screen.img).save("screen_flipped_cut_bgr.png")
        print(screen.img.shape)
        print(screen.img[50, 70])
