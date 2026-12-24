"""Key-band ladder label placer guardrails (2026-12-24).

V9 #878 audit warned 3x: VAL label overprinted by far Put Wall
arrow (far labels were placed blind at the bottom edge, outside
every other group's avoidance). All right-side ladder labels now
route through v9PlaceSvgLabels with a 30px displacement cap,
shrink/shorten beyond the cap, omit only secondary labels, and
leader lines when displaced (audit-verified in browser audit).
"""
import pathlib
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TEMPLATE = (ROOT / 'templates' / 'v9-pro-react-template.html').read_text(
    encoding='utf-8')
AUDIT = (ROOT / 'tests' / 'browser_dashboard_audit.mjs').read_text(
    encoding='utf-8')


def run_node(body):
    start = TEMPLATE.index('function v9PlaceSvgLabels')
    end = TEMPLATE.index('function v9LadderChart')
    script = TEMPLATE[start:end] + body
    result = subprocess.run(['node', '-e', script],
                            capture_output=True, text=True, timeout=60)
    return result


class TestLadderLabelPlacer(unittest.TestCase):
    def test_all_right_labels_routed_through_placer(self):
        chart = TEMPLATE[TEMPLATE.index('function v9LadderChart'):]
        chart = chart[:chart.index('關鍵帶明細')]
        self.assertIn('v9PlaceSvgLabels(rightLabels,{top,bottom,cap:30})',
                      chart)
        for spec_id in ('"va-"', '"vwap"', '"chip-"', '"chip-far-"',
                        '"marker-"'):
            self.assertIn(spec_id, chart)
        self.assertIn('"data-leader-for"', chart)
        self.assertIn('"data-displacement"', chart)

    def test_audit_guardrails_block(self):
        self.assertIn('ladder label guardrail violations', AUDIT)
        self.assertIn('data-label-cap', AUDIT)
        self.assertIn('without leader line', AUDIT)

    def test_today_val_far_wall_no_overlap(self):
        # 2026-12-23 geometry: VAL desired y~414, far-below arrows
        # stacked at 452/437/422 (Gamma/Flip/Put) overprinted VAL.
        result = run_node(r'''
const specs=[
 {id:"va-VAL",text:"VAL 37,310",x:202,align:"start",desiredY:414,anchorY:417,color:"#ffb26b",fontSize:10,priority:5,secondary:true},
 {id:"va-POC",text:"POC 37,345",x:202,align:"start",desiredY:399,anchorY:402,color:"#ffb26b",fontSize:10,priority:2},
 {id:"chip-far-gamma",text:"↓ Gamma Wall 36,900 (-3.31%)",shortText:"↓ Gamma Wall 36,900",x:392,align:"end",desiredY:452,anchorY:454,color:"#6bb6ff",fontSize:10,priority:6,secondary:true},
 {id:"chip-far-flip",text:"↓ Gamma Flip 35,624 (-6.65%)",shortText:"↓ Gamma Flip 35,624",x:392,align:"end",desiredY:437,anchorY:454,color:"#ffd93d",fontSize:10,priority:6.01,secondary:true},
 {id:"chip-far-put",text:"↓ Put Wall 30,600 (-19.82%)",shortText:"↓ Put Wall 30,600",x:392,align:"end",desiredY:422,anchorY:454,color:"#7fe3b1",fontSize:10,priority:6.02,secondary:true},
];
const out=v9PlaceSvgLabels(specs,{top:16,bottom:456,cap:30});
const ov=(a,b)=>Math.min(a.box.x1,b.box.x1)-Math.max(a.box.x0,b.box.x0)>2
  &&Math.min(a.box.y1,b.box.y1)-Math.max(a.box.y0,b.box.y0)>1;
for(let i=0;i<out.length;i++)for(let j=i+1;j<out.length;j++)
  if(ov(out[i],out[j]))throw Error("overlap "+out[i].id+" x "+out[j].id);
if(out.length!==5)throw Error("labels dropped: "+out.length);
for(const o of out)if(o.displacement>30)throw Error("cap exceeded "+o.id);
console.log("today geometry PASS",out.map(o=>o.id+"@"+o.labelY).join(" "));
''')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('today geometry PASS', result.stdout)

    def test_dense_cluster_cap_shrink_omit(self):
        result = run_node(r'''
const specs=[];
for(let i=0;i<8;i++)specs.push({id:"p"+i,text:"Primary Label "+i+" 38,000",
  x:202,align:"start",desiredY:200,anchorY:203,color:"#fff",
  fontSize:10,priority:i});
specs.push({id:"trend",text:"順進",x:392,align:"end",desiredY:200,
  anchorY:203,color:"#a9bdd4",fontSize:10.5,priority:7,
  secondary:true,omitOk:true});
const out=v9PlaceSvgLabels(specs,{top:16,bottom:456,cap:30});
for(const o of out)if(o.displacement>30.01)
  throw Error("cap exceeded "+o.id+" "+o.displacement);
const primaries=out.filter(o=>o.id.startsWith("p"));
if(primaries.length!==8)throw Error("primary dropped");
console.log("dense PASS placed="+out.length);
''')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('dense PASS', result.stdout)

    def test_shrink_preferred_before_displacement(self):
        # User suggestion 2026-12-24: crowded label shrinks in
        # place (floor 8.5px) before it displaces from its line.
        result = run_node(r"""
const specs=[
 {id:"a",text:"VAL 37,310",x:202,align:"start",desiredY:420,anchorY:423,color:"#ffb26b",fontSize:10,priority:2},
 {id:"b",text:"↓ Put Wall 30,600 (-19.82%)",shortText:"↓ Put Wall 30,600",x:392,align:"end",desiredY:420,anchorY:454,color:"#7fe3b1",fontSize:10,priority:6,secondary:true},
];
const out=v9PlaceSvgLabels(specs,{top:16,bottom:456,cap:30});
const b=out.find(o=>o.id==="b");
if(!b)throw Error("b dropped");
if(b.fontSize<8.5)throw Error("below readability floor");
console.log("shrink-first PASS disp="+b.displacement+" fs="+b.fontSize+" text="+b.text);
""")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('shrink-first PASS', result.stdout)
        self.assertIn('readability floor 8.5px', AUDIT)



    def test_mtf_mini_labels_routed_and_axis_overlap_fixed(self):
        chart = TEMPLATE[TEMPLATE.index('function v9MtfMini'):]
        chart = chart[:chart.index('function v9FreshnessLight')]
        self.assertIn('v9PlaceSvgLabels(mtfLabels,{top:0,bottom:H,cap:22.5})', chart)
        self.assertIn('"mtf-"', chart)
        self.assertIn('主進 / 主停 / 主目', TEMPLATE)  # glossary definition
        # 2026-12-24 geometry: swing L desired y~163 over axis label
        # "12-23 13:40" at y=170 (7x2px overlap warning).
        result = run_node(r"""
const specs=[
 {id:"mtf-axis1",text:"12-23 13:40",x:348,align:"end",desiredY:170,anchorY:170,color:"#5a718a",fontSize:9.5,priority:1},
 {id:"mtf-swing0",text:"L",x:340,align:"center",desiredY:163,anchorY:150,color:"#7fe3b1",fontSize:9.5,priority:3},
 {id:"mtf-grid0",text:"38,900",x:352,align:"start",desiredY:23.5,anchorY:20,color:"#5a718a",fontSize:10,priority:2},
];
const out=v9PlaceSvgLabels(specs,{top:0,bottom:176,cap:22.5});
const ov=(a,b)=>Math.min(a.box.x1,b.box.x1)-Math.max(a.box.x0,b.box.x0)>2
  &&Math.min(a.box.y1,b.box.y1)-Math.max(a.box.y0,b.box.y0)>1;
for(let i=0;i<out.length;i++)for(let j=i+1;j<out.length;j++)
  if(ov(out[i],out[j]))throw Error("overlap "+out[i].id+" x "+out[j].id);
if(out.length!==3)throw Error("labels dropped");
for(const o of out){if(o.displacement>22.5)throw Error("cap "+o.id);
  if(o.fontSize<8.5)throw Error("floor "+o.id);}
console.log("mtf PASS",out.map(o=>o.id+"@"+o.labelY+"fs"+o.fontSize).join(" "));
""")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('mtf PASS', result.stdout)


if __name__ == '__main__':
    unittest.main()
