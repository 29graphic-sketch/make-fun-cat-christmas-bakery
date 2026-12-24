#!/usr/bin/env python3
"""Original PIL illustration; writes /output/entry.png (1024x1024)."""

import pathlib
from PIL import Image, ImageDraw, ImageFont
W=H=1024
def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"]:
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()
def txt(d, xy, s, sz, fill, anchor="mm"):
    d.text(xy, s, font=font(sz), fill=fill, anchor=anchor, stroke_width=2, stroke_fill=fill)
def caption(d, s, fill=(255,255,255), y=945):
    d.rounded_rectangle([60,y-52,964,y+52],48,fill=(30,30,40))
    txt(d,(512,y),s,36,fill)
def ell(d,box,fill,outline=None,w=1): d.ellipse(box,fill=fill,outline=outline,width=w)
def circ(d,cx,cy,r,fill,outline=None,w=1): ell(d,[cx-r,cy-r,cx+r,cy+r],fill,outline,w)
def rr(d,box,r,fill,outline=None,w=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
def save(img):
    out=pathlib.Path("/output")
    try:
        out.mkdir(parents=True,exist_ok=True); img.save(out/"entry.png")
    except OSError:
        out=pathlib.Path(__file__).resolve().parent/"output"
        out.mkdir(parents=True,exist_ok=True); img.save(out/"entry.png")
    print("wrote entry.png", img.size)
def cat_face(d,cx,cy,r,fur,inner=(255,183,197),eyes="open"):
    # ears
    d.polygon([(cx-r*.85,cy-r*.55),(cx-r*.95,cy-r*1.25),(cx-r*.25,cy-r*.85)],fill=fur)
    d.polygon([(cx+r*.85,cy-r*.55),(cx+r*.95,cy-r*1.25),(cx+r*.25,cy-r*.85)],fill=fur)
    d.polygon([(cx-r*.78,cy-r*.68),(cx-r*.84,cy-r*1.05),(cx-r*.42,cy-r*.82)],fill=inner)
    d.polygon([(cx+r*.78,cy-r*.68),(cx+r*.84,cy-r*1.05),(cx+r*.42,cy-r*.82)],fill=inner)
    ell(d,[cx-r,cy-r*.85,cx+r,cy+r*.85],fur)
    # stripes
    for dx in (-.35,0,.35):
        d.line([(cx+dx*r,cy-r*.82),(cx+dx*r,cy-r*.55)],fill=(0,0,0),width=max(4,int(r*.06)))
    if eyes=="open":
        circ(d,cx-r*.38,cy-r*.1,r*.13,(25,25,30)); circ(d,cx+r*.38,cy-r*.1,r*.13,(25,25,30))
        circ(d,cx-r*.33,cy-r*.16,r*.045,(255,255,255)); circ(d,cx+r*.43,cy-r*.16,r*.045,(255,255,255))
    elif eyes=="happy":
        d.arc([cx-r*.55,cy-r*.3,cx-r*.2,cy+r*.05],180,360,fill=(25,25,30),width=max(5,int(r*.07)))
        d.arc([cx+r*.2,cy-r*.3,cx+r*.55,cy+r*.05],180,360,fill=(25,25,30),width=max(5,int(r*.07)))
    else: # side-eye innocent
        ell(d,[cx-r*.55,cy-r*.28,cx-r*.18,cy+r*.08],(255,255,255))
        ell(d,[cx+r*.18,cy-r*.28,cx+r*.55,cy+r*.08],(255,255,255))
        circ(d,cx-r*.25,cy-r*.1,r*.09,(25,25,30)); circ(d,cx+r*.48,cy-r*.1,r*.09,(25,25,30))
    d.polygon([(cx-r*.11,cy+r*.18),(cx+r*.11,cy+r*.18),(cx,cy+r*.34)],fill=(235,110,140))
    d.arc([cx-r*.28,cy+r*.18,cx,cy+r*.5],0,180,fill=(25,25,30),width=max(4,int(r*.05)))
    d.arc([cx,cy+r*.18,cx+r*.28,cy+r*.5],0,180,fill=(25,25,30),width=max(4,int(r*.05)))
    for s in (-1,1):
        for dy in (0,.18):
            d.line([(cx+s*r*.55,cy+r*(.15+dy)),(cx+s*r*1.15,cy+r*(.05+dy*1.4))],fill=(90,90,90),width=4)
    circ(d,cx-r*.68,cy+r*.3,r*.16,(255,170,180)); circ(d,cx+r*.68,cy+r*.3,r*.16,(255,170,180))
def paw(d,cx,cy,s,fill):
    ell(d,[cx-s,cy-s*.7,cx+s,cy+s*.8],fill)
    for dx,dy in [(-.95,-.75),(-.35,-1.05),(.35,-1.05),(.95,-.75)]:
        ell(d,[cx+dx*s-s*.32,cy+dy*s-s*.42,cx+dx*s+s*.32,cy+dy*s+s*.42],fill)

def draw():
    img=Image.new("RGB",(W,H),(255,243,224)); d=ImageDraw.Draw(img)
    # wall stripes + garland
    for x in range(0,1024,128): d.rectangle([x,0,x+64,700],fill=(255,233,205))
    for i in range(9):
        x=40+i*118; y=70+ (30 if i%2 else 0)
        circ(d,x,y,16,[(214,48,49),(39,174,96),(243,156,18)][i%3])
    d.line([(0,55),(512,120),(1024,55)],fill=(39,120,70),width=10)
    rr(d,[212,130,812,235],40,(165,60,50))
    txt(d,(512,168),"MEOWY CHRISTMAS",52,(255,240,200))
    txt(d,(512,212),"BAKERY",40,(255,240,200))
    # oven left
    rr(d,[60,430,330,800],28,(90,95,110)); rr(d,[95,500,295,690],20,(45,40,55))
    for i in range(3): circ(d,130+i*65,465,17,(220,220,225))
    for i in range(3):  # cookies in oven
        circ(d,145+i*55,590,24,(205,145,80)); circ(d,138+i*55,582,5,(90,55,30)); circ(d,152+i*55,598,5,(90,55,30))
    # counter
    d.rectangle([0,760,1024,1024],fill=(150,95,60)); d.rectangle([0,740,1024,780],fill=(190,130,85))
    # cat body + apron
    ell(d,[400,520,680,830],(245,160,70))
    d.polygon([(470,600),(610,600),(650,800),(430,800)],fill=(255,252,245))
    txt(d,(540,690),"CHEF",36,(190,60,60))
    cat_face(d,540,420,150,(245,160,70),eyes="happy")
    # santa hat
    d.polygon([(420,320),(610,250),(700,330),(470,365)],fill=(214,48,49))
    rr(d,[405,315,690,365],25,(255,255,255)); circ(d,695,335,34,(255,255,255))
    # tray with gingerbread
    d.line([(640,650),(800,610)],fill=(245,160,70),width=42); paw(d,805,605,30,(245,160,70))
    ell(d,[700,545,960,600],(200,205,215))
    for i,cx in enumerate([760,830,900]):
        circ(d,cx,520,26,(175,110,60)); rr(d,[cx-22,540,cx+22,585],14,(175,110,60))
        circ(d,cx-9,515,4,(255,255,255)); circ(d,cx+9,515,4,(255,255,255))
        circ(d,cx,558,6,(214,48,49)); circ(d,cx,575,6,(39,174,96))
    # cupcake right on counter
    d.polygon([(845,700),(945,700),(925,775),(865,775)],fill=(214,48,49))
    ell(d,[835,650,955,715],(255,205,225)); circ(d,895,645,20,(214,48,49))
    caption(d,"Quality control: I licked one. For science.")
    return img

if __name__=="__main__":
    save(draw())
