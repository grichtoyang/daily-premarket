"""twse-proxy V2.1 candidate: TWT93U duplicate 前日餘額 regression
(2026-12-28 first night stored ~700x wrong listed sbl change) +
per-sub-source diagnostics. Runs the real Worker JS under node with
mocked fetch/KV; no network, no deploy."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKER = ROOT / "workers" / "twse-proxy_V2.1.js"

HARNESS = r"""
import worker from "__WORKER_URL__";
const RealDate = Date;
globalThis.Date = class extends RealDate {
  constructor(...a) { super(...(a.length ? a : ["2026-12-28T15:46:55Z"])); }
  static now() { return RealDate.parse("2026-12-28T15:46:55Z"); }
};
// 2026-12-28 evidence: margin 前日餘額=240,891,000 (first, wrong),
// borrowed-short 前日餘額=17,140,142,066, 當日餘額=17,163,792,930,
// correct change = 23,650,864.
const twt93 = {stat:"OK", date:"20261228",
  fields:["代號","名稱","前日餘額","賣出","買進","現券","今日餘額","次一營業日限額",
          "前日餘額","當日賣出","當日還券","當日調整","當日餘額","次一營業日可限額","備註"],
  data:[["合計","","240,891,000","1","1","1","241,000,000","0",
         "17,140,142,066","100,000,000","76,349,136","0","17,163,792,930","0",""]]};
const twt72 = {stat:"OK", date:"20261228",
  fields:["代號","名稱","市場別","前日借券餘額(1)股","本日異動股借券(2)",
          "本日異動股還券(3)","本日借券餘額股(4)=(1)+(2)-(3)"],
  data:[["","整體市場","整體市場","33,000,000,000","200,000,000","84,369,000","33,115,631,000"]]};
const mode = process.argv[2];
globalThis.fetch = async (url) => {
  const u = String(url);
  const json = (obj) => ({ok:true, status:200, json:async()=>obj, text:async()=>JSON.stringify(obj)});
  if (u.includes("finmindtrade")) {
    if (mode === "index_missing")
      return json({data:[{date:"2026-12-24",open:1,max:2,min:1,close:2,spread:1}]});
    return json({data:[{date:"2026-12-28",open:37965.71,max:38220.84,min:37208.29,close:37870.34,spread:-100}]});
  }
  if (u.includes("histock")) {
    const html = "<table><tr><td>12/28</td><td>4177.3</td><td>-26.6</td><td>218324</td><td>-22567</td></tr></table>";
    return {ok:true, status:200, text:async()=>html, json:async()=>({})};
  }
  if (u.includes("TWT72U")) return json(twt72);
  if (u.includes("TWT93U")) {
    if (mode === "identity_bad") {
      const bad = JSON.parse(JSON.stringify(twt93));
      bad.data[0][9] = "999";  // roll-forward no longer balances
      return json(bad);
    }
    return json(twt93);
  }
  if (u.includes("tpex_margin_sbl")) {
    if (mode === "tpex_stale")
      return json([{Date:"1151224",SecuritiesCompanyCode:"1234",
        SecuritiesBorrowingBalancePreviousDay:"100",SecuritiesBorrowingSale:"10",
        SecuritiesBorrowingReturn:"0",SecuritiesBorrowingAdjustment:"0",
        SecuritiesBorrowingBalanceOfTheMarketDay:"110"}]);
    return json([{Date:"1151228",SecuritiesCompanyCode:"1234",
      SecuritiesBorrowingBalancePreviousDay:"1000",SecuritiesBorrowingSale:"100",
      SecuritiesBorrowingReturn:"50",SecuritiesBorrowingAdjustment:"0",
      SecuritiesBorrowingBalanceOfTheMarketDay:"1050"}]);
  }
  throw new Error("unexpected fetch " + u);
};
const store = {};
const env = {TWSE_SNAPSHOTS:{
  get: async (k)=>store[k] ?? null,
  put: async (k,v)=>{ store[k]=v; }}};
let waited;
await worker.scheduled({}, env, {waitUntil:(p)=>{ waited=p; }});
await waited;
console.log(store["twse-snapshot:" + new Date().toLocaleDateString("en-CA",{timeZone:"Asia/Taipei"})]
  || Object.values(store)[0]);
"""


@unittest.skipUnless(shutil.which("node"), "node required")
class TwseWorkerV21Tests(unittest.TestCase):
    def _run(self, mode="ok"):
        harness = HARNESS.replace("__WORKER_URL__", WORKER.as_uri())
        with tempfile.TemporaryDirectory() as td:
            script = Path(td) / "harness.mjs"
            script.write_text(harness, encoding="utf-8")
            out = subprocess.run(
                ["node", str(script), mode], capture_output=True, text=True,
                timeout=30)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout.strip().splitlines()[-1])

    def test_duplicate_prev_balance_picks_borrowed_short_section(self):
        bundle = self._run()
        sbl = bundle["data"]["sbl"]
        self.assertEqual(sbl["listed_sale_bal_shares"], 17163792930)
        # NOT 16,922,901,930 (margin-section prev grabbed by V2.0)
        self.assertEqual(sbl["listed_sale_chg_shares"], 23650864)
        self.assertEqual(sbl["bal_shares"], 33115631000)
        self.assertEqual(sbl["otc_sale_chg_shares"], 50)
        self.assertTrue(bundle["complete"], bundle)
        self.assertEqual(bundle["partial_fields"], [])
        for key in ("index_ohlc", "margin_listed", "margin_otc",
                    "sbl_twt72u", "sbl_twt93u", "sbl_tpex"):
            self.assertEqual(bundle["diagnostics"][key]["status"], "ok", key)

    def test_identity_mismatch_rejects_listed_fields_not_wrong_value(self):
        bundle = self._run("identity_bad")
        sbl = bundle["data"]["sbl"]
        self.assertIsNone(sbl["listed_sale_bal_shares"])
        self.assertIsNone(sbl["listed_sale_chg_shares"])
        self.assertEqual(
            bundle["diagnostics"]["sbl_twt93u"]["status"], "identity_mismatch")
        self.assertIn("sbl.listed_sale_chg_shares", bundle["partial_fields"])

    def test_missing_index_and_stale_tpex_diagnosed(self):
        bundle = self._run("index_missing")
        self.assertIn("index_ohlc", bundle["missing"])
        self.assertEqual(bundle["diagnostics"]["index_ohlc"]["status"],
                         "not_published_or_no_row")
        self.assertEqual(bundle["diagnostics"]["index_ohlc"]["latest_date"],
                         "2026-12-24")
        bundle = self._run("tpex_stale")
        self.assertIsNone(bundle["data"]["sbl"]["otc_sale_bal_shares"])
        diag = bundle["diagnostics"]["sbl_tpex"]
        self.assertEqual(diag["status"], "date_mismatch")
        self.assertEqual(diag["sample_dates"], ["1151224"])


if __name__ == "__main__":
    unittest.main()
