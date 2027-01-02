"""Presentation-only adaptation of the existing page. Original claims, assets,
anchor IDs and links are retained. `build-site.py` may call restyle_site()."""
from pathlib import Path
import re,json,html,textwrap,hashlib
REF='https://web.cshe.nagoya-u.ac.jp/publication/handbook/img/design_fundation.pdf'
E=html.escape

def add_gif_preview(primary,c,ja):
    p=c.get('lead_preview')
    if not p or 'class="lead-gif"' in primary:return primary
    m=re.search(r'<video\b[^>]*>.*?</video>(?:\s*<p class="video-error"[^>]*>.*?</p>)?',primary,re.S)
    assert m,c['media']
    original=m.group();source=re.search(r'<source\b[^>]*src="([^"]+)"',original).group(1);label='元のMP4を開く' if ja else 'Open full MP4';duration=p['duration_ja' if ja else 'duration_en']
    note=f'{duration}の自動ループ抜粋。クリックで元動画を開く。' if ja else f'Auto-loop preview ({duration}). Click for the original video.'
    summary='ページ内で元動画を再生' if ja else 'Play the original video here'
    style=' style="image-rendering:pixelated"' if c['key']=='wave' else ''
    alt=E(('代表動画の自動ループGIF：' if ja else 'Auto-loop GIF preview: ')+(re.search(r'<h3>(.*?)</h3>',primary,re.S).group(1)))
    preview=f'<a class="lead-gif" href="{E(source)}" aria-label="{label}"><picture><source media="(prefers-reduced-motion: reduce)" srcset="{E(p["poster"])}"><img src="{E(p["gif"])}" width="{p["width"]}" height="{p["height"]}" alt="{alt}"{style}></picture></a><p class="loop-caption">{E(note)}</p><details class="lead-original"><summary>{summary}</summary>{original}</details>'
    return primary[:m.start()]+preview+primary[m.end():]

def update_existing(s,c):
    if not c.get('lead_preview') or 'class="lead-gif"' in s:return s
    ja=bool(re.search(r'<html\s+lang="ja"',s));m=re.search(r'(<div class="research-lead">)(<(article|figure)\b[^>]*>.*?</\3>)',s,re.S);assert m
    return s[:m.start(2)]+add_gif_preview(m.group(2),c,ja)+s[m.end(2):]

def intro(c,ja,primary):
    primary=add_gif_preview(primary,c,ja)
    lang='ja' if ja else 'en'; d=c[lang]
    w=lambda a,b:a if ja else b
    # Keep comparison caption and fixed source next to the original media.
    ctag='figcaption' if primary.lstrip().startswith('<figure') else 'p'
    annotation=f'<{ctag} class="comparison-source">{E(d["comparison_scope"])} <a href="{d["visual_source"]}">{w("固定版の出典","Fixed source")}</a></{ctag}>'
    if ctag=='figcaption':
        if '</figcaption>' in primary:primary=primary.replace('</figcaption>','<br><span class="comparison-source">'+E(d['comparison_scope'])+' <a href="'+d['visual_source']+'">'+w('固定版の出典','Fixed source')+'</a></span></figcaption>',1)
        else:primary=primary.replace('</figure>',annotation+'</figure>',1)
    else:primary=primary.replace('</article>',annotation+'</article>',1)
    return f'''<div class="research-lead">{primary}
<aside class="research-summary" aria-label="{w('研究の要点','Research at a glance')}">
<p class="lead-claim">{E(d['claim'])}</p><dl><dt>{w('主な証左・確認条件','Key evidence and test conditions')}</dt><dd>{E(d['proof'])} <a href="{d['evidence']}">{w('検証を見る','See evidence')}</a> · <a href="{d['fixed_evidence']}">{w('固定版','Fixed evidence')}</a></dd></dl>
<p class="lead-limit"><strong>{w('適用限界：','Scope: ')}</strong>{E(d['limit'])}</p>
<div class="links"><a href="{d['details']}">{w('定義・全体構成','Definitions and structure')}</a></div></aside></div>'''

def flow(c,ja):
    d=c['ja' if ja else 'en'];w=lambda a,b:a if ja else b
    items=''.join(f'<li><strong>{E(a)}</strong><span>{E(b)}</span></li>' for a,b in d['steps'])
    return f'''<div class="research-flow" id="research-model"><h3>{w('計算の見取り図','How the shared computation works')}</h3><ol class="process">{items}</ol><p>{E(d['flow_caption'])} <a href="presentation/overview-{'ja' if ja else 'en'}.svg">{w('図版','Diagram')}</a></p></div>'''

def supplement_links(s,c):
    """Append fixed evidence links to existing link groups, not research claims."""
    lang='ja' if re.search(r'<html\s+lang="ja"',s) else 'en'
    additions=c.get('supplements',[])
    for link in additions:
        target=link['target']
        if target=='summary':
            pat=r'(<aside class="research-summary"[^>]*>.*?<div class="links">)(.*?)(</div>.*?</aside>)'
            sep=''
        elif target=='soft-tissue':
            pat=r'(<section id="soft-tissue">.*?<p><a class="button"[^>]*>)(.*?)(</p>.*?</section>)'
            sep=' · '
        else:raise ValueError('unknown supplement target: '+target)
        m=re.search(pat,s,re.S)
        if not m:raise ValueError('missing supplement target: '+target)
        anchor=f'<a href="{E(link["href"],quote=True)}">{E(link[lang])}</a>'
        if anchor in m.group(2):continue
        if f'href="{E(link["href"],quote=True)}"' in m.group(2):
            raise ValueError('supplement link exists with different label')
        s=s[:m.end(2)]+sep+anchor+s[m.end(2):]
    return s


def transform(s,c):
    if 'data-research=' in s:return supplement_links(update_existing(s,c),c)
    ja=bool(re.search(r'<html\s+lang="ja"',s));lang='ja' if ja else 'en';w=lambda a,b:a if ja else b
    s=s.replace('</head>','<link rel="stylesheet" href="presentation.css"></head>',1).replace('<body>',f'<body data-research="{c["key"]}">',1)
    # The original long introduction remains available alongside the detailed
    # flow, while the initial viewport contains a concise research claim.
    d=c[lang];context=[]
    cls='lead' if c['key']=='sway' else 'subtitle'
    lead_re=re.compile(r'<p class="'+cls+r'">.*?</p>',re.S)
    mm=lead_re.search(s);assert mm
    context.append(mm.group().replace('class="'+cls+'"','class="research-context"'))
    s=s[:mm.start()]+f'<p class="{cls}">{E(d["claim"])}</p>'+s[mm.end():]
    if c['key']=='snow':
        mm=re.search(r'<p class="small">.*?</p>',s,re.S)
        if mm:context.append(mm.group());s=s[:mm.start()]+s[mm.end():]
    if c['key']=='sway':
        for cl in ('tags','actions'):
            mm=re.search(r'<div class="'+cl+r'">.*?</div>',s,re.S)
            if mm:context.append(mm.group());s=s[:mm.start()]+s[mm.end():]
    # SwSG previously placed architecture ahead of the current actual render.
    # Keep every section and every ID, but establish the observation first.
    if c['key']=='sway':
        s=re.sub(r'<h1>.*?</h1>',f'<h1>{w("揺れ共有幾何（SwSG）","Sway Sharing Geometry (SwSG)")}</h1>',s,count=1,flags=re.S)
        reg=re.compile(r'<section id="native">.*?</section>',re.S);m=reg.search(s);assert m
        n=m.group();s=s[:m.start()]+s[m.end():];s=s.replace('<section id="architecture">',n+'\n<section id="architecture">',1)
        s=re.sub(r'(<nav[^>]*>)(.*?)(</nav>)',lambda m:m[1]+re.search(r'<a[^>]+href="#native"[^>]*>.*?</a>',m[2]).group()+re.sub(r'<a[^>]+href="#native"[^>]*>.*?</a>','',m[2],count=1)+m[3],s,count=1,flags=re.S)
    # Keep every navigation link; on phones a compact native disclosure makes
    # the first view about the research rather than an extensive menu.
    nav=re.search(r'<nav[^>]*>.*?</nav>',s,re.S);assert nav
    if c['key']=='sway':
        nt=nav.group();langs=re.findall(r'<a[^>]+href="(?:index(?:\.ja)?\.html|https://github\.com/sejiseji/sway-sharing-geometry)"[^>]*>.*?</a>',nt,re.S)
        for link in langs:nt=nt.replace(link,'',1)
        s=s[:nav.start()]+'<div class="top research-header-links">'+''.join(langs)+'</div>'+f'<details class="research-toc" open><summary>{w("目次","Contents")}</summary>'+nt+'</details>'+s[nav.end():]
    else:s=s[:nav.start()]+f'<details class="research-toc" open><summary>{w("目次","Contents")}</summary>'+nav.group()+'</details>'+s[nav.end():]
    s=s.replace('</body>','<script>if(matchMedia("(max-width:700px)").matches){document.querySelector(".research-toc").open=false;}</script></body>',1)
    reg=re.compile(r'<section id="'+re.escape(c['section'])+r'">.*?</section>',re.S);m=reg.search(s);assert m,c['section'];sect=m.group()
    nodes=list(re.finditer(r'<(article|figure)\b[^>]*>.*?</\1>',sect,re.S));matches=[n for n in nodes if c['media'] in n.group()];assert len(matches)==1,(c['media'],len(matches));n=matches[0]
    primary=n.group();new=sect[:n.start()]+sect[n.end():];new=re.sub(r'<div class="grid(?: hero-video)?">\s*</div>','',new)
    # Attach the original result to its own evidence and limits. No new render,
    # no crop, no duplicated image, no new measurements.
    h=re.search(r'<h2>.*?</h2>',new,re.S);assert h
    new=new[:h.end()]+'\n'+intro(c,ja,primary)+flow(c,ja)+''.join(context)+new[h.end():]
    s=s[:m.start()]+new+s[m.end():]
    credit=f'''<p class="research-design-credit">{w('資料構成・視覚設計の参考：','Presentation-design reference: ')}<a href="{REF}">{w('名古屋大学高等教育研究センター『研究を視覚に伝える 学術情報デザインの基礎［増補改訂版］』','Nagoya University Center for the Studies of Higher Education, Fundamentals of Academic Information Design (revised edition)')}</a>{w('。研究の定義・数値の根拠とは区別しています。',' (a presentation reference, not evidence for the research claims).')}</p>'''
    s=s.replace('</footer>',credit+'</footer>',1);return supplement_links(s,c)

def diagram(c,ja):
    d=c['ja' if ja else 'en'];a=c['accent'];t=c['tint'];title='計算の見取り図（概念図）' if ja else 'Shared computation (concept diagram)'
    # Vertical reading order is legible at narrower widths; labels always left aligned.
    buf=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 440" width="760" height="440" role="img" aria-label="{E(title)}"><title>{E(title)}</title><rect width="760" height="440" fill="#fff"/><text x="34" y="37" font-size="24" font-weight="700" fill="#172b36" font-family="Arial, Hiragino Sans, Noto Sans CJK JP, sans-serif">{E(title)}</text>']
    for i,(label,desc) in enumerate(d['steps']):
        y=58+i*123;buf.append(f'<rect x="34" y="{y}" width="692" height="98" fill="{t}"/><rect x="34" y="{y}" width="5" height="98" fill="{a}"/><text x="55" y="{y+31}" fill="{a}" font-size="22" font-weight="700" font-family="Arial, Hiragino Sans, Noto Sans CJK JP, sans-serif">0{i+1}  {E(label)}</text>')
        lines=textwrap.wrap(desc,width=29 if ja else 51,break_long_words=ja,break_on_hyphens=False) or ['']
        for k,line in enumerate(lines[:2]):buf.append(f'<text x="55" y="{y+60+k*25}" fill="#172b36" font-size="22" font-family="Arial, Hiragino Sans, Noto Sans CJK JP, sans-serif">{E(line)}</text>')
        if i<2:buf.append(f'<path d="M380 {y+98} v17 m-6 -6 l6 6 6 -6" fill="none" stroke="{a}" stroke-width="2"/>')
    buf.append('</svg>');return ''.join(buf)

def restyle_site(D):
    D=Path(D);c=json.loads((D/'presentation-data.json').read_text())
    for p in sorted(D.glob('index*.html')):
        s=p.read_text();o=transform(s,c);p.write_text(o)
    out=D/'presentation';out.mkdir(exist_ok=True)
    for lang in ('ja','en'):(out/f'overview-{lang}.svg').write_text(diagram(c,lang=='ja'))
    # The original site integrity manifest lists public artifacts. Retain that
    # exact scope and extend it only with these presentation files.
    manifest=D/'SITE.sha256'
    if manifest.exists():
        paths={line.split('  ',1)[1] for line in manifest.read_text().splitlines() if '  ' in line};paths.update(['presentation.css','presentation.py','presentation-data.json','presentation/overview-ja.svg','presentation/overview-en.svg','PRESENTATION-DESIGN.md'])
        if c.get('lead_preview'):paths.add(c['lead_preview']['gif'])
        manifest.write_text(''.join(f'{hashlib.sha256((D/p).read_bytes()).hexdigest()}  {p}\n' for p in sorted(paths) if (D/p).is_file()))
if __name__=='__main__':restyle_site(Path(__file__).parent)
