from PIL import Image,ImageFont,ImageDraw
from matplotlib.font_manager import findfont,FontProperties
from audit import stats
im=Image.new('RGB',(1200,1350),'#102e31')
d=ImageDraw.Draw(im)
cream='#faf5e8';ink='#102e31';gold='#ffe172';mint='#61d9b6';peach='#ffa46c'
def txt(x,y,s,n,col=cream,b=True):
    d.text((x,y),s,font=ImageFont.truetype(findfont(FontProperties(family='DejaVu Sans',weight='bold' if b else 'normal')),n),fill=col)
txt(60,52,'WAITLAB    /    DAY 14',26,gold);txt(889,52,'ADNAN ALAM',26)
txt(55,127,'Six buses an hour.',86)
txt(55,239,'64% longer wait.',92,gold)
txt(60,375,'What changes when buses arrive in pairs?',42,cream,False)
for y,gaps,title in [(490,[10]*6,'EVEN SERVICE'),(765,[2,18]*3,'BUNCHED SERVICE')]:
    d.rounded_rectangle((55,y,1145,y+242),25,cream)
    txt(90,y+34,title,28,ink);txt(754,y+28,f'{stats(gaps)[0]:.1f} min avg wait',34,ink)
    x=90
    for g in gaps:
        d.rounded_rectangle((x,y+103,x+g*17-4,y+166),6,mint if g==10 else peach)
        txt(x+g*8.5-(18 if g>=10 else 10),y+116,str(g),26,ink)
        x+=g*17
    txt(91,y+186,'Minutes between consecutive buses',23,ink,False)
txt(60,1064,'90% of random arrivals fall in the 18-minute gaps.',37)
txt(60,1137,'Those three gaps take up 54 minutes of the hour.',34,cream,False)
d.line((60,1233,1140,1233),fill=mint,width=2)
txt(60,1263,'Synthetic timetable   /   Uniform arrivals   /   Unlimited seats   /   AI-assisted',25,cream,False)
im.save('waitlab.png')
