#!/usr/bin/env python3
"""নিউজ বাংলা static site builder. Reads data.json, writes index.html + news/<slug>.html"""
import json, html, os
BASE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(BASE, 'data.json'), encoding='utf-8'))
arts = data['articles']

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:'Hind Siliguri',system-ui,sans-serif;background:#f4f4f4;color:#111}
a{color:inherit;text-decoration:none}
header{background:#fff;border-bottom:3px solid #c00;position:sticky;top:0;z-index:10}
.hwrap{max-width:1100px;margin:auto;display:flex;align-items:center;gap:14px;padding:10px 16px}
.hwrap img{height:56px;width:56px;border-radius:8px;object-fit:cover}
h1.logo{font-size:30px;margin:0;color:#c00}.tag{color:#555;font-size:14px}
nav{background:#111}nav .nwrap{max-width:1100px;margin:auto;display:flex;gap:4px;padding:0 10px;overflow-x:auto}
nav a{color:#fff;padding:11px 16px;font-weight:600;white-space:nowrap}nav a:hover{background:#c00}
main{max-width:1100px;margin:auto;padding:18px 14px}
.hero{display:block;background:#fff;border-radius:12px;overflow:hidden;margin-bottom:20px;box-shadow:0 1px 6px #0002}
.hero img{width:100%;max-height:460px;object-fit:cover;display:block}
.hero .pad{padding:16px}.hero h2{margin:0 0 8px;font-size:28px;line-height:1.35}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.card{background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 1px 6px #0002;display:block}
.card img{width:100%;height:190px;object-fit:cover;display:block}
.card .pad{padding:13px}.card h3{margin:0 0 8px;font-size:19px;line-height:1.4}
.meta{color:#777;font-size:13px}.cat{color:#c00;font-weight:700;font-size:13px}
article{background:#fff;border-radius:12px;padding:22px;box-shadow:0 1px 6px #0002}
article h1{font-size:30px;line-height:1.4;margin:6px 0 10px}
article img.main{width:100%;border-radius:10px;margin:14px 0}
article p{font-size:18px;line-height:1.85}
footer{background:#111;color:#ddd;text-align:center;padding:26px 14px;margin-top:30px}
@media(max-width:600px){.hero h2{font-size:22px}article h1{font-size:24px}article p{font-size:17px}}
"""

def page(title, body, root=''):
    return f"""<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | নিউজ বাংলা</title>
<meta name="description" content="নিউজ বাংলা — সবার আগে, সঠিক খবর। দেশ-বিদেশের সর্বশেষ সংবাদ, যাচাই করে প্রতিদিন।">
<link rel="icon" href="{root}images/logo.jpg">
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div class="hwrap"><a href="{root}index.html"><img src="{root}images/logo.jpg" alt="নিউজ বাংলা"></a>
<div><h1 class="logo"><a href="{root}index.html">নিউজ বাংলা</a></h1><div class="tag">সবার আগে, সঠিক খবর</div></div></div>
<nav><div class="nwrap"><a href="{root}index.html">সর্বশেষ</a><a href="{root}index.html#bangladesh">বাংলাদেশ</a><a href="{root}index.html#world">বিশ্ব</a><a href="{root}index.html">রাজনীতি</a></div></nav></header>
<main>{body}</main>
<footer>নিউজ বাংলা — সবার আগে, সঠিক খবর<br>দেশ-বিদেশের সর্বশেষ সংবাদ, যাচাই করে প্রতিদিন।</footer>
</body></html>"""

def card(a):
    return f"""<a class="card" href="news/{a['slug']}.html"><img src="{a['image']}" alt="">
<div class="pad"><span class="cat">{html.escape(a['category'])}</span>
<h3>{html.escape(a['headline'])}</h3><div class="meta">{html.escape(a['date'])}</div></div></a>"""

hero = arts[0]
body = f"""<a class="hero" href="news/{hero['slug']}.html"><img src="{hero['image']}" alt="">
<div class="pad"><span class="cat">{html.escape(hero['category'])}</span>
<h2>{html.escape(hero['headline'])}</h2><p>{html.escape(hero['summary'])}</p>
<div class="meta">{html.escape(hero['date'])}</div></div></a>
<h2 id="latest">সর্বশেষ খবর</h2><div class="grid">{''.join(card(a) for a in arts[1:])}</div>
<h2 id="bangladesh">বাংলাদেশ</h2><div class="grid">{''.join(card(a) for a in arts if a['category']=='বাংলাদেশ')}</div>
<h2 id="world">বিশ্ব</h2><div class="grid">{''.join(card(a) for a in arts if a['category']=='বিশ্ব')}</div>"""
open(os.path.join(BASE,'index.html'),'w',encoding='utf-8').write(page('সর্বশেষ খবর', body))

os.makedirs(os.path.join(BASE,'news'), exist_ok=True)
for a in arts:
    paras = ''.join(f"<p>{html.escape(p)}</p>" for p in a['body'])
    others = ''.join(card(x).replace('href="news/','href="').replace('src="images/','src="../images/') for x in arts if x['slug']!=a['slug'])[:0]
    rel = [x for x in arts if x['slug']!=a['slug']][:3]
    relhtml = ''.join(f"""<a class="card" href="{x['slug']}.html"><img src="../{x['image']}" alt=""><div class="pad"><h3>{html.escape(x['headline'])}</h3><div class="meta">{html.escape(x['date'])}</div></div></a>""" for x in rel)
    b = f"""<article><span class="cat">{html.escape(a['category'])}</span>
<h1>{html.escape(a['headline'])}</h1><div class="meta">নিউজ বাংলা | {html.escape(a['date'])}</div>
<img class="main" src="../{a['image']}" alt="">{paras}<p><b>— নিউজ বাংলা</b></p></article>
<h2>আরও খবর</h2><div class="grid">{relhtml}</div>"""
    open(os.path.join(BASE,'news',a['slug']+'.html'),'w',encoding='utf-8').write(page(a['headline'], b, root='../'))
print(f"Built index + {len(arts)} articles")
