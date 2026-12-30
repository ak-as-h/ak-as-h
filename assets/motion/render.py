"""Original profile illustrations. Animated WebP; render locally with Pillow and NumPy."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math, json, pathlib, collections, sys
OUT=pathlib.Path(__file__).parent
FONT='/System/Library/Fonts/Supplemental/Arial.ttf'
BOLD='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
MONO='/System/Library/Fonts/Menlo.ttc'
SERIF='/System/Library/Fonts/Supplemental/Georgia.ttf'
WHITE='#f5efe8'; MUTED='#b1b0bd'; GOLD='#f8be83'; GREEN='#79e8cc'; PURPLE='#b8b1ff'; BLUE='#8ac6ff'
def rgb(c):
    return tuple(int(c[i:i+2],16) for i in (1,3,5)) if isinstance(c,str) else c
def blend(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(rgb(a),rgb(b)))
def font(n,b=False,mono=False,serif=False):return ImageFont.truetype(MONO if mono else SERIF if serif else BOLD if b else FONT,n)
def txt(d,xy,s,n=24,c=WHITE,b=False,mono=False,anchor=None,serif=False):d.text(xy,s,font=font(n,b,mono,serif),fill=c,anchor=anchor)
def bg(w,h,accent=GOLD):
    X,Y=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h))
    a=np.exp(-((X-.80)**2*4+(Y-.43)**2*6)); b=np.exp(-((X-.15)**2*5+(Y-.8)**2*6))
    base=np.array([14,16,28])[None,None,:]+a[:,:,None]*np.array([16,20,29])[None,None,:]+b[:,:,None]*np.array([10,4,12])[None,None,:]
    base+=a[:,:,None]*np.array(rgb(accent))[None,None,:]*.055
    im=Image.fromarray(np.uint8(np.clip(base,0,255))).convert('RGB');d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,w-2,h-2),radius=22,outline='#4b4a58',width=2)
    for x in range(25,w-20,24):
        for y in range(25,h-20,24):
            if (x+y)%3==0:d.ellipse((x,y,x+1,y+1),fill='#343541')
    return im
def line(d,pts,fill,width=2):d.line(pts,fill=fill,width=width,joint='curve')
def pulse(d,a,b,t,color,r=4):
    q=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    for rad in (r*3,r*2,r):
        col=blend('#202335',color,{r*3:.20,r*2:.43,r:1}[rad]);d.ellipse((q[0]-rad,q[1]-rad,q[0]+rad,q[1]+rad),fill=col)
def poly(d,pts,fill,outline=None):d.polygon(pts,fill=fill,outline=outline,width=1)
def iso(origin,scale=1):
    def p(x,y,z):return (origin[0]+(x-y)*.88*scale,origin[1]+(x+y)*.47*scale-z*scale)
    return p
def slab(d,p,x,y,z,w,h,th,color,detail=True):
    a,b,c,e=[p(*q) for q in [(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z)]]
    a2,b2,c2,e2=[(q[0],q[1]+th) for q in (a,b,c,e)]
    poly(d,[e,c,c2,e2],blend(color,'#0b1020',.65),'#5c5263')
    poly(d,[b,c,c2,b2],blend(color,'#0b1020',.40),'#655b70')
    poly(d,[a,b,c,e],blend(color,'#101729',.59),blend(color,'#c5c1dc',.3))
    if detail:
        z+=.4
        for i in range(1,5):
            x1=x+w*i/5
            line(d,[p(x1,y+7,z),p(x1,y+h-7,z)],blend(color,'#182032',.70),1)
        for i in range(1,5):
            y1=y+h*i/5
            line(d,[p(x+7,y1,z),p(x+w-7,y1,z)],blend(color,'#182032',.70),1)
    return a,b,c,e
def panel(d,box,accent=GOLD,fill='#222638'):
    d.rounded_rectangle(box,12,fill=fill,outline=blend(accent,'#2b2c3b',.65),width=2)
def label(d,xy,s,c=GOLD):txt(d,xy,s,18,c,mono=True)
def header(d,w,title,sub,accent):
    label(d,(32,25),sub,accent);txt(d,(32,55),title,43,WHITE,True);line(d,[(32,114),(w-32,114)],'#424150',1)
def save(name,fn,n=48,duration=45):
    frames=[fn(i/n) for i in range(n)]
    frames[0].save(OUT/(name+'.webp'),save_all=True,append_images=frames[1:],duration=duration,loop=0,quality=81,method=4)
    frames[0].save(OUT/(name+'.png'))
    print(name, (OUT/(name+'.webp')).stat().st_size,flush=True)
def hero(t):
    w,h=1100,600; im=bg(w,h);d=ImageDraw.Draw(im)
    label(d,(42,36),'AK / ENGINEERING PORTFOLIO')
    txt(d,(42,102),'Akash H',78,WHITE,True)
    txt(d,(46,204),'Full Stack Developer',38,WHITE,True)
    txt(d,(46,253),'Python  /  AI engineering',28,GREEN)
    txt(d,(46,313),'Software that connects',26,MUTED)
    txt(d,(46,349),'people, data and intelligence.',26,MUTED)
    line(d,[(46,407),(460,407)],'#51515f',1)
    label(d,(46,428),'REACH US BUSINESS HUB',GOLD)
    txt(d,(46,463),'Thiruvananthapuram, Kerala',22,MUTED)
    # Three dimensional exploded stack, detailed pads and circuit traces.
    p=iso((802,386),.98)
    d.ellipse((550,419,1058,554),fill='#10121f')
    slab(d,p,-153,-147,0,306,294,20,'#71728f')
    for axis in [-118,-72,-26,20,66,112]:
        line(d,[p(axis,-141,1),p(axis,140,1)],'#667485',1)
        line(d,[p(-146,axis,1),p(146,axis,1)],'#667485',1)
    for x,y in [(-110,-100),(-110,90),(95,-100),(95,90)]:
        line(d,[p(x,y,0),p(x,y,252)],'#5b647d',2)
        for z in [32,102,174,247]:
            q=p(x,y,z);d.ellipse((q[0]-3,q[1]-3,q[0]+3,q[1]+3),fill='#79919f')
    # panels floating at different z; animate data evenly
    for k,(z,col,name) in enumerate([(55,BLUE,'DATA'),(139,PURPLE,'API'),(225,GREEN,'AI')]):
        wobble=6*math.sin(2*math.pi*t+k*.8);z+=wobble
        slab(d,p,-111,-89,z,222,178,13,col)
        slab(d,p,-48,-43,z+16,96,86,14,col)
        # chip rim, connectors and internal traces
        for a in range(-92,93,31):
            line(d,[p(a,-88,z+1),p(a,-61,z+1),p(a*.45,-43,z+1)],blend(col,'#232539',.25),2)
            line(d,[p(a,89,z+1),p(a,63,z+1),p(a*.45,43,z+1)],blend(col,'#232539',.25),2)
            pulse(d,p(a,-88,z+1),p(a,-61,z+1),(t+k*.22+a*.002)%1,col,3)
        q=p(0,0,z+18);txt(d,q,name,21,col,True,mono=True,anchor='mm')
    # exterior labelled paths
    for x,y,z,col,name in [(110,-89,225,GREEN,'INTELLIGENCE'),(110,-89,139,PURPLE,'APPLICATION'),(110,-89,55,BLUE,'PERSISTENCE')]:
        q=p(x,y,z);end=(1058,q[1]-20)
        line(d,[q,(q[0]+21,q[1]-20),end],blend(col,'#202335',.28),2)
        pulse(d,(q[0]+21,q[1]-20),end,(t+.18*z/225)%1,col,3)
        txt(d,(1058,q[1]-42),name,13,col,True,mono=True,anchor='ra')
    label(d,(641,541),'INTERFACE  /  LOGIC  /  DATA',MUTED)
    d.rounded_rectangle((46,521,462,556),10,fill='#292638',outline='#504759')
    txt(d,(62,529),'BUILD RELIABLE. THINK INTELLIGENT.',16,GOLD,True,mono=True)
    return im
def journey(t):
    w,h=1100,390;im=bg(w,h,PURPLE);d=ImageDraw.Draw(im);header(d,w,'From foundations to intelligent systems','01 / CAREER PATH',PURPLE)
    nodes=[
        (143,'2022–2026','B.Tech / CSE','','John Cox Memorial','CSI Institute of Technology',PURPLE),
        (414,'JUNE 2026','MEAN/MERN Stack','Developer Intern','Luminar Technolab','',PURPLE),
        (686,'CURRENT','Full Stack','Developer','Reach Us Business Hub','',PURPLE),
        (956,'NEXT FOCUS','AI Engineering','','LLMs · Automation','Intelligent agents',GREEN)
    ]
    a,b=(143,193),(956,193);line(d,[a,(686,193)],'#4e4e67',5)
    for x in range(702,946,18):line(d,[(x,193),(x+10,193)],'#608f86',3)
    pulse(d,a,b,t,GREEN,6)
    for x,date,title,second,desc,sub,col in nodes:
        d.ellipse((x-18,175,x+18,211),fill='#292e47',outline=col,width=3);d.ellipse((x-5,188,x+5,198),fill=col)
        txt(d,(x,144),date,18,col,True,mono=True,anchor='mm')
        txt(d,(x,246 if second else 258),title,23,WHITE,True,anchor='mm')
        if second:txt(d,(x,274),second,23,WHITE,True,anchor='mm')
        txt(d,(x,313),desc,18,MUTED,anchor='mm')
        if sub:txt(d,(x,338),sub,17,MUTED,anchor='mm')
    return im
def stack(t):
    w,h=1100,480;im=bg(w,h,GREEN);d=ImageDraw.Draw(im);header(d,w,'The stack I work with','02 / TOOLKIT',GREEN)
    blocks=[('01','FRONTEND','React • Next.js','TypeScript • Tailwind',PURPLE),('02','BACKEND','Python • Node.js','Express • REST APIs',GOLD),('03','DATA','Supabase • PostgreSQL','MongoDB • Firebase',BLUE),('04','AI & ML','Ollama • LLM integration','TensorFlow • OpenCV',GREEN)]
    for i,(k,title,l1,l2,col) in enumerate(blocks):
        x=32+(i%2)*526;y=138+(i//2)*142
        panel(d,(x,y,x+510,y+126),col)
        d.rounded_rectangle((x+16,y+16,x+78,y+78),11,fill=blend(col,'#20283b',.7),outline=col,width=2)
        txt(d,(x+47,y+47),k,23,col,True,mono=True,anchor='mm');txt(d,(x+96,y+13),title,19,col,True,mono=True);txt(d,(x+96,y+43),l1,27,WHITE,True);txt(d,(x+96,y+79),l2,22,MUTED)
        pulse(d,(x+16,y+109),(x+492,y+109),(t+i*.25)%1,col,3)
    label(d,(32,439),'DEPLOYMENT / GIT · GITHUB · VERCEL · LINUX',MUTED)
    return im
projects=[
('vyron','VYRON CRM','Sales pipeline & quotes','Next.js · MongoDB',GOLD,0),
('oakridge','Oakridge','School management','Next.js · Supabase',BLUE,1),
('grocery','Smart Grocery OS','Retail & inventory','React · PostgreSQL',GREEN,2),
('solitude','Solitude','AI wellness platform','Next.js · Ollama',PURPLE,3),
('freshkeep','FreshKeep','Food expiry & stock','React · REST API','#f2c27c',4),
('resume','Resume Builder','Live preview & PDF','React · jsPDF','#f2a5ad',5)]
def card(t,project):
    key,title,desc,tech,col,kind=project;w,h=600,390;im=bg(w,h,col);d=ImageDraw.Draw(im)
    label(d,(28,22),f'PROJECT / 0{kind+1}',col);txt(d,(28,52),title,43,WHITE,True)
    txt(d,(28,105),desc,26,MUTED)
    # miniature application schematic; high contrast readable at half-width
    panel(d,(28,154,572,323),col,fill='#161b2b')
    d.rounded_rectangle((40,168,560,188),5,fill='#30364b')
    for i in range(3):d.ellipse((50+i*15,174,56+i*15,180),fill=blend(col,'#3d4058',.2+i*.2))
    if kind==0:
        for j,name in enumerate(['Enquiry','Pipeline','Quote']):
            x=44+j*175;panel(d,(x,202,x+161,307),col)
            txt(d,(x+13,211),name,21,col,True)
            for k in range(3):
                d.rounded_rectangle((x+12,247+k*17,x+148-(k%2)*25,256+k*17),4,fill='#3b4258')
        pulse(d,(62,297),(540,297),t,col,5)
    elif kind==1:
        for j,name in enumerate(['Staff','Students','Parents']):
            x=47+j*174;panel(d,(x,202,x+153,299),col);d.ellipse((x+55,213,x+91,249),outline=col,width=4)
            txt(d,(x+76,274),name,20,WHITE,True,anchor='mm')
        pulse(d,(52,314),(548,314),t,col,3)
    elif kind==2 or kind==4:
        for j in range(5):
            x=54+j*70;ht=[57,31,70,48,83][j];ht+=6*math.sin(2*math.pi*t+j)
            d.rounded_rectangle((x,298-ht,x+46,300),5,fill=blend(col,'#1a2536',.26+j*.09))
        panel(d,(421,205,548,300),col)
        txt(d,(484,230),'STOCK' if kind==2 else 'EXPIRY',19,col,True,anchor='mm')
        for j in range(3):line(d,[(434,255+j*13),(535-j*13,255+j*13)],'#606a80',5)
    elif kind==3:
        for j,(x,y,x2,y2) in enumerate([(45,205,322,230),(244,245,549,270),(45,285,322,310)]):
            d.rounded_rectangle((x,y,x2,y2),10,fill=blend(col,'#1b2336',.65 if j%2==0 else .82))
            line(d,[(x+12,y+12),(x2-25,y+12)],blend(col,'#11182a',.3),3)
        for j in range(3):
            xx=400+j*14;yy=297-3*math.sin(2*math.pi*t+j)
            d.ellipse((xx-4,yy-4,xx+4,yy+4),fill=col)
    else:
        for j in range(5):
            d.rounded_rectangle((48,203+j*21,285,216+j*21),5,fill='#37435a')
        d.rounded_rectangle((336,197,530,312),4,fill='#e8e8e5')
        for j in range(5):line(d,[(352,214+j*17),(511-(j%3)*24,214+j*17)],'#7b8291',4)
        yy=203+(t*100);line(d,[(337,yy),(529,yy)],col,2)
    txt(d,(28,344),tech,22,WHITE,True);txt(d,(571,348),'LIVE',17,col,True,mono=True,anchor='ra')
    return im
def languages(t,stats):
    w,h=1100,400;im=bg(w,h,BLUE);d=ImageDraw.Draw(im);header(d,w,'Language footprint','04 / PUBLIC CODE',BLUE)
    sumall=sum(stats.values());items=stats.most_common(5);remaining=sumall-sum(v for _,v in items)
    if remaining:items.append(('Other',remaining))
    cols=[PURPLE,GOLD,GREEN,BLUE,'#eea7ba','#9cabbc']
    x0=32;totalw=1036
    for i,(name,v) in enumerate(items):
        wid=round(v/sumall*totalw);d.rectangle((x0,140,x0+wid,177),fill=cols[i]);x0+=wid
    for i,(name,v) in enumerate(items):
        x=32+i%3*350;y=207+i//3*72;d.ellipse((x,y+5,x+17,y+22),fill=cols[i])
        txt(d,(x+28,y),name,24,WHITE,True);txt(d,(x+28,y+31),f'{100*v/sumall:.1f}%',22,cols[i],mono=True)
    txt(d,(32,365),'Public repository code bytes • snapshot, not a proficiency rating.',19,MUTED)
    pulse(d,(32,185),(1068,185),t,BLUE,4)
    return im
if __name__=='__main__':
    save('hero',hero,60,40)
    save('journey',journey,48,45)
    save('stack',stack,48,45)
    for p in projects:save(p[0],lambda t,p=p:card(t,p),36,55)
    if len(sys.argv)>1:
        st=collections.Counter()
        j=json.load(open(sys.argv[1]))
        for repo in j['data']['user']['repositories']['nodes']:
            for edge in repo['languages']['edges']:st[edge['node']['name']]+=edge['size']
        if st:save('languages',lambda t:languages(t,st),40,55)
