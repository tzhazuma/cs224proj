"""Render the offline comparison table (Pillow and a Chinese font)."""
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


@lru_cache(maxsize=50)
def font(size, bold):
    for face in [
        "msyhbd.ttc" if bold else "msyh.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-" + ("Bold" if bold else "Regular") + ".ttc",
        "/System/Library/Fonts/PingFang.ttc",
    ]:
        try:
            return ImageFont.truetype(face, size)
        except OSError:
            pass
    raise RuntimeError("Install Microsoft YaHei or Noto Sans CJK to render the results.")


def render(report, file):
    W, H = 1890, 1400
    im = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(im)
    ink, blue, green, muted = "#112F48","#125A9C","#006B65","#455D70"

    def txt(x,y,value,size=26,bold=False,color=ink,left=False):
        draw.text((x,y), str(value), font=font(size,bold), fill=color,
                  anchor="lm" if left else "mm")

    def band(x,y,w,h,color):
        draw.rectangle((x,y,x+w-1,y+h-1),fill=color)

    def percent(x):
        return "—" if x is None else f"{x:.1%}"

    def number(x):
        return "—" if x is None else f"{x:.3f}"

    def signed(x,places):
        return "—" if x is None else f"{x:+.{places}f}"

    def label(arm):
        return "高" if arm["thinking"]=="enabled" else "关闭"

    def context(arm):
        return "有" if arm["context"]=="on" else "无"

    def model(arm):
        return arm["model"]

    def count(a,b):
        return f"{a}/{b}"

    txt(64,58,"SecVulEval  |  DeepSeek 函数检测与修复评测",44,True,ink,True)
    text = "全量结果" if report["complete"] else "部分结果"
    txt(1610,58,f"{text}   {report['recorded']:,} / 3,200",25,True,green if report["complete"] else "#A0500B")
    common = report["common"]
    nd, nr = common["detection"]["n"], common["repair"]["n"]
    txt(66,121,f"八组共同样本覆盖 {nd}/200 个独立函数与 {nr}/200 对修复函数。输出上限为 Thinking High 32,768 Token，关闭时 8,192 Token。",26,False,muted,True)
    x = [77,440,597,765,918,1078,1240,1374,1504,1639,1762]
    for start,end,title,color in [(64,680,"模型与输入",ink),(680,1168,"检测",blue),(1168,1826,"修复",green)]:
        band(start,171,end-start,55,color)
        txt((start+end)//2,197,title,26,True,"white")
    headings = ["模型 ID","Thinking","上下文","有效数","准确率","Macro-F1","通过","待核","未改","未交付","通过率"]
    for i,h in enumerate(headings):
        txt(x[i],257,h,23,True,muted,i==0)
    for j,a in enumerate(report["groups"]):
        y = 315+59*j
        if j%2==1:
            band(64,y-29,1762,59,"#EFF6FA")
        else:
            band(64,y-29,1762,1,"#CCDBE4")
        d = a["detection"]["common"]["strict"] or {}
        r = a["repair"]["common"]
        vals = [model(a),label(a),context(a),count(d.get("valid",0),d.get("n",0)),
                percent(d.get("accuracy")),number(d.get("macro_f1")),r["pass"],r["review"],
                r["fail"],r["no_submission"],percent(r["pass_rate"])]
        for i,v in enumerate(vals):
            txt(x[i],y,v,24 if i==0 else 26,i in (5,10),blue if i==5 else green if i==10 else ink,i==0)
    band(64,758,1762,1,"#B8CDDA")
    txt(64,814,"加入上下文后，哪些结果发生了变化？",32,True,ink,True)
    txt(65,863,"仅比较上述共同样本中能提取上下文的函数。差值均为有上下文减去无上下文，正值表示提高。",24,False,muted,True)
    cx=[77,456,647,849,1070,1290,1515,1732]
    band(64,905,1762,54,"#E1ECF2")
    for i,h in enumerate(["模型 ID","Thinking","检测样本","准确率差 (pp)","Macro-F1 差","修复样本","通过数变化","通过率差 (pp)"]):
        txt(cx[i],931,h,23,True,ink,i==0)
    for j,a in enumerate(report["context_comparisons"]):
        d,r=a["detection"]["common"],a["repair"]["common"]
        vals=[model(a),label(a),d["n"],signed(d["delta_rate_pp"],2),signed(d["delta_macro_f1"],3),
              r["n"],f"{r['gained']-r['lost']:+d}" if r["n"] else "—",signed(r["delta_rate_pp"],2)]
        for i,v in enumerate(vals):
            txt(cx[i],988+j*52,v,24,False,ink,i==0)
    band(64,1180,1762,2,"#C7DAE4")
    for i,note in enumerate([
        "检测按严格口径计分，无效或截断回答按错误处理。上下文缺失时仅发送函数正文。pp 表示百分点。",
        "修复通过要求修改后与参考版本的文本或词法单元序列一致。待核表示其他修改，未改包括只调整注释或格式。",
        "未交付包括截断、无效输出和无法应用的编辑。通过率以共同修复样本为分母，未进行原项目编译或运行验证。",
    ]):
        txt(65,1228+51*i,note,24,False,muted,True)
    tmp=Path(file).with_suffix(".tmp")
    im.save(tmp,format="PNG")
    tmp.replace(file)
