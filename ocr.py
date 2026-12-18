import numpy as np
from PIL import Image, ImageDraw, ImageFont
from rapidocr import RapidOCR
import mss
from capture import read_screen

engine = RapidOCR(params={
    "Global.max_side_len": 3000,
    "Det.limit_type": "max",
    "Det.limit_side_len": 2560,
})             

if __name__ == "__main__":    
    with mss.MSS() as sct:
        screen = read_screen(sct,2)
        result = engine(screen.img)   
        if result.txts is None:
            print("ничего нет")
        else:
            for text, score in zip(result.txts, result.scores):
                print(f"{score:.2f}  {text}")