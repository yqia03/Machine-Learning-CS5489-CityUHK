"""Build the twelve-lecture reading site from the editable content directory."""
import json
import re
from collections import defaultdict
from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit
from lxml import etree, html
from resource_layout import LINKED_PREVIEWS, pages_file_path

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT / 'scripts/study'))
from render import render
from visual import visual
from ui import COURSES, OWNER
DOCS = ROOT / 'docs'
CONTENT = ROOT / 'content'
SLUG = COURSES['cs5489']['slug']
BASE = f'/{SLUG}/'
REPO = f'https://github.com/{OWNER}/{SLUG}'
ORIGIN = f'https://{OWNER}.github.io'
TITLE = 'CS5489 机器学习手册'
WEEKS = [f'{i:02d}' for i in range(1, 13)]
metrics = {}
metadata = {}
search_records = []
aliases = {}
resources = defaultdict(list)
intro = {
    'tutorials': 'Tutorials · 课堂练习', 'assignments': 'Assignment · 个人作业',
    'project': 'Project · 小组项目', 'exams': '考试与复习',
}

def read_json(path):
    return json.loads(path.read_text())

def write(route, page):
    target = DOCS / route
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(page)

def text(s):
    return ' '.join(''.join(s.itertext()).split())

def inner(s):
    return (escape(s.text) if s.text else '') + ''.join(etree.tostring(i, encoding='unicode',method='html') for i in s)

def fragment(payload):
    return html.fragment_fromstring(payload,create_parent='div')

def shell(title, route, body, week='', toc='', desc='', counts=None):
    styles = []
    if week:
        styles.append('textbook.css')
        if (DOCS/f'assets/notes/{week}/notes.css').exists():
            styles.append(f'notes/{week}/notes.css')
    styles.extend(['site.css','course.css'])
    return render('cs5489',route,f'{title} · {TITLE}',body,base=BASE,desc=desc,toc=toc,counts=counts,
                  styles=''.join(f'<link rel="stylesheet" href="{BASE}assets/{css}">' for css in styles),
                  extra=f'<link rel="canonical" href="{ORIGIN+BASE+route}"><link rel="icon" href="{BASE}assets/favicon.svg">')

def material_group(record):
    group=record['group']
    return f'lecture-{int(group[8:])}' if group.startswith('lecture-') else group

def material_id(record):
    path = record.get('path')
    key = ('materials/' + pages_file_path(path)) if path else record['group']+'/'+record['title']
    return 'file-'+sha256(key.encode()).hexdigest()[:12]

def material_url(item):
    path=item.get('path')
    if not path:
        return item.get('url','')
    suffix=Path(path).suffix.lower()
    if suffix in LINKED_PREVIEWS:
        return BASE+'files/'+quote(pages_file_path(path))
    return REPO+'/blob/main/'+quote(path)

def configure_resources():
    for record in read_json(ROOT/'materials/catalog.json'):
        resources[material_group(record)].append(record)
        for key in record.get('keys',[]):
            aliases[key]=record

def normalise_article(node, w):
    # Keep MathML intact. WebKit needs an HTML box for independently scrollable equations.
    for formula in node.xpath('.//math[@display="inline"]'):
        parent=formula.getparent()
        if set(parent.get('class','').split()) & {'math-inline','math-inline-scroll','site-inline-math'}:
            continue
        box=etree.Element('span',{'class':'site-inline-math'})
        box.tail,formula.tail=formula.tail,None
        parent.replace(formula,box)
        box.append(formula)
    ids=set(node.xpath('.//@id')); sequence=0
    for h in node.xpath('.//h2|.//h3|.//h4|.//details'):
        if not h.get('id') and h.tag=='h2' and h.getparent().get('id'):
            parent=h.getparent()
            h.set('id',parent.attrib.pop('id'))
        if not h.get('id'):
            sequence+=1; ident=f'w{w}-part-{sequence}'
            while ident in ids:
                sequence+=1; ident=f'w{w}-part-{sequence}'
            h.set('id',ident); ids.add(ident)
    for a in node.xpath('.//a[@data-original]'):
        key=sha256(a.attrib.pop('data-original').encode()).hexdigest()
        ref=a.attrib.pop('data-locator',None)
        record=aliases.get(key)
        if record and record.get('path'):
            url=material_url(record)
            if ref and record['path'].lower().endswith(('.html','.htm','.pdf')):
                url+='#'+quote(ref,safe='=')
            a.set('href',url)
    return node

def index_passages(node, week, title, route, kind='week', label=''):
    active_entry=None; current_heading=''
    def add(e,title_text):
        nonlocal active_entry,current_heading
        if not e.get('id'):return None
        e_id=e.get('id')
        alias_text=e.get('data-aliases','')
        active_entry=dict(week=week,weekTitle=title,kind=kind,label=label,title=title_text,breadcrumb=current_heading,aliases=alias_text.split('|') if alias_text else [],href=BASE+route+'#'+quote(e_id),text='')
        search_records.append(active_entry)
        return active_entry
    def walk(e):
        nonlocal active_entry,current_heading
        if not isinstance(e.tag,str) or e.tag in ('script','style','annotation','noscript','svg'):return
        if e.tag in ('h2','h3','h4'):
            if e.tag=='h2':current_heading=text(e)
            add(e,text(e));return
        if e.tag=='details':
            summ=e.find('summary')
            if summ is not None and active_entry is not None:
                prior=active_entry; head=text(summ)
                current=add(e,head+' · '+prior['title'] if len(head)<12 else head)
                if current:current['text']=text(e)
                active_entry=prior;return
        if active_entry and e.text:active_entry['text']+=' '+e.text
        for child in e:
            walk(child)
            if active_entry and child.tail:active_entry['text']+=' '+child.tail
    walk(node)

def build_week(w):
    d=metadata[w];a=normalise_article(fragment((CONTENT/f'weeks/{w}.html').read_text()),w)
    heads=a.xpath('.//h2|.//h3|.//h4');route=f'weeks/{w}/'
    metrics[w]=(len(a.xpath('.//h2')),len(a.xpath('.//details')))
    index_passages(a,w,d['title'],route)
    toc='<ol class="site-chapter-list">'+''.join(f'<li class="site-toc-level-{h.tag[1]}"><a href="#{escape(h.get("id"))}">{escape(text(h))}</a></li>' for h in heads if h.tag!='h4' or not h.xpath('ancestor::details'))+'</ol>'
    article=f'''<div class="lesson-content"><header class="book-header"><h1 id="page-title">Lecture {w} · {escape(d["english"])}（{escape(d["title"])}）</h1><p class="book-subtitle">{escape(d["summary"])}</p><a class="chapter-materials" href="{BASE}materials/#lecture-{int(w)}">查看本讲课件与配套资料</a></header><article class="textbook-body note-body">{inner(a)}</article></div>'''
    write(route+'index.html',shell(d['title'],route,article,w,toc,d['summary']))

def build_home():
    counts={w:f'{metrics[w][0]} 个章节' for w in WEEKS}
    write('index.html',shell('课程首页','','',counts=counts))
    write('visual/index.html',visual('cs5489'))

def build_materials():
    order=[f'lecture-{i}' for i in range(1,13)]+['tutorials','assignments','project','exams']
    sections=[]; targets=[]
    for group in order:
        w=group.split('-')[-1].zfill(2)
        name=(f'Lecture {w} · '+metadata[w]['title']) if group.startswith('lecture-') else intro[group]
        targets.append(f'<a href="#{group}">{("L"+w) if group.startswith("lecture-") else name}</a>')
        entries=[]
        for item in resources[group]:
            title=escape(item['title']);note=escape(item.get('note',''))
            url=escape(material_url(item),quote=True)
            ext=Path(item.get('path','')).suffix.upper().lstrip('.')
            file_link=f'<a href="{url}">{title}</a>' if url else f'<strong>{title}</strong>'
            if item.get('path'):
                raw=REPO+'/blob/main/'+quote(item['path'])
                aside=f'<a class="repo-file" href="{raw}">仓库文件</a>' if url!=raw else ''
            else:aside=''
            entries.append(f'<li id="{material_id(item)}"><div class="resource-line">{file_link}<small>{escape(ext)}</small>{aside}</div>{("<p>"+note+"</p>") if note else ""}</li>')
        backlink=f'<a href="{BASE}weeks/{w}/">阅读本讲笔记</a>' if group.startswith('lecture-') else ''
        sections.append(f'<section class="resource-group"><div class="resource-head"><h2 id="{group}">{escape(name)}</h2>{backlink}</div><ul class="resource-list">{"".join(entries)}</ul></section>')
    body='<div class="site-document resources"><h1>课堂资料</h1><p class="site-lead">按讲次查阅课件、转录与课堂演示。Tutorials、Assignment、Project 和历年试卷各自独立归档。</p><nav class="group-jumps" aria-label="资料分类">'+''.join(targets)+'</nav>'+''.join(sections)+'</div>'
    tree=fragment(body)
    for heading in tree.xpath('.//h2'):
        group=heading.get('id')
        name=text(heading)
        search_records.append(dict(kind='materials',label='课堂资料',week='materials',weekTitle='课堂资料',title=name,breadcrumb='资料索引',href=BASE+'materials/#'+group,aliases=[],text=' '.join(x['title'] for x in resources[group])))
    write('materials/index.html',shell('课堂资料','materials/',body))

def build_assessments():
    a=normalise_article(fragment((CONTENT/'assessments.html').read_text()),'tasks')
    for link in a.xpath('.//a[@href]'):
        p=link.get('href')
        if p.startswith('../materials/') and not p.startswith('../materials/#'):
            target='materials/'+p[len('../materials/'):]; obj=next((it for g in resources.values() for it in g if it.get('path') and 'materials/'+pages_file_path(it['path'])==target),None)
            if obj:link.set('href',material_url(obj))
    # Preserve explicit task headings so assignment-scoped searches reach the correct section.
    index_passages(a,'assignments','作业与项目','assignments/','assignment','课程考核')
    current=''
    for hit in search_records:
        if hit['kind']!='assignment':continue
        phrase=hit['title']+' '+hit['breadcrumb']
        m=re.search(r'(?:assignment|作业)\s*([12一二])',phrase,re.I)
        if m:current='assignment-'+{'一':'1','二':'2'}.get(m[1],m[1])
        elif re.search(r'project|小组项目|课程项目',phrase,re.I):current='project'
        hit['week']=current or 'assignments'
        hit['label']='课程项目' if current=='project' else '课程作业'
    write('assignments/index.html',shell('作业与项目','assignments/','<div class="site-document assessment lesson-content"><h1>作业与项目</h1>'+inner(a)+'</div>'))

def build_references():
    route='references/'
    a=normalise_article(fragment((CONTENT/'references.html').read_text()),'references')
    toc='<nav class="group-jumps" aria-label="按讲次浏览">'+''.join(
        f'<a href="#lecture-{w}">Lecture {w}</a>' for w in WEEKS)+'</nav>'
    index_passages(a,'references','参考资料',route,'materials','参考资料')
    write(route+'index.html',shell('参考资料',route,
        '<div class="site-document lesson-content"><h1>References（参考资料）</h1>'+toc+inner(a)+'</div>'))

def main():
    for w in WEEKS:metadata[w]=read_json(CONTENT/f'weeks/{w}.json')
    configure_resources()
    for w in WEEKS:build_week(w)
    build_home();build_materials();build_assessments();build_references()
    for item in search_records:item['text']=' '.join(item['text'].split())
    encoded=json.dumps(search_records,ensure_ascii=False,separators=(',',':'))
    write('search-index.json',encoded)
    write('assets/search.js','window.STUDY_INDEX = '+encoded+';\n')
    write('404.html',shell('找不到页面','404.html',f'<div class="site-document"><h1>找不到这个页面</h1><a class="site-primary" href="{BASE}">返回课程首页</a></div>'))
    write('.nojekyll','')
    print(f'{len(WEEKS)} lectures and {len(search_records)} searchable passages')

if __name__=='__main__':
    main()
