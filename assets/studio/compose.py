"""Compose the original SceneKit motion scenes and designed profile artwork.
Usage: python compose.py <rendered-frame-dir> <public-language-json> <public-contributions-html>
"""
from PIL import Image,ImageDraw,ImageFont
import pathlib,sys,math,json,re,datetime,collections,numpy as np
OUT=pathlib.Path(__file__).parent; FRAMES=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else OUT
PAPER='#111827'; PALE='#24273A'; NAVY='#1D2635'; INK='#F3F4F6'; DIM='#BBC6D4'; BLUE='#34D399'; ORANGE='#F5C77B'; MINT='#A78BFA'; WHITE='#F3F4F6'; BORDER='#39465A'; GRAY='#9CAEBE'
SUP='/System/Library/Fonts/Supplemental/'
def font(n,b=False,mono=False,serif=False):
    mac='/System/Library/Fonts/Menlo.ttc' if mono else SUP+('Georgia.ttf' if serif else 'Arial Bold.ttf' if b else 'Arial.ttf')
    if pathlib.Path(mac).exists(): return ImageFont.truetype(mac,n)
    linux='/usr/share/fonts/truetype/dejavu/'+('DejaVuSansMono.ttf' if mono else 'DejaVuSerif.ttf' if serif else 'DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf')
    return ImageFont.truetype(linux,n)
def txt(d,p,s,n=24,c=INK,b=False,mono=False,serif=False,anchor=None):d.text(p,s,font=font(n,b,mono,serif),fill=c,anchor=anchor)
def rule(d,a,b,c=BORDER,w=1):d.line([a,b],fill=c,width=w)
def canvas(w,h,c=PAPER):
    if c!=PAPER:return Image.new('RGB',(w,h),c)
    # Subtle blue-black to forest/indigo lighting, not a flat monochrome fill.
    x,y=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h))
    base=np.tile(np.array([17,24,39],dtype=float),(h,w,1))
    base+=np.exp(-((x-0.95)**2*5+(y-0.14)**2*5))[:,:,None]*np.array([9,14,14])
    base+=np.exp(-((x-0.05)**2*5+(y-0.95)**2*6))[:,:,None]*np.array([8,2,13])
    return Image.fromarray(np.uint8(np.clip(base,0,255))).convert('RGB')
def frame(name,i):return Image.open(FRAMES/f'{name}-{i:03}.png').convert('RGB')
def dots(d,x,y,i,c=ORANGE):
    for k in range(6):
        color=c if k==i%6 else BORDER;d.ellipse((x+k*15,y,x+k*15+6,y+6),fill=color)
def save(name,arr,dur=50):
    arr[0].save(OUT/f'{name}.webp',save_all=True,append_images=arr[1:],duration=dur,loop=0,quality=84,method=4)
    arr[0].save(OUT/f'{name}.png');print(name,len(arr),(OUT/f'{name}.webp').stat().st_size,flush=True)
def hero(i):
    w,h=1100,520;im=canvas(w,h);d=ImageDraw.Draw(im)
    # Two-tone editorial cover, branded border/caption.
    d.rectangle((506,0,w,h),fill=NAVY)
    shot=frame('hero',i)
    # SceneKit background sampled to avoid visible seams
    scene_bg=shot.getpixel((0,0));d.rectangle((506,0,w,h),fill=scene_bg)
    scale=shot.width/700
    art=shot.crop(tuple(round(n*scale) for n in (42,125,658,610))).resize((570,449),Image.Resampling.LANCZOS)
    im.paste(art,(518,63))
    d=ImageDraw.Draw(im)
    rule(d,(505,0),(505,h),BORDER,2)
    txt(d,(35,95),'Akash H',83,INK,serif=True)
    d.rectangle((37,207,112,213),fill=ORANGE)
    txt(d,(35,246),'Full Stack Developer',33,INK,b=True)
    txt(d,(35,292),'Python · AI engineering',26,BLUE,b=True)
    txt(d,(35,374),'Building practical software.',24,DIM)
    txt(d,(35,409),'Exploring intelligent systems.',24,DIM)
    txt(d,(1070,33),'PYTHON · WEB · DATA · AI',15,GRAY,mono=True,anchor='ra')
    return im
def timeline(i):
    w,h=1100,390;im=canvas(w,h);d=ImageDraw.Draw(im)
    txt(d,(30,42),'Career journey',41,INK,serif=True)
    rule(d,(30,116),(1070,116),BORDER)
    items=[(142,'2022–2026','B.Tech / CSE','John Cox Memorial','CSI Institute of Technology',MINT),
          (414,'JUNE 2026','MEAN/MERN Stack','Developer Intern','Luminar Technolab',ORANGE),
          (686,'CURRENT','Full Stack','Developer','Reach Us Business Hub',BLUE),
          (957,'NEXT FOCUS','AI Engineering','LLMs · Automation','Intelligent agents',MINT)]
    rule(d,(142,181),(414,181),MINT,4)
    rule(d,(414,181),(686,181),BLUE,4)
    for x in range(690,955,18):rule(d,(x,181),(x+11,181),MINT,3)
    px=142+(957-142)*(i/48);d.ellipse((px-9,172,px+9,190),fill=ORANGE)
    for x,date,title,s1,s2,col in items:
        d.ellipse((x-13,168,x+13,194),fill=PAPER,outline=col,width=4);d.ellipse((x-4,177,x+4,185),fill=col)
        txt(d,(x,144),date,18,col,b=True,mono=True,anchor='mm')
        txt(d,(x,234),title,23,INK,b=True,anchor='mm')
        txt(d,(x,267),s1,19,INK if x in (414,686) else DIM,b=x in (414,686),anchor='mm')
        txt(d,(x,300),s2,18,DIM,anchor='mm')
    rule(d,(30,364),(1070,364),BORDER)
    return im
def stack(i):
    w,h=1100,390;im=canvas(w,h);d=ImageDraw.Draw(im)
    txt(d,(30,42),'Technologies I work with',42,INK,serif=True)
    rule(d,(30,116),(1070,116),BORDER)
    blocks=[('01','INTERFACE','React / Next.js','TypeScript','Tailwind CSS'),('02','LOGIC','Python / Node.js','Express','REST APIs'),('03','DATA','Supabase / PostgreSQL','MongoDB','Firebase'),('04','AI','Ollama / LLMs','TensorFlow','OpenCV')]
    for k,(num,title,a,b,c) in enumerate(blocks):
        x=30+k*266;active=(i//12)%4==k
        if k:rule(d,(x-12,136),(x-12,323),BORDER)
        txt(d,(x,158),title,26,INK,b=True)
        rule(d,(x,213),(x+225,213),[MINT,BLUE,ORANGE,MINT][k],4 if active else 2)
        txt(d,(x,233),a,20,INK,b=True)
        txt(d,(x,264),b,20,DIM)
        txt(d,(x,294),c,20,DIM)
    d.rectangle((0,342,w,h),fill=NAVY);txt(d,(30,357),'DEPLOY   /   Git · GitHub · Vercel · Linux',21,WHITE,mono=True)
    return im
pjs=[('vyron','VYRON CRM','Sales and quotation','Next.js · MongoDB','01'),
('oakridge','Oakridge','School management','Next.js · Supabase','02'),
('grocery','Smart Grocery OS','Retail operations','React · PostgreSQL','03'),
('solitude','Solitude','AI-assisted wellness','Next.js · Ollama','04'),
('freshkeep','FreshKeep','Expiry & inventory','React · REST API','05'),
('resume','Resume Builder','Documents & PDF','React · jsPDF','06')]
def project(i,p):
    name,title,desc,tech,num=p;w,h=600,435;im=canvas(w,h);d=ImageDraw.Draw(im)
    scene=frame(name,i); sc=scene.getpixel((0,0));d.rectangle((0,0,w,286),fill=sc)
    # Crop empty vertical margins while keeping the full object and place central scene.
    tile=scene.crop((0,48,390,342)).resize((390,294),Image.Resampling.LANCZOS)
    im.paste(tile,(105,0))
    d=ImageDraw.Draw(im)
    
    d.rectangle((0,286,w,h),fill=PAPER)
    d.rectangle((22,308,29,342),fill=BLUE if name=='vyron' else MINT)
    txt(d,(42,302),title,37,INK,serif=True)
    txt(d,(42,350),desc,24,DIM)
    txt(d,(42,392),tech,19,BLUE,b=True)
    txt(d,(576,393),'EXPLORE',15,ORANGE,b=True,mono=True,anchor='ra')
    return im
def contributions(i):
    html=pathlib.Path(sys.argv[3]).read_text()
    dates={id:dt for dt,id in re.findall(r'data-date="(\d{4}-\d{2}-\d{2})" id="([^"]+)"',html)}
    counts={}
    for id,v in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]+)</tool-tip>',html):
        m=re.match(r'(No|[\d,]+) contributions? on',v.strip())
        if id in dates and m:counts[dates[id]]=0 if m[1]=='No' else int(m[1].replace(',',''))
    end=datetime.date.fromisoformat(max(counts));start=end-datetime.timedelta(days=111)
    values=[sum(counts.get((start+datetime.timedelta(days=j)).isoformat(),0) for j in range(k*7,k*7+7)) for k in range(16)]
    maxv=max(values) or 1
    w,h=1100,440;im=canvas(w,h);d=ImageDraw.Draw(im)
    txt(d,(30,42),'Contribution activity',42,INK,serif=True);rule(d,(30,105),(1070,105),BORDER)
    txt(d,(35,149),str(sum(values)),89,BLUE,serif=True)
    txt(d,(35,252),'contributions shown',24,INK,b=True);txt(d,(35,289),'last 16 weeks',22,DIM)
    txt(d,(35,330),f'Peak week / {maxv}',22,ORANGE,b=True)
    x0=370;base=354
    for q in (0,.25,.5,.75,1):y=base-186*q;rule(d,(x0,y),(1065,y),BORDER)
    for k,n in enumerate(values):
        x=x0+k*42;y=base-max(2,n/maxv*186);col=ORANGE if i//3%16==k else BLUE
        d.rounded_rectangle((x,y,x+23,base),radius=2,fill=col)
        d.polygon([(x,y),(x+8,y-5),(x+31,y-5),(x+23,y)],fill='#FFE4B5' if col==ORANGE else '#A7F3D0')
        d.polygon([(x+23,y),(x+31,y-5),(x+31,base-5),(x+23,base)],fill='#9D723C' if col==ORANGE else '#167153')
        if n:txt(d,(x+15,y-13),str(n),16,DIM,b=True,anchor='mb')
    txt(d,(x0,374),start.strftime('%b %d'),18,DIM);txt(d,(1065,374),end.strftime('%b %d, %Y'),18,DIM,anchor='ra')
    txt(d,(35,409),'PUBLIC PROFILE SNAPSHOT · WEEKLY COUNTS',15,DIM,mono=True)
    return im
def languages(i):
    data=json.load(open(sys.argv[2]));counts=collections.Counter()
    for r in data['data']['user']['repositories']['nodes']:
        for edge in r['languages']['edges']:counts[edge['node']['name']]+=edge['size']
    total=sum(counts.values());items=counts.most_common(5);more=total-sum(c for _,c in items)
    if more:items.append(('Other',more))
    w,h=1100,390;im=canvas(w,h);d=ImageDraw.Draw(im)
    txt(d,(30,42),'Languages across my public projects',42,INK,serif=True)
    rule(d,(30,116),(1070,116),BORDER)
    cols=[BLUE,ORANGE,MINT,'#60A5FA','#F0ABFC','#94A3B8']
    x=35
    for k,(name,v) in enumerate(items):
        width=round(v/total*1030);d.rectangle((x,145,x+width,185),fill=cols[k]);x+=width
    for k,(name,v) in enumerate(items):
        x=35+k%3*350;y=220+k//3*70
        d.rectangle((x,y+3,x+16,y+19),fill=cols[k]);txt(d,(x+27,y),name,24,INK,b=True);txt(d,(x+27,y+32),f'{v/total*100:.1f}%',22,DIM,mono=True)
    rule(d,(35+int((i/48)*1030),139),(35+int((i/48)*1030),191),NAVY,2)
    txt(d,(35,357),'Public non-fork project code bytes · not a skills rating.',18,DIM)
    return im
def navigation(i,kind):
    labels={
      'portfolio':('Portfolio','Explore my work'),
      'linkedin':('LinkedIn','Connect with me'),
      'repositories':('Repositories','Browse my code')
    }
    title,subtitle=labels[kind]
    accent={'portfolio':ORANGE,'linkedin':'#60A5FA','repositories':BLUE}[kind]
    w,h=360,112
    im=canvas(w,h,PAPER);d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,w-2,h-2),radius=15,fill=NAVY,outline=BORDER,width=2)
    # Blue glass tile, white icon and a restrained traveling light along the edge.
    x0,y0=16,16
    d.rounded_rectangle((x0+4,y0+5,x0+79,y0+80),radius=13,fill='#0C121C',outline=BORDER,width=1)
    for q in range(75):
        fraction=q/74
        col=tuple(round(a+(b-a)*fraction) for a,b in zip((46,58,72),(24,32,44)))
        d.line((x0+3,y0+3+q,x0+75,y0+3+q),fill=col,width=1)
    d.rounded_rectangle((x0,y0,x0+78,y0+78),radius=13,outline=accent,width=2)
    if kind=='portfolio':
        d.rounded_rectangle((x0+14,y0+18,x0+64,y0+56),radius=5,outline=WHITE,width=3)
        rule(d,(x0+14,y0+28),(x0+64,y0+28),accent,2)
        for k in range(3):d.ellipse((x0+20+k*6,y0+22,x0+23+k*6,y0+25),fill=accent)
        rule(d,(x0+24,y0+36),(x0+42,y0+36),WHITE,3)
        rule(d,(x0+24,y0+44),(x0+52,y0+44),GRAY,3)
        rule(d,(x0+24,y0+50),(x0+37,y0+50),GRAY,2)
    elif kind=='linkedin':
        d.rounded_rectangle((x0+17,y0+17,x0+61,y0+61),radius=6,fill='#2563A8')
        txt(d,(x0+39,y0+39),'in',36,WHITE,b=True,anchor='mm')
    else:
        for (xx,yy) in [(24,20),(24,59),(56,23)]:d.ellipse((x0+xx-6,y0+yy-6,x0+xx+6,y0+yy+6),outline=WHITE,width=3)
        rule(d,(x0+24,y0+26),(x0+24,y0+53),WHITE,3)
        rule(d,(x0+56,y0+29),(x0+56,y0+40),accent,3)
        rule(d,(x0+56,y0+40),(x0+24,y0+49),accent,3)
    txt(d,(112,24),title,29,WHITE,b=True)
    txt(d,(112,65),subtitle,19,DIM)
    # Arrow drawn directly instead of relying on a font glyph.
    shift=2*math.sin(i*2*math.pi/40)
    xo=318+shift;yo=34-shift
    rule(d,(xo-9,yo+9),(xo+8,yo-8),accent,3)
    rule(d,(xo+8,yo-8),(xo+8,yo+1),accent,3)
    rule(d,(xo-1,yo-8),(xo+8,yo-8),accent,3)
    return im
# Responsive portrait artwork for GitHub's narrow mobile profile column.
def mobile_hero(i):
    w,h=680,700
    shot=frame('hero',i); scene_bg=shot.getpixel((0,0))
    im=canvas(w,h,scene_bg);d=ImageDraw.Draw(im)
    txt(d,(34,43),'Akash H',83,INK,serif=True)
    d.rectangle((36,144,104,150),fill=ORANGE)
    txt(d,(34,171),'Full Stack Developer',40,INK,b=True)
    txt(d,(34,222),'Python · AI engineering',33,BLUE,b=True)
    scale=shot.width/700
    art=shot.crop(tuple(round(n*scale) for n in (43,126,658,610))).resize((650,447),Image.Resampling.LANCZOS)
    im.paste(art,(15,264))
    return im
def mobile_journey(i):
    w,h=680,754;im=canvas(w,h);d=ImageDraw.Draw(im)
    txt(d,(35,25),'Career journey',47,INK,serif=True)
    rule(d,(35,92),(645,92),BORDER,2)
    entries=[
        ('2022–2026','B.Tech / CSE','John Cox Memorial CSI Institute',MINT),
        ('JUNE 2026','MEAN/MERN Stack Developer Intern','Luminar Technolab',ORANGE),
        ('CURRENT','Full Stack Developer','Reach Us Business Hub',BLUE),
        ('NEXT FOCUS','AI Engineering','LLMs · Automation · Intelligent agents',MINT)
    ]
    for j in range(3):
        a=132+155*j;b=a+155
        if j==2:
            for y in range(a+12,b,20):rule(d,(53,y),(53,min(y+11,b)),MINT,4)
        else:rule(d,(53,a),(53,b),BLUE if j==1 else MINT,4)
    py=132+(465*i/48);d.ellipse((44,py-9,62,py+9),fill=ORANGE)
    for k,(date,title,detail,col) in enumerate(entries):
        y=130+k*155
        d.ellipse((39,y-14,67,y+14),fill=PAPER,outline=col,width=4)
        d.ellipse((48,y-5,58,y+5),fill=col)
        txt(d,(89,y-27),date,24,col,mono=True,b=True)
        # one line if possible; longest title wraps naturally into two lines at full size.
        if k==1:
            txt(d,(89,y+8),'MEAN/MERN Stack',34,INK,b=True)
            txt(d,(89,y+46),'Developer Intern',34,INK,b=True)
            txt(d,(89,y+86),detail,26,DIM)
        else:
            txt(d,(89,y+8),title,34,INK,b=True)
            txt(d,(89,y+54),detail,25,DIM)
    return im
def mobile_stack(i):
    w,h=680,645;im=canvas(w,h);d=ImageDraw.Draw(im)
    txt(d,(35,26),'Technical toolkit',47,INK,serif=True)
    rule(d,(35,92),(645,92),BORDER,2)
    blocks=[('FRONTEND',['React / Next.js','TypeScript','Tailwind CSS'],MINT),
      ('BACKEND',['Python / Node.js','Express','REST APIs'],BLUE),
      ('DATA',['Supabase','PostgreSQL','MongoDB / Firebase'],ORANGE),
      ('AI & ML',['Ollama / LLMs','TensorFlow','OpenCV'],MINT)]
    for j,(title,tech,col) in enumerate(blocks):
        x=34+(j%2)*322;y=125+(j//2)*215
        txt(d,(x,y),title,29,col,b=True)
        rule(d,(x,y+44),(x+278,y+44),col,4 if (i//12)%4==j else 2)
        for k,line in enumerate(tech):txt(d,(x,y+63+39*k),line,27,INK if k==0 else DIM,b=k==0)
    rule(d,(35,534),(645,534),BORDER,2)
    txt(d,(35,553),'DEPLOYMENT',25,ORANGE,mono=True,b=True)
    txt(d,(35,588),'Git · GitHub · Vercel · Linux',30,INK)
    return im
def nav_mobile(i,kind):
    labels={'portfolio':('Portfolio',ORANGE),'linkedin':('LinkedIn','#60A5FA'),'repositories':('Code',BLUE)}
    title,col=labels[kind]
    w,h=220,160;im=canvas(w,h,NAVY);d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,w-2,h-2),radius=16,fill=NAVY,outline=BORDER,width=2)
    cx=110;cy=61
    if kind=='portfolio':
        d.rounded_rectangle((cx-35,cy-24,cx+35,cy+25),radius=7,outline=col,width=4)
        rule(d,(cx-35,cy-9),(cx+35,cy-9),col,3)
        for j in range(3):d.ellipse((cx-28+j*9,cy-18,cx-23+j*9,cy-13),fill=WHITE)
        for j in range(3):rule(d,(cx-20,cy+2+j*8),(cx+20-j*6,cy+2+j*8),WHITE,3)
    elif kind=='linkedin':
        d.rounded_rectangle((cx-30,cy-30,cx+30,cy+30),radius=8,fill='#2563A8')
        txt(d,(cx,cy-1),'in',47,WHITE,b=True,anchor='mm')
    else:
        pts=[(cx-25,cy-28),(cx-25,cy+27),(cx+27,cy-24)]
        rule(d,pts[0],pts[1],col,4);rule(d,pts[2],(cx+27,cy),col,4);rule(d,(cx+27,cy),(cx-25,cy+15),col,4)
        for x,y in pts:d.ellipse((x-7,y-7,x+7,y+7),fill=NAVY,outline=WHITE,width=3)
    txt(d,(cx,126),title,29,WHITE,b=True,anchor='mm')
    shift=2*math.sin(i*2*math.pi/40)
    rule(d,(184+shift,31-shift),(196+shift,19-shift),col,2)
    rule(d,(196+shift,19-shift),(196+shift,27-shift),col,2)
    rule(d,(188+shift,19-shift),(196+shift,19-shift),col,2)
    return im
def mobile_contrib(i,weeks,start,end):
    w,h=680,570;im=canvas(w,h);d=ImageDraw.Draw(im)
    txt(d,(35,30),'Contribution activity',43,INK,serif=True)
    rule(d,(35,91),(645,91),BORDER,2)
    txt(d,(35,108),str(sum(weeks)),85,BLUE,serif=True)
    txt(d,(35,212),'contributions in the last 16 weeks',26,DIM)
    txt(d,(35,253),f'Peak week: {max(weeks)}',28,ORANGE,b=True)
    maxv=max(weeks) or 1;base=480;x0=36
    for q in (0,.5,1):rule(d,(35,base-180*q),(645,base-180*q),BORDER)
    for j,value in enumerate(weeks):
        x=x0+j*38;top=base-max(2,value/maxv*180);col=ORANGE if i//3%16==j else BLUE
        d.rounded_rectangle((x,top,x+26,base),2,fill=col)
        if value:txt(d,(x+13,top-4),str(value),19,INK,b=True,anchor='mb')
    txt(d,(35,507),start.strftime('%b %d'),25,DIM)
    txt(d,(645,507),end.strftime('%b %d, %Y'),25,DIM,anchor='ra')
    return im
def mobile_lang(i,items,total):
    w,h=680,585;im=canvas(w,h);d=ImageDraw.Draw(im)
    txt(d,(35,30),'Public code languages',43,INK,serif=True)
    rule(d,(35,91),(645,91),BORDER,2)
    cols=[BLUE,ORANGE,MINT,'#60A5FA','#F0ABFC','#94A3B8'];x=35
    for j,(name,v) in enumerate(items):
        right=35+round(610*sum(z for _,z in items[:j+1])/total)
        if right>x:d.rectangle((x,130,right,170),fill=cols[j])
        x=right
    pointer=35+round(610*i/48);rule(d,(pointer,124),(pointer,177),INK,2)
    for j,(name,v) in enumerate(items):
        y=205+j*54;d.rounded_rectangle((35,y+4,60,y+29),radius=4,fill=cols[j])
        txt(d,(78,y),name,31,INK,b=True)
        txt(d,(645,y),f'{100*v/total:.1f}%',31,DIM,mono=True,anchor='ra')
    txt(d,(35,543),'Public project code bytes',23,DIM)
    return im
def vyron_feature(i,mobile=False):
    shot=frame('vyron',i);bg=shot.getpixel((0,0))
    if mobile:
        w,h=680,500;im=canvas(w,h,bg);d=ImageDraw.Draw(im)
        txt(d,(35,25),'From enquiry to quotation',39,INK,serif=True)
        rule(d,(35,84),(645,84),BORDER,2)
        tile=shot.crop((0,48,390,342)).resize((490,370),Image.Resampling.LANCZOS)
        im.paste(tile,(95,90));d=ImageDraw.Draw(im)
        for x,label,col in [(148,'Enquiry',BLUE),(340,'Pipeline',MINT),(530,'Quotation',ORANGE)]:
            txt(d,(x,459),label,28,col,b=True,anchor='mm')
        return im
    w,h=1100,365;im=canvas(w,h);d=ImageDraw.Draw(im)
    d.rectangle((574,0,w,h),fill=bg)
    tile=shot.crop((0,48,390,342)).resize((486,366),Image.Resampling.LANCZOS)
    im.paste(tile,(594,0));d=ImageDraw.Draw(im)
    txt(d,(34,31),'From enquiry',53,INK,serif=True)
    txt(d,(34,91),'to quotation.',53,INK,serif=True)
    rule(d,(35,162),(540,162),BORDER,2)
    stages=[(95,'Enquiry',BLUE),(280,'Pipeline',MINT),(465,'Quotation',ORANGE)]
    for j,(x,label,col) in enumerate(stages):
        if j<2:rule(d,(x,221),(stages[j+1][0],221),BORDER,4)
        d.ellipse((x-14,207,x+14,235),fill=PAPER,outline=col,width=3)
        txt(d,(x,259),label,26,col,b=True,anchor='mm')
    pulse=95+(465-95)*i/40;d.ellipse((pulse-6,215,pulse+6,227),fill=ORANGE)
    txt(d,(35,319),'Next.js APIs · Role-based access · MongoDB Atlas',19,DIM)
    return im
def navigation_studio(i,kind,mobile=False):
    titles={'portfolio':('Portfolio','Explore my work',ORANGE),
            'linkedin':('LinkedIn','Connect with me','#60A5FA'),
            'repositories':('Repositories','Browse my code',BLUE)}
    title,subtitle,col=titles[kind]
    shot=frame('nav-'+kind,i); bg=shot.getpixel((0,0))
    w,h=(220,160) if mobile else (360,124)
    im=canvas(w,h,bg);d=ImageDraw.Draw(im)
    if mobile:
        icon=shot.crop((47,47,253,253)).resize((111,111),Image.Resampling.LANCZOS)
        im.paste(icon,(54,7));d=ImageDraw.Draw(im)
        txt(d,(w//2,137),'Code' if kind=='repositories' else title,28,WHITE,b=True,anchor='mm')
        x,y=193,19
    else:
        icon=shot.crop((45,45,255,255)).resize((112,112),Image.Resampling.LANCZOS)
        im.paste(icon,(5,6));d=ImageDraw.Draw(im)
        txt(d,(123,28),title,28,WHITE,b=True)
        txt(d,(123,69),subtitle,19,DIM)
        x,y=336,26
    # Deliberate, quiet shape: no extra copy, no serial numbers.
    d.rounded_rectangle((1,1,w-2,h-2),radius=12,outline=BORDER,width=2)
    d.rounded_rectangle((1,1,5,h-2),radius=2,fill=col)
    rule(d,(x-11,y+11),(x,y),col,3)
    rule(d,(x-9,y),(x,y),col,3)
    rule(d,(x,y),(x,y+9),col,3)
    return im
def tactile_link(i,kind,mobile=False):
    """Original tactile-card motion. A physical-looking face presses and returns;
    no CSS or JavaScript hover events are required by GitHub's README renderer."""
    labels={'portfolio':('Portfolio','Explore my work',ORANGE,0.0),
            'linkedin':('LinkedIn','Connect with me','#60A5FA',0.14),
            'repositories':('Repositories','Browse my code',BLUE,0.28)}
    title,subtitle,accent,phase=labels[kind]
    w,h=(220,174) if mobile else (360,142)
    shot=frame('nav-'+kind,i%48);bg=shot.getpixel((0,0))
    p=(i/72+phase)%1
    travel=math.sin(math.pi*(p-0.28)/0.36)**2 if 0.28<=p<=0.64 else 0
    y=3+round(8*travel);faceh=h-23
    im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
    # Lower support and a pressed-face reveal provide visible depth.
    d.rounded_rectangle((6,13,w-6,h-2),radius=13,fill='#080D15',outline=BORDER,width=1)
    d.rounded_rectangle((6,10,w-6,h-6),radius=12,fill='#1B2634',outline=accent,width=2)
    d.rounded_rectangle((2,y,w-2,y+faceh+7),radius=13,fill='#101721',outline='#303C4B',width=2)
    d.rounded_rectangle((2,y,w-2,y+faceh),radius=13,fill=bg,outline=accent if travel>0.65 else BORDER,width=2)
    # Brushed, tinted top edge and concise iconography.
    d.line((15,y+3,w-15,y+3),fill=accent,width=1 if travel<0.5 else 2)
    if mobile:
        icon=shot.crop((47,47,253,253)).resize((105,105),Image.Resampling.LANCZOS)
        im.paste(icon,(57,y+6));d=ImageDraw.Draw(im)
        txt(d,(w//2,y+127),'Code' if kind=='repositories' else title,28,WHITE,b=True,anchor='mm')
        x,yy=194,y+22
    else:
        icon=shot.crop((45,45,255,255)).resize((106,106),Image.Resampling.LANCZOS)
        im.paste(icon,(9,y+6));d=ImageDraw.Draw(im)
        txt(d,(123,y+24),title,28,WHITE,b=True)
        txt(d,(123,y+64),subtitle,19,DIM)
        x,yy=336,y+27
    rule(d,(x-11,yy+11),(x,yy),accent,3)
    rule(d,(x-9,yy),(x,yy),accent,3)
    rule(d,(x,yy),(x,yy+9),accent,3)
    return im
if __name__ == "__main__":
    if "--navigation-only" not in sys.argv:
        save('hero-minimal',[hero(i) for i in range(72)],65)
    if "--navigation" in sys.argv or "--navigation-only" in sys.argv:
        for key in ("portfolio","linkedin","repositories"):
            save("nav-"+key+"-graphite",[navigation(i,key) for i in range(40)],50)
    if "--hero-only" not in sys.argv and "--navigation-only" not in sys.argv:
        save('journey-graphite',[timeline(i) for i in range(48)],45)
        save('stack-graphite',[stack(i) for i in range(48)],55)
        for p in pjs:save(p[0]+'-graphite',[project(i,p) for i in range(40)],50)
        save('contributions',[contributions(i) for i in range(48)],55)
        save('languages',[languages(i) for i in range(48)],55)
