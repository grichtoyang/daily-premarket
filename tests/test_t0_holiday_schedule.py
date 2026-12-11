"""TWSE 休市日曆 load_closed 年度修正測試。

背景：OpenAPI holidaySchedule 現在只回目前公布的年度（2026-12-11 實測：
不論帶什麼參數都回 116 年／2027 年），所以 load_closed(2026) 原本回空集，
2026-12-25 會被誤判為交易日。修正後 load_closed 改走 TWSE 網站 JSON
（可指定年份）為主、OpenAPI 為輔，兩者都拿不到該年資料時用靜態備援；
兩個 API 都連不上時維持 fail-closed。

Fixture 是 2026-12-11 從 TWSE 官方回應逐筆抄下的真實資料：
- _ROWS_2026_LEGACY：網站 JSON ?response=json&date=20260101（115 年，27 列）
- _ROWS_2027_OPENAPI：OpenAPI（116 年，29 列，民國年日期）
- _ROWS_2027_LEGACY：網站 JSON ?response=json&date=20270101（116 年，29 列）
測試只用 mock HTTP，不碰真實網路。
"""
import unittest
from datetime import date
from unittest.mock import patch

from src import t0


# (日期, 名稱)；網站 JSON 形狀
_ROWS_2026_LEGACY = [
    ("2026-01-01", "中華民國開國紀念日"),
    ("2026-01-02", "國曆新年開始交易日"),
    ("2026-02-11", "農曆春節前最後交易日"),
    ("2026-02-12", "市場無交易，僅辦理結算交割作業"),
    ("2026-02-13", "市場無交易，僅辦理結算交割作業"),
    ("2026-02-15", "農曆除夕及春節"),
    ("2026-02-16", "農曆除夕及春節"),
    ("2026-02-17", "農曆除夕及春節"),
    ("2026-02-18", "農曆除夕及春節"),
    ("2026-02-19", "農曆除夕及春節"),
    ("2026-02-20", "農曆除夕及春節"),
    ("2026-02-23", "農曆春節後開始交易日"),
    ("2026-02-27", "和平紀念日"),
    ("2026-02-28", "和平紀念日"),
    ("2026-04-03", "兒童節及民族掃墓節"),
    ("2026-04-04", "兒童節及民族掃墓節"),
    ("2026-04-05", "兒童節及民族掃墓節"),
    ("2026-04-06", "兒童節及民族掃墓節"),
    ("2026-05-01", "勞動節"),
    ("2026-06-19", "端午節"),
    ("2026-09-25", "中秋節"),
    ("2026-09-28", "孔子誕辰紀念日/ 教師節"),
    ("2026-10-09", "國慶日"),
    ("2026-10-10", "國慶日"),
    ("2026-10-25", "臺灣光復暨金門古寧頭大捷紀念日"),
    ("2026-10-26", "臺灣光復暨金門古寧頭大捷紀念日"),
    ("2026-12-25", "行憲紀念日"),
]

# (民國年日期, 名稱)；OpenAPI 形狀
_ROWS_2027_OPENAPI = [
    ("1160101", "中華民國開國紀念日"),
    ("1160104", "國曆新年開始交易日"),
    ("1160201", "農曆春節前最後交易日"),
    ("1160202", "市場無交易，僅辦理結算交割作業。"),
    ("1160203", "市場無交易，僅辦理結算交割作業。"),
    ("1160204", "農曆除夕及春節"),
    ("1160205", "農曆除夕及春節"),
    ("1160206", "農曆除夕及春節"),
    ("1160207", "農曆除夕及春節"),
    ("1160208", "農曆除夕及春節"),
    ("1160209", "農曆除夕及春節"),
    ("1160210", "農曆除夕及春節"),
    ("1160211", "農曆春節後開始交易日"),
    ("1160228", "和平紀念日"),
    ("1160301", "和平紀念日"),
    ("1160404", "兒童節及民族掃墓節"),
    ("1160405", "兒童節及民族掃墓節"),
    ("1160406", "兒童節及民族掃墓節"),
    ("1160430", "勞動節"),
    ("1160501", "勞動節"),
    ("1160609", "端午節"),
    ("1160915", "中秋節"),
    ("1160928", "孔子誕辰紀念日/ 教師節"),
    ("1161010", "國慶日"),
    ("1161011", "國慶日"),
    ("1161025", "臺灣光復暨金門古寧頭大捷紀念日"),
    ("1161224", "行憲紀念日"),
    ("1161225", "行憲紀念日"),
    ("1161231", "117年中華民國開國紀念日"),
]

# (日期, 名稱)；網站 JSON 形狀
_ROWS_2027_LEGACY = [
    ("2027-01-01", "中華民國開國紀念日"),
    ("2027-01-04", "國曆新年開始交易日"),
    ("2027-02-01", "農曆春節前最後交易日"),
    ("2027-02-02", "市場無交易，僅辦理結算交割作業。"),
    ("2027-02-03", "市場無交易，僅辦理結算交割作業。"),
    ("2027-02-04", "農曆除夕及春節"),
    ("2027-02-05", "農曆除夕及春節"),
    ("2027-02-06", "農曆除夕及春節"),
    ("2027-02-07", "農曆除夕及春節"),
    ("2027-02-08", "農曆除夕及春節"),
    ("2027-02-09", "農曆除夕及春節"),
    ("2027-02-10", "農曆除夕及春節"),
    ("2027-02-11", "農曆春節後開始交易日"),
    ("2027-02-28", "和平紀念日"),
    ("2027-03-01", "和平紀念日"),
    ("2027-04-04", "兒童節及民族掃墓節"),
    ("2027-04-05", "兒童節及民族掃墓節"),
    ("2027-04-06", "兒童節及民族掃墓節"),
    ("2027-04-30", "勞動節"),
    ("2027-05-01", "勞動節"),
    ("2027-06-09", "端午節"),
    ("2027-09-15", "中秋節"),
    ("2027-09-28", "孔子誕辰紀念日/ 教師節"),
    ("2027-10-10", "國慶日"),
    ("2027-10-11", "國慶日"),
    ("2027-10-25", "臺灣光復暨金門古寧頭大捷紀念日"),
    ("2027-12-24", "行憲紀念日"),
    ("2027-12-25", "行憲紀念日"),
    ("2027-12-31", "117年中華民國開國紀念日"),
]

# 開始交易／最後交易列不算休市；其餘列全算休市（含落在週末的列示日）。
_EXPECTED_2026 = {
    "2026-01-01", "2026-02-12", "2026-02-13", "2026-02-15",
    "2026-02-16", "2026-02-17", "2026-02-18", "2026-02-19",
    "2026-02-20", "2026-02-27", "2026-02-28", "2026-04-03",
    "2026-04-04", "2026-04-05", "2026-04-06", "2026-05-01",
    "2026-06-19", "2026-09-25", "2026-09-28", "2026-10-09",
    "2026-10-10", "2026-10-25", "2026-10-26", "2026-12-25",
}
_EXPECTED_2027 = {
    "2027-01-01", "2027-02-02", "2027-02-03", "2027-02-04",
    "2027-02-05", "2027-02-06", "2027-02-07", "2027-02-08",
    "2027-02-09", "2027-02-10", "2027-02-28", "2027-03-01",
    "2027-04-04", "2027-04-05", "2027-04-06", "2027-04-30",
    "2027-05-01", "2027-06-09", "2027-09-15", "2027-09-28",
    "2027-10-10", "2027-10-11", "2027-10-25", "2027-12-24",
    "2027-12-25", "2027-12-31",
}


def _legacy_response(rows):
    return _FakeResponse({
        "stat": "ok",
        "title": "115 年市場開休市日期" if rows and rows[0][0].startswith("2026")
        else "116 年市場開休市日期",
        "fields": ["日期", "名稱", "說明"],
        "data": [[d, n, ""] for d, n in rows],
    })


def _openapi_response(rows):
    return _FakeResponse([{"Name": n, "Date": d} for d, n in rows])


class _FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


class T0HolidayScheduleTests(unittest.TestCase):
    def setUp(self):
        t0._CLOSED_CACHE.clear()
        t0._LAST_CAL_ERROR = ""

    def tearDown(self):
        t0._CLOSED_CACHE.clear()
        t0._LAST_CAL_ERROR = ""

    @patch("src.t0.requests.get")
    def test_load_closed_2026_from_legacy_endpoint(self, mock_get):
        mock_get.return_value = _legacy_response(_ROWS_2026_LEGACY)
        closed = t0.load_closed(2026)
        self.assertEqual(closed, _EXPECTED_2026)
        self.assertIn("2026-12-25", closed)
        self.assertEqual(t0._LAST_CAL_ERROR, "")
        # 第一次請求必須帶年份參數去網站 JSON
        first_url = mock_get.call_args_list[0].args[0]
        self.assertIn("date=20260101", first_url)
        self.assertIn("response=json", first_url)

    @patch("src.t0.requests.get")
    def test_load_closed_2026_wrong_year_falls_back_to_static(self, mock_get):
        # 兩個 API 都只回 2027 年（OpenAPI 現在就是這樣）：靜態備援接手
        mock_get.side_effect = [
            _legacy_response(_ROWS_2027_LEGACY),
            _openapi_response(_ROWS_2027_OPENAPI),
        ]
        closed = t0.load_closed(2026)
        self.assertEqual(closed, _EXPECTED_2026)
        self.assertIn("2026-12-25", closed)
        self.assertEqual(t0._LAST_CAL_ERROR, "")

    @patch("src.t0.requests.get")
    def test_load_closed_2027_from_openapi(self, mock_get):
        # 網站 JSON 回空，OpenAPI 回 2027 年民國年格式
        mock_get.side_effect = [
            _FakeResponse({"stat": "ok", "data": []}),
            _openapi_response(_ROWS_2027_OPENAPI),
        ]
        closed = t0.load_closed(2027)
        self.assertEqual(closed, _EXPECTED_2027)
        self.assertIn("2027-01-01", closed)
        self.assertIn("2027-12-31", closed)
        self.assertEqual(t0._LAST_CAL_ERROR, "")

    @patch("src.t0.requests.get")
    def test_load_closed_2027_from_legacy_endpoint(self, mock_get):
        mock_get.return_value = _legacy_response(_ROWS_2027_LEGACY)
        closed = t0.load_closed(2027)
        self.assertEqual(closed, _EXPECTED_2027)
        self.assertEqual(t0._LAST_CAL_ERROR, "")

    @patch("src.t0.requests.get")
    def test_prev_trading_day_across_2026_christmas(self, mock_get):
        mock_get.return_value = _legacy_response(_ROWS_2026_LEGACY)
        closed = t0.load_closed(2026)
        # 12/28（週一）往前：12/27 日、12/26 六、12/25 五休市 → 12/24 四
        self.assertEqual(
            t0.prev_trading_day(date(2026, 12, 28), closed), date(2026, 12, 24))
        self.assertEqual(
            t0.prev_trading_day(date(2026, 11, 30), closed), date(2026, 11, 27))

    @patch("src.t0.requests.get")
    def test_prev_trading_day_across_2027_new_year(self, mock_get):
        mock_get.return_value = _openapi_response(_ROWS_2027_OPENAPI)
        closed = t0.load_closed(2027)
        # 2027-01-04（週一）往前：01/03 日、01/02 六、01/01 五休市 → 2026-12-31 四
        self.assertEqual(
            t0.prev_trading_day(date(2027, 1, 4), closed), date(2026, 12, 31))
        self.assertEqual(
            t0.prev_trading_day(date(2027, 1, 1), closed), date(2026, 12, 31))

    @patch("src.t0.requests.get")
    def test_lunar_new_year_2027_range(self, mock_get):
        mock_get.return_value = _legacy_response(_ROWS_2027_LEGACY)
        closed = t0.load_closed(2027)
        # 2027 春節休市是 02-02～02-10（02-02／02-03 僅辦結算，02-04～02-10 除夕春節）
        for day in range(2, 11):
            self.assertIn(f"2027-02-{day:02d}", closed)
        self.assertNotIn("2027-02-01", closed)  # 春節前最後交易日，開市
        self.assertNotIn("2027-02-11", closed)  # 春節後開始交易日，開市

    @patch("src.t0.requests.get")
    def test_fallback_when_api_returns_nothing_usable(self, mock_get):
        # 兩個 API 都回空：靜態備援仍給出該年日曆（API 有回應，只是無資料）
        mock_get.side_effect = [
            _FakeResponse({"stat": "ok", "data": []}),
            _FakeResponse([]),
        ]
        closed = t0.load_closed(2026)
        self.assertEqual(closed, _EXPECTED_2026)
        self.assertEqual(t0._LAST_CAL_ERROR, "")

    @patch("src.t0.requests.get", side_effect=RuntimeError("network down"))
    def test_network_failure_stays_fail_closed(self, _get):
        closed = t0.load_closed(2026)
        self.assertEqual(closed, set())
        self.assertTrue(t0._LAST_CAL_ERROR)
        with self.assertRaisesRegex(RuntimeError, "交易日曆不可用"):
            t0.is_trading_day_on("2026-12-25")

    @patch("src.t0.requests.get")
    def test_is_trading_day_on(self, mock_get):
        mock_get.return_value = _legacy_response(_ROWS_2026_LEGACY)
        self.assertFalse(t0.is_trading_day_on("2026-12-25"))  # 行憲紀念日
        self.assertTrue(t0.is_trading_day_on("2026-12-28"))
        self.assertFalse(t0.is_trading_day_on("2026-12-26"))  # 週六
        self.assertFalse(t0.is_trading_day_on("2026-01-01"))  # 元旦


if __name__ == "__main__":
    unittest.main()
