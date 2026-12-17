import sys
from PIL import Image, ImageDraw, ImageFont
font = ImageFont.truetype(sys.argv[1], 48)
lines = sys.argv[3:]
W = 60*max(len(l) for l in lines)+20; H = 130*len(lines)
img = Image.new("RGB",(W,H),"white"); d = ImageDraw.Draw(img)
lab = ImageFont.load_default()
for r,l in enumerate(lines):
    for i,c in enumerate(l):
        d.text((10+60*i, 130*r+10), c, font=font, fill="black")
        d.text((10+60*i+15, 130*r+90), c, font=lab, fill="red")
img.save(sys.argv[2])
