"""Refresh the profile charts using public GitHub data only.
Run from any directory with Python 3, pillow, numpy and an authenticated gh CLI.
GitHub Actions uses its temporary GITHUB_TOKEN; no private repositories are queried.
"""
from pathlib import Path
from urllib.parse import quote
import collections, datetime, hashlib, html, json, re, shutil, subprocess, sys, tempfile, urllib.request
from PIL import Image
import compose
BASE=Path(__file__).resolve().parents[2]
ASSETS=BASE/'assets/studio'
USER='ak-as-h'
QUERY='''query($endCursor:String){user(login:"ak-as-h"){repositories(first:100,after:$endCursor,privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false){pageInfo{hasNextPage endCursor} nodes{name visibility languages(first:100,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}'''
def fetch():
    req=urllib.request.Request(f'https://github.com/users/{USER}/contributions',headers={'User-Agent':'GitHub-profile-chart-refresh'})
    with urllib.request.urlopen(req,timeout=25) as resp: raw=resp.read().decode()
    dates={id:dt for dt,id in re.findall(r'data-date="(\d{4}-\d{2}-\d{2})" id="([^"]+)"',raw)}
    counts={}
    for id,v in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]+)</tool-tip>',raw):
        m=re.match(r'(No|[\d,]+) contributions? on',v.strip())
        if id in dates and m: counts[dates[id]]=0 if m[1]=='No' else int(m[1].replace(',',''))
    if len(counts)<340: raise RuntimeError('Public contribution calendar unavailable; preserving previous charts.')
    # Check the canonical public project list, then query only those repositories.
    # Some GitHub App tokens cannot enumerate a user's whole public portfolio via GraphQL;
    # fall back to REST language endpoints without granting additional permissions.
    def public_pages(endpoint):
        return json.loads(subprocess.check_output(
            ['gh','api',endpoint,'--paginate','--slurp'],timeout=60))
    public_names={r['name'] for page in public_pages(f'/users/{USER}/repos?type=owner&per_page=100')
                  for r in page if not r['private'] and not r['fork'] and r['name']!=USER}
    if not public_names:raise RuntimeError('No public project repositories found; preserving previous charts.')
    try:
        pages=json.loads(subprocess.check_output(
            ['gh','api','graphql','--paginate','--slurp','-f','query='+QUERY],timeout=60))
        nodes=[]
        for page in pages:
            if page.get('errors'):raise RuntimeError('GitHub language query failed')
            nodes.extend(page['data']['user']['repositories']['nodes'])
        nodes=[n for n in nodes if n['visibility']=='PUBLIC' and n['name'] in public_names]
        if {n['name'] for n in nodes}!=public_names:raise RuntimeError('Incomplete GraphQL coverage')
    except (subprocess.SubprocessError,RuntimeError,KeyError,TypeError,ValueError):
        nodes=[]
        for name in sorted(public_names):
            counts_by_lang=json.loads(subprocess.check_output(
                ['gh','api',f'/repos/{USER}/{quote(name,safe="")}/languages'],timeout=20))
            nodes.append({'name':name,'visibility':'PUBLIC','languages':{'edges':[
                {'size':size,'node':{'name':lang}} for lang,size in counts_by_lang.items()]}})
    counter=collections.Counter()
    for n in nodes:
        for e in n['languages']['edges']:counter[e['node']['name']]+=e['size']
    if not counter:raise RuntimeError('No public language data; preserving previous charts')
    return raw,counts,nodes,counter
def main():
    raw,counts,nodes,counter=fetch()
    end=datetime.date.fromisoformat(max(counts));start=end-datetime.timedelta(days=111)
    weeks=[sum(counts.get((start+datetime.timedelta(days=j)).isoformat(),0) for j in range(k*7,k*7+7)) for k in range(16)]
    digest=hashlib.sha256(json.dumps(['graphite-mobile-v2',str(end),weeks,sorted(counter.items())],sort_keys=True).encode()).hexdigest()[:12]
    prefix=f'{end.isoformat()}-{digest}'
    names=[f'stats-contributions-{prefix}',f'stats-languages-{prefix}',f'stats-contributions-mobile-{prefix}',f'stats-languages-mobile-{prefix}']
    md=BASE/'README.md'
    body=md.read_text()
    items=counter.most_common(5);other=sum(counter.values())-sum(v for _,v in items)
    if other:items.append(('Other',other))
    lang_alt='Public project code by language: '+', '.join(f'{k} {v/sum(counter.values())*100:.1f}%' for k,v in items)+'.'
    contrib_alt=f'{sum(weeks)} publicly displayed contributions, {start.isoformat()} to {end.isoformat()}; peak seven-day period: {max(weeks)}.'
    def pic(name,mobile,alt):
        return f'<picture><source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/studio/{mobile}.png"><source media="(max-width: 600px)" srcset="assets/studio/{mobile}.webp"><source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/{name}.png"><img src="assets/studio/{name}.webp" width="100%" alt="{html.escape(alt,quote=True)}"/></picture>'
    block='<!-- STATS:START -->\n'+pic(names[0],names[2],contrib_alt)+'\n\n'+pic(names[1],names[3],lang_alt)+f'\n\n<sub>Automatically refreshed daily from publicly visible GitHub contributions and public non-fork project repository language bytes (excluding this profile repository). Last data date: {end.strftime("%d %b %Y")}.</sub>\n<!-- STATS:END -->'
    new,n=re.subn(r'<!-- STATS:START -->.*?<!-- STATS:END -->',lambda _:block,body,flags=re.S)
    if n!=1:raise RuntimeError('Expected exactly one statistics block')
    if new==body and all((ASSETS/f'{name}.{ext}').exists() for name in names for ext in ('png','webp')):
        print('Public statistics unchanged.');return
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp); h=d/'contributions.html';j=d/'languages.json'
        h.write_text(raw);j.write_text(json.dumps({'data':{'user':{'repositories':{'nodes':nodes}}}}))
        sys.argv=['compose.py',str(d),str(j),str(h)]
        compose.OUT=d
        compose.save(names[0],[compose.contributions(i) for i in range(48)],55)
        compose.save(names[1],[compose.languages(i) for i in range(48)],55)
        compose.save(names[2],[compose.mobile_contrib(i,weeks,start,end) for i in range(48)],55)
        compose.save(names[3],[compose.mobile_lang(i,items,sum(counter.values())) for i in range(48)],55)
        for name in names:
            for ext in ('png','webp'):
                p=d/f'{name}.{ext}';im=Image.open(p)
                if ext=='webp' and im.n_frames<2:raise RuntimeError('Invalid animated asset')
        for name in names:
            for ext in ('png','webp'):shutil.copy2(d/f'{name}.{ext}',ASSETS/f'{name}.{ext}')
    md.write_text(new)
    for p in ASSETS.glob('stats-*'):
        if p.suffix in ('.webp','.png') and p.stem not in names:p.unlink()
    print(f'Refreshed {sum(weeks)} contributions, {len(nodes)} public project repositories.')
if __name__=='__main__':main()
