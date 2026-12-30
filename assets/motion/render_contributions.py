import sys, pathlib, re, datetime, collections, math
from render import *
html=pathlib.Path(sys.argv[1]).read_text()
dates={id:date for date,id in re.findall(r'data-date="(\d{4}-\d{2}-\d{2})" id="([^"]+)"',html)}
count={}
for id,value in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]+)</tool-tip>',html):
    if id not in dates:continue
    m=re.match(r'(No|[\d,]+) contributions? on',value.strip())
    if m:count[dates[id]]=0 if m[1]=='No' else int(m[1].replace(',',''))
print('Public contribution days',len(count),'Total',sum(count.values()),'latest',max(count),flush=True)
assert len(count)>340
end=datetime.date.fromisoformat(max(count))
start=end-datetime.timedelta(days=16*7-1)
weeks=[sum(count.get((start+datetime.timedelta(days=j)).isoformat(),0) for j in range(i*7,i*7+7)) for i in range(16)]
maximum=max(weeks) or 1
def contribution(t):
    w,h=1100,440;im=bg(w,h,GREEN);d=ImageDraw.Draw(im);header(d,w,'The contribution skyline','04 / GITHUB ACTIVITY',GREEN)
    txt(d,(34,150),str(sum(weeks)),66,WHITE,True)
    txt(d,(37,221),'contributions shown',22,MUTED)
    txt(d,(37,254),'in the last 16 weeks',22,MUTED)
    txt(d,(37,304),f'Peak week: {maximum}',25,GREEN,True)
    txt(d,(37,350),'Public profile snapshot',19,MUTED)
    # weekly chart: each block has exact fixed proportion
    base=332;x0=366;dx=39;bh=172
    for height in [0,.25,.5,.75,1]:
        y=base-height*bh
        line(d,[(x0-7,y),(1047,y)],'#363d4f',1)
    for i,n in enumerate(weeks):
        x=x0+i*dx; ht=max(2,n/maximum*bh);col=blend('#65778d',GREEN,n/maximum*.8+.2)
        top=base-ht;depth=9
        poly(d,[(x,top),(x+23,top),(x+23,base),(x,base)],blend(col,'#101827',.35),col)
        poly(d,[(x,top),(x+9,top-6),(x+32,top-6),(x+23,top)],col)
        poly(d,[(x+23,top),(x+32,top-6),(x+32,base-6),(x+23,base)],blend(col,'#101827',.48))
        if n:txt(d,(x+16,top-12),str(n),16,WHITE,True,anchor='mb')
    pulse(d,(x0,373),(x0+15*dx+32,373),t,GREEN,4)
    txt(d,(x0,390),start.strftime('%b %d'),18,MUTED);txt(d,(1047,390),end.strftime('%b %d, %Y'),18,MUTED,anchor='ra')
    return im
save('contributions',contribution,48,45)

