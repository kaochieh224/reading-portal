"""Original stroke alphabet for small serial plates, graduations and keys."""
GLYPHS="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ-./:+%!?=<>*# "
# Each point is on a 5 by 7 drafting grid. Pen up separates paths.
PATHS=[
    "103041453616050110 0531", "01202026 0646", "0110304142040646",
    "004023334445361605", "36300444", "40000313234345361605", "413010010516364543331303",
    "004016", "103041423313020110 1304051636454433", "051636454130100102133343",
    "060110304146 0343", "00063645443303 0030414233", "4130100105163645",
    "00063645413000", "40000646 0323", "400006 0323", "41301001051636454424",
    "0006 4046 0343", "0040 2026 0646", "00404045361605", "0006 400346",
    "000646", "0600224046", "06004640", "103041453616050110", "06003041423303",
    "103041443615050110 2446", "06003041423303 2346", "4110010213334445361605",
    "0040 2026", "000516364540", "0003264340", "0006234640", "0046 0640",
    "002340 2326", "00400646", "0343", "2526", "0640", "2122 2425", "2026 0343",
    "0640 0010110100 3545463635", "2024 2526", "01103041422324 2526",
    "0242 0444", "410345", "014305", "012345 4105 2026", "1016 3036 0242 0444", "",
]


def make():
    import numpy as np
    from PIL import Image, ImageDraw
    from textures import field, pbr, light, mix
    assert len(GLYPHS)==len(PATHS)
    mask=Image.new("L",(1024,1024))
    draw=ImageDraw.Draw(mask)
    for j,path in enumerate(PATHS):
        for row in (0,5):
            u,v=12+100*(j%10),12+100*(row+j//10)
            for line in path.split():
                pts=[(u+20+15*int(x),v+12+12*int(y)) for x,y in zip(line[::2],line[1::2])]
                draw.line(pts,fill=255,width=9,joint="curve")
                for x,y in pts:
                    draw.ellipse((x-4,y-4,x+4,y+4),fill=255)
    image=np.asarray(mask.resize((512,512), Image.Resampling.LANCZOS))/255
    shape=(512,512)
    cloud=field(19,shape)+.51*field(56,shape)
    grain=field(400,shape)
    fade=np.clip(.084+.11*cloud+.09*grain+.16*field(103,shape),0,.91)
    k=image*(1-fade)
    k[256:]=1-k[256:]
    swatch=mix((25,26,24),(219,202,165),k)
    pbr("stencil",light(swatch,1+.047*cloud+.066*grain),.35*image+.055*grain,
        .43+.19*k+.061*cloud,1-.83*k,intensity=.39)


if __name__=="__main__":
    make()
