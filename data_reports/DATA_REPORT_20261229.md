# DATA_REPORT_20261229

- 報告日期：`2026-12-30`
- T0 交易日期：`2026-12-29`
- 首次資料產出時間：`2026-12-30 08:28:44`
- 本次更新開始時間：`2026-12-30 08:28:44`
- 時區：`Asia/Taipei`
- 產出盤別：`全日`
- 產出者：`actions`
- 排定班別：`manual`

---

## 一、現貨

### 1. 台股大盤行情

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE OpenAPI MI_INDEX`)

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 加權指數 | 38,774.44 | 點 | twse-proxy |
| 開盤 | 38,230.33 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 38,928.34 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 38,116.57 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 38,774.44 | 點 | twse-proxy |
| 漲跌點數 | 904.10 | 點 | twse-proxy |
| 漲跌幅 | +2.39 | % | twse-proxy |
| 成交金額 | 5,452.0 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 832 | twse-proxy |
| 下跌家數 | 167 | twse-proxy |
| 平盤家數 | 73 | twse-proxy |
| 漲停家數 | 40 | twse-proxy |
| 跌停家數 | 0 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 624 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 184 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 69 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 46 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 1 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +224.4 | 億元 | twse-proxy /institutional |
| 投信 | +83.2 | 億元 | twse-proxy /institutional |
| 自營商 | +73.4 | 億元 | twse-proxy /institutional |
| 三大法人合計 | +381.1 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-29；估值 1255 檔；6 檔採最近有效收盤價（價格日期 20261228 至 20261229）；Blave 同 T0 交叉驗證 159.0080%；差異 0.017 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,499.5 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +9.5 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 245,052 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 91 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 159.03 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-29；估值 1255 檔；6 檔採最近有效收盤價（價格日期 20261228 至 20261229）；Blave 同 T0 交叉驗證 159.0080%；差異 0.017 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,319,882 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,141,345.25 | 1,966,870.856 | 19,108,216.106 | 張 |
| 借券賣出增減 | -22,447.68 | +12,508.046 | -9,939.634 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261229`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-30T08:29:02+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261229`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-30T08:29:01+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 5,452.0 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,390.4 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 6,842.3 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,393.40 | -25.57 | -0.34 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 24,936.33 | -154.30 | -0.61 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,755.77 | -168.86 | -0.60 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 50,455.94 | -25.98 | -0.05 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,634.80 | -190.27 | -1.94 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 15.55 | 0.12 | +0.78 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 60,755.81 | 808.54 | +1.35 | 2026-12-29 | 2026-12-30T00:28:51+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,238.44 | 99.35 | +1.93 | 2026-12-29 | 2026-12-30T00:28:51+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 22,496.09 | 112.54 | +0.50 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,562.50 | 8.83 | +0.25 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,317.81 | 42.93 | +0.42 | 2026-12-29 | 2026-12-30T00:28:47+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,448.00 | -32.25 | -0.43 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 27,979.50 | -205.25 | -0.73 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,824.00 | -16.00 | -0.03 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,704.80 | -7.20 | -0.27 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.85 | 0.00 | 29-DEC-26 | 2026-12-30T00:28:53+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 5.06 | 0.03 | 2026-12-29 | 2026-12-30T00:28:53+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.49 | 0.02 | 29-DEC-26 | 2026-12-30T00:28:53+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.46 | 0.02 | 2026-12-29 | 2026-12-30T00:28:53+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.02 | -0.04 | -0.11 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.77 | 0.37 | +0.35 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 162.75 | 0.17 | +0.11 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,334.38 | -2.76 | -0.21 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 342.59 | -5.44 | -1.56 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.50 | -0.13 | -1.03 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 30.85 | -0.24 | -0.77 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 78.63 | -1.26 | -1.58 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,554.40 | -48.70 | -1.35 | 2026-12-29 | 2026-12-30T00:28:50+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 48,056.52 | -908.51 | -1.86 | 2026-12-30 | 2026-12-30T00:28:50+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：賣股認賠連環爆 皇翔再處分聯發科虧了近億
  - 來源：Yahoo 台股；發布時間：2026-12-29T15:05:00Z；台北時間：2026-12-29 23:05
  - 摘要：皇翔（2545）再賣出250張聯發科（2454），認列處分損失9,792萬元，加上先前處分國巨（2327）虧損約2.71億元，財經專家葉育碩質疑建商跨足股市的投資績效。(記者唐家興)
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%9A%87%E7%BF%94%E6%8A%95%E8%B3%87%E5%A4%B1%E5%88%A9%E9%80%A3%E7%92%B0%E7%88%86-%E7%8B%82%E8%B3%A3%E8%81%AF%E7%99%BC%E7%A7%91%E5%86%8D%E8%B3%A0%E8%BF%91%E5%84%84-%E5%B0%88%E5%AE%B6-%E5%B9%B4%E5%BA%A6%E6%9C%80%E5%A4%A7%E9%9F%AD%E8%8F%9C%E7%8D%8E-150500884.html
- 事件2：Google聖誕節資安出大事！Gemini程式碼遭竊
  - 來源：Yahoo 台股；發布時間：2026-12-29T23:06:52Z；台北時間：2026-12-30 07:06
  - 摘要：[NOWNEWS今日新聞]全球AI產業爆出重大資安事件！Google母公司Alphabet於29日證實，一名駭客在聖誕節期間利用涉及員工登入憑證的安全漏洞，入侵Google雲端測試環境，竊取旗下2款A...
  - 原文連結：https://tw.stock.yahoo.com/news/google%E9%87%8D%E5%A4%A7%E8%B3%87%E5%AE%89%E4%BA%8B%E4%BB%B6-2%E6%AC%BEgemini%E7%A8%8B%E5%BC%8F%E7%A2%BC%E9%81%AD%E7%AB%8A-230652730.html
- 事件3：美股四大指數盡墨 標普「死亡交叉」費半挫近2%
  - 來源：Yahoo 台股；發布時間：2026-12-29T21:55:09Z；台北時間：2026-12-30 05:55
  - 摘要：美股三大指數連兩日收黑，標普500現「死亡交叉」；10年期美債殖利率升至5.06%，科技股賣壓加劇 Google證實耶誕節遭駭客竊取Gemini程式碼，市場憂AI監管趨嚴，5大科技與AI執行長將於2/9赴眾院聽證
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-ai%E8%B3%87%E5%AE%89%E9%A2%A8%E6%9A%B4%E5%BB%B6%E7%87%92-%E6%A8%99%E6%99%AE%E9%A9%9A%E7%8F%BE%E6%AD%BB%E4%BA%A1%E4%BA%A4%E5%8F%89-%E8%B2%BB%E5%8D%8A%E6%8C%AB%E8%BF%912-%E7%BE%8E%E5%85%89%E6%91%94%E9%80%BE4-215509268.html
- 事件4：英業達砸93億擴大北美布局 另將賣近六成穩懋持股
  - 來源：Yahoo 台股；發布時間：2026-12-29T22:46:37Z；台北時間：2026-12-30 06:46
  - 摘要：代工大廠英業達擴大北美布局，昨（29）日公告董事會通過總金額2.8億美元（約新台幣93億元）的北美投資案，鎖定AI伺服器製造。
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%8B%B1%E6%A5%AD%E9%81%94%E6%96%A5%E8%B3%8793%E5%84%84%E5%85%83%E6%93%B4%E5%A4%A7%E5%8C%97%E7%BE%8E%E5%B8%83%E5%B1%80-%E9%8E%96%E5%AE%9Aai%E4%BC%BA%E6%9C%8D%E5%99%A8%E8%A3%BD%E9%80%A0-224637395.html
- 事件5：美債殖利率衝破5%壓制 金價恐回測3426美元
  - 來源：Yahoo 台股；發布時間：2026-12-29T22:55:57Z；台北時間：2026-12-30 06:55
  - 摘要：商傳媒｜吳承岳／台北報導黃金市場週二早盤試圖反彈，但漲勢很快在強勁的公債殖利率面前遭遇阻力。儘管美元指數漲勢稍作停歇，逢低買盤一度將金價推升至每盎司 3,618 美元附近，基準 10 年期美債殖利率攀升至 5.10% 水準，持續壓制無息資產
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E5%82%B5%E6%AE%96%E5%88%A9%E7%8E%87%E8%A1%9D%E7%A0%B45-%E5%A3%93%E5%88%B6%E9%81%BF%E9%9A%AA%E8%B2%B7%E7%9B%A4-%E9%87%91%E5%83%B9%E5%8F%8D%E5%BD%88%E5%A4%B1%E5%88%A9%E6%81%90%E6%B8%AC3500%E7%BE%8E%E5%85%83-225557564.html
- 事件6：Megaspeed被起訴竟牽連華碩伺服器　華碩聲明：每筆交易均依法審查
  - 來源：Yahoo 台股；發布時間：2026-12-29T12:15:40Z；台北時間：2026-12-29 20:15
  - 摘要：雲端運算公司Megaspeed因涉嫌共謀轉移伺服器，28日遭新加坡檢方起訴，其中一項指控涉及向Superphi公司出售64台搭載輝達（NVIDIA）H800晶片的華碩伺服器。華碩今（29）日發布聲明表示，每筆交易皆依據當時施行的法規執行盡職
  - 原文連結：https://tw.stock.yahoo.com/news/megaspeed%E8%A2%AB%E8%B5%B7%E8%A8%B4%E7%AB%9F%E7%89%BD%E9%80%A3%E8%8F%AF%E7%A2%A9%E4%BC%BA%E6%9C%8D%E5%99%A8-%E8%8F%AF%E7%A2%A9%E8%81%B2%E6%98%8E-%E6%AF%8F%E7%AD%86%E4%BA%A4%E6%98%93%E5%9D%87%E4%BE%9D%E6%B3%95%E5%AF%A9%E6%9F%A5-121540432.html
- 事件7：Trump could hike tariffs on Canadian vehicles and auto parts to 50% on Jan. 1
  - 來源：CNBC；發布時間：Mon, 28 Dec 2026 13:00:41 GMT；台北時間：2026-12-28 21:00
  - 摘要：President Donald Trump announced the Jan. 1 deadline in a Truth Social post in August amid a lack of progress in trade talks between the countries.
  - 原文連結：https://www.cnbc.com/2026/12/28/trump-canada-auto-tariffs-jan-1.html
- 事件8：The Federal Reserve is the 'most dangerous enemy' of the U.S., Trump says, calling for lower rates
  - 來源：CNBC；發布時間：Mon, 28 Dec 2026 14:33:25 GMT；台北時間：2026-12-28 22:33
  - 摘要："The Federal Reserve, not China, Russia, or anyone else, is our Country's biggest and most dangerous enemy": Trump
  - 原文連結：https://www.cnbc.com/2026/12/28/trump-fed-rates-inflation-warsh.html
- 事件9：Net-zero economy? GDP could show no growth at the end of 2026 &#x2014; but don't be fooled.
  - 來源：MarketWatch；發布時間：Tue, 29 Dec 2026 18:43:00 GMT；台北時間：2026-12-30 02:43
  - 摘要：After ripping off the fastest pace of growth in three years, the U.S. economy appears due for a big letdown in the waning months of 2026: potentially 
  - 原文連結：https://www.marketwatch.com/story/net-zero-economy-gdp-could-show-no-growth-at-the-end-of-2026-but-dont-be-fooled-19fd449b?mod=mw_rss_topstories
- 事件10：What Trump’s Cuba strike could mean for China’s Taiwan plans
  - 來源：CNBC；發布時間：Tue, 29 Dec 2026 21:31:47 GMT；台北時間：2026-12-30 05:31
  - 摘要：Trump reportedly warned lawmakers over the holidays that a Chinese attack on Taiwan is "inevitable" now that an export controls bill has passed.
  - 原文連結：https://www.cnbc.com/2026/12/29/trump-cuba-china-taiwan.html
- 事件11：The Iran war tested crypto. Here's how Dubai and bitcoin fared
  - 來源：CNBC；發布時間：Tue, 29 Dec 2026 03:44:43 GMT；台北時間：2026-12-29 11:44
  - 摘要：The Iran war disrupted Dubai's crypto industry, but exchange flows recovered within weeks. Oil prices and U.S. sanctions could shape what happens in 2
  - 原文連結：https://www.cnbc.com/2026/12/29/dubai-crypto-iran-war-bitcoin.html
- 事件12：Nvidia may be a coiled spring. Here's how Mike Khouw is trading it
  - 來源：CNBC；發布時間：Mon, 28 Dec 2026 16:59:21 GMT；台北時間：2026-12-29 00:59
  - 摘要：Nvidia could be the surprise 'contrarian' pick of 2027
  - 原文連結：https://www.cnbc.com/2026/12/28/nvidia-may-be-a-coiled-spring-heres-how-mike-khouw-is-trading-it.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-29

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,720 | 點 | TAIFEX Proxy |
| 最高價 | 39,279 | 點 | TAIFEX Proxy |
| 最低價 | 38,301 | 點 | TAIFEX Proxy |
| 收盤價 | 39,062 | 點 | TAIFEX Proxy |
| 漲跌點數 | +1,079 | 點 | TAIFEX Proxy |
| 漲跌幅 | +2.84 | % | TAIFEX Proxy |
| 成交量 | 50,905 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 39,279 / 38,301 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 39,079 | 點 | TAIFEX Proxy |
| 最高價 | 39,303 | 點 | TAIFEX Proxy |
| 最低價 | 38,613 | 點 | TAIFEX Proxy |
| 收盤價 | 38,709 | 點 | TAIFEX Proxy |
| 漲跌點數 | -370 | 點 | TAIFEX Proxy |
| 漲跌幅 | -0.95 | % | TAIFEX Proxy |
| 成交量 | 23,648 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 39,303 / 38,613 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 5,134 | TAIFEX Proxy |
| 外資空方 OI | 107,128 | TAIFEX Proxy |
| 外資多空淨 OI | -101,994 | TAIFEX Proxy |
| 投信多方 OI | 104,900 | TAIFEX Proxy |
| 投信空方 OI | 3,589 | TAIFEX Proxy |
| 投信多空淨 OI | +101,311 | TAIFEX Proxy |
| 自營商多方 OI | 1,467 | TAIFEX Proxy |
| 自營商空方 OI | 5,831 | TAIFEX Proxy |
| 自營商多空淨 OI | -4,364 | TAIFEX Proxy |
| 三大法人合計多方 OI | 111,501 | TAIFEX Proxy |
| 三大法人合計空方 OI | 116,548 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -5,047 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -3,362 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | +2,994 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -1,024 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 105,803 | TAIFEX Proxy |
| 前十大交易人空方 OI | 86,426 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +19,377 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-28→2026-12-29) | +3,355 | TAIFEX Proxy snapshots (2026-12-28) |
- 資料日期：2026-12-29 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-29；多方 OI 105,893；空方 OI 87,184；淨 OI +18,709

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 46,413 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 49,895 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -3,482 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 14,018 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 13,887 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +131 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -3,613 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | +2,994 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | +2,994 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | -997 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | +26 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -1,023 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | -1,485 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | +157 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -114.1 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | +11.7 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 39,062 | TAIFEX Proxy |
| 加權指數價格 | 38,774.44 | twse-proxy |
| 台指期與加權指數價差 | +287.56 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.74 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +287.56 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | -353 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 39,062 | 38,709 | +353 | TAIFEX Proxy |
| 成交量 | 50,905 | 23,648 | +27,257 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-1,392（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 46,413 | 49,895 | -3,482 | 14,018 | 13,887 | +131 | -3,613 | 5,134 | 107,128 | -101,994 | -3,362 | TAIFEX Proxy |
| 投信 | 3,167 | 173 | +2,994 | 0 | 0 | +0 | +2,994 | 104,900 | 3,589 | +101,311 | +2,994 | TAIFEX Proxy |
| 自營商 | 2,076 | 3,073 | -997 | 204 | 178 | +26 | -1,023 | 1,467 | 5,831 | -4,364 | -1,024 | TAIFEX Proxy |
| 三大法人合計 | 51,656 | 53,141 | -1,485 | 14,222 | 14,065 | +157 | -1,642 | 111,501 | 116,548 | -5,047 | -1,392 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 105,803 | TAIFEX Proxy |
| 前十大交易人空方 OI | 86,426 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +19,377 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-28→2026-12-29) | +3,355 | TAIFEX Proxy snapshots (2026-12-28) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 31.72% | TAIFEX Proxy |
| 夜盤漲跌點數 | -370 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +131 | TAIFEX Proxy |
| 流量分類 | 劇本四 | 規則對應 |
| 分類條件 | 夜盤下跌＋外資偏多 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-29 | TAIFEX Proxy |
| 到期月份／到期日 | 202612W5 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-30 08:28:44 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 138,422 | TAIFEX Proxy |
| Call 總未平倉量 OI | 54,699 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-28→2026-12-29) | +24,587 | TAIFEX Proxy snapshot bundle (2026-12-28→2026-12-29) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 179,159 | TAIFEX Proxy |
| Put 總未平倉量 OI | 36,762 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-28→2026-12-29) | +25,578 | TAIFEX Proxy snapshot bundle (2026-12-28→2026-12-29) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 0.77 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.49 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.67 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-28→2026-12-29) | 47.87 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-28→2026-12-29) | 19.56 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 50,540 | TAIFEX Proxy |
| 外資 Call日賣 | 48,572 | TAIFEX Proxy |
| 外資 Call日淨 | +1,968 | TAIFEX Proxy |
| 外資 Put日買 | 78,731 | TAIFEX Proxy |
| 外資 Put日賣 | 78,214 | TAIFEX Proxy |
| 外資 Put日淨 | +517 | TAIFEX Proxy |
| 外資 Call夜買 | 28,648 | TAIFEX Proxy |
| 外資 Call夜賣 | 29,005 | TAIFEX Proxy |
| 外資 Call夜淨 | -357 | TAIFEX Proxy |
| 外資 Put夜買 | 32,811 | TAIFEX Proxy |
| 外資 Put夜賣 | 32,706 | TAIFEX Proxy |
| 外資 Put夜淨 | +105 | TAIFEX Proxy |
| 外資 日盤淨總量 | +1,451 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +2,325 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | +412 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 31,370 | TAIFEX Proxy |
| 自營商 Call日賣 | 29,928 | TAIFEX Proxy |
| 自營商 Call日淨 | +1,442 | TAIFEX Proxy |
| 自營商 Put日買 | 41,484 | TAIFEX Proxy |
| 自營商 Put日賣 | 44,009 | TAIFEX Proxy |
| 自營商 Put日淨 | -2,525 | TAIFEX Proxy |
| 自營商 Call夜買 | 4,577 | TAIFEX Proxy |
| 自營商 Call夜賣 | 6,663 | TAIFEX Proxy |
| 自營商 Call夜淨 | -2,086 | TAIFEX Proxy |
| 自營商 Put夜買 | 4,923 | TAIFEX Proxy |
| 自營商 Put夜賣 | 5,531 | TAIFEX Proxy |
| 自營商 Put夜淨 | -608 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +3,967 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | +3,528 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -1,917 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 39,600 | 4,243 | TAIFEX Proxy |
| Call OI 第2大履約價 | 36,900 | 3,627 | TAIFEX Proxy |
| Call OI 第3大履約價 | 37,200 | 3,621 | TAIFEX Proxy |
| Call OI 最大履約價 | 39,600 | 4,243 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612W5)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 39,600 | 4,243 | 7.76% | TAIFEX Proxy |
| C2 | 36,900 | 3,627 | 6.63% | TAIFEX Proxy |
| C3 | 37,200 | 3,621 | 6.62% | TAIFEX Proxy |
| C4 | 36,800 | 3,616 | 6.61% | TAIFEX Proxy |
| C5 | 39,500 | 3,135 | 5.73% | TAIFEX Proxy |
| C6 | 40,000 | 2,721 | 4.97% | TAIFEX Proxy |
| C7 | 39,000 | 2,132 | 3.9% | TAIFEX Proxy |
| C8 | 37,500 | 2,044 | 3.74% | TAIFEX Proxy |
| C9 | 42,500 | 2,026 | 3.7% | TAIFEX Proxy |
| C10 | 38,800 | 1,891 | 3.46% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 37,000 | 3,379 | TAIFEX Proxy |
| Put OI 第2大履約價 | 36,000 | 2,204 | TAIFEX Proxy |
| Put OI 第3大履約價 | 38,000 | 1,942 | TAIFEX Proxy |
| Put OI 最大履約價 | 37,000 | 3,379 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612W5)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 37,000 | 3,379 | 9.19% | TAIFEX Proxy |
| P2 | 36,000 | 2,204 | 6.0% | TAIFEX Proxy |
| P3 | 38,000 | 1,942 | 5.28% | TAIFEX Proxy |
| P4 | 37,800 | 1,817 | 4.94% | TAIFEX Proxy |
| P5 | 37,500 | 1,642 | 4.47% | TAIFEX Proxy |
| P6 | 35,000 | 1,464 | 3.98% | TAIFEX Proxy |
| P7 | 36,800 | 1,111 | 3.02% | TAIFEX Proxy |
| P8 | 36,500 | 900 | 2.45% | TAIFEX Proxy |
| P9 | 32,400 | 851 | 2.31% | TAIFEX Proxy |
| P10 | 38,500 | 785 | 2.14% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 39,600 (+3,911) | TAIFEX Proxy snapshot bundle (2026-12-28→2026-12-29) |
| Call OI 減少最多的履約價（共同合約） | 41,200 (-43) | TAIFEX Proxy snapshot bundle (2026-12-28→2026-12-29) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 37,000 (+2,486) | TAIFEX Proxy snapshot bundle (2026-12-28→2026-12-29) |
| Put OI 減少最多的履約價（共同合約） | 33,200 (-10) | TAIFEX Proxy snapshot bundle (2026-12-28→2026-12-29) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 39,600 | TAIFEX Proxy |
| 對應到期月份 | 202612W5 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-28→2026-12-29) | +2,700 | TAIFEX Proxy snapshots (2026-12-28) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 37,000 | TAIFEX Proxy |
| 對應到期月份 | 202612W5 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-28→2026-12-29) | +1,000 | TAIFEX Proxy snapshots (2026-12-28) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 39,600.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612W5 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-30 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612W5 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-30 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612W5 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-29 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 38,094.17 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612W5 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-30 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-29 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612W5 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-30 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-29 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612W5 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 54,699 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 54,699 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 36,762 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 36,682 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：34,897.00～42,651.88
- 搜尋步長／計算次數：10.00／321
- 起點／終點 Net GEX：-1,084,133,911.88／14,756,099.98
- 搜尋區間最低／最高 Net GEX：-2,441,141,638.73／14,756,099.98
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-29","chain_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":292,"delta_rows":292},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":256,"delta_rows":256},{"contract_month":"202701F2","expiry":"2027-01-08","chain_rows":210,"delta_rows":210},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：32,958.27～44,590.61
- 搜尋步長／計算次數：10.00／1164
- 起點／終點 Net GEX：-438,539,341.38／406,750,531.60
- 搜尋區間最低／最高 Net GEX：-2,441,146,158.31／8,856,338,027.83
- 正負號交叉次數：1
- 擴大區間診斷 Flip：38,094.17

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 4,517,929,743.55 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 13,189,512,289.89 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 169 | 資料日期：2026-12-29 |
| 正 Net GEX 最大履約價 | 39,600 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 37,800 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：39,600（953,124,212.53 NT$）、39,500（785,082,978.98 NT$）、39,000（574,850,729.19 NT$）、38,800（520,374,436.54 NT$）、37,200（337,452,323.07 NT$）
- 負 Net GEX Top 5：37,800（-263,854,018.50 NT$）、38,000（-226,041,239.10 NT$）、37,000（-168,113,488.36 NT$）、38,700（-121,691,138.22 NT$）、38,250（-119,649,995.64 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-29","gex_date":"2026-12-29","flip_source":"options-gamma-levels","flip_date":"2026-12-29","underlying":38774.44,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":4517929743.554511,"gross_gex_1pct":13189512289.885527,"gamma_diagnostics":{"chain_rows":338,"delta_rows":338,"matched_strike_keys":338,"positive_oi_settlement_eligible":251,"invalid_oi":87,"invalid_settlement":0,"below_intrinsic":13,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":238},"formal_flip_diagnostics":{"search_lower_underlying":34896.99600000001,"search_upper_underlying":42651.884000000005,"step":10,"evaluations":321,"start_net_gex_1pct":-1084133911.876088,"end_net_gex_1pct":14756099.97613561,"min_net_gex_1pct":-2441141638.729177,"max_net_gex_1pct":14756099.97613561,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":38088.274,"upper_underlying":38098.274,"estimated_underlying":38094.17091995752,"lower_net_gex_1pct":-30867711.10545293,"upper_net_gex_1pct":21477769.802895114},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":32958.274,"search_upper_underlying":44590.606,"reference_underlying":38774.44,"step":10,"evaluations":1164,"start_net_gex_1pct":-438539341.3754644,"end_net_gex_1pct":406750531.59655607,"min_net_gex_1pct":-2441146158.309982,"max_net_gex_1pct":8856338027.832817,"zero_crossings":1,"found":true,"selected_crossing_distance":680.2690800424825},"flip_diagnostics":{"search_lower_underlying":34896.99600000001,"search_upper_underlying":42651.884000000005,"step":10,"evaluations":321,"start_net_gex_1pct":-1084133911.876088,"end_net_gex_1pct":14756099.97613561,"min_net_gex_1pct":-2441141638.729177,"max_net_gex_1pct":14756099.97613561,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":38088.274,"upper_underlying":38098.274,"estimated_underlying":38094.17091995752,"lower_net_gex_1pct":-30867711.10545293,"upper_net_gex_1pct":21477769.802895114},"wide_range_flip_diagnostics":{"search_lower_underlying":32958.274,"search_upper_underlying":44590.606,"reference_underlying":38774.44,"step":10,"evaluations":1164,"start_net_gex_1pct":-438539341.3754644,"end_net_gex_1pct":406750531.59655607,"min_net_gex_1pct":-2441146158.309982,"max_net_gex_1pct":8856338027.832817,"zero_crossings":1,"found":true,"selected_crossing_distance":680.2690800424825},"expiry_selection_diagnostics":{"requested_date":"2026-12-29","chain_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":292,"delta_rows":292},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":256,"delta_rows":256},{"contract_month":"202701F2","expiry":"2027-01-08","chain_rows":210,"delta_rows":210},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-245048.43618150475,"net_gex_1pct":-245048.43618150475,"gross_gex_1pct":245048.43618150475,"call_oi":0,"put_oi":851},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-16332.04623408248,"net_gex_1pct":-16332.04623408248,"gross_gex_1pct":16332.04623408248,"call_oi":0,"put_oi":55},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-15930.308316609618,"net_gex_1pct":-15930.308316609618,"gross_gex_1pct":15930.308316609618,"call_oi":0,"put_oi":52},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-10434.491506599397,"net_gex_1pct":-10434.491506599397,"gross_gex_1pct":10434.491506599397,"call_oi":0,"put_oi":33},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-4571.113289644867,"net_gex_1pct":-4571.113289644867,"gross_gex_1pct":4571.113289644867,"call_oi":0,"put_oi":14},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-9782.175720370085,"net_gex_1pct":-9782.175720370085,"gross_gex_1pct":9782.175720370085,"call_oi":0,"put_oi":29},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-78098.56997149483,"net_gex_1pct":-78098.56997149483,"gross_gex_1pct":78098.56997149483,"call_oi":0,"put_oi":224},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-17306.75071705164,"net_gex_1pct":-17306.75071705164,"gross_gex_1pct":17306.75071705164,"call_oi":0,"put_oi":48},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-6715.148567511066,"net_gex_1pct":-6715.148567511066,"gross_gex_1pct":6715.148567511066,"call_oi":0,"put_oi":18},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-20020.808925742265,"net_gex_1pct":-20020.808925742265,"gross_gex_1pct":20020.808925742265,"call_oi":0,"put_oi":31},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-20062.31828596867,"net_gex_1pct":-20062.31828596867,"gross_gex_1pct":20062.31828596867,"call_oi":0,"put_oi":30},{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-94923.33635568758,"net_gex_1pct":-94923.33635568758,"gross_gex_1pct":94923.33635568758,"call_oi":0,"put_oi":137},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-15084.35095410555,"net_gex_1pct":-15084.35095410555,"gross_gex_1pct":15084.35095410555,"call_oi":0,"put_oi":21},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-35766.470842351024,"net_gex_1pct":-35766.470842351024,"gross_gex_1pct":35766.470842351024,"call_oi":0,"put_oi":48},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-20883.804849530065,"net_gex_1pct":-20883.804849530065,"gross_gex_1pct":20883.804849530065,"call_oi":0,"put_oi":27},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-21692.8025314669,"net_gex_1pct":-21692.8025314669,"gross_gex_1pct":21692.8025314669,"call_oi":0,"put_oi":27},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-560588.4787319258,"net_gex_1pct":-560588.4787319258,"gross_gex_1pct":560588.4787319258,"call_oi":0,"put_oi":501},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-55855.07316598485,"net_gex_1pct":-55855.07316598485,"gross_gex_1pct":55855.07316598485,"call_oi":0,"put_oi":48},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-190137.1599462115,"net_gex_1pct":-190137.1599462115,"gross_gex_1pct":190137.1599462115,"call_oi":0,"put_oi":157},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-79469.31817227755,"net_gex_1pct":-79469.31817227755,"gross_gex_1pct":79469.31817227755,"call_oi":0,"put_oi":63},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-106511.56259130128,"net_gex_1pct":-106511.56259130128,"gross_gex_1pct":106511.56259130128,"call_oi":0,"put_oi":81},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-275687.95074110094,"net_gex_1pct":-275687.95074110094,"gross_gex_1pct":275687.95074110094,"call_oi":0,"put_oi":164},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-250976.18863659253,"net_gex_1pct":-250976.18863659253,"gross_gex_1pct":250976.18863659253,"call_oi":0,"put_oi":143},{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-199920.46534827803,"net_gex_1pct":-199920.46534827803,"gross_gex_1pct":199920.46534827803,"call_oi":0,"put_oi":109},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-315862.814295376,"net_gex_1pct":-315862.814295376,"gross_gex_1pct":315862.814295376,"call_oi":0,"put_oi":141},{"strike":34900.0,"call_gex_1pct":0.0,"put_gex_1pct":-265023.8407668449,"net_gex_1pct":-265023.8407668449,"gross_gex_1pct":265023.8407668449,"call_oi":0,"put_oi":113},{"strike":35000.0,"call_gex_1pct":0.0,"put_gex_1pct":-4077012.761608324,"net_gex_1pct":-4077012.761608324,"gross_gex_1pct":4077012.761608324,"call_oi":0,"put_oi":1464},{"strike":35050.0,"call_gex_1pct":0.0,"put_gex_1pct":-279493.38630748965,"net_gex_1pct":-279493.38630748965,"gross_gex_1pct":279493.38630748965,"call_oi":0,"put_oi":98},{"strike":35100.0,"call_gex_1pct":35048.90841098724,"put_gex_1pct":-572629.3076554716,"net_gex_1pct":-537580.3992444844,"gross_gex_1pct":607678.2160664588,"call_oi":1,"put_oi":196},{"strike":35150.0,"call_gex_1pct":0.0,"put_gex_1pct":-431105.0116940302,"net_gex_1pct":-431105.0116940302,"gross_gex_1pct":431105.0116940302,"call_oi":0,"put_oi":144},{"strike":35200.0,"call_gex_1pct":0.0,"put_gex_1pct":-623187.3140757908,"net_gex_1pct":-623187.3140757908,"gross_gex_1pct":623187.3140757908,"call_oi":0,"put_oi":183},{"strike":35250.0,"call_gex_1pct":0.0,"put_gex_1pct":-272331.9602056874,"net_gex_1pct":-272331.9602056874,"gross_gex_1pct":272331.9602056874,"call_oi":0,"put_oi":78},{"strike":35300.0,"call_gex_1pct":0.0,"put_gex_1pct":-726905.8417314184,"net_gex_1pct":-726905.8417314184,"gross_gex_1pct":726905.8417314184,"call_oi":0,"put_oi":203},{"strike":35350.0,"call_gex_1pct":0.0,"put_gex_1pct":-96386.10166770684,"net_gex_1pct":-96386.10166770684,"gross_gex_1pct":96386.10166770684,"call_oi":0,"put_oi":24},{"strike":35400.0,"call_gex_1pct":0.0,"put_gex_1pct":-498683.2712177004,"net_gex_1pct":-498683.2712177004,"gross_gex_1pct":498683.2712177004,"call_oi":0,"put_oi":121},{"strike":35450.0,"call_gex_1pct":0.0,"put_gex_1pct":-182922.76053000402,"net_gex_1pct":-182922.76053000402,"gross_gex_1pct":182922.76053000402,"call_oi":0,"put_oi":40},{"strike":35500.0,"call_gex_1pct":0.0,"put_gex_1pct":-2254041.0820572963,"net_gex_1pct":-2254041.0820572963,"gross_gex_1pct":2254041.0820572963,"call_oi":0,"put_oi":480},{"strike":35550.0,"call_gex_1pct":0.0,"put_gex_1pct":-178483.2760488723,"net_gex_1pct":-178483.2760488723,"gross_gex_1pct":178483.2760488723,"call_oi":0,"put_oi":37},{"strike":35600.0,"call_gex_1pct":0.0,"put_gex_1pct":-406492.24106203753,"net_gex_1pct":-406492.24106203753,"gross_gex_1pct":406492.24106203753,"call_oi":0,"put_oi":82},{"strike":35650.0,"call_gex_1pct":0.0,"put_gex_1pct":-256565.43425845055,"net_gex_1pct":-256565.43425845055,"gross_gex_1pct":256565.43425845055,"call_oi":0,"put_oi":47},{"strike":35700.0,"call_gex_1pct":44806.54152758719,"put_gex_1pct":-1407983.5618459487,"net_gex_1pct":-1363177.0203183615,"gross_gex_1pct":1452790.103373536,"call_oi":1,"put_oi":223},{"strike":35750.0,"call_gex_1pct":0.0,"put_gex_1pct":-553608.2968406281,"net_gex_1pct":-553608.2968406281,"gross_gex_1pct":553608.2968406281,"call_oi":0,"put_oi":81},{"strike":35800.0,"call_gex_1pct":234265.4524537189,"put_gex_1pct":-1069912.4178691956,"net_gex_1pct":-835646.9654154767,"gross_gex_1pct":1304177.8703229146,"call_oi":5,"put_oi":139},{"strike":35850.0,"call_gex_1pct":0.0,"put_gex_1pct":-362951.1687809092,"net_gex_1pct":-362951.1687809092,"gross_gex_1pct":362951.1687809092,"call_oi":0,"put_oi":44},{"strike":35900.0,"call_gex_1pct":98107.74245706401,"put_gex_1pct":-864330.5032263924,"net_gex_1pct":-766222.7607693285,"gross_gex_1pct":962438.2456834564,"call_oi":2,"put_oi":98},{"strike":35950.0,"call_gex_1pct":0.0,"put_gex_1pct":-933890.8589630325,"net_gex_1pct":-933890.8589630325,"gross_gex_1pct":933890.8589630325,"call_oi":0,"put_oi":96},{"strike":36000.0,"call_gex_1pct":51425.80215617551,"put_gex_1pct":-23479484.352284808,"net_gex_1pct":-23428058.55012863,"gross_gex_1pct":23530910.154440984,"call_oi":1,"put_oi":2204},{"strike":36050.0,"call_gex_1pct":0.0,"put_gex_1pct":-1886238.6705431321,"net_gex_1pct":-1886238.6705431321,"gross_gex_1pct":1886238.6705431321,"call_oi":0,"put_oi":167},{"strike":36100.0,"call_gex_1pct":0.0,"put_gex_1pct":-1627081.8109001103,"net_gex_1pct":-1627081.8109001103,"gross_gex_1pct":1627081.8109001103,"call_oi":0,"put_oi":136},{"strike":36150.0,"call_gex_1pct":55347.858078571924,"put_gex_1pct":-1177583.9019236872,"net_gex_1pct":-1122236.0438451152,"gross_gex_1pct":1232931.7600022592,"call_oi":1,"put_oi":93},{"strike":36200.0,"call_gex_1pct":283818.56347692024,"put_gex_1pct":-3544445.5935471496,"net_gex_1pct":-3260627.0300702294,"gross_gex_1pct":3828264.1570240697,"call_oi":5,"put_oi":253},{"strike":36250.0,"call_gex_1pct":0.0,"put_gex_1pct":-1230446.8019856361,"net_gex_1pct":-1230446.8019856361,"gross_gex_1pct":1230446.8019856361,"call_oi":0,"put_oi":80},{"strike":36300.0,"call_gex_1pct":0.0,"put_gex_1pct":-8676485.461437384,"net_gex_1pct":-8676485.461437384,"gross_gex_1pct":8676485.461437384,"call_oi":0,"put_oi":517},{"strike":36350.0,"call_gex_1pct":0.0,"put_gex_1pct":-2496393.221947354,"net_gex_1pct":-2496393.221947354,"gross_gex_1pct":2496393.221947354,"call_oi":0,"put_oi":137},{"strike":36400.0,"call_gex_1pct":0.0,"put_gex_1pct":-7173703.701395919,"net_gex_1pct":-7173703.701395919,"gross_gex_1pct":7173703.701395919,"call_oi":0,"put_oi":359},{"strike":36450.0,"call_gex_1pct":324072.5776625208,"put_gex_1pct":-2548662.551367427,"net_gex_1pct":-2224589.973704906,"gross_gex_1pct":2872735.1290299483,"call_oi":5,"put_oi":117},{"strike":36500.0,"call_gex_1pct":666487.6454657621,"put_gex_1pct":-21505369.225226466,"net_gex_1pct":-20838881.579760704,"gross_gex_1pct":22171856.870692227,"call_oi":10,"put_oi":900},{"strike":36550.0,"call_gex_1pct":137138.73124045954,"put_gex_1pct":-4455013.6461320985,"net_gex_1pct":-4317874.914891639,"gross_gex_1pct":4592152.377372558,"call_oi":2,"put_oi":171},{"strike":36600.0,"call_gex_1pct":145180.5095635357,"put_gex_1pct":-15971900.937445262,"net_gex_1pct":-15826720.427881727,"gross_gex_1pct":16117081.447008798,"call_oi":2,"put_oi":565},{"strike":36650.0,"call_gex_1pct":1718486.6085060027,"put_gex_1pct":-2838960.373153782,"net_gex_1pct":-1120473.7646477793,"gross_gex_1pct":4557446.981659785,"call_oi":23,"put_oi":96},{"strike":36700.0,"call_gex_1pct":153895.72986727336,"put_gex_1pct":-8759932.21548925,"net_gex_1pct":-8606036.485621976,"gross_gex_1pct":8913827.945356524,"call_oi":2,"put_oi":270},{"strike":36750.0,"call_gex_1pct":3964544.4787005894,"put_gex_1pct":-11808941.531638611,"net_gex_1pct":-7844397.052938022,"gross_gex_1pct":15773486.0103392,"call_oi":50,"put_oi":336},{"strike":36800.0,"call_gex_1pct":295622688.99927664,"put_gex_1pct":-42152132.57313196,"net_gex_1pct":253470556.42614466,"gross_gex_1pct":337774821.5724086,"call_oi":3616,"put_oi":1111},{"strike":36850.0,"call_gex_1pct":5819898.848751471,"put_gex_1pct":-6626440.01482215,"net_gex_1pct":-806541.1660706783,"gross_gex_1pct":12446338.863573622,"call_oi":69,"put_oi":165},{"strike":36900.0,"call_gex_1pct":315830662.6022427,"put_gex_1pct":-26879166.21774139,"net_gex_1pct":288951496.38450134,"gross_gex_1pct":342709828.8199841,"call_oi":3627,"put_oi":619},{"strike":36950.0,"call_gex_1pct":1259423.7250140018,"put_gex_1pct":-14762539.629790323,"net_gex_1pct":-13503115.904776322,"gross_gex_1pct":16021963.354804324,"call_oi":14,"put_oi":303},{"strike":37000.0,"call_gex_1pct":6975144.4925328735,"put_gex_1pct":-175088632.8484468,"net_gex_1pct":-168113488.3559139,"gross_gex_1pct":182063777.34097967,"call_oi":75,"put_oi":3379},{"strike":37050.0,"call_gex_1pct":1539523.8923634405,"put_gex_1pct":-16931815.39151299,"net_gex_1pct":-15392291.49914955,"gross_gex_1pct":18471339.28387643,"call_oi":16,"put_oi":292},{"strike":37100.0,"call_gex_1pct":2689971.5729424595,"put_gex_1pct":-21017494.32338628,"net_gex_1pct":-18327522.750443824,"gross_gex_1pct":23707465.89632874,"call_oi":27,"put_oi":342},{"strike":37150.0,"call_gex_1pct":2271354.646935842,"put_gex_1pct":-12614930.264820525,"net_gex_1pct":-10343575.617884684,"gross_gex_1pct":14886284.911756366,"call_oi":22,"put_oi":191},{"strike":37200.0,"call_gex_1pct":393027417.4110781,"put_gex_1pct":-55575094.339321956,"net_gex_1pct":337452323.0717561,"gross_gex_1pct":448602511.75040007,"call_oi":3621,"put_oi":775},{"strike":37250.0,"call_gex_1pct":3377625.106590624,"put_gex_1pct":-7211915.518523834,"net_gex_1pct":-3834290.4119332097,"gross_gex_1pct":10589540.625114458,"call_oi":30,"put_oi":95},{"strike":37300.0,"call_gex_1pct":145650674.24845976,"put_gex_1pct":-34701455.62979976,"net_gex_1pct":110949218.61866,"gross_gex_1pct":180352129.8782595,"call_oi":1246,"put_oi":415},{"strike":37350.0,"call_gex_1pct":4980978.228187911,"put_gex_1pct":-17809237.833099857,"net_gex_1pct":-12828259.604911946,"gross_gex_1pct":22790216.06128777,"call_oi":41,"put_oi":198},{"strike":37400.0,"call_gex_1pct":6319678.853798119,"put_gex_1pct":-50231858.79805298,"net_gex_1pct":-43912179.94425486,"gross_gex_1pct":56551537.6518511,"call_oi":50,"put_oi":513},{"strike":37450.0,"call_gex_1pct":5557231.560840992,"put_gex_1pct":-18242269.68988219,"net_gex_1pct":-12685038.129041197,"gross_gex_1pct":23799501.250723183,"call_oi":42,"put_oi":172},{"strike":37500.0,"call_gex_1pct":281753568.2941065,"put_gex_1pct":-187019470.3274108,"net_gex_1pct":94734097.9666957,"gross_gex_1pct":468773038.6215173,"call_oi":2044,"put_oi":1642},{"strike":37550.0,"call_gex_1pct":9489469.705889774,"put_gex_1pct":-16318632.315313514,"net_gex_1pct":-6829162.60942374,"gross_gex_1pct":25808102.021203287,"call_oi":66,"put_oi":132},{"strike":37600.0,"call_gex_1pct":26429327.94007939,"put_gex_1pct":-58370291.64940501,"net_gex_1pct":-31940963.70932562,"gross_gex_1pct":84799619.5894844,"call_oi":176,"put_oi":440},{"strike":37650.0,"call_gex_1pct":12564480.4090957,"put_gex_1pct":-32384158.537540983,"net_gex_1pct":-19819678.128445283,"gross_gex_1pct":44948638.946636684,"call_oi":80,"put_oi":226},{"strike":37700.0,"call_gex_1pct":70214648.9632012,"put_gex_1pct":-84486137.20775363,"net_gex_1pct":-14271488.244552433,"gross_gex_1pct":154700786.17095482,"call_oi":428,"put_oi":547},{"strike":37750.0,"call_gex_1pct":17777091.739733376,"put_gex_1pct":-42716231.35225669,"net_gex_1pct":-24939139.612523317,"gross_gex_1pct":60493323.09199007,"call_oi":104,"put_oi":260},{"strike":37800.0,"call_gex_1pct":58066200.77206372,"put_gex_1pct":-321920219.26799256,"net_gex_1pct":-263854018.49592882,"gross_gex_1pct":379986420.0400563,"call_oi":324,"put_oi":1817},{"strike":37850.0,"call_gex_1pct":14919051.776815834,"put_gex_1pct":-54786698.290786386,"net_gex_1pct":-39867646.513970554,"gross_gex_1pct":69705750.06760222,"call_oi":80,"put_oi":289},{"strike":37900.0,"call_gex_1pct":46646119.712469175,"put_gex_1pct":-106619375.66686082,"net_gex_1pct":-59973255.95439164,"gross_gex_1pct":153265495.37932998,"call_oi":238,"put_oi":526},{"strike":37950.0,"call_gex_1pct":18139438.215231147,"put_gex_1pct":-50092314.64998702,"net_gex_1pct":-31952876.434755873,"gross_gex_1pct":68231752.86521816,"call_oi":89,"put_oi":232},{"strike":38000.0,"call_gex_1pct":219951540.69766352,"put_gex_1pct":-445992779.79691535,"net_gex_1pct":-226041239.09925184,"gross_gex_1pct":665944320.4945788,"call_oi":1024,"put_oi":1942},{"strike":38050.0,"call_gex_1pct":22864888.577901226,"put_gex_1pct":-128127601.75588961,"net_gex_1pct":-105262713.17798838,"gross_gex_1pct":150992490.33379084,"call_oi":104,"put_oi":526},{"strike":38100.0,"call_gex_1pct":47733065.26340723,"put_gex_1pct":-79059239.9413732,"net_gex_1pct":-31326174.67796597,"gross_gex_1pct":126792305.20478043,"call_oi":211,"put_oi":307},{"strike":38150.0,"call_gex_1pct":58072791.489157915,"put_gex_1pct":-35657055.15768169,"net_gex_1pct":22415736.331476226,"gross_gex_1pct":93729846.6468396,"call_oi":243,"put_oi":131},{"strike":38200.0,"call_gex_1pct":85958303.56697728,"put_gex_1pct":-168739079.9002972,"net_gex_1pct":-82780776.33331992,"gross_gex_1pct":254697383.4672745,"call_oi":343,"put_oi":588},{"strike":38250.0,"call_gex_1pct":29635283.715752173,"put_gex_1pct":-149285279.35720226,"net_gex_1pct":-119649995.64145009,"gross_gex_1pct":178920563.07295445,"call_oi":115,"put_oi":497},{"strike":38300.0,"call_gex_1pct":93476619.21206099,"put_gex_1pct":-118933504.11298883,"net_gex_1pct":-25456884.90092784,"gross_gex_1pct":212410123.32504982,"call_oi":353,"put_oi":377},{"strike":38350.0,"call_gex_1pct":24483667.009491753,"put_gex_1pct":-41528759.83531574,"net_gex_1pct":-17045092.82582399,"gross_gex_1pct":66012426.84480749,"call_oi":89,"put_oi":127},{"strike":38400.0,"call_gex_1pct":87988148.32970321,"put_gex_1pct":-83734139.23842718,"net_gex_1pct":4254009.091276035,"gross_gex_1pct":171722287.56813037,"call_oi":304,"put_oi":246},{"strike":38450.0,"call_gex_1pct":29323200.80978668,"put_gex_1pct":-44940800.37330443,"net_gex_1pct":-15617599.563517746,"gross_gex_1pct":74264001.1830911,"call_oi":101,"put_oi":125},{"strike":38500.0,"call_gex_1pct":254135552.3032585,"put_gex_1pct":-287726103.79730463,"net_gex_1pct":-33590551.49404612,"gross_gex_1pct":541861656.1005632,"call_oi":820,"put_oi":785},{"strike":38550.0,"call_gex_1pct":29660596.7951764,"put_gex_1pct":-58413235.38055076,"net_gex_1pct":-28752638.585374355,"gross_gex_1pct":88073832.17572716,"call_oi":98,"put_oi":155},{"strike":38600.0,"call_gex_1pct":135925352.35218388,"put_gex_1pct":-154673503.28707588,"net_gex_1pct":-18748150.934892,"gross_gex_1pct":290598855.63925976,"call_oi":421,"put_oi":394},{"strike":38650.0,"call_gex_1pct":80633522.77137384,"put_gex_1pct":-51063187.980668604,"net_gex_1pct":29570334.790705234,"gross_gex_1pct":131696710.75204244,"call_oi":246,"put_oi":129},{"strike":38700.0,"call_gex_1pct":168530959.15669772,"put_gex_1pct":-290222097.37387437,"net_gex_1pct":-121691138.21717665,"gross_gex_1pct":458753056.53057206,"call_oi":505,"put_oi":720},{"strike":38750.0,"call_gex_1pct":95703935.36399025,"put_gex_1pct":-50592381.932035744,"net_gex_1pct":45111553.4319545,"gross_gex_1pct":146296317.296026,"call_oi":284,"put_oi":119},{"strike":38800.0,"call_gex_1pct":652784361.2482661,"put_gex_1pct":-132409924.70648113,"net_gex_1pct":520374436.541785,"gross_gex_1pct":785194285.9547472,"call_oi":1891,"put_oi":321},{"strike":38850.0,"call_gex_1pct":71295278.1842141,"put_gex_1pct":-49974728.23238072,"net_gex_1pct":21320549.951833382,"gross_gex_1pct":121270006.41659482,"call_oi":214,"put_oi":121},{"strike":38900.0,"call_gex_1pct":226789844.82742175,"put_gex_1pct":-101240294.87297533,"net_gex_1pct":125549549.95444642,"gross_gex_1pct":328030139.7003971,"call_oi":661,"put_oi":244},{"strike":38950.0,"call_gex_1pct":94110711.07026166,"put_gex_1pct":-28713324.66028167,"net_gex_1pct":65397386.409979984,"gross_gex_1pct":122824035.73054333,"call_oi":274,"put_oi":67},{"strike":39000.0,"call_gex_1pct":724573284.3808763,"put_gex_1pct":-149722555.19489703,"net_gex_1pct":574850729.1859792,"gross_gex_1pct":874295839.5757734,"call_oi":2132,"put_oi":363},{"strike":39050.0,"call_gex_1pct":132203730.58334874,"put_gex_1pct":-14369215.721577344,"net_gex_1pct":117834514.86177139,"gross_gex_1pct":146572946.30492607,"call_oi":390,"put_oi":35},{"strike":39100.0,"call_gex_1pct":163823740.22885498,"put_gex_1pct":-19567606.59630847,"net_gex_1pct":144256133.6325465,"gross_gex_1pct":183391346.82516345,"call_oi":493,"put_oi":48},{"strike":39150.0,"call_gex_1pct":73235589.89857478,"put_gex_1pct":-8811621.969390461,"net_gex_1pct":64423967.929184325,"gross_gex_1pct":82047211.86796525,"call_oi":222,"put_oi":22},{"strike":39200.0,"call_gex_1pct":186048886.95408913,"put_gex_1pct":-19381508.183018424,"net_gex_1pct":166667378.77107072,"gross_gex_1pct":205430395.13710755,"call_oi":581,"put_oi":50},{"strike":39250.0,"call_gex_1pct":129186699.41146103,"put_gex_1pct":-4790229.214825718,"net_gex_1pct":124396470.1966353,"gross_gex_1pct":133976928.62628675,"call_oi":414,"put_oi":13},{"strike":39300.0,"call_gex_1pct":173931338.9843067,"put_gex_1pct":-3815081.3319357415,"net_gex_1pct":170116257.65237096,"gross_gex_1pct":177746420.31624243,"call_oi":572,"put_oi":11},{"strike":39350.0,"call_gex_1pct":41466858.864660926,"put_gex_1pct":-2243506.474488079,"net_gex_1pct":39223352.39017285,"gross_gex_1pct":43710365.339149006,"call_oi":143,"put_oi":7},{"strike":39400.0,"call_gex_1pct":109390262.35498808,"put_gex_1pct":-6549816.62897691,"net_gex_1pct":102840445.72601117,"gross_gex_1pct":115940078.983965,"call_oi":393,"put_oi":23},{"strike":39450.0,"call_gex_1pct":52985413.46947247,"put_gex_1pct":-4848810.8058134,"net_gex_1pct":48136602.663659066,"gross_gex_1pct":57834224.27528587,"call_oi":199,"put_oi":20},{"strike":39500.0,"call_gex_1pct":793026519.6497092,"put_gex_1pct":-7943540.673899541,"net_gex_1pct":785082978.9758097,"gross_gex_1pct":800970060.3236088,"call_oi":3135,"put_oi":44},{"strike":39550.0,"call_gex_1pct":52109649.03974679,"put_gex_1pct":0.0,"net_gex_1pct":52109649.03974679,"gross_gex_1pct":52109649.03974679,"call_oi":218,"put_oi":0},{"strike":39600.0,"call_gex_1pct":953124212.5284859,"put_gex_1pct":0.0,"net_gex_1pct":953124212.5284859,"gross_gex_1pct":953124212.5284859,"call_oi":4243,"put_oi":0},{"strike":39650.0,"call_gex_1pct":53396928.36937529,"put_gex_1pct":0.0,"net_gex_1pct":53396928.36937529,"gross_gex_1pct":53396928.36937529,"call_oi":254,"put_oi":0},{"strike":39700.0,"call_gex_1pct":120787772.98714224,"put_gex_1pct":0.0,"net_gex_1pct":120787772.98714224,"gross_gex_1pct":120787772.98714224,"call_oi":618,"put_oi":0},{"strike":39750.0,"call_gex_1pct":19155925.93362932,"put_gex_1pct":0.0,"net_gex_1pct":19155925.93362932,"gross_gex_1pct":19155925.93362932,"call_oi":106,"put_oi":0},{"strike":39800.0,"call_gex_1pct":112789567.28710867,"put_gex_1pct":0.0,"net_gex_1pct":112789567.28710867,"gross_gex_1pct":112789567.28710867,"call_oi":678,"put_oi":0},{"strike":39850.0,"call_gex_1pct":21692136.002062082,"put_gex_1pct":0.0,"net_gex_1pct":21692136.002062082,"gross_gex_1pct":21692136.002062082,"call_oi":142,"put_oi":0},{"strike":39900.0,"call_gex_1pct":92426338.42190458,"put_gex_1pct":0.0,"net_gex_1pct":92426338.42190458,"gross_gex_1pct":92426338.42190458,"call_oi":665,"put_oi":0},{"strike":39950.0,"call_gex_1pct":25577828.218114395,"put_gex_1pct":0.0,"net_gex_1pct":25577828.218114395,"gross_gex_1pct":25577828.218114395,"call_oi":201,"put_oi":0},{"strike":40000.0,"call_gex_1pct":312044184.2611152,"put_gex_1pct":0.0,"net_gex_1pct":312044184.2611152,"gross_gex_1pct":312044184.2611152,"call_oi":2721,"put_oi":0},{"strike":40050.0,"call_gex_1pct":11207235.867216056,"put_gex_1pct":0.0,"net_gex_1pct":11207235.867216056,"gross_gex_1pct":11207235.867216056,"call_oi":109,"put_oi":0},{"strike":40100.0,"call_gex_1pct":48432153.779213145,"put_gex_1pct":0.0,"net_gex_1pct":48432153.779213145,"gross_gex_1pct":48432153.779213145,"call_oi":520,"put_oi":0},{"strike":40150.0,"call_gex_1pct":17710148.85224912,"put_gex_1pct":0.0,"net_gex_1pct":17710148.85224912,"gross_gex_1pct":17710148.85224912,"call_oi":212,"put_oi":0},{"strike":40200.0,"call_gex_1pct":26428517.089770317,"put_gex_1pct":0.0,"net_gex_1pct":26428517.089770317,"gross_gex_1pct":26428517.089770317,"call_oi":376,"put_oi":0},{"strike":40250.0,"call_gex_1pct":7455336.891614473,"put_gex_1pct":0.0,"net_gex_1pct":7455336.891614473,"gross_gex_1pct":7455336.891614473,"call_oi":118,"put_oi":0},{"strike":40300.0,"call_gex_1pct":24618691.43844157,"put_gex_1pct":0.0,"net_gex_1pct":24618691.43844157,"gross_gex_1pct":24618691.43844157,"call_oi":421,"put_oi":0},{"strike":40350.0,"call_gex_1pct":2605713.057475997,"put_gex_1pct":0.0,"net_gex_1pct":2605713.057475997,"gross_gex_1pct":2605713.057475997,"call_oi":50,"put_oi":0},{"strike":40400.0,"call_gex_1pct":4436642.037358056,"put_gex_1pct":0.0,"net_gex_1pct":4436642.037358056,"gross_gex_1pct":4436642.037358056,"call_oi":96,"put_oi":0},{"strike":40450.0,"call_gex_1pct":5446391.892409013,"put_gex_1pct":0.0,"net_gex_1pct":5446391.892409013,"gross_gex_1pct":5446391.892409013,"call_oi":128,"put_oi":0},{"strike":40500.0,"call_gex_1pct":27150113.731146514,"put_gex_1pct":0.0,"net_gex_1pct":27150113.731146514,"gross_gex_1pct":27150113.731146514,"call_oi":703,"put_oi":0},{"strike":40550.0,"call_gex_1pct":888796.2312258492,"put_gex_1pct":0.0,"net_gex_1pct":888796.2312258492,"gross_gex_1pct":888796.2312258492,"call_oi":27,"put_oi":0},{"strike":40600.0,"call_gex_1pct":11073522.966737116,"put_gex_1pct":0.0,"net_gex_1pct":11073522.966737116,"gross_gex_1pct":11073522.966737116,"call_oi":356,"put_oi":0},{"strike":40650.0,"call_gex_1pct":576486.294239579,"put_gex_1pct":0.0,"net_gex_1pct":576486.294239579,"gross_gex_1pct":576486.294239579,"call_oi":21,"put_oi":0},{"strike":40700.0,"call_gex_1pct":3920024.7223811015,"put_gex_1pct":0.0,"net_gex_1pct":3920024.7223811015,"gross_gex_1pct":3920024.7223811015,"call_oi":161,"put_oi":0},{"strike":40800.0,"call_gex_1pct":19312316.60576111,"put_gex_1pct":0.0,"net_gex_1pct":19312316.60576111,"gross_gex_1pct":19312316.60576111,"call_oi":876,"put_oi":0},{"strike":40900.0,"call_gex_1pct":1349018.182871715,"put_gex_1pct":0.0,"net_gex_1pct":1349018.182871715,"gross_gex_1pct":1349018.182871715,"call_oi":75,"put_oi":0},{"strike":41000.0,"call_gex_1pct":19619322.424586985,"put_gex_1pct":0.0,"net_gex_1pct":19619322.424586985,"gross_gex_1pct":19619322.424586985,"call_oi":1392,"put_oi":0},{"strike":41100.0,"call_gex_1pct":590464.8710931769,"put_gex_1pct":0.0,"net_gex_1pct":590464.8710931769,"gross_gex_1pct":590464.8710931769,"call_oi":49,"put_oi":0},{"strike":41200.0,"call_gex_1pct":2075078.5413568083,"put_gex_1pct":0.0,"net_gex_1pct":2075078.5413568083,"gross_gex_1pct":2075078.5413568083,"call_oi":217,"put_oi":0},{"strike":41300.0,"call_gex_1pct":1010053.6654168752,"put_gex_1pct":0.0,"net_gex_1pct":1010053.6654168752,"gross_gex_1pct":1010053.6654168752,"call_oi":130,"put_oi":0},{"strike":41400.0,"call_gex_1pct":610413.195403021,"put_gex_1pct":0.0,"net_gex_1pct":610413.195403021,"gross_gex_1pct":610413.195403021,"call_oi":101,"put_oi":0},{"strike":41500.0,"call_gex_1pct":4296692.259033779,"put_gex_1pct":0.0,"net_gex_1pct":4296692.259033779,"gross_gex_1pct":4296692.259033779,"call_oi":853,"put_oi":0},{"strike":41600.0,"call_gex_1pct":441015.51494847005,"put_gex_1pct":0.0,"net_gex_1pct":441015.51494847005,"gross_gex_1pct":441015.51494847005,"call_oi":108,"put_oi":0},{"strike":41700.0,"call_gex_1pct":447788.0514139395,"put_gex_1pct":0.0,"net_gex_1pct":447788.0514139395,"gross_gex_1pct":447788.0514139395,"call_oi":116,"put_oi":0},{"strike":41800.0,"call_gex_1pct":311462.4426018069,"put_gex_1pct":0.0,"net_gex_1pct":311462.4426018069,"gross_gex_1pct":311462.4426018069,"call_oi":104,"put_oi":0},{"strike":41900.0,"call_gex_1pct":167598.65094309693,"put_gex_1pct":0.0,"net_gex_1pct":167598.65094309693,"gross_gex_1pct":167598.65094309693,"call_oi":59,"put_oi":0},{"strike":42000.0,"call_gex_1pct":1701094.4895152298,"put_gex_1pct":0.0,"net_gex_1pct":1701094.4895152298,"gross_gex_1pct":1701094.4895152298,"call_oi":840,"put_oi":0},{"strike":42100.0,"call_gex_1pct":53938.54847408228,"put_gex_1pct":0.0,"net_gex_1pct":53938.54847408228,"gross_gex_1pct":53938.54847408228,"call_oi":28,"put_oi":0},{"strike":42200.0,"call_gex_1pct":8863.081350424474,"put_gex_1pct":0.0,"net_gex_1pct":8863.081350424474,"gross_gex_1pct":8863.081350424474,"call_oi":8,"put_oi":0},{"strike":42300.0,"call_gex_1pct":106690.61980231624,"put_gex_1pct":0.0,"net_gex_1pct":106690.61980231624,"gross_gex_1pct":106690.61980231624,"call_oi":101,"put_oi":0},{"strike":42400.0,"call_gex_1pct":3025.7443053326133,"put_gex_1pct":0.0,"net_gex_1pct":3025.7443053326133,"gross_gex_1pct":3025.7443053326133,"call_oi":3,"put_oi":0},{"strike":42500.0,"call_gex_1pct":1953530.8621198807,"put_gex_1pct":0.0,"net_gex_1pct":1953530.8621198807,"gross_gex_1pct":1953530.8621198807,"call_oi":2026,"put_oi":0},{"strike":42600.0,"call_gex_1pct":29534.84897945583,"put_gex_1pct":0.0,"net_gex_1pct":29534.84897945583,"gross_gex_1pct":29534.84897945583,"call_oi":32,"put_oi":0},{"strike":42700.0,"call_gex_1pct":12382.930200504588,"put_gex_1pct":0.0,"net_gex_1pct":12382.930200504588,"gross_gex_1pct":12382.930200504588,"call_oi":14,"put_oi":0},{"strike":42800.0,"call_gex_1pct":5939.985255404045,"put_gex_1pct":0.0,"net_gex_1pct":5939.985255404045,"gross_gex_1pct":5939.985255404045,"call_oi":7,"put_oi":0},{"strike":42900.0,"call_gex_1pct":10594.499570167665,"put_gex_1pct":0.0,"net_gex_1pct":10594.499570167665,"gross_gex_1pct":10594.499570167665,"call_oi":13,"put_oi":0},{"strike":43000.0,"call_gex_1pct":36039.66203414534,"put_gex_1pct":0.0,"net_gex_1pct":36039.66203414534,"gross_gex_1pct":36039.66203414534,"call_oi":46,"put_oi":0},{"strike":43100.0,"call_gex_1pct":4523.510780810418,"put_gex_1pct":0.0,"net_gex_1pct":4523.510780810418,"gross_gex_1pct":4523.510780810418,"call_oi":6,"put_oi":0},{"strike":43200.0,"call_gex_1pct":1452.2877777295453,"put_gex_1pct":0.0,"net_gex_1pct":1452.2877777295453,"gross_gex_1pct":1452.2877777295453,"call_oi":2,"put_oi":0},{"strike":43300.0,"call_gex_1pct":7700.0373665008565,"put_gex_1pct":0.0,"net_gex_1pct":7700.0373665008565,"gross_gex_1pct":7700.0373665008565,"call_oi":11,"put_oi":0},{"strike":43400.0,"call_gex_1pct":9455.147212387956,"put_gex_1pct":0.0,"net_gex_1pct":9455.147212387956,"gross_gex_1pct":9455.147212387956,"call_oi":14,"put_oi":0},{"strike":43500.0,"call_gex_1pct":726461.7673219152,"put_gex_1pct":0.0,"net_gex_1pct":726461.7673219152,"gross_gex_1pct":726461.7673219152,"call_oi":1114,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 37,500 | TAIFEX Proxy |
| 對應到期月份 | 202612W5 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-28→2026-12-29) | +600 | TAIFEX Proxy snapshots (2026-12-28) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 128,754 | 127,303 | +1,451 | 61,354 | 61,816 | -462 | +1,913 | TAIFEX Proxy |
| 投信 | 0 | 6,773 | -6,773 | 0 | 0 | +0 | -6,773 | TAIFEX Proxy |
| 自營商 | 75,379 | 71,412 | +3,967 | 10,108 | 11,586 | -1,478 | +5,445 | TAIFEX Proxy |
| 三大法人合計 | 204,133 | 205,488 | -1,355 | 71,462 | 73,402 | -1,940 | +585 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 12.20 | 12.13 | +0.06 | 4.37 | 4.38 | -0.01 | +0.07 | TAIFEX Proxy |
| 投信 | 0.00 | 0.54 | -0.54 | 0.00 | 0.00 | +0 | -0.54 | TAIFEX Proxy |
| 自營商 | 7.65 | 6.47 | +1.18 | 0.93 | 0.95 | -0.02 | +1.20 | TAIFEX Proxy |
| 三大法人合計 | 19.85 | 19.14 | +0.71 | 5.30 | 5.33 | -0.03 | +0.74 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 10,507 | TAIFEX Proxy |
| 買權空方 OI | 11,723 | TAIFEX Proxy |
| 買權多空淨 OI | -1,216 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-28→2026-12-29) | +304 | TAIFEX Proxy snapshots (2026-12-28) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 8,062 | TAIFEX Proxy |
| 賣權空方 OI | 7,989 | TAIFEX Proxy |
| 賣權多空淨 OI | +73 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-28→2026-12-29) | -458 | TAIFEX Proxy snapshots (2026-12-28) |
- 資料日期：買權 2026-12-29／賣權 2026-12-29 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-29；多方 OI 52,515；空方 OI 66,710；淨 OI -14,195
- 賣權所有契約前十大基準：資料日期 2026-12-29；多方 OI 32,185；空方 OI 27,077；淨 OI +5,108

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +3,355 | 2026-12-28→2026-12-29 | TAIFEX Proxy snapshots (2026-12-28) |
| 買權前十大 | +304 | 2026-12-28→2026-12-29 | TAIFEX Proxy snapshots (2026-12-28) |
| 賣權前十大 | -458 | 2026-12-28→2026-12-29 | TAIFEX Proxy snapshots (2026-12-28) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-29；本次報告產製時間：2026-12-30 08:28:44；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-29`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-28`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-28）：日期 `2026-12-28`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- 部分取得欄位 (0)：無
- 真實缺失：0 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (0)：無（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-29；到期月份 202612W5；到期日 20261230；合約 32400:P:851;32500:P:55;32600:P:52;32700:P:33;32800:P:14;32900:P:29;33000:P:224;33100:P:48;33200:P:18;33300:P:31;33400:P:30;33500:P:137;33600:P:21;33700:P:48;33800:P:27;33900:P:27;34000:P:501;34100:P:48;34200:P:157;34300:P:63;34400:P:81;34500:P:164;34600:P:143;34700:P:109;34800:P:141;34900:P:113;35000:P:1464;35050:P:98;35100:C:1;35100:P:196;35150:P:144;35200:P:183;35250:P:78;35300:P:203;35350:P:24;35400:P:121;35450:P:40;35500:P:480;35550:P:37;35600:P:82;35650:P:47;35700:C:1;35700:P:223;35750:P:81;35800:C:5;35800:P:139;35850:P:44;35900:C:2;35900:P:98;35950:P:96;36000:C:1;36000:P:2204;36050:P:167;36100:P:136;36150:C:1;36150:P:93;36200:C:5;36200:P:253;36250:P:80;36300:P:517;36350:P:137;36400:P:359;36450:C:5;36450:P:117;36500:C:10;36500:P:900;36550:C:2;36550:P:171;36600:C:2;36600:P:565;36650:C:23;36650:P:96;36700:C:2;36700:P:270;36750:C:50;36750:P:336;36800:C:3616;36800:P:1111;36850:C:69;36850:P:165;36900:C:3627;36900:P:619;36950:C:14;36950:P:303;37000:C:75;37000:P:3379;37050:C:16;37050:P:292;37100:C:27;37100:P:342;37150:C:22;37150:P:191;37200:C:3621;37200:P:775;37250:C:30;37250:P:95;37300:C:1246;37300:P:415;37350:C:41;37350:P:198;37400:C:50;37400:P:513;37450:C:42;37450:P:172;37500:C:2044;37500:P:1642;37550:C:66;37550:P:132;37600:C:176;37600:P:440;37650:C:80;37650:P:226;37700:C:428;37700:P:547;37750:C:104;37750:P:260;37800:C:324;37800:P:1817;37850:C:80;37850:P:289;37900:C:238;37900:P:526;37950:C:89;37950:P:232;38000:C:1024;38000:P:1942;38050:C:104;38050:P:526;38100:C:211;38100:P:307;38150:C:243;38150:P:131;38200:C:343;38200:P:588;38250:C:115;38250:P:497;38300:C:353;38300:P:377;38350:C:89;38350:P:127;38400:C:304;38400:P:246;38450:C:101;38450:P:125;38500:C:820;38500:P:785;38550:C:98;38550:P:155;38600:C:421;38600:P:394;38650:C:246;38650:P:129;38700:C:505;38700:P:720;38750:C:284;38750:P:119;38800:C:1891;38800:P:321;38850:C:214;38850:P:121;38900:C:661;38900:P:244;38950:C:274;38950:P:67;39000:C:2132;39000:P:363;39050:C:390;39050:P:35;39100:C:493;39100:P:48;39150:C:222;39150:P:22;39200:C:581;39200:P:50;39250:C:414;39250:P:13;39300:C:572;39300:P:11;39350:C:143;39350:P:7;39400:C:393;39400:P:23;39450:C:199;39450:P:20;39500:C:3135;39500:P:44;39550:C:218;39550:P:7;39600:C:4243;39600:P:9;39650:C:254;39650:P:3;39700:C:618;39700:P:4;39750:C:106;39750:P:4;39800:C:678;39800:P:5;39850:C:142;39900:C:665;39900:P:6;39950:C:201;40000:C:2721;40000:P:20;40050:C:109;40100:C:520;40150:C:212;40200:C:376;40250:C:118;40300:C:421;40350:C:50;40400:C:96;40400:P:3;40450:C:128;40500:C:703;40550:C:27;40600:C:356;40600:P:1;40650:C:21;40650:P:2;40700:C:161;40800:C:876;40800:P:15;40900:C:75;41000:C:1392;41100:C:49;41200:C:217;41300:C:130;41400:C:101;41500:C:853;41600:C:108;41700:C:116;41800:C:104;41900:C:59;42000:C:840;42000:P:1;42100:C:28;42200:C:8;42300:C:101;42400:C:3;42500:C:2026;42600:C:32;42700:C:14;42800:C:7;42900:C:13;43000:C:46;43100:C:6;43200:C:2;43300:C:11;43400:C:14;43500:C:1114
- 法人部位基準：資料日期 2026-12-29；外資期貨日淨 -3,482；外資選擇權日淨 +1,451；自營商期貨日淨 -997；自營商選擇權日淨 +3,967
- 牆位基準：資料日期 2026-12-29；到期月份 202612W5；Call Wall 39,600；Put Wall 37,000；Max Pain 37,500
- 比例基準：資料日期 2026-12-29；成交量比例 130.06；OI 比例 63.76

## 五、資料來源、時間與完整性

- 台股現貨、TAIFEX 期貨／選擇權以 T0 為基準；海外指數、匯率、ADR、原油、黃金與 Bitcoin 採各來源最新可得報價。各表格均列示實際資料日期；時間皆為 `Asia/Taipei`。
- taiex：`twse-proxy`
- taiex_ohlc：`FinMind TaiwanStockPrice TAIEX`
- listed_breadth：`twse-proxy`
- listed_turnover：`twse-proxy market_statistics`
- otc_breadth：`TPEx 歷史市場現況 highlight_result.php`
- otc_turnover：`TPEx 歷史市場現況 highlight_result.php`
- otc：`漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`
- institutional：`twse-proxy /institutional`
- margin：`HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)`
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-29；估值 1255 檔；6 檔採最近有效收盤價（價格日期 20261228 至 20261229）；Blave 同 T0 交叉驗證 159.0080%；差異 0.017 個百分點；門檻 <1.00 個百分點；PASS）`
- sbl_bal：`TWSE TWT72U（SLBNLB；上市+上櫃）`
- sbl_sale_bal_listed：`TWSE TWT93U（上市）`
- sbl_sale_bal_otc：`TPEx S47（上櫃）`
- sbl_sale_chg_listed：`TWSE TWT93U（上市）`
- sbl_sale_chg_otc：`TPEx S47（上櫃）`
- sbl_sale_bal：`TWSE TWT93U（上市） + TPEX S47（上櫃）`
- sbl_sale_chg：`TWSE TWT93U（上市） + TPEX S47（上櫃）`
- 期貨選擇權：`TAIFEX Proxy`
- 新聞：台股 Yahoo／國際 Fed＋CNBC＋MarketWatch；台股 Yahoo（不足時財訊快報備援）/ 國際 Fed 公告＋CNBC＋MarketWatch RSS；Fed 無摘要；investing 港股為主已退役；cnyes CSR、wantgoo JS 算繪、中央社/台灣央行路徑待查，未採用
- 美股/亞股/期貨/匯率/ADR/商品：`Yahoo Finance Chart API`；美債：`Yahoo Finance (備援)`
- 註記：大盤指數欄位由晚間快照補齊：open, high, low
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；6 檔採最近有效收盤價（價格日期 20261228 至 20261229）。Blave 同 T0 交叉驗證 159.0080%；差異 0.017 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-29）為真相來源，已種入 futures-institutional、futures-institutional-oi、futures-price、options-day-call-put、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-29 與預期夜盤歸屬日 2026-12-30 不一致（假日前夜盤歸屬次一交易日，曆日/fetch-day 不是節次證明），視為上一節或歸屬日未公布，不採用，誠實缺失
- TAIFEX 註記：GEX 來源：Worker 快照 bundle（傍晚收集，資料日期 2026-12-29，快照優先）
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-29，快照優先）
- TAIFEX 註記：主力到期月份已由 202612F4 換至 202612W5；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +224.4 | -101,994 | -3,482 | +131 | +1,451 | -462 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
| 投信 | +83.2 | +101,311 | +2,994 | +0 | -6,773 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | +73.4 | -4,364 | -997 | +26 | +3,967 | -1,478 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
