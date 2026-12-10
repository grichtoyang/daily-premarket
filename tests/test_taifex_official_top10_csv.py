"""TAIFEX 官方前十大 CSV 解析（2026-12-01 修正 f72bc858 之後的鎖定測試）。

官方 /OpenInterestOfLargeTradersOptions 有時回 CSV（content-type
application/octet-stream）而非 JSON；11/30 run（2026-12-01 07:14Z）當時
程式只會 parse JSON，兩個 try 都報 "Expecting value: line 1 column 1
(char 0)"，資料明明在回傳裡卻讀不到。CSV 解析修正於該 run 之後
40 分鐘才落地。本測試以 11/30 式 CSV 餵給 _get／top10_opt，鎖住該行為。
"""
import csv
import io
import json
import unittest
from unittest.mock import patch

import src.sources.taifex_official as m

HEADERS = ["日期", "契約", "商品名稱(契約名稱)", "買賣權", "到期月份(週別)",
           "交易人類別", "前五大交易人買方數量", "前五大交易人賣方數量",
           "前十大交易人買方數量", "前十大交易人賣方數量", "全市場未沖銷部位數"]

# 11/30 式 CSV：TXO 買權／賣權 202612 列、TXO 合計列（666666，須排除）、
# 其他契約列（CA 南亞，須排除）。數值取 2026-12-09 即時資料實測值。
CSV_ROWS = [
    ["20261209", "TXO", "臺指選擇權", "買權", "202612", "0", "0", "0", "30152", "33956", "0"],
    ["20261209", "TXO", "臺指選擇權", "賣權", "202612", "0", "0", "0", "21009", "21659", "0"],
    ["20261209", "TXO", "臺指選擇權", "買權", "666666", "0", "0", "0", "999", "999", "0"],
    ["20261209", "TXO", "臺指選擇權", "賣權", "666666", "0", "0", "0", "999", "999", "0"],
    ["20261209", "CA", "南亞", "買權", "202612", "0", "0", "0", "7", "7", "0"],
]

JSON_ROWS = [
    {"Date": "20261209", "Contract": "TXO", "ContractName": "臺指選擇權",
     "CallPut": "買權", "SettlementMonth": "202612", "TypeOfTraders": "0",
     "Top5Buy": "0", "Top5Sell": "0", "Top10Buy": "30152", "Top10Sell": "33956",
     "OIOfMarket": "0"},
    {"Date": "20261209", "Contract": "TXO", "ContractName": "臺指選擇權",
     "CallPut": "賣權", "SettlementMonth": "202612", "TypeOfTraders": "0",
     "Top5Buy": "0", "Top5Sell": "0", "Top10Buy": "21009", "Top10Sell": "21659",
     "OIOfMarket": "0"},
]


def _csv_bytes(rows):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(HEADERS)
    for r in rows:
        w.writerow(r)
    return buf.getvalue().encode("utf-8-sig")


class _CsvResponse:
    """模擬官方回 CSV 的 requests 回應：json() 報錯、body 為 CSV bytes。"""

    def __init__(self, body_bytes):
        self.status_code = 200
        self.content = body_bytes
        self.text = body_bytes.decode("utf-8-sig")
        self.headers = {"content-type": "application/octet-stream"}

    def raise_for_status(self):
        pass

    def json(self):
        raise ValueError("Expecting value: line 1 column 1 (char 0)")


class _JsonResponse:
    def __init__(self, rows):
        self.status_code = 200
        self.text = json.dumps(rows, ensure_ascii=False)
        self.content = self.text.encode("utf-8")
        self.headers = {"content-type": "application/json"}

    def raise_for_status(self):
        pass

    def json(self):
        return json.loads(self.text)


class OfficialTop10CsvTests(unittest.TestCase):
    def setUp(self):
        m._cache.clear()

    def tearDown(self):
        m._cache.clear()

    def test_csv_top10_opt_call_returns_txo_202612(self):
        with patch.object(m.requests, "get",
                          return_value=_CsvResponse(_csv_bytes(CSV_ROWS))):
            out = m.top10_opt("202612", "買權", "")
        self.assertEqual(out["date"], "2026-12-09")
        self.assertEqual(out["buy"], 30152.0)
        self.assertEqual(out["sell"], 33956.0)
        self.assertEqual(out["net"], -3804.0)
        self.assertEqual(out["month"], "202612")
        self.assertEqual(out["via"], "official")
        self.assertEqual(out["callput"], "買權")

    def test_csv_top10_opt_put_returns_txo_202612(self):
        with patch.object(m.requests, "get",
                          return_value=_CsvResponse(_csv_bytes(CSV_ROWS))):
            out = m.top10_opt("202612", "賣權", "")
        self.assertEqual(out["date"], "2026-12-09")
        self.assertEqual(out["buy"], 21009.0)
        self.assertEqual(out["sell"], 21659.0)
        self.assertEqual(out["net"], -650.0)
        self.assertEqual(out["month"], "202612")
        self.assertEqual(out["via"], "official")
        self.assertEqual(out["callput"], "賣權")

    def test_csv_top10_opt_ignores_total_and_other_contracts(self):
        # 只有合計列（666666）與其他契約（CA）時，TXO 無資料 → 全 None。
        rows = [r for r in CSV_ROWS if r[1] != "TXO" or r[4] == "666666"]
        with patch.object(m.requests, "get",
                          return_value=_CsvResponse(_csv_bytes(rows))):
            out = m.top10_opt("202612", "買權", "")
        self.assertEqual(out, {"date": None, "buy": None, "sell": None,
                               "net": None, "month": None,
                               "via": "official", "callput": "買權"})

    def test_json_top10_opt_still_works(self):
        # 官方格式會變來變去：JSON 回應仍須正常解析。
        with patch.object(m.requests, "get",
                          return_value=_JsonResponse(JSON_ROWS)):
            out = m.top10_opt("202612", "買權", "")
        self.assertEqual(out["date"], "2026-12-09")
        self.assertEqual(out["buy"], 30152.0)
        self.assertEqual(out["sell"], 33956.0)
        self.assertEqual(out["net"], -3804.0)
        self.assertEqual(out["month"], "202612")
        self.assertEqual(out["via"], "official")


if __name__ == "__main__":
    unittest.main()
