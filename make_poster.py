# -*- coding: utf-8 -*-
"""生成可改版年会通知（HTML），并用 Edge 无头截图成 PNG。

用法：python make_html.py 19:00 out.png
"""
import os, subprocess, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

ITEMS = [
    ("时间", "2026 年 1 月 18 日（周六）{t} 入场，19:00 开席"),
    ("地点", "滨江路 88 号 华美酒店 三楼宴会厅"),
    ("报名", "1 月 10 日前找行政小周，分机 8021"),
    ("着装", "商务休闲，别穿运动鞋"),
    ("交通", "地铁 2 号线滨江路站 B 口步行 300 米；酒店车位 80 个，停满即止"),
    ("座位", "按部门排桌，运营 3 桌、商品 2 桌、仓配 2 桌"),
    ("节目", "每部门出一个，1 月 5 日前把节目名报给行政"),
    ("抽奖", "一等奖 1 名（手机）、二等奖 3 名（耳机）、三等奖 10 名（购物卡 500）"),
    ("家属", "可带 1 位家属，报名时注明，儿童餐另计"),
    ("费用", "人均 280 元，从部门团建预算扣除"),
    ("摄影", "现场拍照，不愿上镜的当天找小周领「免拍」贴纸"),
    ("离场", "21:30 统一离场，不安排大巴，请自行返程"),
]

HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;background:#f6f3ec;font-family:"Microsoft YaHei","PingFang SC",sans-serif;color:#1c1a17;padding:64px 72px}}
.kicker{{font-size:26px;color:#a8412c;letter-spacing:2px}}
h1{{font-size:76px;line-height:1.1;margin:18px 0 12px;font-weight:800}}
.sub{{font-size:28px;color:#8a8378;margin-bottom:44px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:24px}}
.card{{background:#fff;border:2px solid #e4dbc9;border-radius:18px;padding:26px 28px;min-height:196px}}
.h{{display:flex;align-items:baseline;gap:14px;margin-bottom:14px}}
.n{{background:#a8412c;color:#f6f3ec;font-size:24px;width:42px;height:42px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:700}}
.t{{font-size:34px;font-weight:700}}
.b{{font-size:27px;line-height:1.5;color:#2a2622}}
.foot{{margin-top:38px;display:flex;justify-content:space-between;align-items:center;font-size:26px;color:#8a8378}}
.tag{{background:#a8412c;color:#f6f3ec;padding:10px 22px;border-radius:999px;font-size:26px}}
</style></head><body>
<div class="kicker">华远商贸 · 行政部</div>
<h1>2026 年公司<br>年会通知</h1>
<div class="sub">12 条，一次说清 · 请转给同事</div>
<div class="grid">
{cards}
</div>
<div class="foot"><span>报名截止 1 月 10 日 · 分机 8021</span><span class="tag">不见不散</span></div>
</body></html>"""

CARD = '<div class="card"><div class="h"><div class="n">{i}</div><div class="t">{t}</div></div><div class="b">{b}</div></div>'


def build(time_str="18:30"):
    cards = "\n".join(CARD.format(i=i + 1, t=t, b=b.format(t=time_str) if "{t}" in b else b)
                      for i, (t, b) in enumerate(ITEMS))
    return HTML.format(cards=cards)


def shoot(html, out, tmp="poster.html"):
    p = os.path.join(HERE, tmp)
    open(p, "w", encoding="utf-8").write(html)
    url = "file:///" + p.replace("\\", "/")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--screenshot={out}", "--window-size=1080,1920", "--force-device-scale-factor=1", url],
                   check=False, timeout=180, capture_output=True)
    print("  ", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    t = sys.argv[1] if len(sys.argv) > 1 else "18:30"
    out = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "B_可改版.png"))
    shoot(build(t), out)
