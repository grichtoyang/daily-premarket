from pathlib import Path
import re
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


class ReactTemplateStaticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = TEMPLATE.read_text(encoding="utf-8")

    def test_template_uses_injected_dashboard_data_without_demo_fallback(self):
        self.assertIn("var vf=window.DASHBOARD_DATA;", self.html)
        self.assertNotIn("window.DASHBOARD_DATA||df", self.html)
        self.assertNotIn("var vf=df", self.html)
        for binding in ("l.factor_details", "l.instOptForce", "n.top10Call", "n.top10Put"):
            self.assertIn(binding, self.html)

    def test_borrowed_securities_fields_and_scope_are_rendered(self):
        for field in ("borrowedSell", "borrowedSellDiff", "borrowedSellDiffScope"):
            self.assertIn(field, self.html)
        self.assertIn('"借券賣出增減"', self.html)
        self.assertIn('"借券賣出增減範圍"', self.html)
        self.assertIn("借券賣出增減範圍", self.html)
        self.assertIn('["借券賣出增減範圍",l.borrowedSellDiffScope||"範圍未註明"]', self.html)
        self.assertIn('function qn(e,n){kr(e,n),kr(e+"Capture",n)}', self.html)

    def test_borrowed_securities_table_stacks_on_mobile_without_wrapping_values(self):
        self.assertIn('className:"borrowed-sbl-table"', self.html)
        self.assertIn(".borrowed-sbl-table { grid-template-columns: minmax(0, 1fr); }", self.html)
        self.assertIn(".borrowed-sbl-table > div > span:last-child { flex-shrink: 0; white-space: nowrap; }", self.html)

    def test_option_institutional_chart_parses_signed_thousands(self):
        # The chart must render both session fields, not just the daytime field.
        self.assertIn('(l.instOptForce||[]).filter((row)=>row[0]!=="三大法人合計").flatMap', self.html)
        self.assertIn('Number(String(row[3]).replace(/,/g,""))', self.html)
        self.assertIn('Number(String(row[6]).replace(/,/g,""))', self.html)
        self.assertIn('height:240,decimals:2', self.html)
        self.assertIn('淨額＝多方契約金額－空方契約金額', self.html)
        self.assertIn(".filter((item)=>Number.isFinite(item.v))", self.html)
        match = re.search(r"function v9ProOptionNetNumber\(e\)\{[^}]+\}", self.html)
        self.assertIsNotNone(match, "Chart number normalizer v9ProOptionNetNumber must exist")
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for chart number parsing tests")
        script = (
            match.group(0)
            + ';const actual=[v9ProOptionNetNumber("+6,624"),v9ProOptionNetNumber("-4,937"),v9ProOptionNetNumber("0"),v9ProOptionNetNumber(null),v9ProOptionNetNumber(""),v9ProOptionNetNumber("not-a-number")];'
            + 'const expected=[6624,-4937,0,null,null,null];'
            + 'if(JSON.stringify(actual)!==JSON.stringify(expected)){console.error(actual);process.exit(1)}'
        )
        result = run_node_script(node, script)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_candlestick_volume_unit_is_not_shadowed_by_canvas_coordinate(self):
        # The candle x-coordinate must not overwrite the unit label passed by the chart caller.
        self.assertRegex(self.html, r'function Pt\(\{[^}]*volUnit:unitLabel="口"')
        self.assertIn('volScaleMax:volScaleMax=200000', self.html)
        self.assertIn('Math.min(1,o/Math.max(volScaleMax,o))*20', self.html)
        self.assertIn('`${volumeLabel} ${g(o)} ${unitLabel}`', self.html)
        self.assertNotIn('volUnit:a="口"', self.html)

    def test_all_three_ranked_charts_expand_without_container_clipping(self):
        # Hn is shared by the futures day/night institutional chart, options top-10 chart,
        # and per-strike GEX chart. Its canvas must grow to fit every rendered row.
        self.assertIn("height:Math.max(n,e.length*46+48)", self.html)
        self.assertIn('style:{width:"100%",height:Math.max(n,e.length*46+48),display:"block",maxWidth:"100%"}', self.html)
        self.assertIn("function OiCompareChart(", self.html)
        self.assertIn('title:"主要 OI 集中"', self.html)
        self.assertIn("callData:n.callOiDist.slice(0,4)", self.html)
        self.assertIn("putData:n.putOiDist.slice(0,4)", self.html)
        self.assertIn(
            'chartNote:"圖顯示 Call／Put 各前四大 OI 集中履約價（與下方標籤相同）；'
            '虛線為 Put Wall／現價／Call Wall；距現價逾 25% 的遠履約價畫在圖緣並標示，'
            '不壓縮橫軸。履約價：點；OI：口。"',
            self.html,
        )

    def test_bias_card_renders_live_gex_status_and_value(self):
        self.assertIn('gexReady=l.gexStatus==="available"&&Number.isFinite(gexValue)', self.html)
        self.assertIn('gexLabel=gexReady?', self.html)
        self.assertIn('toFixed(2)', self.html)
        self.assertIn("gexValue/1e8", self.html)
        self.assertIn("億 NT$", self.html)
        self.assertIn('{label:gexLabel,color:gexColor', self.html)
        self.assertIn('gexLabel," · MaxPain "', self.html)
        self.assertNotIn('label:"GEX unavailable"', self.html)
        self.assertNotIn('" · GEX unavailable · MaxPain "', self.html)

    def test_option_pcr_card_shows_call_put_volume_structure(self):
        self.assertIn('function yf({callVol:e,putVol:n,height:l=200})', self.html)
        self.assertIn('title:"PCR／成交量結構"', self.html)
        self.assertIn('chart:p(yf,{callVol:n.callVol,putVol:n.putVol,height:220})', self.html)
        self.assertIn('Call／Put 成交量占比（合計 100%）', self.html)
        self.assertIn('Put 成交量', self.html)
        self.assertIn('成交量只呈現 Call／Put 相對結構，不直接代表多空方向', self.html)
        self.assertIn('Call OI', self.html)
        self.assertIn('Put OI', self.html)
        self.assertIn('PCR 是 Put／Call 比值；成交量反映當日交易活躍度，OI 反映未平倉部位', self.html)
        self.assertIn('analysis:optionsNarrative.pcr', self.html)
        self.assertIn('OI PCR 低於 1，Put OI 少於 Call OI', self.html)
        self.assertNotIn('title:"Call/Put Vol OI PCR"', self.html)
        self.assertNotIn('label:`上市 ${g(e)}億', self.html)
        self.assertNotIn('label:`上櫃 ${g(n)}億', self.html)

    def test_known_hardcoded_market_samples_are_absent(self):
        forbidden = (
            "-86043", "85052", "48600", "1972口", "48500", "53500", "47000",
            "-1742", "-1854", "-3596", "13.85", "13.88", "5.41", "5.28",
            "-0.03", "+0.12", "+1451", "-1794", "+296", "+1470", "-4736",
            "+976", "開高續漲 70%", "悲觀30%", "中性40%", "樂觀30%",
            "SOX+3.6%", "ADR+1.4%", "Bias44分", "10Y近5%", "VIX -4.73%",
            "WTI-1.34%", "BTC+0.77%", "新聞10則", "重大新聞 8則",
            "90天飆498%", "509億", "破46K",
        )
        present = [value for value in forbidden if value in self.html]
        self.assertEqual(present, [], f"Hardcoded sample data remains: {present}")

    def test_factor_and_chart_values_are_not_hardcoded(self):
        scripts = "\n".join(
            source for attrs, source in re.findall(
                r"<script\b([^>]*)>([\s\S]*?)</script\s*>", self.html, re.IGNORECASE
            )
            if "application/json" not in attrs.lower()
        )
        data_fields = (
            "v", "value", "score", "bias", "price", "close", "open", "high", "low",
            "change", "pct", "percent", "ratio", "volume", "oi", "pcr", "rsi", "macd",
            "strike", "wall", "flip", "maxPain", "callWall", "putWall", "gammaWall",
            "count", "weight", "amount", "total", "net", "up", "down", "flat",
            "timestamp", "year", "month", "day", "x", "y",
        )
        fields = "|".join(re.escape(field) for field in data_fields)
        object_literals = re.findall(
            rf"\b(?:{fields})\s*:\s*[+-]?\d+(?:\.\d+)?\b",
            scripts,
            re.IGNORECASE,
        )
        self.assertEqual(
            object_literals,
            [],
            "Numeric market-data properties must come from DATA_REPORT/Builder JSON",
        )
        literal_arrays = re.findall(
            r"\b(?:data|series|values|points)\s*:\s*\[\s*[+-]?\d+(?:\.\d+)?",
            scripts,
            re.IGNORECASE,
        )
        self.assertEqual(
            literal_arrays,
            [],
            "Chart data arrays must be derived from injected dashboard data",
        )
        declared_numeric_arrays = re.findall(
            r"\b(?:const|let|var)\s+[A-Za-z_$][\w$]*\s*=\s*\[\s*[+-]?\d+(?:\.\d+)?",
            scripts,
        )
        self.assertEqual(
            declared_numeric_arrays,
            [],
            "Standalone numeric sample arrays are not allowed in the React template",
        )

    def test_three_scenario_paths_render_conditionally_without_probability_or_maxpain_target(self):
        # Phase 2 + user correction: 夜盤劇本 stays a prominent analysis
        # module; paths follow the single level_ladder sequentially (no
        # skipping to far walls) and reconcile with the plan direction.
        self.assertIn('function Pth({plan,ladder,night,foreignNight})', self.html)
        self.assertIn('chart:p(Pth,{plan:u.trade_plan,ladder:u.level_ladder,night:o.night,foreignNight:r.foreign_night})', self.html)
        self.assertIn('夜盤劇本（重要分析證據）', self.html)
        self.assertIn('情境一｜偏多延續', self.html)
        self.assertIn('情境三｜偏空延續', self.html)
        self.assertIn('背離提示：夜盤劇本證據指向', self.html)
        self.assertIn('路徑只走階梯順序壓力，不跳至遠端牆位', self.html)
        self.assertIn('MaxPain 僅作磁吸參考，不當作下跌目標', self.html)

    def test_kpi_sparklines_do_not_fabricate_history(self):
        self.assertIn("function e2(e,n=10,r=0.02,l=0){return[]}", self.html)

    def test_market_index_renderer_exists_without_fabricated_sparkline(self):
        self.assertIn('function gf({data:e,height:n=220,changeUnit:unit="%",tw:tw=true})', self.html)
        self.assertIn('rows=(e||[]).slice(0,7)', self.html)
        self.assertIn('S.v!=null&&S.v!==""&&Number.isFinite(v)', self.html)
        self.assertIn('l.fillText("缺值",x+w/2,k+rowH/2+1)', self.html)
        self.assertNotIn("(Math.random()-0.5)*0.6", self.html)

    def test_financing_gauge_uses_dynamic_range(self):
        self.assertIn("validFinance=e!=null&&Number.isFinite(Number(e))", self.html)
        self.assertIn("validRatio=l!=null&&Number.isFinite(Number(l))", self.html)
        self.assertIn("if(validFinance){let F=Math.max(0,Math.floor((Number(e)-1000)/1000)*1000)", self.html)
        self.assertNotIn("F=7000,a=9000", self.html)

    def test_futures_volume_bar_is_capped_to_available_height(self):
        self.assertIn("volScaleMax:volScaleMax=200000", self.html)
        self.assertIn("Math.min(1,o/Math.max(volScaleMax,o))*20", self.html)
        self.assertNotIn("o/200000*22", self.html)

    def test_stale_proxy_gamma_flip_is_reference_only_and_formal_extended_flip_is_separate(self):
        builder = (ROOT / "scripts" / "v9_pro_builder.py").read_text(encoding="utf-8")
        self.assertIn("gamma_flip_is_stale=bool(gamma_flip is not None and gamma_flip_date and gamma_flip_date != t0_date)", builder)
        self.assertIn("'referenceFlip': gamma_flip_reference", builder)
        self.assertIn("'flipStatus': 'stale_proxy' if gamma_flip_is_stale", builder)
        self.assertIn("formal_wide_flip=gex_payload.get('formal_wide_range_flip') or {}", builder)
        self.assertIn("formal_wide_diag.get('found') is True else None", builder)
        self.assertIn("if gamma_flip is None and gex_status=='available'", builder)
        self.assertIn('options?.referenceFlipDate', self.html)
        self.assertIn('前一交易日 Proxy Flip', self.html)
        self.assertIn('前日 Proxy Flip', self.html)
        self.assertIn('當日正式 GEX 延伸 Flip（±15%）', self.html)
        self.assertIn('v:n.referenceFlip,label:"前日 Proxy Flip"', self.html)
        function_start = self.html.index("function v9ProEffectiveGammaFlip(")
        function_end = self.html.index("function ", function_start + 1)
        function_source = self.html[function_start:function_end]
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for Gamma Flip freshness tests")
        script = function_source + """
const staleProxy={flip:null,referenceFlip:37182.94,referenceFlipDate:"2026-11-26",extendedFlip:34633.93,gexStatus:"available",gexDate:"2026-11-27"};
const current=v9ProEffectiveGammaFlip(staleProxy,{close:39308.08});
if(current.value!==34633.93||current.estimated!==true){console.error(current);process.exit(1)}
const currentDay={flip:37200,flipDate:"2026-11-27",extendedFlip:34633.93,gexStatus:"available",gexDate:"2026-11-27"};
const formal=v9ProEffectiveGammaFlip(currentDay,{close:39308.08});
if(formal.value!==37200||formal.estimated!==false){console.error(formal);process.exit(1)}
"""
        result = run_node_script(node, script)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_inline_javascript_syntax(self):
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for React template syntax validation")
        scripts = re.findall(r"<script\b([^>]*)>([\s\S]*?)</script\s*>", self.html, re.IGNORECASE)
        checked = 0
        with tempfile.TemporaryDirectory() as tmp:
            for index, (attrs, source) in enumerate(scripts):
                if "application/json" in attrs.lower() or not source.strip():
                    continue
                suffix = ".mjs" if 'type="module"' in attrs.lower() else ".js"
                path = Path(tmp) / f"inline_{index}{suffix}"
                path.write_text(source, encoding="utf-8")
                # Node's built-in parser is sufficient here; do not depend on undeclared acorn.
                result = subprocess.run(
                    [node, "--check", str(path)],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                diagnostic = result.stderr.strip()
                self.assertEqual(
                    result.returncode,
                    0,
                    f"JavaScript syntax error in inline script {index}:\n{diagnostic}",
                )
                checked += 1
        self.assertGreater(checked, 0, "No inline JavaScript was checked")

    def test_bias_chart_uses_signed_factor_contributions_and_chinese_names(self):
        self.assertIn('title:"多空因子方向貢獻"', self.html)
        self.assertIn("Bias ${u.bias}分｜${u.regime}", self.html)
        self.assertIn('(u.factor_details||[]).filter(x=>x.status==="active"&&Number.isFinite(Number(x.contribution)))', self.html)
        self.assertIn('map(x=>({l:x.name,v:Number(x.contribution)}))', self.html)
        self.assertIn("方向貢獻分數（非權重）", self.html)
        self.assertIn('height:260,tw:true}),chartNote:"方向貢獻分數', self.html)
        self.assertIn("正值推升 Bias、偏多；負值壓低 Bias、偏空", self.html)
        self.assertNotIn('Object.entries(u.weights).slice(0,8)', self.html)

    def test_option_force_table_normalizes_amounts_and_signed_net_values(self):
        self.assertIn('cellIndex===3||cellIndex===6', self.html)
        self.assertIn('numeric.toFixed(2)', self.html)
        self.assertIn('numeric>0?"+":""', self.html)
        self.assertIn('Number(String(cell).replace(/,/g,""))', self.html)
        self.assertIn("各欄由原始千元金額獨立換算並四捨五入至小數二位", self.html)
        self.assertIn("淨額以未四捨五入原始值計算", self.html)

    def test_three_scenario_runtime_paths_require_trigger_and_target_levels(self):
        start = self.html.index("function Pth(")
        end = self.html.index("function ", start + 1)
        function_source = self.html[start:end]
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for scenario path tests")
        script = """
const O=(type,props)=>({type,props});
const p=(type,props)=>({type,props});
const g=(value)=>String(value);
""" + function_source + """
function textOf(value){
  if(value==null) return "";
  if(typeof value==="string"||typeof value==="number") return String(value);
  if(Array.isArray(value)) return value.map(textOf).join(" ");
  return textOf(value.props?.children);
}
const ladder={anchor:37301,anchor_label:"夜盤收",levels:[
  {label:"前日高",price:37759},{label:"夜盤高",price:37499},
  {label:"Put Wall",price:36900},{label:"Gamma Wall",price:36600}]};
const plan={direction_label:"弱空",anchor:37301,anchor_label:"夜盤收",levels:ladder.levels};
// Night up + foreign long vs weak-short plan => divergence surfaced,
// bull path walks ladder resistance sequentially, never to a far wall.
const div=textOf(Pth({plan,ladder,night:{o:36659,c:37301},foreignNight:2024})).replace(/\s+/g," ");
if(!div.includes("背離提示")||!div.includes("情境一偏多延續")||!div.includes("弱空")) throw Error("divergence not surfaced: "+div);
if(!div.includes("夜盤高 37499")||!div.includes("前日高 37759")) throw Error("ladder-sequential bull path missing: "+div);
if(div.includes("42000")) throw Error("path skipped to far wall: "+div);
if(!div.includes("情境三｜偏空延續")||!div.includes("Put Wall 36900")) throw Error("bear scenario missing: "+div);
// Aligned: night down + foreign short vs weak-short plan => no divergence.
const aligned=textOf(Pth({plan,ladder,night:{o:37499,c:36800},foreignNight:-1500})).replace(/\s+/g," ");
if(aligned.includes("背離提示")||!aligned.includes("情境三偏空延續")) throw Error("aligned case wrong: "+aligned);
// Old JSON without ladder/plan => honest fallback, no fabricated path.
const old=textOf(Pth({plan:null,ladder:null,night:{},foreignNight:null}));
if(!old.includes("舊版 data JSON")) throw Error("old JSON fallback missing: "+old);
console.log("night scenario ladder paths PASS");
"""
        result = run_node_script(node, script)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("night scenario ladder paths PASS", result.stdout)

    def test_synthesis_narratives_are_derived_from_live_data(self):
        self.assertIn("function v9ProSynthesisAnalysis({day,night,futures,institutional,spot,options,analysis})", self.html)
        self.assertIn('function v2({data:e})', self.html)
        self.assertIn('v9ProSynthesisAnalysis({day:o.day,night:o.night,futures:r,institutional:n,spot:i,options:l,analysis:u})', self.html)
        night_block_start = self.html.index('title:"區塊C 日夜盤劇本"')
        night_block_end = self.html.index('title:"三劇本路徑"', night_block_start)
        night_block = self.html[night_block_start:night_block_end]
        self.assertIn("analysis:narrative.night", night_block)
        self.assertNotIn("收盤價 日${g(o.day.c)}夜", night_block)
        for binding in (
            "analysis:narrative.night", "analysis:narrative.scenarios",
            "analysis:narrative.factors", "analysis:narrative.correlation",
            "analysis:narrative.trade",
        ):
            self.assertIn(binding, self.html)
        self.assertNotIn("站上${g(l.gammaWall)}偏多，跌破${g(l.putWall)}追空", self.html)
        helper_start = self.html.index("function v9ProCorrelationMatrixReady(")
        start = self.html.index("function v9ProSynthesisAnalysis(", helper_start)
        end = self.html.index("function y2(", start)
        function_source = self.html[helper_start:end]
        self.assertIn("v9ProCorrelationMatrixReady(e.analysis.correlation?.labels,e.analysis.correlation?.matrix)", self.html)
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for synthesis narrative runtime tests")
        fixture = {
            "day": {"c": 45301, "vol": 73987},
            "night": {"c": 44433, "vol": 44305, "l": 44200},
            "futures": {"foreign_night": 1365, "foreign_oi": 0},
            "spot": {"close": 44920},
            "options": {"putWall": 44000, "callWall": 48000, "gammaWall": None, "flip": None},
            "analysis": {
                "bias": 24, "regime": "偏空",
                "factor_quality": {"active_count": 14, "confidence": "high", "missing_factors": ["gex", "yield"]},
                "factor_details": [
                    {"key":"spot_trend","name":"現貨趨勢","status":"active","contribution":-1.9},
                    {"key":"foreign_spot","name":"外資現貨","status":"active","contribution":-7.1},
                    {"key":"trust","name":"投信","status":"active","contribution":1.8},
                    {"key":"gex","name":"GEX","status":"disabled","contribution":0},
                    {"key":"yield","name":"殖利率","status":"disabled","contribution":0},
                ],
                "correlation": {
                    "labels": ["現貨","外資現貨","費半"],
                    "matrix": [[1,0.85,-0.64],[0.85,1,-0.46],[-0.64,-0.46,1]],
                    "desc": "日期對齊樣本矩陣"
                }
            }
        }
        script = "const fixture=" + __import__("json").dumps(fixture, ensure_ascii=False) + ";\n" + function_source + """
const out=v9ProSynthesisAnalysis(fixture);
if(!out.night.compass.includes("背離")) throw Error("night flow/price divergence not identified");
if(!out.scenarios.compass.includes("夜盤劇本為重要分析證據")||!out.scenarios.look.includes("夜盤劇本證據指向")) throw Error("night scenario analysis missing: "+out.scenarios.compass);
if(!out.factors.look.includes("正向貢獻合計 +1.8 分")||!out.factors.look.includes("負向貢獻合計 -9.0 分")||!out.factors.look.includes("可見子集合淨貢獻 -7.2 分")||!out.factors.look.includes("外資現貨 -7.1")) throw Error("visible factor contribution summary does not match chart values");
if(!out.factors.compass.includes("不可將可見子集合計當成全部因子的總貢獻")) throw Error("visible factor subset limitation missing: "+out.factors.compass);
if(!out.correlation.look.includes("現貨／外資現貨 +0.85")||!out.correlation.look.includes("現貨／費半 -0.64")) throw Error("strongest correlation pairs not identified");
if(!out.scenarios.look.includes("Put Wall 44,000")||!out.scenarios.look.includes("Call Wall 48,000")||!out.scenarios.target.includes("劇本不另設操作指令")||!out.trade.target.includes("操作計畫未提供")) throw Error("plan alignment missing: "+out.scenarios.look+" | "+out.scenarios.target+" | "+out.trade.target);

// Missing night price inputs must not produce actionable text containing fake zero/missing levels.
const missing=v9ProSynthesisAnalysis({day:{},night:{},futures:{},spot:{},options:{},analysis:{}});
if(!missing.night.target.includes("夜盤劇本觀察條件待資料完整")) throw Error("missing day/night closes still produce a trigger: "+missing.night.target);
if(!missing.scenarios.look.includes("未提供")||!missing.trade.target.includes("操作計畫未提供")||missing.trade.target.includes("偏多候選")||missing.trade.target.includes("偏空候選")) throw Error("missing key levels produce a directional trade plan: "+missing.scenarios.look+" | "+missing.trade.target);

// The price-action target must reverse with night-session direction, not remain bearish.
const upNight=JSON.parse(JSON.stringify(fixture));
upNight.night.c=45500; upNight.night.l=45000; upNight.futures.foreign_night=-1200;
const upNightOut=v9ProSynthesisAnalysis(upNight);
if(!upNightOut.night.target.includes("守住日盤收盤 45,301")||!(upNightOut.night.target.includes("操作計畫卡為準")||upNightOut.night.target.includes("操作計畫未提供"))) throw Error("night scenario observation/alignment missing: "+upNightOut.night.target);
const downNight=JSON.parse(JSON.stringify(fixture));
downNight.night.c=43000; downNight.night.l=42000; downNight.futures.foreign_night=-1200;
const downNightOut=v9ProSynthesisAnalysis(downNight);
if(!downNightOut.night.target.includes("收復日盤收盤 45,301")||!(downNightOut.night.target.includes("操作計畫卡為準")||downNightOut.night.target.includes("操作計畫未提供"))) throw Error("night scenario observation/alignment missing: "+downNightOut.night.target);

// Zero is a valid numeric flow/OI value, but not a valid Taiwan index price or option wall.
const zero=JSON.parse(JSON.stringify(fixture));
zero.day.c=0; zero.night.c=0; zero.night.l=0; zero.futures.foreign_night=0; zero.futures.foreign_oi=0;
zero.spot.close=44920; zero.options.putWall=0; zero.options.callWall=48000;
const zeroOut=v9ProSynthesisAnalysis(zero);
if(!zeroOut.night.look.includes("日盤收 缺值")||!zeroOut.night.look.includes("外資夜盤淨交易 0 口")||!zeroOut.night.look.includes("外資期貨 OI 0 口")) throw Error("zero price/flow/OI semantics are inconsistent");
if(!zeroOut.night.target.includes("夜盤劇本觀察條件待資料完整")) throw Error("zero close treated as a valid price level");
if(!zeroOut.scenarios.look.includes("Put Wall 缺值")) throw Error("zero Put Wall incorrectly treated as valid in narrative");
if(zeroOut.trade.target.includes("區間")) throw Error("zero Put Wall incorrectly triggers range trade plan");

// A malformed/non-square correlation matrix must not be described or drawn as a valid NxN heatmap.
const malformed=JSON.parse(JSON.stringify(fixture));
malformed.analysis.correlation={labels:["A","B","C"],matrix:[[1,0],[0,1]],desc:"invalid dimensions"};
const malformedOut=v9ProSynthesisAnalysis(malformed);
if(!malformedOut.correlation.look.includes("缺值或維度不一致")||malformedOut.correlation.look.includes("矩陣 3×3")) throw Error("malformed correlation matrix reported as valid");
if(v9ProCorrelationMatrixReady(["A","B"],[[1,1.2],[1,1]])) throw Error("out-of-range upper correlation coefficient accepted");
if(v9ProCorrelationMatrixReady(["A","B"],[[1,0.4],[1.01,1]])) throw Error("out-of-range lower-row correlation coefficient accepted");
if(v9ProCorrelationMatrixReady(["A","B"],[[1,-1.01],[-1.01,1]])) throw Error("out-of-range negative correlation coefficient accepted");
if(v9ProCorrelationMatrixReady(["A","B"],[[1,null],[null,1]])) throw Error("matrix without computable pairs accepted");
if(!v9ProCorrelationMatrixReady(["A","B"],[[1,0.4],[null,1]])) throw Error("valid partial correlation matrix rejected");
const reverse=JSON.parse(JSON.stringify(fixture));
reverse.spot.close=43000; reverse.options.putWall=44000; reverse.options.flip=42000; reverse.options.gammaWall=43500;
const reverseOut=v9ProSynthesisAnalysis(reverse);
if(!reverseOut.scenarios.look.includes("夜盤劇本證據指向")) throw Error("reverse price state lost night scenario classification");
if(!reverseOut.scenarios.target.includes("劇本不另設操作指令")) throw Error("reverse price state narrative must stay plan-aligned");
console.log("synthesis narrative actual + missing + zero + malformed + reverse fixtures PASS");
"""
        result = run_node_script(node, script)
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout or f"Node exited with code {result.returncode} and no output")
        self.assertIn("synthesis narrative actual + missing + zero + malformed + reverse fixtures PASS", result.stdout)

    def test_futures_analysis_narratives_are_derived_from_live_data(self):
        helper_start = self.html.index("function v9ProFuturesAnalysis(")
        helper_end = self.html.index("function v2(", helper_start)
        helper_source = self.html[helper_start:helper_end]
        for card in ("day", "night", "basis", "oi", "flow"):
            self.assertIn(f"analysis:futuresNarrative.{card}", self.html)

        fixture = {
            "day": {"o": 45000, "h": 45332, "l": 44700, "c": 45256, "diff": -44, "pct": -0.10, "vol": 52221, "basis": 335.86, "prem": 0.75},
            "night": {"o": 45227, "h": 45487, "l": 44271, "c": 44310, "diff": -917, "pct": -2.03, "vol": 38487, "change": -946},
            "futures": {"foreign_oi": -89379, "trust_oi": 89139, "dealer_oi": 1307, "top10": 14239, "foreign_day": 2801, "foreign_night": -1349}
        }
        script = "const fixture=" + __import__("json").dumps(fixture, ensure_ascii=False) + ";" + chr(10) + helper_source + """
const out=v9ProFuturesAnalysis(fixture);
if(!out.day.compass.includes("日內收高於開盤")||!out.day.compass.includes("相對前結算仍下跌 -44 點")) throw Error("day session failed to distinguish open-close from previous settlement");
if(!out.night.compass.includes("夜盤收盤另低於日盤收盤")||!out.night.compass.includes("收盤靠近夜盤區間下緣")) throw Error("night session structure not identified: "+out.night.compass);
if(!out.basis.compass.includes("正價差")||!out.basis.compass.includes("不能抵銷夜盤跌勢")) throw Error("positive basis incorrectly overrides night decline");
if(!out.oi.look.includes("三大法人合計 +1,067 口")||!out.oi.compass.includes("法人持倉分歧")) throw Error("institutional OI split/total not explained: "+out.oi.look+" | "+out.oi.compass);
if(!out.flow.compass.includes("日夜流量方向反轉")||!out.flow.compass.includes("外資淨 OI 存量偏空")) throw Error("day/night flow divergence not explained separately from OI");

// Missing values must stay unavailable and never be converted to zero.
const missing=v9ProFuturesAnalysis({day:{},night:{},futures:{}});
if(!missing.day.compass.includes("資料不足")||!missing.oi.compass.includes("資料不足")||!missing.flow.compass.includes("資料不足")) throw Error("missing futures fields produce directional claims");
if(missing.oi.look.includes("0 口")||missing.flow.look.includes("0 口")) throw Error("missing futures fields were coerced to zero");
// Plain-language OI explanations must survive missing OI (2026-12-24: holiday-eve
// report had no institutional OI, audit blocked publish on absent explanations).
for(const phrase of ["往正方向移動","往負方向移動","目前 Dashboard 只有當期 OI 存量","不能以缺值補零"])
  if(!missing.oi.target.includes(phrase)) throw Error("missing-OI target lost plain explanation: "+phrase+" | "+missing.oi.target);
const partial=v9ProFuturesAnalysis({day:fixture.day,night:fixture.night,futures:{foreign_oi:-89379,top10:14239,foreign_day:2801}});
if(!partial.oi.target.includes("往正方向移動")||!partial.oi.target.includes("往負方向移動")) throw Error("partial-OI target lost plain explanation: "+partial.oi.target);

// Zero is a valid OI/flow value, distinct from missing data.
const zero=v9ProFuturesAnalysis({day:fixture.day,night:fixture.night,futures:{foreign_oi:0,trust_oi:0,dealer_oi:0,top10:0,foreign_day:0,foreign_night:0}});
if(!zero.oi.look.includes("外資淨未平倉部位（淨 OI）0 口")||!zero.flow.compass.includes("均為零")) throw Error("zero OI/flow was treated as missing: "+zero.oi.look+" | "+zero.flow.compass);
console.log("futures narratives actual + missing + zero fixtures PASS");
"""
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for futures narrative runtime tests")
        result = run_node_script(node, script)
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout or f"Node exited with code {result.returncode} and no output")
        self.assertIn("futures narratives actual + missing + zero fixtures PASS", result.stdout)

    def test_options_analysis_narratives_are_derived_from_visible_data(self):
        helper_start = self.html.index("function v9ProOptionsAnalysis(")
        helper_end = self.html.index("function m2(", helper_start)
        helper_source = self.html[helper_start:helper_end]
        for card in ("pcr", "concentration", "callOi", "putOi", "walls", "institution", "top10", "gex"):
            self.assertIn(f"analysis:optionsNarrative.{card}", self.html)

        fixture = {
            "spot": {"close": 44920.14},
            "options": {
                "callVol": 140350, "putVol": 135722, "callOi": 61578, "putOi": 34887, "pcr": 0.57,
                "callWall": 48000, "putWall": 44000, "gammaWall": 46000, "flip": 44256.47, "maxPain": 44400,
                "callOiDist": [["C1","48,000","4,503","7.31%","TAIFEX Proxy"],["C2","49,400","4,384","7.12%","TAIFEX Proxy"],["C3","44,500","2,534","4.12%","TAIFEX Proxy"]],
                "putOiDist": [["P1","44,000","2,661","7.63%","TAIFEX Proxy"],["P2","43,000","2,543","7.29%","TAIFEX Proxy"],["P3","41,400","1,756","5.03%","TAIFEX Proxy"]],
                "instOpt": [["外資","91,251","91,418","-167","52,192","52,770","-578","+411"],["投信","0","6,362","-6,362","0","0","+0","-6,362"],["自營商","79,677","72,278","+7,399","24,642","28,286","-3,644","+11,043"],["三大法人合計","170,928","170,058","+870","76,834","81,056","-4,222","+5,092"]],
                "top10Call": [["買權多方 OI","10,357"],["買權空方 OI","13,230"],["買權多空淨 OI","-2,873"],["買權多空淨 OI 變化","-1,741"]],
                "top10Put": [["賣權多方 OI","8,297"],["賣權空方 OI","10,337"],["賣權多空淨 OI","-2,040"],["賣權多空淨 OI 變化","+12"]],
                "netGex1pct": 3510697647.65, "grossGex1pct": 16362020678.96, "gexDate": "2026-11-02", "gexStatus": "available",
                "gexLevels": [{"strike":46000,"net_gex_1pct":458793202},{"strike":44500,"net_gex_1pct":453493668.97},{"strike":44000,"net_gex_1pct":-271383834.60}]
            }
        }
        script = "const fixture=" + __import__("json").dumps(fixture, ensure_ascii=False) + ";" + chr(10) + helper_source + """
const out=v9ProOptionsAnalysis(fixture);
if(!out.pcr.look.includes("占比 50.8%")||!out.pcr.look.includes("占比 49.2%")||!out.pcr.compass.includes("OI PCR 低於 1")) throw Error("PCR/volume dimensions not separated");
if(!out.concentration.look.includes("48,000 點 4,503 口")||!out.concentration.look.includes("44,000 點 2,661 口")) throw Error("main OI concentration not explained");
if(!out.callOi.look.includes("49,400 點 4,384 口")||!out.callOi.compass.includes("高於現價")) throw Error("Call OI top strikes not aligned with spot");
if(!out.putOi.look.includes("44,000 點 2,661 口")||!out.putOi.compass.includes("低於現價")) throw Error("Put OI top strikes not aligned with spot");
if(!out.walls.compass.includes("Max Pain ")||!out.walls.compass.includes("不是支撐、壓力或價格目標")) throw Error("Max Pain incorrectly treated as support/target");
if(!out.institution.compass.includes("日夜方向反轉")||!out.institution.look.includes("日盤三大法人合計 +870 口")||!out.institution.look.includes("夜盤合計 -4,222 口")) throw Error("options institution day/night divergence missing");
if(!out.top10.look.includes("買權多空淨 OI -2,873 口")||!out.top10.look.includes("賣權多空淨 OI -2,040 口")||!out.top10.compass.includes("不是當日交易流量")) throw Error("top10 OI semantics missing");
if(!out.gex.look.includes("Net GEX +3,510,697,648 NT$")||!out.gex.look.includes("最大正曝險 46,000 點 +458,793,202 NT$")||!out.gex.look.includes("最大負曝險 44,000 點 -271,383,835 NT$")) throw Error("GEX visible bars/totals not explained");
if(!out.gex.compass.includes("不等於造市商真實持倉")) throw Error("GEX model limitation missing");

const missing=v9ProOptionsAnalysis({options:{},spot:{}});
if(!missing.pcr.compass.includes("成交量合計為零或資料不足")||!missing.institution.compass.includes("資料不足")||!missing.gex.compass.includes("資料不完整")) throw Error("missing options data produced a directional claim");
if(missing.pcr.look.includes("0 口")||missing.top10.look.includes("0 口")) throw Error("missing options values were coerced to zero");

const zero=v9ProOptionsAnalysis({options:{callVol:0,putVol:0,callOi:0,putOi:0,pcr:null,instOpt:[["外資","0","0","0","0","0","0","0"],["投信","0","0","0","0","0","0","0"],["自營商","0","0","0","0","0","0","0"],["三大法人合計","0","0","0","0","0","0","0"]]},spot:{close:44920}});
if(!zero.pcr.compass.includes("成交量合計為零")||!zero.institution.compass.includes("其中一時段為零")) throw Error("zero options values treated as missing");
console.log("options narratives actual + missing + zero fixtures PASS");
"""
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for options narrative runtime tests")
        result = run_node_script(node, script)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("options narratives actual + missing + zero fixtures PASS", result.stdout)

    def test_plan_card_ladder_shows_full_levels_with_family_tags(self):
        # 2026-12-16: user could not see technical/volume levels because the
        # plan card rendered only plan_trigger levels and buried far levels
        # in one dim run-on line, with no family headings.
        self.assertIn("function v9LevelFamilies(l){", self.html)
        for fam in ("籌碼面", "技術面", "量價", "價格結構"):
            self.assertIn(fam, self.html)
        # full main ladder, not the plan_trigger subset
        self.assertIn("e?.analysis?.level_ladder?.levels", self.html)
        self.assertIn("關鍵位階梯", self.html)
        self.assertIn("劇本位", self.html)
        # far levels are an expandable readable list, not a dim run-on line
        self.assertIn('O("details"', self.html)
        self.assertIn("遠端位階（離參考價較遠，含技術面/量價遠端位）", self.html)
        self.assertNotIn("遠端結構位（離參考價較遠、今天大概用不到的價位）", self.html)
        # kind -> family mapping covers every ladder source kind family
        for kind in ("call_wall", "max_pain", "swing_low", "bollinger_lower",
                     "ma60", "fib", "gap", "round_number",
                     "volume_day_high", "vwap20", "night_low", "pivot"):
            self.assertIn(kind + ":", self.html)

    def test_level_family_mapping_runtime(self):
        match = re.search(
            r"function v9LevelFamilies\(l\)\{.*?\n\}\n", self.html, re.S)
        self.assertIsNotNone(match, "v9LevelFamilies not found")
        script = match.group(0) + """
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const merged={sources:[{kind:"call_wall"},{kind:"gap"},{kind:"volume_day_low"},{kind:"night_high"}]};
if(!eq(v9LevelFamilies(merged),["籌碼面","技術面","量價","價格結構"])) throw Error("merged families wrong: "+v9LevelFamilies(merged));
const tech={sources:[{kind:"swing_low"},{kind:"bollinger_lower"},{kind:"prev_month_low"}]};
if(!eq(v9LevelFamilies(tech),["技術面"])) throw Error("tech family wrong");
const vol={sources:[{kind:"ma20"},{kind:"vwap20"}]};
if(!eq(v9LevelFamilies(vol),["技術面","量價"])) throw Error("volume family wrong");
if(!eq(v9LevelFamilies({}),[])) throw Error("missing sources must yield no tags");
if(!eq(v9LevelFamilies(null),[])) throw Error("null level must yield no tags");
console.log("level families runtime PASS");
"""
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js is required for level family runtime tests")
        result = run_node_script(node, script)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("level families runtime PASS", result.stdout)

    def test_audit_required_strings_inventory(self):
        # FULL inventory (2026-12-25, V9 #881/#882): every string the
        # six-tab audit requires must exist in the template (or builder
        # narrative) so no conditional branch can silently drop it.
        # Runtime-constructed phrases are allowlisted explicitly.
        audit = (ROOT / "tests" / "browser_dashboard_audit.mjs").read_text(encoding="utf-8")
        builder = (ROOT / "scripts" / "v9_pro_builder.py").read_text(encoding="utf-8")
        constructed = {"日夜盤法人合計同為淨買方", "日夜盤法人合計同為淨賣方"}
        for name in ("requiredMarketChecks", "flowDecisionStates",
                     "requiredExplanations", "requiredOptions",
                     "requiredCrossChecks", "dealerFlowOutcomes",
                     "requiredSections"):
            match = re.search(name + r"\s*=\s*\[(.*?)\];", audit, re.S)
            self.assertIsNotNone(match, name)
            for item in re.findall(r'"([^"]+)"', match.group(1)):
                if item in constructed:
                    # "日夜盤法人合計同為" + 淨買方/淨賣方 at runtime
                    self.assertIn("日夜盤法人合計同為", self.html)
                    continue
                self.assertTrue(item in self.html or item in builder,
                                f"{name}: audit requires {item!r} but neither template nor builder contains it")
        # Inline alternative groups must each be producible.
        for item in ("正斜率", "倒掛", "近乎平坦", "斜率缺值",
                     "P 樞紐", "Max Pain", "Gamma Flip", "VWAP", "Bias",
                     "主進 / 主停 / 主目", "目前 Dashboard 只有當期 OI 存量",
                     "日盤流量：", "夜盤流量：", "OI 分布 unavailable",
                     "GEX 綜合判讀 unavailable", "上游無符合條件新聞",
                     "成交量占比 unavailable", "data-volume-state",
                     "至少一項訊號中性，未高亮劇本", "資料不足，未分類"):
            self.assertIn(item, self.html, item)
        self.assertNotIn("未高亮分類", self.html)

    def test_options_synthesis_flow_branches_match_audit(self):
        # Every flowState branch (night-missing / missing / partial / zero /
        # same / opposite) must contain an audit-accepted outcome phrase.
        audit = (ROOT / "tests" / "browser_dashboard_audit.mjs").read_text(encoding="utf-8")
        outcomes = re.findall(r'"([^"]+)"', re.search(
            r"dealerFlowOutcomes\s*=\s*\[(.*?)\];", audit, re.S).group(1))
        start = self.html.index("function v9ProOptionsSynthesis(")
        helper = self.html[start:self.html.index("function m2(", start)]
        inst_start = self.html.index("function v9ProOptionsAnalysis(")
        inst_helper = self.html[inst_start:self.html.index("function v9ProOptionsSynthesis(", inst_start)]
        script = helper + inst_helper + """
const outcomes = """ + __import__("json").dumps(outcomes, ensure_ascii=False) + """;
const nn = "unavailable";
const nightMissing = {options:{instOpt:[
  ["外資","91,691","91,943","-252",nn,nn,nn,nn],
  ["投信","615","2,738","-2,123",nn,nn,nn,nn],
  ["自營商","52,851","49,014","+3,837",nn,nn,nn,nn],
  ["三大法人合計","145,157","143,695","+1,462",nn,nn,nn,nn]]},spot:{close:38306}};
const rows=(d,n)=>[["外資","1","1",d,"1","1",n,"0"],["投信","1","1","-100","1","1","50","0"],
  ["自營商","1","1","200","1","1","-30","0"],
  ["三大法人合計","1","1",String(Number(d)+100),"1","1",n===nn?n:String(Number(n)+20),"0"]];
const cases = {
  nightMissing, nightAndDayMissing:{options:{instOpt:rows("unavailable",nn)},spot:{}},
  missing:{options:{instOpt:[]},spot:{}},
  partial:{options:{instOpt:[["三大法人合計","1","1","100","1","1","50","0"]]},spot:{}},
  zero:{options:{instOpt:rows("-100","-20")},spot:{}},
  same:{options:{instOpt:rows("500","300")},spot:{}},
  opposite:{options:{instOpt:rows("500","-300")},spot:{}},
};
for (const [k,v] of Object.entries(cases)) {
  const o = v9ProOptionsSynthesis(v);
  if (!outcomes.some(x => o.compass.includes(x)))
    throw Error(k + " has no audit-accepted flow outcome: " + o.compass);
}
const inst = v9ProOptionsAnalysis(nightMissing);
if (!inst.institution.look.includes("夜盤合計缺值"))
  throw Error("night-missing institution look wrong: " + inst.institution.look);
if (!inst.institution.compass.includes("資料不足"))
  throw Error("night-missing compass must honestly say insufficient: " + inst.institution.compass);
console.log("options synthesis flow branches PASS");
"""
        node = shutil.which("node")
        self.assertIsNotNone(node)
        result = run_node_script(node, script)
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
        self.assertIn("options synthesis flow branches PASS", result.stdout)

    def test_trade_plan_keeps_max_pain_separate_from_support(self):
        self.assertIn("Max Pain 僅作磁吸參考，不作支撐、壓力或交易目標。", self.html)
        self.assertIn("MaxPain 僅作磁吸參考，不當作下跌目標。", self.html)
        self.assertNotIn('["支撐",`${g(l.putWall)} / ${g(l.maxPain)}`]', self.html)

if __name__ == "__main__":
    unittest.main()
