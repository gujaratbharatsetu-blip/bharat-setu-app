"""Blank New Year 2027 greeting letter (card-2027.webp); the visitor's name is written on it in the browser.
usage: make_card.py <Bharat-Setu-video folder> <picture that holds the signature>"""
import re,sys,textwrap
from PIL import Image,ImageDraw
R=sys.argv[1].rstrip('/')+'/'
ny=open(R+'assets/posters/newyear_2027_letters/ny.py').read()
exec(ny.split('people=[')[0].replace("R='/home/claude/bharat-setu-video/'","R=%r"%R))
exec(textwrap.dedent(ny[ny.index("    im=Image.new('RGB',(W,H)"):ny.index("    d.text((90,470)")]))
d.text((1564,470),'તા. 1 જાન્યુઆરી 2027',font=N(34,700),fill=INK,anchor='rm')
d.text((W//2,580),'નૂતન વર્ષાભિનંદન 2027',font=N(84,900),fill=RED,anchor='mm')
d.line([(560,650),(1094,650)],fill=SAF,width=6)
mp=gmap(None,470)
red=Image.new('RGBA',mp.size,RED+(255,));red.putalpha(mp.getchannel('A'));im.paste(red,(90,1790),red)
d=ImageDraw.Draw(im)
d.text((325,1790+mp.height+28),'આપનું ગુજરાત',font=N(34,900),fill=RED,anchor='mm')
cx,cy=870,1980
for r,w in [(125,7),(108,3)]: d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=NAVY,width=w)
d.text((cx,cy-50),'ભારત સેતુ',font=N(34,900),fill=NAVY,anchor='mm');d.text((cx,cy+5),'2027',font=N(58,900),fill=RED,anchor='mm');d.text((cx,cy+58),'નવું વર્ષ',font=N(30,900),fill=NAVY,anchor='mm')
src=Image.open(sys.argv[2]).convert('RGB').resize((1624,2296),Image.LANCZOS)
sig=src.crop((1165,1842,1545,1940))
# keep only the blue ink
a=sig.convert('L').point(lambda v:0 if v>235 else 255 if v<150 else int((235-v)*3))
im.paste(sig,(1168,1850),a)
d=ImageDraw.Draw(im)
d.text((1560,1825),'સ્નેહ સહ,',font=N(40,700),fill=INK,anchor='rm')
d.text((1560,2010),'આશિષ વઘાસિયા',font=N(52,900),fill=NAVY,anchor='rm')
d.text((1560,2078),'ફાઉન્ડર, ભારત સેતુ ન્યુઝ',font=N(34,700),fill=RED,anchor='rm')
exec(textwrap.dedent(ny[ny.index('    d.rectangle([0,2215'):ny.index("    fn=f'NewYear")]))
im.save('card-2027.webp',quality=90)
