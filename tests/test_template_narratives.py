"""Static guard + runtime branch tests for the P0 hardcoded narratives
fixed 2026-12-11 (analysis-layer review step 1), the night-basis
sentence fixed in step 2 (same hardcoded-direction class), the
historical-similarity UI block added to complete step 2 Fix C — the
builder computed the payload but the template never rendered it — and
the step 3 rendering fixes (double-minus chart labels, TW factor-bar
colors, margin-bar units, 主力意圖解碼 conditional).

The narrative sentences live in templates/v9-pro-react-template.html as JS
template literals evaluated in the browser, so the runtime tests extract the
exact literals from the template and evaluate them in Node with the
2026-12-10 fixtures (spot 38,880 < pivot 39,073, SOX -4.69%, VIX +26.53%,
foreign futures day -2,540 / night +1,606, KOSPI +1.71%) and with flipped
signs, asserting the rendered sentence follows the data.
"""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "v9-pro-react-template.html"


def run_node_script(node, script):
    """Run generated JavaScript from a UTF-8 file, avoiding Windows -e command-line limits."""
    with tempfile.TemporaryDirectory() as tmp:
        script_path = Path(tmp) / "runtime_test.js"
        script_path.write_text(script, encoding="utf-8")
        return subprocess.run(
            [node, str(script_path)],
            capture_output=True,
            text=True,
            check=False,
        )


# Stubs mirroring the template's formatters closely enough for the
# narrative assertions (thousands separators, signed percentages).
NODE_STUBS = """
const g=v=>v==null?"unavailable":Number(v).toLocaleString("en-US",{minimumFractionDigits:0,maximumFractionDigits:2});
const B=(v,d)=>v==null?"unavailable":Number(v).toFixed(d==null?0:d);
const num=(row,key)=>{key=key||"v"; if(!row||row[key]==null||row[key]==="")return null; const v=Number(row[key]); return Number.isFinite(v)?v:null;};
const fmt=(value,d)=>{d=d==null?2:d; return value==null?"缺值":Number(value).toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d});};
const signed=(value,d)=>value==null?"缺值":(value>0?"+":"")+fmt(value,d);
const breadth=rows=>{const valid=(rows||[]).filter(row=>num(row)!==null&&num(row,"close")!==null); const up=valid.filter(row=>num(row)>0).length; const down=valid.filter(row=>num(row)<0).length; const flat=valid.length-up-down; return {total:valid.length,up,down,flat,text:valid.length?valid.length+"項有效：上漲"+up+"、下跌"+down+"、持平"+flat:"T0可用漲跌資料不足"};};
"""


def extract(html, start_marker, end_marker):
    """Return the template source from start_marker through end_marker (inclusive)."""
    start = html.index(start_marker)
    end = html.index(end_marker, start) + len(end_marker)
    return html[start:end]


# Canvas-stub harness for the chart components (step 3, Items A/B).
# The lollipop (Ol) and horizontal-bar (Hn) charts draw value labels on
# canvas, so their text never appears in the built HTML — the only way to
# assert on it is to run the extracted component with a recording ctx.
CANVAS_STUBS = """
const __texts=[];
function __ctx(){return {fillStyle:"#000",strokeStyle:"#000",lineWidth:1,lineCap:"butt",font:"",textAlign:"left",textBaseline:"top",shadowColor:"",shadowBlur:0,
clearRect(){},fillText(s,x,y){__texts.push([String(s),this.fillStyle]);},
measureText(s){return {width:String(s).length*6};},
beginPath(){},moveTo(){},lineTo(){},stroke(){},arc(){},fill(){},save(){},restore(){},setLineDash(){},
createLinearGradient(){return {addColorStop(){}};},createRadialGradient(){return {addColorStop(){}};},
fillRect(){},quadraticCurveTo(){},closePath(){}};}
const te=fn=>{fn(__ctx(),480,200);return null;};
const Be=()=>{};
const M=()=>{};
const p=(t,pr,...rest)=>({t:typeof t==="function"?(t.name||"fn"):t,pr,rest});
const O=(t,pr,...rest)=>({t,pr,rest});
const B=(e,n=2)=>{if(e===null||e===void 0||isNaN(Number(e)))return"-";return Number(e).toLocaleString("zh-TW",{minimumFractionDigits:n,maximumFractionDigits:n});};
const g=(e)=>B(e,0);
const num=value=>{if(value==null||value==="")return null;const parsed=typeof value==="number"?value:Number(String(value).replace(/,/g,"").trim());return Number.isFinite(parsed)?parsed:null;};
"""


class TemplateNarrativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = TEMPLATE.read_text(encoding="utf-8")

    def test_hardcoded_directional_claims_are_gone(self):
        # These exact contiguous strings were the hardcoded claims. They must
        # no longer appear as unconditional text; the directional words now
        # only occur inside conditional branches (asserted in the runtime
        # tests below and in test_hardcoded_claims_survive_only_as_branches).
        forbidden = (
            "美股科技偏強（SOX",
            "VIX 雖回落，水準仍為",
            "亞洲主要指數同步大跌",
            "與台股當日重挫形成風險背景",
            "現貨外資賣超、外資期貨淨 OI 為負且日夜淨交易皆為負",
            "不將區域指數跌幅直接套用到台股",
            "夜盤收盤較日盤高；負值則較低",
        )
        present = [value for value in forbidden if value in self.html]
        self.assertEqual(present, [], f"Hardcoded narrative remains: {present}")

    def test_hardcoded_claims_survive_only_as_branches(self):
        # The directional words still exist, but only as conditional branches.
        for fragment in (
            "已跌破 P 樞紐",
            "日夜淨交易皆為正",
            "領漲：",
            "背離提示：夜盤劇本證據指向",
        ):
            self.assertIn(fragment, self.html)

    def test_night_session_bases_are_labelled(self):
        self.assertIn("（相對前結算）", self.html)
        self.assertIn('["漲跌（相對前結算）"', self.html)
        # The cross-session base keeps its distinct label in the futures table.
        self.assertIn("夜盤相對日盤收盤", self.html)

    def _node(self):
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for narrative runtime tests")
        return node

    def _run(self, script):
        result = run_node_script(self._node(), script)
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout)

    def test_bias_card_pivot_sentence_follows_close_vs_pivot(self):
        frag = extract(
            self.html,
            "a=`現價 ${g(sp.close)} 點",
            "不是進場訊號。`",
        )
        base = NODE_STUBS + "const sp={close:38880.12},pvt=39073,sup=38738.29,res=39600.83,wall=37000;\n"
        script = base + frag + """
if(!a.includes("已跌破 P 樞紐 39,073 點")) throw Error("20261210 (below pivot) must say 已跌破: "+a);
if(!a.includes("操作計畫卡為準")) throw Error("20261210 observation must reference plan: "+a);
if(a.includes("在 P 樞紐")||a.includes("尚未確認失守")) throw Error("20261210 must not claim above-pivot: "+a);
"""
        self._run(script)
        flipped = base.replace("close:38880.12", "close:39500") + frag + """
if(!a.includes("仍在 P 樞紐 39,073 點上方")) throw Error("above pivot must say 仍在上方: "+a);
if(a.includes("偏空觸發")) throw Error("above pivot must not issue own trigger: "+a);
if(a.includes("已跌破")) throw Error("above pivot must not say 已跌破: "+a);
"""
        self._run(flipped)
        missing = base.replace("pvt=39073", "pvt=null") + frag + """
if(!a.includes("P 樞紐位置未確認")) throw Error("missing pivot must say 未確認: "+a);
"""
        self._run(missing)

    def test_trend_card_pivot_sentences_follow_close_vs_pivot(self):
        compass = extract(
            self.html,
            "compass:`趨勢仍偏弱，但現價",
            "不保證支撐。`",
        )
        target = extract(
            self.html,
            "target:`P 樞紐 ${pvt==null",
            "本卡只提供趨勢證據。`",
        )
        base = NODE_STUBS + "const n={close:38880.12},pvt=39073,sup=38738.29,res=39600.83,wall=37000;\n"
        script = base + "const out={" + compass + "," + target + "};\n" + """
if(!out.compass.includes("已跌破 P 樞紐 39,073 點")) throw Error("20261210 trend compass must say 已跌破: "+out.compass);
if(!out.compass.includes("五日下跌已伴隨破位")) throw Error("20261210 trend compass must link decline to break: "+out.compass);
if(!out.target.includes("操作計畫卡為準")) throw Error("20261210 trend target must reference plan: "+out.target);
if(out.compass.includes("不能把五日下跌直接等同當下已破位")) throw Error("20261210 must not deny the break: "+out.compass);
"""
        self._run(script)
        flipped = base.replace("close:38880.12", "close:39500") + "const out={" + compass + "," + target + "};\n" + """
if(!out.compass.includes("仍在 P 樞紐 39,073 點上方")) throw Error("above pivot trend compass must say 仍在上方: "+out.compass);
if(out.target.includes("偏空觸發")) throw Error("above pivot trend target must not issue own trigger: "+out.target);
"""
        self._run(flipped)

    def test_institutional_compass_follows_day_night_flow_signs(self):
        compass = extract(
            self.html,
            "compass:`現貨外資${o.foreign==null",
            "連續加碼或減碼判讀以序列卡為準。`",
        )
        target = extract(
            self.html,
            "target:`下一交易日追蹤三個變化：外資現貨${o.foreign==null",
            "不單憑單日數字追單。`",
        )
        base = NODE_STUBS + "const o={foreign:-83,trust:18.4,all:-69.1},i={foreign_oi:-100001,foreign_day:-2540,foreign_night:1606},pvt=39073,res=39600.83;\n"
        script = base + "const out={" + compass + "," + target + "};\n" + """
if(!out.compass.includes("日盤淨交易 -2,540 口、夜盤淨交易 1,606 口")) throw Error("20261210 mixed flows must be stated separately: "+out.compass);
if(out.compass.includes("日夜淨交易皆為負")) throw Error("20261210 night is positive; must not say 皆為負: "+out.compass);
if(!out.compass.includes("當日外資籌碼偏空")) throw Error("20261210 conclusion must stay 偏空: "+out.compass);
if(!out.target.includes("外資現貨賣超是否收斂")) throw Error("20261210 target keeps 賣超是否收斂: "+out.target);
"""
        self._run(script)
        both_neg = base.replace("foreign_night:1606", "foreign_night:-3303") + "const out={" + compass + "," + target + "};\n" + """
if(!out.compass.includes("日夜淨交易皆為負")) throw Error("both-negative flows must say 皆為負: "+out.compass);
"""
        self._run(both_neg)
        both_pos = base.replace("foreign:-83", "foreign:50").replace("foreign_oi:-100001", "foreign_oi:60000").replace("foreign_day:-2540", "foreign_day:3000").replace("foreign_night:1606", "foreign_night:1200").replace("trust:18.4", "trust:-5") + "const out={" + compass + "," + target + "};\n" + """
if(!out.compass.includes("日夜淨交易皆為正")) throw Error("both-positive flows must say 皆為正: "+out.compass);
if(!out.compass.includes("當日外資籌碼偏多")) throw Error("both-positive conclusion must be 偏多: "+out.compass);
if(!out.target.includes("外資現貨買超是否延續")) throw Error("buying day target must say 買超是否延續: "+out.target);
"""
        self._run(both_pos)

    def test_us_linkage_compass_and_target_follow_market_signs(self):
        compass = extract(
            self.html,
            "compass:`美股科技${t.us.find",
            '未見反彈抵銷訊號"}。`',
        )
        target = extract(
            self.html,
            "target:`外部市場為證據背景：P 樞紐",
            "方向與觸發以操作計畫卡為準。`",
        )
        down_day = (
            "const t={us:[{l:'SOX',v:-4.69},{l:'Nasdaq 100',v:-3.25},{l:'Dow Jones',v:-3.13},{l:'VIX',v:26.53,close:26.23}],"
            "asia:[{l:'日經225',v:0.77,close:48000},{l:'KOSPI',v:1.71,close:4100},{l:'HSI',v:-0.08,close:26000},{l:'SSE',v:0.24,close:3900},{l:'SZSE',v:0.19,close:12500}],"
            "adr:[{l:'台積電 ADR',v:-5.03}]};\n"
            "const n={close:38880.12,pct:0.64},s=[{type:'P',v:39073},{type:'R',v:39600.83}];\n"
        )
        script = NODE_STUBS + down_day + "const out={" + compass + "," + target + "};\n" + """
if(!out.compass.includes("美股科技偏弱")) throw Error("20261210 SOX/Nasdaq down must say 偏弱: "+out.compass);
if(!out.compass.includes("VIX 上升")) throw Error("20261210 VIX up must say 上升: "+out.compass);
if(!out.compass.includes("亞洲主要指數多數收漲")) throw Error("20261210 Asia 4 up / 1 down must say 多數收漲: "+out.compass);
if(!out.compass.includes("台股當日上漲")) throw Error("20261210 TW spot up must say 上漲: "+out.compass);
if(!out.compass.includes("形成偏多背景")) throw Error("20261210 Asia up + TW up must say 偏多背景: "+out.compass);
if(!out.compass.includes("同步下跌，未見反彈抵銷訊號")) throw Error("20261210 SOX/ADR down must say 同步下跌: "+out.compass);
for(const bad of ["偏強","雖回落","同步大跌","重挫","反彈只能視為"]) if(out.compass.includes(bad)) throw Error("20261210 compass still has hardcoded claim "+bad+": "+out.compass);
if(!out.target.includes("P 樞紐 39,073 點")) throw Error("20261210 target must cite pivot level: "+out.target);
if(!out.target.includes("只調整證據權重")) throw Error("20261210 target must demote external evidence: "+out.target);
if(out.target.includes("追空")||out.target.includes("追價")) throw Error("20261210 target must not issue chase instructions: "+out.target);
"""
        self._run(script)
        up_day = (
            "const t={us:[{l:'SOX',v:3.2},{l:'Nasdaq 100',v:2.1},{l:'Dow Jones',v:1.0},{l:'VIX',v:-10.5,close:18.4}],"
            "asia:[{l:'日經225',v:0.9,close:48000},{l:'KOSPI',v:1.2,close:4100},{l:'HSI',v:0.5,close:26000},{l:'SSE',v:0.4,close:3900},{l:'SZSE',v:0.3,close:12500}],"
            "adr:[{l:'台積電 ADR',v:2.0}]};\n"
            "const n={close:39500,pct:1.2},s=[{type:'P',v:39073},{type:'R',v:39600.83}];\n"
        )
        flipped = NODE_STUBS + up_day + "const out={" + compass + "," + target + "};\n" + """
if(!out.compass.includes("美股科技偏強")) throw Error("all-up day must say 偏強: "+out.compass);
if(!out.compass.includes("美股全面上漲")) throw Error("all-up day must say 全面上漲: "+out.compass);
if(!out.compass.includes("VIX 雖回落")) throw Error("VIX down must say 雖回落: "+out.compass);
if(!out.compass.includes("亞洲主要指數同步收漲")) throw Error("all-up Asia must say 同步收漲: "+out.compass);
if(!out.compass.includes("美股科技與台積電 ADR 反彈只能視為抵銷訊號")) throw Error("ADR/SOX up must keep 反彈抵銷 wording: "+out.compass);
if(!out.target.includes("P 樞紐 39,073 點")) throw Error("above pivot target must cite pivot level: "+out.target);
if(!out.target.includes("操作計畫卡為準")) throw Error("up day target must reference plan: "+out.target);
"""
        self._run(flipped)

    def test_asia_best_worst_labels_follow_sign(self):
        frag = extract(
            self.html,
            '(worst?(num(worst)<0?"跌幅最大：":"漲幅最小：")',
            '+(best?(num(best)>0?"領漲：":"相對抗跌：")+best.l+" "+signed(num(best))+"%。":"");',
        )
        asia_20261210 = (
            "const rows=[{l:'日經225',v:0.77,close:48000},{l:'KOSPI',v:1.71,close:4100},{l:'HSI',v:-0.08,close:26000},{l:'SSE',v:0.24,close:3900},{l:'SZSE',v:0.19,close:12500}];\n"
            "const valid=rows,b=breadth(rows),worst=valid.slice().sort((a,b)=>num(a)-num(b))[0],best=valid.slice().sort((a,b)=>num(b)-num(a))[0];\n"
        )
        script = NODE_STUBS + asia_20261210 + "const compass=b.text+'。'+(b.total&&b.down===b.total?'區域主要指數同步收跌，呈現廣泛走弱。':b.total&&b.up===b.total?'區域主要指數同步收漲，呈現廣泛走強。':'區域市場漲跌分歧，不能視為單一方向。')+" + frag + ";\n" + """
if(!compass.includes("領漲：KOSPI +1.71%")) throw Error("20261210 positive best must say 領漲: "+compass);
if(!compass.includes("跌幅最大：HSI -0.08%")) throw Error("20261210 worst must say 跌幅最大: "+compass);
if(compass.includes("相對抗跌")) throw Error("20261210 positive best must not say 相對抗跌: "+compass);
"""
        self._run(script)
        all_down = (
            "const rows=[{l:'日經225',v:-1.5,close:48000},{l:'KOSPI',v:-0.05,close:4100},{l:'HSI',v:-2.0,close:26000},{l:'SSE',v:-0.8,close:3900},{l:'SZSE',v:-1.1,close:12500}];\n"
            "const valid=rows,b=breadth(rows),worst=valid.slice().sort((a,b)=>num(a)-num(b))[0],best=valid.slice().sort((a,b)=>num(b)-num(a))[0];\n"
        )
        flipped = NODE_STUBS + all_down + "const compass=b.text+'。'+(b.total&&b.down===b.total?'區域主要指數同步收跌，呈現廣泛走弱。':b.total&&b.up===b.total?'區域主要指數同步收漲，呈現廣泛走強。':'區域市場漲跌分歧，不能視為單一方向。')+" + frag + ";\n" + """
if(!compass.includes("相對抗跌：KOSPI -0.05%")) throw Error("all-down best must say 相對抗跌: "+compass);
if(!compass.includes("跌幅最大：HSI -2.00%")) throw Error("all-down worst must say 跌幅最大: "+compass);
if(compass.includes("領漲")) throw Error("all-down day must not say 領漲: "+compass);
"""
        self._run(flipped)

    def test_options_card_pivot_sentences_follow_close_vs_pivot(self):
        compass = extract(
            self.html,
            "compass:`目前 Bias ${l.bias} 分為背景偏向",
            "缺值時不推定。`",
        )
        target = extract(
            self.html,
            "target:`Call Wall ${g(u.callWall)} 點、P 樞紐",
            "方向與觸發以操作計畫卡為準。`",
        )
        base = NODE_STUBS + "const l={bias:30},n={close:38880.12},pvt=39073,u={pcr:0.39,callWall:42000,gammaWall:38100,putWall:37000,gexStatus:'available',netGex1pct:4454267000.6,flip:37559.28};\n"
        script = base + "const out={" + compass + "," + target + "};\n" + """
if(!out.compass.includes("P 樞紐 39,073 點已跌破")) throw Error("20261210 options compass must mark pivot as broken: "+out.compass);
if(!out.target.includes("P 樞紐 39,073 點")||!out.target.includes("階梯觀察位")) throw Error("20261210 options target must cite ladder levels: "+out.target);
"""
        self._run(script)
        flipped = base.replace("close:38880.12", "close:39500") + "const out={" + compass + "," + target + "};\n" + """
if(out.compass.includes("已跌破")) throw Error("above pivot options compass must not say 已跌破: "+out.compass);
if(out.target.includes("偏空情境")||out.target.includes("偏多情境")) throw Error("above pivot options target must not issue own scenarios: "+out.target);
"""
        self._run(flipped)

    def test_night_basis_sentence_follows_cross_session_sign(self):
        # Step 2 Fix A: the basis card said "本例 -1,235 點：夜盤收盤較日盤高"
        # unconditionally (20261210 nightDelta = night close 37,695 - day
        # close 38,930 = -1,235). The 高/低 must follow the sign of the
        # cross-session change.
        frag = extract(
            self.html,
            "chartNote:`① 日盤基差",
            "夜盤收高也不保證次日日盤開高。`",
        )
        # The fragment is the chartNote value; strip the leading
        # "chartNote:" to get the bare template literal.
        literal = frag[len("chartNote:"):]
        # Stubs matching the template's futures-section formatters. NOTE: the
        # template's `num` here is a single-value converter, NOT the
        # row-based `num` in NODE_STUBS, so this test builds its own stubs.
        stubs = (
            "const g=v=>v==null?\"unavailable\":Number(v).toLocaleString(\"en-US\",{minimumFractionDigits:0,maximumFractionDigits:2});\n"
            "const B=(v,d)=>v==null?\"unavailable\":Number(v).toFixed(d==null?0:d);\n"
            "const num=value=>{if(value==null||value===\"\")return null;const parsed=typeof value===\"number\"?value:Number(String(value).replace(/,/g,\"\").trim());return Number.isFinite(parsed)?parsed:null;};\n"
        )
        base = stubs + "const n={day:{basis:-42.50,prem:-0.11}},futuresNarrative={nightDelta:-1235};\n"
        script = base + "const note=" + literal + ";\n" + """
if(!note.includes("本例 -1,235 點：夜盤收盤較日盤低")) throw Error("20261210 (nightDelta -1235) must say 較日盤低: "+note);
if(note.includes("較日盤高")) throw Error("20261210 negative nightDelta must not say 較日盤高: "+note);
"""
        self._run(script)
        flipped = base.replace("nightDelta:-1235", "nightDelta:800") + "const note=" + literal + ";\n" + """
if(!note.includes("本例 +800 點：夜盤收盤較日盤高")) throw Error("positive nightDelta must say 較日盤高: "+note);
if(note.includes("較日盤低")) throw Error("positive nightDelta must not say 較日盤低: "+note);
"""
        self._run(flipped)
        missing = base.replace("nightDelta:-1235", "nightDelta:null") + "const note=" + literal + ";\n" + """
if(note.includes("較日盤高")||note.includes("較日盤低")) throw Error("missing nightDelta must not assert a direction: "+note);
"""
        self._run(missing)

    def test_historical_similarity_block_renders_20261210_days(self):
        # Step 2 completion: the builder computed the historical payload
        # (filled 45/46) but the template never rendered it — no
        # "historical"/"top_days" reference existed at all. The new
        # "歷史相似日" card in the overview tab must render the three most
        # similar days and the summary stats. top_days tuples are
        # (similarity, date, that day's Bias, next-day return %).
        frag = extract(
            self.html,
            'p(Fl,{tw:true,title:"歷史相似日"',
            '不以缺值推定方向。"}})',
        )
        stubs = (
            NODE_STUBS
            + "function Fl(){}\n"
            + "const p=(t,pr,...rest)=>({t:typeof t===\"function\"?(t.name||\"fn\"):t,pr,rest});\n"
        )
        hist_20261210 = (
            "const hist={count:30,avg_next_pct:1.3268231517641667,"
            "positive_rate:0.3333333333333333,negative_rate:0.6666666666666666,"
            "top_days:[[93.3845,\"2026-10-16\",33,-0.6138235317841219],"
            "[93.1405,\"2026-11-23\",28,8.992909627840351],"
            "[91.7922,\"2026-11-18\",36,-4.398616640763729]]};\n"
            "const dbst={exists:true,rows:46,filled:45};\n"
        )
        script = stubs + hist_20261210 + "const el=" + frag + ";\n" + """
const flat=JSON.stringify(el);
if(el.pr.title!=="歷史相似日") throw Error("card title must be 歷史相似日: "+el.pr.title);
if(!el.pr.subtitle.includes("樣本 30 天")) throw Error("subtitle must show 樣本 30 天: "+el.pr.subtitle);
if(!el.pr.subtitle.includes("隔日平均 +1.3%")) throw Error("subtitle must show 隔日平均 +1.3%: "+el.pr.subtitle);
for(const want of ["2026-10-16","2026-11-23","2026-11-18","93.4","93.1","91.8","-0.61%","+8.99%","-4.40%","隔日漲跌"]) if(!flat.includes(want)) throw Error("table must render "+want+": "+flat.slice(0,600));
if(!el.pr.analysis.look.includes("歷史相似 30 天")) throw Error("look must show 歷史相似 30 天: "+el.pr.analysis.look);
if(!el.pr.analysis.look.includes("2026-10-16、2026-11-23、2026-11-18")) throw Error("look must list the three similar days: "+el.pr.analysis.look);
if(!el.pr.analysis.look.includes("隔日上漲 33%、下跌 67%")) throw Error("look must show the up/down split: "+el.pr.analysis.look);
if(!el.pr.analysis.compass.includes("僅作背景參考，不能直接推定明日方向")) throw Error("compass must carry the small-sample caveat: "+el.pr.analysis.compass);
if(!el.pr.analysis.target.includes("不單憑歷史相似日交易")) throw Error("target must warn against trading on similarity alone: "+el.pr.analysis.target);
"""
        self._run(script)

    def test_historical_similarity_block_honest_when_insufficient(self):
        # Same card, no usable payload: it must show the honest 未啟用
        # message (never an empty table or stale-looking numbers).
        frag = extract(
            self.html,
            'p(Fl,{tw:true,title:"歷史相似日"',
            '不以缺值推定方向。"}})',
        )
        stubs = (
            NODE_STUBS
            + "function Fl(){}\n"
            + "const p=(t,pr,...rest)=>({t:typeof t===\"function\"?(t.name||\"fn\"):t,pr,rest});\n"
        )
        few = stubs + "const hist=null;\nconst dbst={exists:true,rows:46,filled:2};\n"
        script = few + "const el=" + frag + ";\n" + """
if(el.pr.table!==null) throw Error("insufficient data must render no table");
if(el.pr.subtitle!=="未啟用") throw Error("subtitle must say 未啟用: "+el.pr.subtitle);
if(!el.pr.analysis.look.includes("有效歷史樣本 2/3")) throw Error("look must state the filled count: "+el.pr.analysis.look);
if(!el.pr.analysis.look.includes("歷史相似分析未啟用")) throw Error("look must say 歷史相似分析未啟用: "+el.pr.analysis.look);
if(!el.pr.analysis.compass.includes("目前沒有可參考的相似日")) throw Error("compass must say no similar days: "+el.pr.analysis.compass);
if(JSON.stringify(el).includes("2026-10-16")) throw Error("empty case must not render stale dates");
"""
        self._run(script)
        nodb = stubs + "const hist=null;\nconst dbst={exists:false,rows:0,filled:0};\n"
        script = nodb + "const el=" + frag + ";\n" + """
if(el.pr.table!==null) throw Error("no-db case must render no table");
if(!el.pr.analysis.look.includes("歷史資料庫不可用")) throw Error("look must say the DB is unavailable: "+el.pr.analysis.look);
"""
        self._run(script)

    def test_hn_chart_renders_single_minus_for_negative_values(self):
        # Step 3 Item A: Hn.formatValue prepended "-" to a magnitude that
        # already carried one (g(x) keeps the sign) when decimals=0, so
        # -100,001 rendered as "--100,001" and -83 as "--83". All 8 Hn
        # call sites use the default decimals=0.
        hn = extract(
            self.html,
            "function Hn(",
            'return p("canvas",{ref:r,style:{width:"100%",height:Math.max(n,e.length*46+48),display:"block",maxWidth:"100%"}})}',
        )
        script = CANVAS_STUBS + hn + """
Hn({items:[{l:"外資",v:-100001,extra:"口"},{l:"投信",v:99181,extra:"口"},{l:"自營",v:-2287,extra:"口"},{l:"前十大",v:16146,extra:"口"}]});
const labels=__texts.map(t=>t[0]);
for(const bad of labels.filter(s=>s.includes("--"))) throw Error("double minus in Hn label: "+bad);
for(const want of ["-100,001 口","-2,287 口","+99,181 口","+16,146 口"]) if(!labels.includes(want)) throw Error("Hn must render "+want+": "+JSON.stringify(labels));
const colorOf=s=>{const hit=__texts.find(t=>t[0]===s); if(!hit) throw Error("label not drawn: "+s); return hit[1];};
if(colorOf("-100,001 口")!=="#3dd68c") throw Error("negative OI label must be green (TW default): "+colorOf("-100,001 口"));
if(colorOf("+99,181 口")!=="#ff6b6b") throw Error("positive OI label must be red (TW default): "+colorOf("+99,181 口"));
"""
        self._run(script)
        # decimals>0 path was already correct (Math.abs); guard it stays so.
        script2 = CANVAS_STUBS + hn + """
Hn({items:[{l:"X",v:-1234.567,extra:"NT$"}],decimals:2});
const labels=__texts.map(t=>t[0]);
if(!labels.includes("-1,234.57 NT$")) throw Error("decimals=2 must render -1,234.57 NT$: "+JSON.stringify(labels));
"""
        self._run(script2)

    def test_hn_chart_20261210_institutional_spot_values(self):
        # Same double-minus root cause, 億元 series: foreign spot -83億.
        hn = extract(
            self.html,
            "function Hn(",
            'return p("canvas",{ref:r,style:{width:"100%",height:Math.max(n,e.length*46+48),display:"block",maxWidth:"100%"}})}',
        )
        script = CANVAS_STUBS + hn + """
Hn({items:[{l:"外資",v:-83,extra:"億元"},{l:"投信",v:18.4,extra:"億元"},{l:"自營商",v:-4.5,extra:"億元"}]});
const labels=__texts.map(t=>t[0]);
for(const bad of labels.filter(s=>s.includes("--"))) throw Error("double minus in Hn label: "+bad);
for(const want of ["-83 億元","+18 億元"]) if(!labels.includes(want)) throw Error("Hn must render "+want+": "+JSON.stringify(labels));
"""
        self._run(script)

    def test_ol_chart_colors_follow_tw_convention(self):
        # Step 3 Item B: the Ol default color was inverted (positive green,
        # negative red). Two call sites rely on the default — the 日盤基差
        # lollipop (+49.88) and the 夜盤相對日盤 lollipop (-1,235) — so the
        # basis rendered green and the night change red, against the TW
        # convention used everywhere else (and against the same -1,235 in
        # the KPI tile, which renders green).
        ol = extract(
            self.html,
            "function Ol(",
            'return p("canvas",{ref:r,style:{width:"100%",height:n,display:"block"}})}',
        )
        script = CANVAS_STUBS + ol + """
Ol({items:[{l:"基差",v:49.88}]});
Ol({items:[{l:"變化",v:-1235}]});
const labels=__texts.map(t=>t[0]);
for(const bad of labels.filter(s=>s.includes("--"))) throw Error("double minus in Ol label: "+bad);
if(!labels.includes("+49.9")) throw Error("basis label must render +49.9: "+JSON.stringify(labels));
if(!labels.includes("-1,235.0")) throw Error("night-change label must render -1,235.0: "+JSON.stringify(labels));
const colorOf=s=>{const hit=__texts.find(t=>t[0]===s); if(!hit) throw Error("label not drawn: "+s); return hit[1];};
if(colorOf("+49.9")!=="#ff6b6b") throw Error("positive basis must be red (TW convention): "+colorOf("+49.9"));
if(colorOf("-1,235.0")!=="#3dd68c") throw Error("negative night change must be green (TW convention): "+colorOf("-1,235.0"));
"""
        self._run(script)

    def test_night_scenario_colors_follow_tw_convention_by_default(self):
        # 2026-12-15 user report: 期貨 tab 夜盤劇本 (Sf) was called
        # without taiwanColors, so the US default rendered 夜漲＋外資多
        # green and 夜跌＋外資空 red. TW convention: 多/漲 red, 空/跌
        # green. Defaults of shared direction components are TW too, so
        # a future call site cannot silently revert.
        for marker in (
            "function Sf({day:e,night:n,foreignNight:r,taiwanColors=true})",
            "p(Sf,{day:n.day.c,night:n.night.c,foreignNight:r.foreign_night,taiwanColors:true})",
            "function o2({items:e,height:n=180,tw:tw=true})",
            "function gf({data:e,height:n=220,changeUnit:unit=\"%\",tw:tw=true})",
            "function mf({items:e,height:n=160,tw:r=!0,",
            "Rl=(e,n=!0)=>",
        ):
            self.assertIn(marker, self.html)
        sf = extract(
            self.html,
            "function Sf(",
            'p("canvas",{ref:l,style:{width:"100%",height:180,display:"block",maxWidth:"100%"}})\n  ]});\n}',
        )
        script = CANVAS_STUBS + "const Rr=()=>{};\n" + sf + """
Sf({day:100,night:110,foreignNight:10});
let tag=__texts.find(t=>t[0]==="目前分類");
if(!tag||tag[1]!=="#ff6b6b") throw Error("夜漲＋外資多 must be red by default: "+JSON.stringify(tag));
__texts.length=0;
Sf({day:110,night:100,foreignNight:-10});
tag=__texts.find(t=>t[0]==="目前分類");
if(!tag||tag[1]!=="#3dd68c") throw Error("夜跌＋外資空 must be green by default: "+JSON.stringify(tag));
"""
        self._run(script)

    def test_borrow_chart_uses_single_unit_wan_zhang(self):
        # Step 3 Item C: the 借券／融券 chart mixed units — 借券餘額 and
        # 融券 in 萬張 (÷1e4) but 借券賣出 in 千張 (÷1000), so the 借券賣出
        # bar rendered ~10x too long relative to the others (19,583.59 千張
        # vs 1,958.36 萬張 for the same 19,583,588 張). All three series
        # must now be 萬張.
        frag = extract(
            self.html,
            'if(sbl!==null)borrowChartItems.push({l:"借券餘額"',
            'if(shortShares!==null)borrowChartItems.push({l:"融券",v:shortShares/1e4,extra:"萬張"});',
        )
        script = (
            "const sbl=33341177,borrowedSell=19583587.836,shortShares=224718;\n"
            "const borrowChartItems=[];\n" + frag + "\n"
            """
if(borrowChartItems.length!==3) throw Error("expected 3 borrow items: "+JSON.stringify(borrowChartItems));
const byLabel={}; for(const it of borrowChartItems) byLabel[it.l]=it;
if(Math.abs(byLabel["借券餘額"].v-3334.1177)>1e-6) throw Error("借券餘額 must be 3334.1177 萬張: "+JSON.stringify(byLabel));
if(Math.abs(byLabel["借券賣出"].v-1958.3587836)>1e-6) throw Error("借券賣出 must be 1958.3588 萬張: "+JSON.stringify(byLabel));
if(Math.abs(byLabel["融券"].v-22.4718)>1e-6) throw Error("融券 must be 22.4718 萬張: "+JSON.stringify(byLabel));
for(const it of borrowChartItems) if(it.extra!=="萬張") throw Error("all borrow items must be 萬張: "+JSON.stringify(it));
"""
        )
        self._run(script)
        self.assertNotIn("千張", self.html)
        self.assertIn("borrowedSell/1e4", self.html)

    def test_factor_bar_label_column_fits_longest_name(self):
        # Step 3 Item E: the factor-bar name column was 80px, but the
        # longest factor name 美債10Y殖利率變化 needs ~98px at 10px font
        # (8 CJK chars ~10px each + "10Y" ~18px), so it rendered clipped
        # with an ellipsis. 110px fits it with headroom.
        self.assertIn("w-[110px] text-[10px] text-right mono shrink-0 truncate", self.html)
        self.assertNotIn("w-[80px]", self.html)


    def test_walls_table_missing_flip_renders_que_zhi_not_dash_dian(self):
        # Cosmetic fix after step 4: the walls table rendered a missing
        # extended Flip as "-點" — g(null) is "-" (the global formatter)
        # plus the "點" unit. The reference-Flip row already guarded its
        # null with "缺值"; the formal Flip row had the same hole (a stale
        # Flip day sets flip to null in the builder), so both flip rows
        # now guard null the same way. Data stays null by design.
        frag = extract(
            self.html,
            '[["現價",`${g(r.close)}點`]',
            '["Max Pain",`${g(n.maxPain)}點`]]',
        )
        script = (
            CANVAS_STUBS
            + "const buildRows=(n,r)=>{return "
            + frag
            + ";};\n"
            + """
const base={callWall:42000,putWall:37000,gammaWall:38100,flip:37559.28,extendedFlip:null,referenceFlip:null,referenceFlipDate:null,maxPain:38150};
const r={close:38880.12};
const val=(rows,label)=>{const row=rows.find(x=>x[0]===label); if(!row) throw Error("row missing: "+label); return row[1];};
const noDashDian=rows=>{for(const row of rows) if(String(row[1]).includes("-點")) throw Error("'-點' placeholder remains: "+JSON.stringify(row));};
// 20261210: formal Flip present, extended + reference Flip missing by design.
let rows=buildRows(base,r);
if(val(rows,"當日正式 GEX 延伸 Flip（±15%）")!=="缺值") throw Error("missing extended Flip must render 缺值: "+JSON.stringify(rows));
if(val(rows,"前日 Proxy Flip（僅歷史參考）")!=="缺值") throw Error("missing reference Flip must render 缺值: "+JSON.stringify(rows));
if(val(rows,"當日正式 Gamma Flip（±10%）")!=="37,559點") throw Error("present formal Flip must keep its unit: "+JSON.stringify(rows));
noDashDian(rows);
// Present extended Flip still renders with its unit.
rows=buildRows({...base,extendedFlip:37559.28},r);
if(val(rows,"當日正式 GEX 延伸 Flip（±15%）")!=="37,559點") throw Error("present extended Flip must render 37,559點: "+JSON.stringify(rows));
noDashDian(rows);
// Stale-Flip day: formal Flip null too — same guard, no "-點".
rows=buildRows({...base,flip:null},r);
if(val(rows,"當日正式 Gamma Flip（±10%）")!=="缺值") throw Error("missing formal Flip must render 缺值: "+JSON.stringify(rows));
noDashDian(rows);
"""
        )
        self._run(script)
        self.assertIn('n.extendedFlip==null?"缺值"', self.html)
        self.assertIn('n.flip==null?"缺值"', self.html)


if __name__ == "__main__":
    unittest.main()
