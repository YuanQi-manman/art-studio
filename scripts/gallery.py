"""Build a standalone, offline gallery. Optional --studio points at a personal library."""
import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--studio', type=Path)
parser.add_argument('--sail', type=Path)
args = parser.parse_args()
rows = json.loads((root/'references/catalog.json').read_text(encoding='utf8'))
if not args.studio:
    for row in rows:
        image = Path('assets') / (row['id']+'.svg')
        if (root/image).is_file():
            row['img'] = image.as_posix()
out = root/'index.html'
if args.studio:
    base = args.studio.resolve()
    out = base/'绘图工作室.html'
    lib = base/'skills/art-studio/references'
    catalog = json.loads((lib/'catalog.json').read_text(encoding='utf8'))
    styles = [r for r in catalog if r['id'].startswith('s-')]
    titles = '酸性实验海报 包豪斯几何 品牌图标 微缩手作场景 赛博终端 双色印刷拼贴 工程蓝图 平面封面 颗粒平涂插画 网点界面拼贴 水墨讽刺人物 黑白编辑插画 新粗野主义 线描人物 纸艺工作流 物件海报 纸上标本 瑞士字体设计 旅行拼贴明信片 视觉识别延展'.split()
    for r,title in zip(styles,titles):
        preview = base/'library/Phil-design-skills-main'/r['title']/'assets/preview.png'
        if preview.exists():
            r['img'] = preview.relative_to(base).as_posix()
        r['title'] = title
    order = [18,8,3,1,10,6,0,16]
    guide = lib/'usage.json'
    if guide.exists():
        usage = json.loads(guide.read_text(encoding='utf8'))
        for entry in catalog:
            entry.update(usage.get(entry['id'], {}))
    styles = [styles[i] for i in order] + [s for i,s in enumerate(styles) if i not in order]
    preview_index = base/'previews/index.json'
    previews = json.loads(preview_index.read_text(encoding='utf8')) if preview_index.exists() else {}
    for r in catalog:
        item = previews.get(r['id'])
        if item and (base/item['img']).is_file():
            r['img'] = item['img']
            r['previewSource'] = item['source']
            if item['original'] != r['id']:
                r['related'] = item['original']
        if r['url']=='moosl/awsome-gpt-image-2-prompts':
            r['url']='https://github.com/davidwuw0811-boop/awesome-gpt-image2-prompts'
    for i,p in enumerate([args.sail,lib/'dial.png',lib/'sea.png']):
        if p and p.exists():
            rows[i]['img']=p.resolve().as_uri()
    rows[0]['title']='牵星过洋'
    rows[2].update(title='金月归帆',body='以星盘的细金线延续海景。右侧一轮金月从雾中升起，赭色帆船经过月光倒影。海面用短笔触表现微波，远山剪影层层淡去，左侧留暗。',tags='夜景 帆船 远山 分镜')
    rows[0].update(body='深蓝夜海，带细微颗粒的平面插画。右侧一艘赭红色中式帆船，船舱亮起几粒暖灯。月亮周围隐约可见星盘细线，金色反光落在水面，左侧留出大片暗色山海。画面无字，横屏 16:9。',tags='夜景 海面 帆船 sailboat night')
    rows = rows[:3] + styles + rows[3:] + [r for r in catalog if r not in styles]
    # Approved project images can also be supplied by the local build.
    for entry in rows:
        if entry.get('img') or entry['id'].startswith('r'):
            continue
        for ext in ('png','jpg','jpeg','webp','avif'):
            image=base/'previews'/'approved'/(entry['id']+'.'+ext)
            if image.is_file():
                entry['img']=image.relative_to(base).as_posix()
                break
examples = [
    'Wide shot of a sailboat at night, two dark ochre sails against a deep blue sea. Broken golden reflections trail behind it. Three misty ridgelines, dark negative space at left.',
    'Top view of dark navy paper. A fine brass arc enters from the right. One star of the Big Dipper shines a little brighter. Leave the center empty and add labels later.',
    'A distant island on the lower right. A lighthouse window glows softly above a cool gray horizon. Leave the beam for animation.',
    'Vertical ink painting with dark willow branches in front, a pale stone bridge in the distance and a small boat. Leave the water white.',
    'Side view of a pixel art shop at night. Align windows to the grid. Four blue grays, two warm yellows, blank lightbox, stepped reflections.',
    'Three torn indigo paper mountains and cream dots arranged along the ridge like a beat. Leave the top third blank. No lettering.'
]
for r in rows:
    if r['id'] in ('sea','dial','tower','ink','pixel','poster'):
        en = examples[('sea','dial','tower','ink','pixel','poster').index(r['id'])]
        if args.studio and r['id']=='sea':
            en='A flat, lightly textured illustration of a deep blue sea at night. A red Chinese junk on the right, warm cabin lights and fine astrolabe lines around the moon. Gold reflections, dark hills and water on the left. No text, 16:9.'
        if args.studio and r['id']=='tower':
            en='Fine gold astrolabe lines, a golden moon rising from mist at right and an ochre sail crossing the reflection. Short strokes on the water and layers of distant mountains, left side dark.'
        r.update(zh=r['body'],en=en,mode='',ref=0,tip='无需上传参考图。')
if not args.studio:
    rows.extend(json.loads((root/'references/community.json').read_text(encoding='utf8')))
data = json.dumps(rows,ensure_ascii=False).replace('<',r'\u003c')
out.write_text((root/'gallery.html').read_text(encoding='utf-8-sig').replace('/*DATA*/[]',data), encoding='utf8')
print(out, len(rows))
