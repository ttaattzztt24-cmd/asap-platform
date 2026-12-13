#!/usr/bin/env python3
"""Builds the four lecture explainer pages from body fragments."""
import pathlib

D = pathlib.Path(__file__).parent

PAGES = [
    dict(n=1, f="b1.html", out="lecture1.html", a="#b8f5d0", a2="#00a862",
         title="コンセプト設計イントロ",
         search="コンセプト設計講座 第1講の解説資料。これまでのネットビジネスの前提が崩れた理由、シンデレラ型ストーリーの問題、理想の世界を掲げる移動型の情報発信への転換を、図とフローで整理した図解ドキュメント。"),
    dict(n=2, f="b2.html", out="lecture2.html", a="#ffe066", a2="#b88a00",
         title="コンセプト設計基礎",
         search="コンセプト設計講座 第2講の解説資料。理想の世界・根本原因・尺度・アンチテーゼ・フィールドの5要素を生活習慣病モデルで図解し、ジャンル横断、教育の再定義、ブログとSEOの実務までまとめた図解ドキュメント。"),
    dict(n=3, f="b3.html", out="lecture3.html", a="#ffc2b3", a2="#d9482b",
         title="人生曲線",
         search="コンセプト設計講座 第3講の解説資料。人生曲線とブレインダンプで人生のテーマを見つけ、情報発信のコンセプトと一致させる方法を、分離と統合、抽象度とエネルギー、受講者の事例で図解したドキュメント。"),
    dict(n=5, f="b5.html", out="life-design.html", a="#ffd0a1", a2="#c45f00",
         title="人生デザイン基礎講座", foot="出典：人生デザイン基礎講座（ライフハックビジネススクール）の文字起こし。誤変換は文脈から補正し、講義の板書・口頭の説明を図と表に再構成しています。講師の個人的な意見は意見として記載しています。",
         search="人生デザイン基礎講座の解説資料。人脈・時間・お金・能力の4つの資源、ライフシフトの3段階、バランスホイールでライフスタイルを可視化して資源を投入する方法、時間の空け方を図解したドキュメント。"),
    dict(n=4, f="b4.html", out="lecture4.html", a="#b5dcff", a2="#1f6fd1",
         title="唯一無二のコンセプト設計",
         search="コンセプト設計講座 第4講の解説資料。自己成長と他者貢献、ターゲティング、自分だけの強み、守備範囲と時間軸で抽象度を上げる方法、商品企画のMAXとMINを図解し、全4講のコンセプト作りの手順をまとめたドキュメント。"),
]

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fff,#0d0d0d);--ink:light-dark(#0b0b0b,#f1f1f1);--sub:light-dark(#555,#a9a9a9);--line:light-dark(#dcdcdc,#2e2e2e);--old:light-dark(#efefef,#1d1d1d);--fld:light-dark(var(--a),#191919);--ak:light-dark(var(--a2),var(--a))}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:24px}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.8 Inter,"Noto Sans JP",system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"Space Grotesk","Noto Sans JP",sans-serif;line-height:1.2;margin:0 0 .5em}
h1{font-size:clamp(32px,5.2vw,52px);line-height:1.08;font-weight:900}
h2{font-size:clamp(23px,3vw,31px);font-weight:900}
h3{font-size:18px;font-weight:700}
p{margin:0 0 1em;max-width:70ch}
.band{padding-block:clamp(28px,4vw,60px);padding-left:max(5vw,16px);padding-right:max(5vw,16px)}
.in{max-width:1240px;margin:0 auto}
.hero{background:var(--fld)}
.hero .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(20px,4vw,48px);align-items:center}
.kick{font-weight:700;font-size:15px;margin:0 0 10px}
.lead{font-size:18px;font-weight:600}
.do{background:var(--bg);border:2px solid var(--ink);border-radius:14px;padding:14px 18px;margin-top:14px}
.do b{display:block;margin-bottom:2px}
.do ul{margin:0;padding-left:1.2em}
svg{display:block;width:100%;height:auto;font-family:"Noto Sans JP",sans-serif}
.pos{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}
.pos span{border:1.5px solid var(--ink);border-radius:99px;padding:3px 12px;font-size:13px;font-weight:600;background:var(--bg)}
.pos span.on{background:var(--ink);color:var(--bg)}
nav.scroll{display:flex;gap:6px;padding:10px max(5vw,16px);border-bottom:1px solid var(--line);white-space:nowrap}
nav.scroll a{color:var(--ink);text-decoration:none;font-size:14px;font-weight:600;padding:8px 12px;border-radius:99px;background:var(--old)}
nav.scroll a:focus-visible,nav.scroll a:hover{background:var(--a);color:#0b0b0b}
section.band:nth-of-type(even){background:var(--old)}
.grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:14px;margin:12px 0 18px}
.card{background:var(--bg);border:1.5px solid var(--line);border-radius:14px;padding:16px 18px}
.card h3{margin-bottom:.3em}
.card p{margin:0;font-size:15.5px}
.card.hot{background:var(--a);color:#0b0b0b;border-color:var(--a)}
.card.dark{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.old{background:var(--old);border:1.5px dashed var(--sub);border-radius:14px;padding:16px 18px}
.new{background:var(--a);color:#0b0b0b;border-radius:14px;padding:16px 18px}
.old h3::before{content:"これまで  ";color:var(--sub);font-size:13px}
.new h3::before{content:"これから  ";font-size:13px}
.old ul,.new ul,.card ul{margin:0;padding-left:1.2em}
.key{background:var(--ink);color:var(--bg);border-radius:16px;padding:20px 24px;font-size:clamp(18px,2.2vw,22px);font-weight:700;line-height:1.6;margin:18px 0}
.key small{display:block;font-size:14px;font-weight:400;opacity:.8;margin-top:6px}
.flow{list-style:none;padding:0;margin:14px 0 18px;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,150px),1fr));gap:10px;counter-reset:s}
.flow li{counter-increment:s;background:var(--bg);border:2px solid var(--ink);border-radius:12px;padding:10px 12px 12px;font-size:15px;line-height:1.5;position:relative}
.flow li::before{content:counter(s);display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--ink);color:var(--bg);font-weight:700;font-size:13px;margin-bottom:6px}
.flow li b{display:block}
.flow li.x{background:var(--a);color:#0b0b0b;border-color:var(--a)}
.flow li.x::before{background:#0b0b0b;color:#fff}
.chain{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;margin:14px 0 18px}
.chain>div{flex:1 1 150px;background:var(--bg);border:2px solid var(--ink);border-radius:12px;padding:12px 14px;font-size:15px;line-height:1.5}
.chain>div b{display:block;font-size:16px}
.chain>i{align-self:center;font-style:normal;font-weight:900;font-size:22px}
.chain>div.x{background:var(--a);color:#0b0b0b;border-color:var(--a)}
.bars{margin:14px 0 18px;display:grid;gap:10px}
.bar{display:grid;grid-template-columns:minmax(0,13em) minmax(0,1fr);gap:12px;align-items:center}
.bar>span{font-size:15px;font-weight:600;line-height:1.4}
.bar>div{background:var(--bg);border-radius:8px;border:1px solid var(--line)}
.bar>div>i{display:block;font-style:normal;background:var(--a);color:#0b0b0b;padding:6px 10px;border-radius:7px;font-size:14px;font-weight:600;line-height:1.4}
.q{border-left:4px solid var(--ak);padding:4px 0 4px 16px;margin:12px 0 16px;font-weight:600}
.tag{display:inline-block;background:var(--a);color:#0b0b0b;border-radius:6px;padding:0 8px;font-weight:700}
.note{font-size:14px;color:var(--sub)}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(18px,3vw,36px);align-items:start}
table{border-collapse:collapse;width:100%;font-size:15px;background:var(--bg)}
th,td{border-bottom:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}
th{font-weight:700;background:var(--a);color:#0b0b0b}
.scroll{overflow-x:auto}
footer{border-top:1px solid var(--line)}
footer p{font-size:14px;color:var(--sub);margin:0}
@media(max-width:820px){.hero .in,.two,.grid2,.grid3{grid-template-columns:minmax(0,1fr)}.bar{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;font-weight:700}.stack td:empty{display:none}}
"""

LECTURES = ["第1講 イントロ", "第2講 基礎", "第3講 人生曲線", "第4講 唯一無二"]

import math
def radar():
    items = [("キャリア",50),("ファイナンス",100),("健康",70),("社会貢献",10),("趣味",100),("環境",80),("人間関係",90),("学習",10)]
    cx, cy, R = 210, 200, 128
    def pt(i, r):
        a = -math.pi/2 + i*2*math.pi/len(items)
        return cx + r*math.cos(a), cy + r*math.sin(a)
    out = [f'<svg viewBox="0 0 420 410" role="img" aria-label="講師のバランスホイール。キャリア50点、ファイナンス100点、健康70点、社会貢献10点、趣味100点、環境80点、人間関係90点、学習10点。">']
    for k in (0.25,0.5,0.75,1):
        pts=" ".join(f"{x:.1f},{y:.1f}" for x,y in (pt(i,R*k) for i in range(len(items))))
        out.append(f'<polygon points="{pts}" fill="{'var(--bg)' if k==1 else 'none'}" stroke="var(--ink)" stroke-opacity="{1 if k==1 else .25}" stroke-width="{2 if k==1 else 1}"/>')
    for i in range(len(items)):
        x,y=pt(i,R); out.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="var(--ink)" stroke-opacity=".25"/>')
    pts=" ".join(f"{x:.1f},{y:.1f}" for x,y in (pt(i,R*v/100) for i,(_,v) in enumerate(items)))
    out.append(f'<polygon points="{pts}" fill="var(--ink)" fill-opacity=".85" stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round"/>')
    for i,(n,v) in enumerate(items):
        x,y=pt(i,R+30); anc="middle" if abs(x-cx)<10 else ("start" if x>cx else "end")
        low = v<=10
        out.append(f'<text x="{x:.1f}" y="{y-4:.1f}" text-anchor="{anc}" font-size="14" font-weight="700" fill="var(--ink)">{n}</text>')
        out.append(f'<text x="{x:.1f}" y="{y+14:.1f}" text-anchor="{anc}" font-size="13" fill="var(--ink)">{v}点{"（足りない）" if low else ""}</text>')
    out.append('</svg>')
    return "\n".join(out)

def build(p):
    body = (D / p["f"]).read_text(encoding="utf-8")
    pos = "".join(
        f'<span class="{"on" if i + 1 == p["n"] else ""}">{t}</span>' for i, t in enumerate(LECTURES)
    )
    if "{{RADAR}}" in body:
        body = body.replace("{{RADAR}}", radar())
    body = body.replace("{{POS}}", f'<div class="pos" aria-label="全4講の中の位置">{pos}</div>')
    html = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['title']}</title>
<meta name="claude:search" content="{p['search']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Noto+Sans+JP:wght@400;600;700;900&family=Space+Grotesk:wght@700&display=swap" rel="stylesheet">
<style>:root{{--a:{p['a']};--a2:{p['a2']}}}{CSS}</style>
<script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script>
</head><body>
{body}
<footer class="band"><div class="in"><p>{p.get('foot','出典：コンセプト設計講座 全4講の文字起こし（音声認識）。誤変換は文脈から補正し、講義の板書・口頭の説明を図と表に再構成しています。')}</p></div></footer>
</body></html>
"""
    (D / p["out"]).write_text(html, encoding="utf-8")

for p in PAGES:
    if (D / p["f"]).exists():
        build(p)
        print("built", p["out"])
