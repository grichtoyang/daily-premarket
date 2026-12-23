# DATA_REPORT_20261222

- 報告日期：`2026-12-23`
- T0 交易日期：`2026-12-22`
- 首次資料產出時間：`2026-12-23 08:31:53`
- 本次更新開始時間：`2026-12-23 08:59:51`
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
| 加權指數 | 38,667.49 | 點 | twse-proxy |
| 開盤 | 39,224.14 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 39,538.62 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 38,549.58 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 38,667.49 | 點 | twse-proxy |
| 漲跌點數 | -853.20 | 點 | twse-proxy |
| 漲跌幅 | -2.16 | % | twse-proxy |
| 成交金額 | 7,313.9 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 453 | twse-proxy |
| 下跌家數 | 522 | twse-proxy |
| 平盤家數 | 101 | twse-proxy |
| 漲停家數 | 20 | twse-proxy |
| 跌停家數 | 5 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 380 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 390 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 88 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 29 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 0 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | -158.1 | 億元 | twse-proxy /institutional |
| 投信 | -20.6 | 億元 | twse-proxy /institutional |
| 自營商 | +0.1 | 億元 | twse-proxy /institutional |
| 三大法人合計 | -178.6 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-22；估值 1253 檔；8 檔採最近有效收盤價（價格日期 20261221 至 20261222）；Blave 同 T0 交叉驗證 158.9830%；差異 0.008 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,565.9 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +10.9 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 237,915 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 17,904 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 158.99 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-22；估值 1253 檔；8 檔採最近有效收盤價（價格日期 20261221 至 20261222）；Blave 同 T0 交叉驗證 158.9830%；差異 0.008 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx OpenAPI tpex_margin_sbl（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 32,883,238 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,224,948.689 | 1,954,592.458 | 19,179,541.147 | 張 |
| 借券賣出增減 | -68,382.398 | -16,919 | -85,301.398 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx OpenAPI tpex_margin_sbl（上櫃）；增減來源：TPEx OpenAPI tpex_margin_sbl（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261222`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-23T09:00:38+08:00`；狀態：`available_after_schedule`
- TPEx OpenAPI tpex_margin_sbl（上櫃）：資料日期：`20261222`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-23T09:01:16+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 7,313.9 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,960.6 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 9,274.5 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

- ⚠️ 重要市場核心行情缺值 3 欄：美股指數.Dow Jones(^DJI).price、美股指數.Dow Jones(^DJI).change、美股指數.Dow Jones(^DJI).pct（上游未取得，誠實 unavailable，不推估；其餘章節照常發布）

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,318.07 | -31.09 | -0.42 | 2026-12-22 | 2026-12-23T00:59:54+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 24,745.98 | -271.30 | -1.08 | 2026-12-22 | 2026-12-23T00:31:58+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,528.26 | -369.66 | -1.33 | 2026-12-22 | 2026-12-23T00:31:58+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | unavailable | unavailable | unavailable | 2026-12-21 | 2026-12-23T00:59:57+00:00 | America/New_York | Yahoo Finance Chart API（Dow Jones資料日期 2026-12-21 與美國最近已收盤交易日 2026-12-22 不一致（寧可缺失，不沿用過時數據，已排除），已排除） |
| 費城半導體 SOX | ^SOX | 9,662.64 | -462.99 | -4.57 | 2026-12-22 | 2026-12-23T00:31:58+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 17.35 | 0.35 | +2.06 | 2026-12-22 | 2026-12-23T00:31:58+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 61,013.60 | -425.16 | -0.69 | 2026-12-22 | 2026-12-23T00:32:00+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,173.41 | -116.93 | -2.21 | 2026-12-22 | 2026-12-23T00:32:00+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 22,230.68 | 15.88 | +0.07 | 2026-12-22 | 2026-12-23T00:31:58+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,603.06 | -21.20 | -0.59 | 2026-12-22 | 2026-12-23T00:31:58+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,621.37 | -211.66 | -1.95 | 2026-12-22 | 2026-12-23T00:31:58+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,387.75 | -27.00 | -0.36 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 27,843.25 | -334.25 | -1.19 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,196.00 | -11.00 | -0.02 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,699.50 | -17.60 | -0.65 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.85 | -0.01 | 22-DEC-26 | 2026-12-23T01:00:01+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 5.01 | 0.00 | 2026-12-22 | 2026-12-23T00:32:02+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.44 | 0.00 | 22-DEC-26 | 2026-12-23T01:00:01+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.41 | 0.01 | 2026-12-22 | 2026-12-23T00:32:02+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.08 | 0.07 | +0.20 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.13 | -0.03 | -0.03 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.56 | -0.13 | -0.08 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,339.68 | 8.17 | +0.61 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 347.09 | -10.95 | -3.06 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.76 | -0.50 | -3.77 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 31.48 | -1.51 | -4.58 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 84.26 | 2.32 | +2.83 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,614.40 | -21.50 | -0.59 | 2026-12-22 | 2026-12-23T00:31:59+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 47,424.60 | 2,440.28 | +5.42 | 2026-12-23 | 2026-12-23T00:59:59+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：風波後首受訪 黃仁勳揭「拒指定接班人」原因
  - 來源：Yahoo 台股；發布時間：2026-12-22T22:34:02Z；台北時間：2026-12-23 06:34
  - 摘要：財經中心／李明融報導在經歷風波並重返輝達（NVIDIA）崗位近1個月後，執行長黃仁勳於美國時間22日播出的科技Podcast節目《No Priors》中首度公開受訪，不僅罕見剖析公司的緊急應變與接班制度，更鬆口談及未來卸任時程。綜合《Bus
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%BC%9D%E9%81%94%E7%B7%8A%E6%80%A5%E6%8E%A5%E7%8F%AD%E8%A8%88%E7%95%AB%E6%9B%9D-%E9%BB%83%E4%BB%81%E5%8B%B3%E5%90%90-%E6%8B%92%E6%8C%87%E5%AE%9A%E6%8E%A5%E7%8F%AD%E4%BA%BA-%E5%8E%9F%E5%9B%A0-223402193.html
- 事件2：美國會通過更嚴出口管制法案 四指數盡墨、費半跌4.5%
  - 來源：Yahoo 台股；發布時間：2026-12-22T22:11:02Z；台北時間：2026-12-23 06:11
  - 摘要：美國國會通過更嚴格對中晶片出口管制，半導體股遭拋售，費半重挫 4.57%，那指跌 1.08%。 標普全球將輝達長期信用評等由 AA 調降至 AA-，並警告未來兩年可能再降評。 輝達、AMD、應用材料與台積電 ADR 皆大跌；市場憂北京反制、
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-%E8%BC%9D%E9%81%94%E9%81%AD%E6%A8%99%E6%99%AE%E9%99%8D%E8%A9%95%E9%87%8D%E6%8C%AB4-6-%E8%B2%BB%E5%8D%8A%E6%91%94%E9%80%BE4-%E9%82%A3%E6%8C%87%E7%B5%82%E7%B5%90%E9%80%A3%E5%9B%9B%E7%B4%85-221102900.html
- 事件3：3000張庫藏股護盤10天就買完 欣興帳面獲利僅81萬
  - 來源：Yahoo 台股；發布時間：2026-12-22T08:43:19Z；台北時間：2026-12-22 16:43
  - 摘要：欣興（3037）今日公告公司第九次買回公司股份期間屆滿及執行情形，買回庫藏股提前執行完畢，均價585.73元，從公告至今僅10個交易日。值得一提的是，今日欣興收盤價落在跌停568元，與買回均價相比價差不到一元，帳面僅獲利81萬元，雖然護盤決
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%AC%A3%E8%88%88%E3%80%8C%E6%9C%80%E9%AB%9829%E5%84%84%E5%85%83%E5%BA%AB%E8%97%8F%E8%82%A1%E3%80%8D%E8%AD%B7%E7%9B%A410%E5%A4%A9%E5%B0%B1%E8%B2%B7%E5%AE%8C%E5%9D%87%E5%83%B958573%E5%85%83-%E9%81%87%E8%B7%8C%E5%81%9C%E5%B8%B3%E9%9D%A2%E7%8D%B2%E5%88%A9%E5%89%A981%E8%90%AC%E5%85%83-000345771.html
- 事件4：國防部今招標322億無人機標案 買盤卡位軍工股
  - 來源：Yahoo 台股；發布時間：2026-12-22T22:31:06Z；台北時間：2026-12-23 06:31
  - 摘要：國防部近322億元無人機採購案今（23）日招標，帶動軍工、無人機族群成為短線盤面亮點。法人認為，近期全球國防安全事件再度受到市場關注，美歐日亞主要國家全面呈現軍事擴張趨勢，持續驗證相關產業進入長多格局。
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%9C%8B%E9%98%B2%E9%83%A8322%E5%84%84%E5%85%83%E7%84%A1%E4%BA%BA%E6%A9%9F%E6%A8%99%E6%A1%88-%E9%BB%9E%E7%81%AB%E8%BB%8D%E5%B7%A5%E8%82%A1-223106502.html
- 事件5：匯豐示警 超級聖嬰現象恐讓糧價接棒成通膨新壓力
  - 來源：Yahoo 台股；發布時間：2026-12-22T23:28:39Z；台北時間：2026-12-23 07:28
  - 摘要：【財訊快報／陳孟朔】外電報導，在能源價格衝擊出現緩和跡象之際，全球糧食市場正醞釀新一波通膨壓力。芝加哥糙米期貨週二(22日)升至18年高位，今年來價格已翻倍有餘，重回2008年全球糧食危機時期的水準，並有望創下2003年以來最大年度漲幅。除
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%B2%B9%E5%83%B9%E9%80%80%E6%BD%AE-%E7%B3%A7%E5%83%B9%E6%8E%A5%E6%A3%92-%E5%8C%AF%E8%B1%90%E7%A4%BA%E8%AD%A6%E8%B6%85%E7%B4%9A%E8%81%96%E5%AC%B0%E7%8F%BE%E8%B1%A1%E6%81%90%E4%BB%A4%E9%80%9A%E8%86%A8%E5%BB%B6%E7%BA%8C%E8%87%B32027%E5%B9%B4-232839208.html
- 事件6：郵局今升息！青安補貼不加碼 利率漲半碼
  - 來源：Yahoo 台股；發布時間：2026-12-22T22:40:40Z；台北時間：2026-12-23 06:40
  - 摘要：中華郵政昨天宣布，自今天起調升各項存款利率，其中，青安貸款利率是以中華郵政二年期定期儲金額度未達五百萬元機動利率為基準利率，郵局足額反映央行升息調升半碼（○點一二五個百分點），青安三點○前三年利率，也將由現行的百分之一點七七五調升至百分之一
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%83%B5%E5%B1%80%E4%BB%8A%E5%8D%87%E6%81%AF-%E9%9D%92%E5%AE%89%E8%A3%9C%E8%B2%BC%E4%B8%8D%E5%8A%A0%E7%A2%BC-%E5%88%A9%E7%8E%87%E6%BC%B2%E5%8D%8A%E7%A2%BC-224040029.html
- 事件7：Federal Reserve Board announces that its additional capital requirement for the largest and most complex banks will be maintained at 2026 levels through December 31, 2027, until its final rule revising the requirement takes effect
  - 來源：Federal Reserve；發布時間：Mon, 21 Dec 2026 21:00:00 GMT；台北時間：2026-12-22 05:00
  - 摘要：Federal Reserve Board announces that its additional capital requirement for the largest and most complex banks will be maintained at 2026 levels throu
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261221a.htm
- 事件8：Federal Reserve Board invites comment on proposal to update more than 20 fixed-dollar thresholds across its banking regulations to reflect changes in the economy
  - 來源：Federal Reserve；發布時間：Thu, 17 Dec 2026 20:30:00 GMT；台北時間：2026-12-18 04:30
  - 摘要：Federal Reserve Board invites comment on proposal to update more than 20 fixed-dollar thresholds across its banking regulations to reflect changes in 
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261217a.htm
- 事件9：Federal Reserve Board issues enforcement action with former employee of Heritage State Bank
  - 來源：Federal Reserve；發布時間：Thu, 17 Dec 2026 16:00:00 GMT；台北時間：2026-12-18 00:00
  - 摘要：Federal Reserve Board issues enforcement action with former employee of Heritage State Bank
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/enforcement20261217a.htm
- 事件10：Federal Reserve Board announces termination of enforcement action with Peoples-Marion Bancorp, Inc. and The Peoples Bank
  - 來源：Federal Reserve；發布時間：Thu, 17 Dec 2026 16:00:00 GMT；台北時間：2026-12-18 00:00
  - 摘要：Federal Reserve Board announces termination of enforcement action with Peoples-Marion Bancorp, Inc. and The Peoples Bank
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/enforcement20261217b.htm
- 事件11：IRS, Treasury limit tax credit refunds for some immigrants. Up to 700,000 filers could be affected
  - 來源：CNBC；發布時間：Tue, 22 Dec 2026 18:18:48 GMT；台北時間：2026-12-23 02:18
  - 摘要：The Trump administration restricted access to four refundable tax credits, including the child tax credit and earned income tax credit.
  - 原文連結：https://www.cnbc.com/2026/12/22/irs-treasury-cuts-tax-credits-immigrants.html
- 事件12：China's record-low bond yields are stoking worries of a Japan-style stagnation
  - 來源：CNBC；發布時間：Tue, 22 Dec 2026 02:48:32 GMT；台北時間：2026-12-22 10:48
  - 摘要：With households saving rather than spending and businesses reluctant to borrow, investors are increasingly channeling excess liquidity into government
  - 原文連結：https://www.cnbc.com/2026/12/22/china-bonds-record-low-stagnation-japan.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-22

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 39,713 | 點 | TAIFEX Proxy |
| 最高價 | 39,850 | 點 | TAIFEX Proxy |
| 最低價 | 38,743 | 點 | TAIFEX Proxy |
| 收盤價 | 38,952 | 點 | TAIFEX Proxy |
| 漲跌點數 | -940 | 點 | TAIFEX Proxy |
| 漲跌幅 | -2.36 | % | TAIFEX Proxy |
| 成交量 | 51,958 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 39,850 / 38,743 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,867 | 點 | TAIFEX Proxy |
| 最高價 | 38,896 | 點 | TAIFEX Proxy |
| 最低價 | 38,053 | 點 | TAIFEX Proxy |
| 收盤價 | 38,592 | 點 | TAIFEX Proxy |
| 漲跌點數 | -334 | 點 | TAIFEX Proxy |
| 漲跌幅 | -0.86 | % | TAIFEX Proxy |
| 成交量 | 32,342 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 38,896 / 38,053 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 3,849 | TAIFEX Proxy |
| 外資空方 OI | 109,015 | TAIFEX Proxy |
| 外資多空淨 OI | -105,166 | TAIFEX Proxy |
| 投信多方 OI | 103,623 | TAIFEX Proxy |
| 投信空方 OI | 3,369 | TAIFEX Proxy |
| 投信多空淨 OI | +100,254 | TAIFEX Proxy |
| 自營商多方 OI | 1,326 | TAIFEX Proxy |
| 自營商空方 OI | 4,603 | TAIFEX Proxy |
| 自營商多空淨 OI | -3,277 | TAIFEX Proxy |
| 三大法人合計多方 OI | 108,798 | TAIFEX Proxy |
| 三大法人合計空方 OI | 116,987 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -8,189 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | +2,322 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | -2,132 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | +3 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 104,765 | TAIFEX Proxy |
| 前十大交易人空方 OI | 89,355 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +15,410 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-21→2026-12-22) | -2,031 | TAIFEX Proxy snapshots (2026-12-21) |
- 資料日期：2026-12-22 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-22；多方 OI 104,825；空方 OI 89,792；淨 OI +15,033

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 46,494 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 44,121 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | +2,373 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 19,706 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 17,500 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +2,206 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | +167 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | -2,132 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | -2,132 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | +13 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | +40 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -27 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | +254 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | +2,246 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | +19.3 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | +171.9 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 38,952 | TAIFEX Proxy |
| 加權指數價格 | 38,667.49 | twse-proxy |
| 台指期與加權指數價差 | +284.51 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.74 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +284.51 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | -360 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 38,952 | 38,592 | +360 | TAIFEX Proxy |
| 成交量 | 51,958 | 32,342 | +19,616 | TAIFEX Proxy |
- 台指期總 OI 前日變化：+193（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 46,494 | 44,121 | +2,373 | 19,706 | 17,500 | +2,206 | +167 | 3,849 | 109,015 | -105,166 | +2,322 | TAIFEX Proxy |
| 投信 | 474 | 2,606 | -2,132 | 0 | 0 | +0 | -2,132 | 103,623 | 3,369 | +100,254 | -2,132 | TAIFEX Proxy |
| 自營商 | 2,323 | 2,310 | +13 | 396 | 356 | +40 | -27 | 1,326 | 4,603 | -3,277 | +3 | TAIFEX Proxy |
| 三大法人合計 | 49,291 | 49,037 | +254 | 20,102 | 17,856 | +2,246 | -1,992 | 108,798 | 116,987 | -8,189 | +193 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 104,765 | TAIFEX Proxy |
| 前十大交易人空方 OI | 89,355 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +15,410 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-21→2026-12-22) | -2,031 | TAIFEX Proxy snapshots (2026-12-21) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 38.37% | TAIFEX Proxy |
| 夜盤漲跌點數 | -334 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +2,206 | TAIFEX Proxy |
| 流量分類 | 劇本四 | 規則對應 |
| 分類條件 | 夜盤下跌＋外資偏多 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-22 | TAIFEX Proxy |
| 到期月份／到期日 | 202612W4 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-23 08:59:51 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 154,404 | TAIFEX Proxy |
| Call 總未平倉量 OI | 77,220 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-21→2026-12-22) | +17,434 | TAIFEX Proxy snapshot bundle (2026-12-21→2026-12-22) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 127,586 | TAIFEX Proxy |
| Put 總未平倉量 OI | 42,904 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-21→2026-12-22) | +11,016 | TAIFEX Proxy snapshot bundle (2026-12-21→2026-12-22) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.21 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.80 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.56 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-21→2026-12-22) | -4.88 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-21→2026-12-22) | 5.31 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 52,890 | TAIFEX Proxy |
| 外資 Call日賣 | 53,695 | TAIFEX Proxy |
| 外資 Call日淨 | -805 | TAIFEX Proxy |
| 外資 Put日買 | 61,676 | TAIFEX Proxy |
| 外資 Put日賣 | 61,785 | TAIFEX Proxy |
| 外資 Put日淨 | -109 | TAIFEX Proxy |
| 外資 Call夜買 | 33,622 | TAIFEX Proxy |
| 外資 Call夜賣 | 33,657 | TAIFEX Proxy |
| 外資 Call夜淨 | -35 | TAIFEX Proxy |
| 外資 Put夜買 | 47,254 | TAIFEX Proxy |
| 外資 Put夜賣 | 47,058 | TAIFEX Proxy |
| 外資 Put夜淨 | +196 | TAIFEX Proxy |
| 外資 日盤淨總量 | -696 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | -770 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | -305 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 26,051 | TAIFEX Proxy |
| 自營商 Call日賣 | 29,981 | TAIFEX Proxy |
| 自營商 Call日淨 | -3,930 | TAIFEX Proxy |
| 自營商 Put日買 | 24,059 | TAIFEX Proxy |
| 自營商 Put日賣 | 24,152 | TAIFEX Proxy |
| 自營商 Put日淨 | -93 | TAIFEX Proxy |
| 自營商 Call夜買 | 7,565 | TAIFEX Proxy |
| 自營商 Call夜賣 | 11,947 | TAIFEX Proxy |
| 自營商 Call夜淨 | -4,382 | TAIFEX Proxy |
| 自營商 Put夜買 | 9,313 | TAIFEX Proxy |
| 自營商 Put夜賣 | 9,018 | TAIFEX Proxy |
| 自營商 Put夜淨 | +295 | TAIFEX Proxy |
| 自營商 日盤淨總量 | -3,837 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | +452 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -388 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 42,900 | 12,786 | TAIFEX Proxy |
| Call OI 第2大履約價 | 40,000 | 5,199 | TAIFEX Proxy |
| Call OI 第3大履約價 | 41,000 | 3,974 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,900 | 12,786 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612W4)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,900 | 12,786 | 16.56% | TAIFEX Proxy |
| C2 | 40,000 | 5,199 | 6.73% | TAIFEX Proxy |
| C3 | 41,000 | 3,974 | 5.15% | TAIFEX Proxy |
| C4 | 37,800 | 3,871 | 5.01% | TAIFEX Proxy |
| C5 | 37,700 | 3,807 | 4.93% | TAIFEX Proxy |
| C6 | 37,900 | 3,749 | 4.85% | TAIFEX Proxy |
| C7 | 35,900 | 3,600 | 4.66% | TAIFEX Proxy |
| C8 | 42,000 | 3,434 | 4.45% | TAIFEX Proxy |
| C9 | 40,500 | 2,172 | 2.81% | TAIFEX Proxy |
| C10 | 39,500 | 1,949 | 2.52% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 38,000 | 2,802 | TAIFEX Proxy |
| Put OI 第2大履約價 | 37,000 | 1,832 | TAIFEX Proxy |
| Put OI 第3大履約價 | 36,000 | 1,810 | TAIFEX Proxy |
| Put OI 最大履約價 | 38,000 | 2,802 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612W4)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 38,000 | 2,802 | 6.53% | TAIFEX Proxy |
| P2 | 37,000 | 1,832 | 4.27% | TAIFEX Proxy |
| P3 | 36,000 | 1,810 | 4.22% | TAIFEX Proxy |
| P4 | 38,500 | 1,763 | 4.11% | TAIFEX Proxy |
| P5 | 37,600 | 1,666 | 3.88% | TAIFEX Proxy |
| P6 | 39,000 | 1,543 | 3.6% | TAIFEX Proxy |
| P7 | 35,000 | 1,291 | 3.01% | TAIFEX Proxy |
| P8 | 37,500 | 1,281 | 2.99% | TAIFEX Proxy |
| P9 | 38,800 | 989 | 2.31% | TAIFEX Proxy |
| P10 | 37,800 | 977 | 2.28% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 40,000 (+2,923) | TAIFEX Proxy snapshot bundle (2026-12-21→2026-12-22) |
| Call OI 減少最多的履約價（共同合約） | 40,800 (-564) | TAIFEX Proxy snapshot bundle (2026-12-21→2026-12-22) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 38,000 (+1,199) | TAIFEX Proxy snapshot bundle (2026-12-21→2026-12-22) |
| Put OI 減少最多的履約價（共同合約） | 33,700 (-236) | TAIFEX Proxy snapshot bundle (2026-12-21→2026-12-22) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,900 | TAIFEX Proxy |
| 對應到期月份 | 202612W4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-21→2026-12-22) | +0 | TAIFEX Proxy snapshots (2026-12-21) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 38,000 | TAIFEX Proxy |
| 對應到期月份 | 202612W4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-21→2026-12-22) | +0 | TAIFEX Proxy snapshots (2026-12-21) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 37,900.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612W4 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-23 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612W4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-23 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612W4 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-22 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 38,513.89 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612W4 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-23 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-22 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612W4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-23 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-22 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612W4 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 77,220 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 77,220 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 42,904 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 42,571 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：34,800.74～42,534.24
- 搜尋步長／計算次數：10.00／373
- 起點／終點 Net GEX：-1,046,802,572.95／26,414,221.83
- 搜尋區間最低／最高 Net GEX：-1,751,786,616.84／26,414,221.83
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-22","chain_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":338,"delta_rows":338},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":338,"delta_rows":338},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":256,"delta_rows":256},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：32,867.37～44,467.61
- 搜尋步長／計算次數：10.00／1161
- 起點／終點 Net GEX：-373,919,678.66／2,355,115,811.46
- 搜尋區間最低／最高 Net GEX：-1,751,791,183.15／9,765,483,959.79
- 正負號交叉次數：1
- 擴大區間診斷 Flip：38,513.89

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 656,464,933.56 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 15,336,987,391.21 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 164 | 資料日期：2026-12-22 |
| 正 Net GEX 最大履約價 | 37,900 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 38,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：37,900（650,326,986.24 NT$）、37,800（578,371,030.59 NT$）、37,700（565,734,727.26 NT$）、40,000（545,262,571.23 NT$）、39,500（305,981,913.87 NT$）
- 負 Net GEX Top 5：38,000（-645,654,045.89 NT$）、38,500（-509,124,463.30 NT$）、37,600（-260,306,543.95 NT$）、38,600（-258,917,303.09 NT$）、38,800（-233,346,492.99 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-22","gex_date":"2026-12-22","flip_source":"options-gamma-levels","flip_date":"2026-12-22","underlying":38667.49,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":656464933.5604464,"gross_gex_1pct":15336987391.213005,"gamma_diagnostics":{"chain_rows":338,"delta_rows":338,"matched_strike_keys":338,"positive_oi_settlement_eligible":308,"invalid_oi":30,"invalid_settlement":0,"below_intrinsic":22,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":286},"formal_flip_diagnostics":{"search_lower_underlying":34800.741,"search_upper_underlying":42534.239,"step":10,"evaluations":373,"start_net_gex_1pct":-1046802572.949557,"end_net_gex_1pct":26414221.829741593,"min_net_gex_1pct":-1751786616.8427684,"max_net_gex_1pct":26414221.829741593,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":38507.3665,"upper_underlying":38517.3665,"estimated_underlying":38513.890504919174,"lower_net_gex_1pct":-25034474.498356603,"upper_net_gex_1pct":13338388.196389385},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":32867.3665,"search_upper_underlying":44467.61349999999,"reference_underlying":38667.49,"step":10,"evaluations":1161,"start_net_gex_1pct":-373919678.6606842,"end_net_gex_1pct":2355115811.456246,"min_net_gex_1pct":-1751791183.1494489,"max_net_gex_1pct":9765483959.792925,"zero_crossings":1,"found":true,"selected_crossing_distance":153.59949508082354},"flip_diagnostics":{"search_lower_underlying":34800.741,"search_upper_underlying":42534.239,"step":10,"evaluations":373,"start_net_gex_1pct":-1046802572.949557,"end_net_gex_1pct":26414221.829741593,"min_net_gex_1pct":-1751786616.8427684,"max_net_gex_1pct":26414221.829741593,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":38507.3665,"upper_underlying":38517.3665,"estimated_underlying":38513.890504919174,"lower_net_gex_1pct":-25034474.498356603,"upper_net_gex_1pct":13338388.196389385},"wide_range_flip_diagnostics":{"search_lower_underlying":32867.3665,"search_upper_underlying":44467.61349999999,"reference_underlying":38667.49,"step":10,"evaluations":1161,"start_net_gex_1pct":-373919678.6606842,"end_net_gex_1pct":2355115811.456246,"min_net_gex_1pct":-1751791183.1494489,"max_net_gex_1pct":9765483959.792925,"zero_crossings":1,"found":true,"selected_crossing_distance":153.59949508082354},"expiry_selection_diagnostics":{"requested_date":"2026-12-22","chain_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":338,"delta_rows":338},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":338,"delta_rows":338},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":256,"delta_rows":256},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":23706.073262648944,"put_gex_1pct":-366464.6779821936,"net_gex_1pct":-342758.60471954464,"gross_gex_1pct":390170.75124484254,"call_oi":2,"put_oi":739},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-24038.954318305947,"net_gex_1pct":-24038.954318305947,"gross_gex_1pct":24038.954318305947,"call_oi":0,"put_oi":47},{"strike":32600.0,"call_gex_1pct":12499.242786668894,"put_gex_1pct":-16360.662014263731,"net_gex_1pct":-3861.419227594837,"gross_gex_1pct":28859.904800932625,"call_oi":1,"put_oi":31},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-16344.805646201567,"net_gex_1pct":-16344.805646201567,"gross_gex_1pct":16344.805646201567,"call_oi":0,"put_oi":30},{"strike":32800.0,"call_gex_1pct":13199.520163917467,"put_gex_1pct":-35450.551507290256,"net_gex_1pct":-22251.03134337279,"gross_gex_1pct":48650.07167120773,"call_oi":1,"put_oi":63},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-41283.49380609345,"net_gex_1pct":-41283.49380609345,"gross_gex_1pct":41283.49380609345,"call_oi":0,"put_oi":71},{"strike":33000.0,"call_gex_1pct":13960.302360687434,"put_gex_1pct":-259089.72343628926,"net_gex_1pct":-245129.42107560183,"gross_gex_1pct":273050.0257969767,"call_oi":1,"put_oi":431},{"strike":33100.0,"call_gex_1pct":14365.665556069798,"put_gex_1pct":-182189.09969533508,"net_gex_1pct":-167823.43413926527,"gross_gex_1pct":196554.7652514049,"call_oi":1,"put_oi":293},{"strike":33200.0,"call_gex_1pct":14789.037932142983,"put_gex_1pct":-24454.316535583417,"net_gex_1pct":-9665.278603440434,"gross_gex_1pct":39243.3544677264,"call_oi":1,"put_oi":38},{"strike":33300.0,"call_gex_1pct":15231.54238635501,"put_gex_1pct":-33986.2555052151,"net_gex_1pct":-18754.71311886009,"gross_gex_1pct":49217.79789157011,"call_oi":1,"put_oi":51},{"strike":33400.0,"call_gex_1pct":15694.393218077403,"put_gex_1pct":-35904.67193127501,"net_gex_1pct":-20210.278713197604,"gross_gex_1pct":51599.065149352406,"call_oi":1,"put_oi":52},{"strike":33500.0,"call_gex_1pct":48536.71618299203,"put_gex_1pct":-133149.04498367378,"net_gex_1pct":-84612.32880068175,"gross_gex_1pct":181685.76116666582,"call_oi":3,"put_oi":186},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-54212.41970679959,"net_gex_1pct":-54212.41970679959,"gross_gex_1pct":54212.41970679959,"call_oi":0,"put_oi":73},{"strike":33700.0,"call_gex_1pct":17218.74067298128,"put_gex_1pct":-62444.763046005115,"net_gex_1pct":-45226.022373023836,"gross_gex_1pct":79663.5037189864,"call_oi":1,"put_oi":81},{"strike":33800.0,"call_gex_1pct":35554.59460534,"put_gex_1pct":-39240.81225660744,"net_gex_1pct":-3686.2176512674414,"gross_gex_1pct":74795.40686194744,"call_oi":2,"put_oi":49},{"strike":33900.0,"call_gex_1pct":18364.010401038136,"put_gex_1pct":-14984.886227249224,"net_gex_1pct":3379.1241737889122,"gross_gex_1pct":33348.89662828736,"call_oi":1,"put_oi":18},{"strike":34000.0,"call_gex_1pct":37961.76644230365,"put_gex_1pct":-375864.15772746626,"net_gex_1pct":-337902.3912851626,"gross_gex_1pct":413825.9241697699,"call_oi":2,"put_oi":434},{"strike":34100.0,"call_gex_1pct":19630.105842799803,"put_gex_1pct":-112705.87410554149,"net_gex_1pct":-93075.76826274168,"gross_gex_1pct":132335.9799483413,"call_oi":1,"put_oi":125},{"strike":34200.0,"call_gex_1pct":60942.23085425601,"put_gex_1pct":-65762.73642834419,"net_gex_1pct":-4820.505574088173,"gross_gex_1pct":126704.9672826002,"call_oi":3,"put_oi":70},{"strike":34300.0,"call_gex_1pct":42070.85737864594,"put_gex_1pct":-36248.88278033698,"net_gex_1pct":5821.97459830896,"gross_gex_1pct":78319.74015898292,"call_oi":2,"put_oi":37},{"strike":34400.0,"call_gex_1pct":21797.0550916536,"put_gex_1pct":-59308.1862850709,"net_gex_1pct":-37511.1311934173,"gross_gex_1pct":81105.2413767245,"call_oi":1,"put_oi":58},{"strike":34500.0,"call_gex_1pct":67806.43415618509,"put_gex_1pct":-296979.1644298243,"net_gex_1pct":-229172.7302736392,"gross_gex_1pct":364785.59858600935,"call_oi":3,"put_oi":278},{"strike":34600.0,"call_gex_1pct":46908.436435776406,"put_gex_1pct":-79314.80667062807,"net_gex_1pct":-32406.37023485166,"gross_gex_1pct":126223.24310640446,"call_oi":2,"put_oi":71},{"strike":34700.0,"call_gex_1pct":121785.85848397885,"put_gex_1pct":-156291.96091855795,"net_gex_1pct":-34506.102434579094,"gross_gex_1pct":278077.8194025368,"call_oi":5,"put_oi":100},{"strike":34800.0,"call_gex_1pct":50630.653947986066,"put_gex_1pct":-360188.3161821288,"net_gex_1pct":-309557.6622341427,"gross_gex_1pct":410818.9701301149,"call_oi":2,"put_oi":220},{"strike":34900.0,"call_gex_1pct":79000.4700001147,"put_gex_1pct":-331017.8685688458,"net_gex_1pct":-252017.3985687311,"gross_gex_1pct":410018.3385689605,"call_oi":3,"put_oi":135},{"strike":35000.0,"call_gex_1pct":1535353.0654671944,"put_gex_1pct":-3321886.9101807266,"net_gex_1pct":-1786533.8447135321,"gross_gex_1pct":4857239.975647921,"call_oi":56,"put_oi":1291},{"strike":35050.0,"call_gex_1pct":27985.140636454118,"put_gex_1pct":-210967.56089509028,"net_gex_1pct":-182982.42025863618,"gross_gex_1pct":238952.7015315444,"call_oi":1,"put_oi":80},{"strike":35100.0,"call_gex_1pct":85715.7133580303,"put_gex_1pct":-510964.226772073,"net_gex_1pct":-425248.5134140427,"gross_gex_1pct":596679.9401301034,"call_oi":3,"put_oi":189},{"strike":35150.0,"call_gex_1pct":29178.173445467804,"put_gex_1pct":-365757.4515636247,"net_gex_1pct":-336579.27811815694,"gross_gex_1pct":394935.6250090925,"call_oi":1,"put_oi":105},{"strike":35200.0,"call_gex_1pct":89414.58820640044,"put_gex_1pct":-476532.59581433714,"net_gex_1pct":-387118.0076079367,"gross_gex_1pct":565947.1840207375,"call_oi":3,"put_oi":122},{"strike":35250.0,"call_gex_1pct":60905.88702123183,"put_gex_1pct":-407204.3137300563,"net_gex_1pct":-346298.42670882447,"gross_gex_1pct":468110.2007512881,"call_oi":2,"put_oi":94},{"strike":35300.0,"call_gex_1pct":466851.7094580791,"put_gex_1pct":-576371.680620147,"net_gex_1pct":-109519.97116206796,"gross_gex_1pct":1043223.3900782261,"call_oi":15,"put_oi":121},{"strike":35350.0,"call_gex_1pct":190904.82373333134,"put_gex_1pct":-379757.67535868887,"net_gex_1pct":-188852.85162535752,"gross_gex_1pct":570662.4990920202,"call_oi":6,"put_oi":73},{"strike":35400.0,"call_gex_1pct":97608.54032723988,"put_gex_1pct":-570636.9770029674,"net_gex_1pct":-473028.4366757275,"gross_gex_1pct":668245.5173302073,"call_oi":3,"put_oi":101},{"strike":35450.0,"call_gex_1pct":109900.7518999806,"put_gex_1pct":-519184.30420750694,"net_gex_1pct":-409283.55230752635,"gross_gex_1pct":629085.0561074875,"call_oi":3,"put_oi":85},{"strike":35500.0,"call_gex_1pct":2584909.173742443,"put_gex_1pct":-5137527.538459281,"net_gex_1pct":-2552618.3647168386,"gross_gex_1pct":7722436.712201724,"call_oi":69,"put_oi":781},{"strike":35550.0,"call_gex_1pct":114964.38177873594,"put_gex_1pct":-764748.5973991771,"net_gex_1pct":-649784.2156204412,"gross_gex_1pct":879712.979177913,"call_oi":3,"put_oi":104},{"strike":35600.0,"call_gex_1pct":0.0,"put_gex_1pct":-1263964.3932858282,"net_gex_1pct":-1263964.3932858282,"gross_gex_1pct":1263964.3932858282,"call_oi":0,"put_oi":161},{"strike":35650.0,"call_gex_1pct":80272.47488078361,"put_gex_1pct":-622646.8446401509,"net_gex_1pct":-542374.3697593673,"gross_gex_1pct":702919.3195209345,"call_oi":2,"put_oi":72},{"strike":35700.0,"call_gex_1pct":164381.78670815594,"put_gex_1pct":-1653694.2801047447,"net_gex_1pct":-1489312.4933965888,"gross_gex_1pct":1818076.0668129006,"call_oi":4,"put_oi":170},{"strike":35750.0,"call_gex_1pct":84183.39612024518,"put_gex_1pct":-1244654.8507347899,"net_gex_1pct":-1160471.4546145448,"gross_gex_1pct":1328838.246855035,"call_oi":2,"put_oi":118},{"strike":35800.0,"call_gex_1pct":1595700.0806737565,"put_gex_1pct":-3200049.594731805,"net_gex_1pct":-1604349.5140580484,"gross_gex_1pct":4795749.675405562,"call_oi":37,"put_oi":281},{"strike":35850.0,"call_gex_1pct":663054.3760518562,"put_gex_1pct":-1428579.5246087331,"net_gex_1pct":-765525.1485568769,"gross_gex_1pct":2091633.9006605893,"call_oi":15,"put_oi":112},{"strike":35900.0,"call_gex_1pct":163165792.50276044,"put_gex_1pct":-2627813.510606203,"net_gex_1pct":160537978.99215424,"gross_gex_1pct":165793606.01336664,"call_oi":3600,"put_oi":183},{"strike":35950.0,"call_gex_1pct":1115764.050612617,"put_gex_1pct":-3217691.7144500464,"net_gex_1pct":-2101927.663837429,"gross_gex_1pct":4333455.765062664,"call_oi":24,"put_oi":214},{"strike":36000.0,"call_gex_1pct":858696.3091640371,"put_gex_1pct":-29351546.04069203,"net_gex_1pct":-28492849.731527995,"gross_gex_1pct":30210242.349856067,"call_oi":18,"put_oi":1810},{"strike":36050.0,"call_gex_1pct":1420196.6833898474,"put_gex_1pct":-2080951.711525561,"net_gex_1pct":-660755.0281357137,"gross_gex_1pct":3501148.3949154085,"call_oi":29,"put_oi":121},{"strike":36100.0,"call_gex_1pct":95558921.0904422,"put_gex_1pct":-2050191.1011848843,"net_gex_1pct":93508729.9892573,"gross_gex_1pct":97609112.19162709,"call_oi":1900,"put_oi":114},{"strike":36150.0,"call_gex_1pct":258371.82968826234,"put_gex_1pct":-1371415.9107058307,"net_gex_1pct":-1113044.0810175682,"gross_gex_1pct":1629787.740394093,"call_oi":5,"put_oi":72},{"strike":36200.0,"call_gex_1pct":2018429.8779740864,"put_gex_1pct":-4730526.917549857,"net_gex_1pct":-2712097.0395757705,"gross_gex_1pct":6748956.795523943,"call_oi":38,"put_oi":222},{"strike":36250.0,"call_gex_1pct":436998.3298549176,"put_gex_1pct":-1179108.2918699419,"net_gex_1pct":-742109.9620150243,"gross_gex_1pct":1616106.6217248593,"call_oi":8,"put_oi":53},{"strike":36300.0,"call_gex_1pct":674440.1374775767,"put_gex_1pct":-4238702.043845931,"net_gex_1pct":-3564261.9063683543,"gross_gex_1pct":4913142.181323508,"call_oi":12,"put_oi":174},{"strike":36350.0,"call_gex_1pct":173570.8336310412,"put_gex_1pct":-1419986.929440986,"net_gex_1pct":-1246416.0958099447,"gross_gex_1pct":1593557.7630720271,"call_oi":3,"put_oi":54},{"strike":36400.0,"call_gex_1pct":417135.0073523035,"put_gex_1pct":-8646685.137264675,"net_gex_1pct":-8229550.129912371,"gross_gex_1pct":9063820.144616978,"call_oi":7,"put_oi":293},{"strike":36450.0,"call_gex_1pct":184230.73522117638,"put_gex_1pct":-8899410.62770439,"net_gex_1pct":-8715179.892483214,"gross_gex_1pct":9083641.362925565,"call_oi":3,"put_oi":277},{"strike":36500.0,"call_gex_1pct":1266432.7469513668,"put_gex_1pct":-22063970.150501892,"net_gex_1pct":-20797537.403550524,"gross_gex_1pct":23330402.89745326,"call_oi":20,"put_oi":648},{"strike":36550.0,"call_gex_1pct":195994.71395995378,"put_gex_1pct":-2649879.849023257,"net_gex_1pct":-2453885.135063303,"gross_gex_1pct":2845874.5629832107,"call_oi":3,"put_oi":72},{"strike":36600.0,"call_gex_1pct":876815.8109263032,"put_gex_1pct":-17555832.312660716,"net_gex_1pct":-16679016.501734413,"gross_gex_1pct":18432648.12358702,"call_oi":13,"put_oi":447},{"strike":36650.0,"call_gex_1pct":696770.7882283019,"put_gex_1pct":-8401216.2490248,"net_gex_1pct":-7704445.460796497,"gross_gex_1pct":9097987.0372531,"call_oi":10,"put_oi":190},{"strike":36700.0,"call_gex_1pct":1518563.999217968,"put_gex_1pct":-11352729.458966494,"net_gex_1pct":-9834165.459748525,"gross_gex_1pct":12871293.458184462,"call_oi":20,"put_oi":243},{"strike":36750.0,"call_gex_1pct":392383.2182247325,"put_gex_1pct":-6119540.151624295,"net_gex_1pct":-5727156.933399563,"gross_gex_1pct":6511923.369849027,"call_oi":5,"put_oi":124},{"strike":36800.0,"call_gex_1pct":892855.5730272436,"put_gex_1pct":-26840429.25351473,"net_gex_1pct":-25947573.680487487,"gross_gex_1pct":27733284.82654197,"call_oi":11,"put_oi":500},{"strike":36850.0,"call_gex_1pct":672128.7290970695,"put_gex_1pct":-8208588.973142325,"net_gex_1pct":-7536460.244045256,"gross_gex_1pct":8880717.702239394,"call_oi":8,"put_oi":145},{"strike":36900.0,"call_gex_1pct":1566574.0818440444,"put_gex_1pct":-23083719.679402582,"net_gex_1pct":-21517145.59755854,"gross_gex_1pct":24650293.761246625,"call_oi":18,"put_oi":373},{"strike":36950.0,"call_gex_1pct":1353459.0022534176,"put_gex_1pct":-8982584.83479993,"net_gex_1pct":-7629125.832546513,"gross_gex_1pct":10336043.837053347,"call_oi":15,"put_oi":135},{"strike":37000.0,"call_gex_1pct":6085845.178867204,"put_gex_1pct":-131826060.41621691,"net_gex_1pct":-125740215.2373497,"gross_gex_1pct":137911905.5950841,"call_oi":65,"put_oi":1832},{"strike":37050.0,"call_gex_1pct":486216.7351820213,"put_gex_1pct":-8012272.75241025,"net_gex_1pct":-7526056.017228229,"gross_gex_1pct":8498489.48759227,"call_oi":5,"put_oi":105},{"strike":37100.0,"call_gex_1pct":2084598.984205362,"put_gex_1pct":-23032412.011824124,"net_gex_1pct":-20947813.027618762,"gross_gex_1pct":25117010.996029485,"call_oi":20,"put_oi":277},{"strike":37150.0,"call_gex_1pct":650124.5651815021,"put_gex_1pct":-7037135.663292207,"net_gex_1pct":-6387011.098110705,"gross_gex_1pct":7687260.228473709,"call_oi":6,"put_oi":80},{"strike":37200.0,"call_gex_1pct":1804133.6303327177,"put_gex_1pct":-25629961.993437096,"net_gex_1pct":-23825828.36310438,"gross_gex_1pct":27434095.623769812,"call_oi":16,"put_oi":271},{"strike":37250.0,"call_gex_1pct":1762061.0845296455,"put_gex_1pct":-11251293.34258231,"net_gex_1pct":-9489232.258052664,"gross_gex_1pct":13013354.427111955,"call_oi":15,"put_oi":111},{"strike":37300.0,"call_gex_1pct":3490424.790409275,"put_gex_1pct":-27620782.186688296,"net_gex_1pct":-24130357.396279022,"gross_gex_1pct":31111206.97709757,"call_oi":28,"put_oi":253},{"strike":37350.0,"call_gex_1pct":3510871.485304949,"put_gex_1pct":-20586077.680963594,"net_gex_1pct":-17075206.195658647,"gross_gex_1pct":24096949.166268542,"call_oi":27,"put_oi":178},{"strike":37400.0,"call_gex_1pct":5296599.548104453,"put_gex_1pct":-48569765.74459334,"net_gex_1pct":-43273166.19648889,"gross_gex_1pct":53866365.29269779,"call_oi":39,"put_oi":393},{"strike":37450.0,"call_gex_1pct":1562407.2627964297,"put_gex_1pct":-16121946.882771755,"net_gex_1pct":-14559539.619975325,"gross_gex_1pct":17684354.145568185,"call_oi":11,"put_oi":121},{"strike":37500.0,"call_gex_1pct":26660880.671888452,"put_gex_1pct":-182061953.16976646,"net_gex_1pct":-155401072.49787802,"gross_gex_1pct":208722833.8416549,"call_oi":178,"put_oi":1281},{"strike":37550.0,"call_gex_1pct":3452214.013497933,"put_gex_1pct":-26324407.69285064,"net_gex_1pct":-22872193.679352704,"gross_gex_1pct":29776621.706348572,"call_oi":22,"put_oi":174},{"strike":37600.0,"call_gex_1pct":7083718.0591784995,"put_gex_1pct":-267390262.01298386,"net_gex_1pct":-260306543.95380536,"gross_gex_1pct":274473980.07216233,"call_oi":43,"put_oi":1666},{"strike":37650.0,"call_gex_1pct":6225747.901849059,"put_gex_1pct":-27110367.106651302,"net_gex_1pct":-20884619.204802245,"gross_gex_1pct":33336115.00850036,"call_oi":36,"put_oi":159},{"strike":37700.0,"call_gex_1pct":692374138.7417985,"put_gex_1pct":-126639411.48332131,"net_gex_1pct":565734727.2584772,"gross_gex_1pct":819013550.2251198,"call_oi":3807,"put_oi":701},{"strike":37750.0,"call_gex_1pct":3999858.6849466497,"put_gex_1pct":-61167921.25049677,"net_gex_1pct":-57168062.56555012,"gross_gex_1pct":65167779.935443416,"call_oi":21,"put_oi":318},{"strike":37800.0,"call_gex_1pct":777382894.5871408,"put_gex_1pct":-199011863.9973689,"net_gex_1pct":578371030.5897719,"gross_gex_1pct":976394758.5845097,"call_oi":3871,"put_oi":977},{"strike":37850.0,"call_gex_1pct":4592781.661231674,"put_gex_1pct":-46105370.7342036,"net_gex_1pct":-41512589.072971925,"gross_gex_1pct":50698152.39543527,"call_oi":22,"put_oi":214},{"strike":37900.0,"call_gex_1pct":821588519.979732,"put_gex_1pct":-171261533.74089727,"net_gex_1pct":650326986.2388347,"gross_gex_1pct":992850053.7206293,"call_oi":3749,"put_oi":752},{"strike":37950.0,"call_gex_1pct":4340791.580817526,"put_gex_1pct":-55701067.42942933,"net_gex_1pct":-51360275.8486118,"gross_gex_1pct":60041859.01024686,"call_oi":19,"put_oi":232},{"strike":38000.0,"call_gex_1pct":59556966.26153303,"put_gex_1pct":-705211012.1544113,"net_gex_1pct":-645654045.8928783,"gross_gex_1pct":764767978.4159443,"call_oi":246,"put_oi":2802},{"strike":38050.0,"call_gex_1pct":9504798.763530223,"put_gex_1pct":-39567127.39801932,"net_gex_1pct":-30062328.634489097,"gross_gex_1pct":49071926.161549546,"call_oi":38,"put_oi":150},{"strike":38100.0,"call_gex_1pct":40599283.865112685,"put_gex_1pct":-79760100.99243648,"net_gex_1pct":-39160817.1273238,"gross_gex_1pct":120359384.85754916,"call_oi":159,"put_oi":287},{"strike":38150.0,"call_gex_1pct":13572419.837080458,"put_gex_1pct":-107825379.94386032,"net_gex_1pct":-94252960.10677986,"gross_gex_1pct":121397799.78094079,"call_oi":50,"put_oi":378},{"strike":38200.0,"call_gex_1pct":44459705.67993341,"put_gex_1pct":-137337964.73638532,"net_gex_1pct":-92878259.05645192,"gross_gex_1pct":181797670.4163187,"call_oi":159,"put_oi":455},{"strike":38250.0,"call_gex_1pct":18935998.60590247,"put_gex_1pct":-66920906.84232174,"net_gex_1pct":-47984908.23641927,"gross_gex_1pct":85856905.44822422,"call_oi":65,"put_oi":214},{"strike":38300.0,"call_gex_1pct":41989212.55730069,"put_gex_1pct":-132204455.24024454,"net_gex_1pct":-90215242.68294385,"gross_gex_1pct":174193667.79754522,"call_oi":140,"put_oi":405},{"strike":38350.0,"call_gex_1pct":26550984.78718096,"put_gex_1pct":-48207275.648126714,"net_gex_1pct":-21656290.860945754,"gross_gex_1pct":74758260.43530768,"call_oi":86,"put_oi":143},{"strike":38400.0,"call_gex_1pct":26379577.576075196,"put_gex_1pct":-223795305.147234,"net_gex_1pct":-197415727.5711588,"gross_gex_1pct":250174882.7233092,"call_oi":83,"put_oi":641},{"strike":38450.0,"call_gex_1pct":22519977.568604257,"put_gex_1pct":-78048502.90998632,"net_gex_1pct":-55528525.34138206,"gross_gex_1pct":100568480.47859058,"call_oi":69,"put_oi":223},{"strike":38500.0,"call_gex_1pct":124028227.95638943,"put_gex_1pct":-633152691.2595301,"net_gex_1pct":-509124463.30314064,"gross_gex_1pct":757180919.2159195,"call_oi":371,"put_oi":1763},{"strike":38550.0,"call_gex_1pct":33051756.050241984,"put_gex_1pct":-110979534.12815577,"net_gex_1pct":-77927778.07791379,"gross_gex_1pct":144031290.17839774,"call_oi":99,"put_oi":302},{"strike":38600.0,"call_gex_1pct":76292478.1802722,"put_gex_1pct":-335209781.26881486,"net_gex_1pct":-258917303.08854264,"gross_gex_1pct":411502259.4490871,"call_oi":225,"put_oi":894},{"strike":38650.0,"call_gex_1pct":41269890.80736163,"put_gex_1pct":-117883434.94384879,"net_gex_1pct":-76613544.13648716,"gross_gex_1pct":159153325.75121042,"call_oi":116,"put_oi":312},{"strike":38700.0,"call_gex_1pct":84587008.06705701,"put_gex_1pct":-127547625.80849911,"net_gex_1pct":-42960617.7414421,"gross_gex_1pct":212134633.8755561,"call_oi":241,"put_oi":335},{"strike":38750.0,"call_gex_1pct":45384530.290788986,"put_gex_1pct":-81480119.67300873,"net_gex_1pct":-36095589.38221974,"gross_gex_1pct":126864649.96379772,"call_oi":128,"put_oi":211},{"strike":38800.0,"call_gex_1pct":152761586.03527117,"put_gex_1pct":-386108079.0225704,"net_gex_1pct":-233346492.9872992,"gross_gex_1pct":538869665.0578415,"call_oi":438,"put_oi":989},{"strike":38850.0,"call_gex_1pct":64427417.175705776,"put_gex_1pct":-148881507.080939,"net_gex_1pct":-84454089.90523322,"gross_gex_1pct":213308924.2566448,"call_oi":184,"put_oi":386},{"strike":38900.0,"call_gex_1pct":115229497.59171689,"put_gex_1pct":-203178226.60788572,"net_gex_1pct":-87948729.01616883,"gross_gex_1pct":318407724.1996026,"call_oi":326,"put_oi":530},{"strike":38950.0,"call_gex_1pct":76790365.41492723,"put_gex_1pct":-122936128.67060322,"net_gex_1pct":-46145763.25567599,"gross_gex_1pct":199726494.08553046,"call_oi":223,"put_oi":326},{"strike":39000.0,"call_gex_1pct":585650184.1091403,"put_gex_1pct":-554973627.4982122,"net_gex_1pct":30676556.61092806,"gross_gex_1pct":1140623811.6073525,"call_oi":1717,"put_oi":1543},{"strike":39050.0,"call_gex_1pct":50922550.40812936,"put_gex_1pct":-77530810.25152639,"net_gex_1pct":-26608259.84339703,"gross_gex_1pct":128453360.65965575,"call_oi":153,"put_oi":227},{"strike":39100.0,"call_gex_1pct":170731563.13214856,"put_gex_1pct":-184058127.50613743,"net_gex_1pct":-13326564.373988867,"gross_gex_1pct":354789690.638286,"call_oi":529,"put_oi":528},{"strike":39150.0,"call_gex_1pct":85232285.688619,"put_gex_1pct":-131212144.08837768,"net_gex_1pct":-45979858.39975868,"gross_gex_1pct":216444429.77699667,"call_oi":272,"put_oi":391},{"strike":39200.0,"call_gex_1pct":232793148.0868372,"put_gex_1pct":-204889664.0681049,"net_gex_1pct":27903484.01873231,"gross_gex_1pct":437682812.1549421,"call_oi":777,"put_oi":650},{"strike":39250.0,"call_gex_1pct":63200460.188326016,"put_gex_1pct":-46579520.32172849,"net_gex_1pct":16620939.866597526,"gross_gex_1pct":109779980.5100545,"call_oi":219,"put_oi":153},{"strike":39300.0,"call_gex_1pct":202817259.56428218,"put_gex_1pct":-106059838.34895384,"net_gex_1pct":96757421.21532834,"gross_gex_1pct":308877097.913236,"call_oi":738,"put_oi":374},{"strike":39350.0,"call_gex_1pct":54785519.78658905,"put_gex_1pct":-38838243.72860909,"net_gex_1pct":15947276.057979956,"gross_gex_1pct":93623763.51519814,"call_oi":209,"put_oi":144},{"strike":39400.0,"call_gex_1pct":191286362.29385638,"put_gex_1pct":-89675678.03341247,"net_gex_1pct":101610684.26044391,"gross_gex_1pct":280962040.32726884,"call_oi":767,"put_oi":359},{"strike":39450.0,"call_gex_1pct":56986231.783103585,"put_gex_1pct":-31439088.631645955,"net_gex_1pct":25547143.15145763,"gross_gex_1pct":88425320.41474953,"call_oi":242,"put_oi":138},{"strike":39500.0,"call_gex_1pct":431958708.7784901,"put_gex_1pct":-125976794.913228,"net_gex_1pct":305981913.86526215,"gross_gex_1pct":557935503.6917181,"call_oi":1949,"put_oi":605},{"strike":39550.0,"call_gex_1pct":68524871.86867808,"put_gex_1pct":-25623407.120254517,"net_gex_1pct":42901464.74842356,"gross_gex_1pct":94148278.9889326,"call_oi":329,"put_oi":142},{"strike":39600.0,"call_gex_1pct":195854993.02669927,"put_gex_1pct":-39886479.35568173,"net_gex_1pct":155968513.67101753,"gross_gex_1pct":235741472.38238102,"call_oi":1008,"put_oi":253},{"strike":39650.0,"call_gex_1pct":53128514.9984994,"put_gex_1pct":-12975073.438279413,"net_gex_1pct":40153441.56021999,"gross_gex_1pct":66103588.43677881,"call_oi":293,"put_oi":98},{"strike":39700.0,"call_gex_1pct":113542145.9320806,"put_gex_1pct":-15990227.643050117,"net_gex_1pct":97551918.28903048,"gross_gex_1pct":129532373.57513072,"call_oi":671,"put_oi":157},{"strike":39750.0,"call_gex_1pct":41433992.45085972,"put_gex_1pct":-7247582.702340503,"net_gex_1pct":34186409.74851921,"gross_gex_1pct":48681575.153200224,"call_oi":266,"put_oi":76},{"strike":39800.0,"call_gex_1pct":139886721.74823928,"put_gex_1pct":-21668667.208328143,"net_gex_1pct":118218054.53991114,"gross_gex_1pct":161555388.9565674,"call_oi":962,"put_oi":242},{"strike":39850.0,"call_gex_1pct":40824703.13765446,"put_gex_1pct":-3792974.9984581703,"net_gex_1pct":37031728.13919629,"gross_gex_1pct":44617678.13611263,"call_oi":305,"put_oi":45},{"strike":39900.0,"call_gex_1pct":101363654.57661538,"put_gex_1pct":-6123994.04467168,"net_gex_1pct":95239660.5319437,"gross_gex_1pct":107487648.62128706,"call_oi":804,"put_oi":77},{"strike":39950.0,"call_gex_1pct":38248159.77441835,"put_gex_1pct":-3610025.9799938523,"net_gex_1pct":34638133.7944245,"gross_gex_1pct":41858185.7544122,"call_oi":329,"put_oi":48},{"strike":40000.0,"call_gex_1pct":557733872.1465783,"put_gex_1pct":-12471300.913349004,"net_gex_1pct":545262571.2332293,"gross_gex_1pct":570205173.0599273,"call_oi":5199,"put_oi":175},{"strike":40050.0,"call_gex_1pct":35934684.031508215,"put_gex_1pct":0.0,"net_gex_1pct":35934684.031508215,"gross_gex_1pct":35934684.031508215,"call_oi":362,"put_oi":0},{"strike":40100.0,"call_gex_1pct":44199911.96641212,"put_gex_1pct":0.0,"net_gex_1pct":44199911.96641212,"gross_gex_1pct":44199911.96641212,"call_oi":493,"put_oi":0},{"strike":40150.0,"call_gex_1pct":5467550.577198889,"put_gex_1pct":0.0,"net_gex_1pct":5467550.577198889,"gross_gex_1pct":5467550.577198889,"call_oi":66,"put_oi":0},{"strike":40200.0,"call_gex_1pct":78198503.43153366,"put_gex_1pct":0.0,"net_gex_1pct":78198503.43153366,"gross_gex_1pct":78198503.43153366,"call_oi":999,"put_oi":0},{"strike":40250.0,"call_gex_1pct":3404021.4067255966,"put_gex_1pct":0.0,"net_gex_1pct":3404021.4067255966,"gross_gex_1pct":3404021.4067255966,"call_oi":46,"put_oi":0},{"strike":40300.0,"call_gex_1pct":54079879.70421177,"put_gex_1pct":0.0,"net_gex_1pct":54079879.70421177,"gross_gex_1pct":54079879.70421177,"call_oi":784,"put_oi":0},{"strike":40350.0,"call_gex_1pct":6976290.472078962,"put_gex_1pct":0.0,"net_gex_1pct":6976290.472078962,"gross_gex_1pct":6976290.472078962,"call_oi":107,"put_oi":0},{"strike":40400.0,"call_gex_1pct":45804768.631986536,"put_gex_1pct":0.0,"net_gex_1pct":45804768.631986536,"gross_gex_1pct":45804768.631986536,"call_oi":756,"put_oi":0},{"strike":40450.0,"call_gex_1pct":7723476.554799525,"put_gex_1pct":0.0,"net_gex_1pct":7723476.554799525,"gross_gex_1pct":7723476.554799525,"call_oi":135,"put_oi":0},{"strike":40500.0,"call_gex_1pct":117305892.31668644,"put_gex_1pct":0.0,"net_gex_1pct":117305892.31668644,"gross_gex_1pct":117305892.31668644,"call_oi":2172,"put_oi":0},{"strike":40550.0,"call_gex_1pct":2140496.8200219194,"put_gex_1pct":0.0,"net_gex_1pct":2140496.8200219194,"gross_gex_1pct":2140496.8200219194,"call_oi":42,"put_oi":0},{"strike":40600.0,"call_gex_1pct":17817482.94699668,"put_gex_1pct":0.0,"net_gex_1pct":17817482.94699668,"gross_gex_1pct":17817482.94699668,"call_oi":389,"put_oi":0},{"strike":40650.0,"call_gex_1pct":3330086.231641726,"put_gex_1pct":0.0,"net_gex_1pct":3330086.231641726,"gross_gex_1pct":3330086.231641726,"call_oi":77,"put_oi":0},{"strike":40700.0,"call_gex_1pct":20104043.569666166,"put_gex_1pct":0.0,"net_gex_1pct":20104043.569666166,"gross_gex_1pct":20104043.569666166,"call_oi":487,"put_oi":0},{"strike":40800.0,"call_gex_1pct":41458654.053718224,"put_gex_1pct":0.0,"net_gex_1pct":41458654.053718224,"gross_gex_1pct":41458654.053718224,"call_oi":1101,"put_oi":0},{"strike":40900.0,"call_gex_1pct":18857111.17119771,"put_gex_1pct":0.0,"net_gex_1pct":18857111.17119771,"gross_gex_1pct":18857111.17119771,"call_oi":646,"put_oi":0},{"strike":41000.0,"call_gex_1pct":103445988.79669657,"put_gex_1pct":0.0,"net_gex_1pct":103445988.79669657,"gross_gex_1pct":103445988.79669657,"call_oi":3974,"put_oi":0},{"strike":41100.0,"call_gex_1pct":15573120.489730295,"put_gex_1pct":0.0,"net_gex_1pct":15573120.489730295,"gross_gex_1pct":15573120.489730295,"call_oi":658,"put_oi":0},{"strike":41200.0,"call_gex_1pct":27784681.83807278,"put_gex_1pct":0.0,"net_gex_1pct":27784681.83807278,"gross_gex_1pct":27784681.83807278,"call_oi":1343,"put_oi":0},{"strike":41300.0,"call_gex_1pct":10547484.498818949,"put_gex_1pct":0.0,"net_gex_1pct":10547484.498818949,"gross_gex_1pct":10547484.498818949,"call_oi":581,"put_oi":0},{"strike":41400.0,"call_gex_1pct":6174139.375038852,"put_gex_1pct":0.0,"net_gex_1pct":6174139.375038852,"gross_gex_1pct":6174139.375038852,"call_oi":467,"put_oi":0},{"strike":41500.0,"call_gex_1pct":17021333.781000692,"put_gex_1pct":0.0,"net_gex_1pct":17021333.781000692,"gross_gex_1pct":17021333.781000692,"call_oi":1480,"put_oi":0},{"strike":41600.0,"call_gex_1pct":5175208.471496618,"put_gex_1pct":0.0,"net_gex_1pct":5175208.471496618,"gross_gex_1pct":5175208.471496618,"call_oi":567,"put_oi":0},{"strike":41700.0,"call_gex_1pct":2699086.438696687,"put_gex_1pct":0.0,"net_gex_1pct":2699086.438696687,"gross_gex_1pct":2699086.438696687,"call_oi":341,"put_oi":0},{"strike":41800.0,"call_gex_1pct":2879769.9295795835,"put_gex_1pct":0.0,"net_gex_1pct":2879769.9295795835,"gross_gex_1pct":2879769.9295795835,"call_oi":426,"put_oi":0},{"strike":41900.0,"call_gex_1pct":1772275.3924542475,"put_gex_1pct":0.0,"net_gex_1pct":1772275.3924542475,"gross_gex_1pct":1772275.3924542475,"call_oi":293,"put_oi":0},{"strike":42000.0,"call_gex_1pct":15640520.62815293,"put_gex_1pct":0.0,"net_gex_1pct":15640520.62815293,"gross_gex_1pct":15640520.62815293,"call_oi":3434,"put_oi":0},{"strike":42100.0,"call_gex_1pct":1543321.9478946468,"put_gex_1pct":0.0,"net_gex_1pct":1543321.9478946468,"gross_gex_1pct":1543321.9478946468,"call_oi":394,"put_oi":0},{"strike":42200.0,"call_gex_1pct":3835354.199656985,"put_gex_1pct":0.0,"net_gex_1pct":3835354.199656985,"gross_gex_1pct":3835354.199656985,"call_oi":1025,"put_oi":0},{"strike":42300.0,"call_gex_1pct":662128.6042411776,"put_gex_1pct":0.0,"net_gex_1pct":662128.6042411776,"gross_gex_1pct":662128.6042411776,"call_oi":185,"put_oi":0},{"strike":42400.0,"call_gex_1pct":414533.3145418175,"put_gex_1pct":0.0,"net_gex_1pct":414533.3145418175,"gross_gex_1pct":414533.3145418175,"call_oi":137,"put_oi":0},{"strike":42500.0,"call_gex_1pct":2092441.061884269,"put_gex_1pct":0.0,"net_gex_1pct":2092441.061884269,"gross_gex_1pct":2092441.061884269,"call_oi":842,"put_oi":0},{"strike":42600.0,"call_gex_1pct":231289.63737601935,"put_gex_1pct":0.0,"net_gex_1pct":231289.63737601935,"gross_gex_1pct":231289.63737601935,"call_oi":97,"put_oi":0},{"strike":42700.0,"call_gex_1pct":180933.67848277077,"put_gex_1pct":0.0,"net_gex_1pct":180933.67848277077,"gross_gex_1pct":180933.67848277077,"call_oi":79,"put_oi":0},{"strike":42800.0,"call_gex_1pct":409914.20843325794,"put_gex_1pct":0.0,"net_gex_1pct":409914.20843325794,"gross_gex_1pct":409914.20843325794,"call_oi":228,"put_oi":0},{"strike":42900.0,"call_gex_1pct":22118651.875528723,"put_gex_1pct":0.0,"net_gex_1pct":22118651.875528723,"gross_gex_1pct":22118651.875528723,"call_oi":12786,"put_oi":0},{"strike":43500.0,"call_gex_1pct":1250.8107692755304,"put_gex_1pct":0.0,"net_gex_1pct":1250.8107692755304,"gross_gex_1pct":1250.8107692755304,"call_oi":2,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 38,000 | TAIFEX Proxy |
| 對應到期月份 | 202612W4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-21→2026-12-22) | +200 | TAIFEX Proxy snapshots (2026-12-21) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 114,675 | 115,371 | -696 | 80,680 | 80,911 | -231 | -465 | TAIFEX Proxy |
| 投信 | 1,200 | 280 | +920 | 0 | 0 | +0 | +920 | TAIFEX Proxy |
| 自營商 | 50,203 | 54,040 | -3,837 | 16,583 | 21,260 | -4,677 | +840 | TAIFEX Proxy |
| 三大法人合計 | 166,078 | 169,691 | -3,613 | 97,263 | 102,171 | -4,908 | +1,295 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 11.43 | 12.11 | -0.68 | 7.36 | 7.34 | +0.02 | -0.70 | TAIFEX Proxy |
| 投信 | 0.00 | 0.01 | -0.00 | 0.00 | 0.00 | +0 | -0.00 | TAIFEX Proxy |
| 自營商 | 4.92 | 5.14 | -0.23 | 1.54 | 2.40 | -0.86 | +0.63 | TAIFEX Proxy |
| 三大法人合計 | 16.35 | 17.26 | -0.91 | 8.90 | 9.74 | -0.84 | -0.07 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 8,818 | TAIFEX Proxy |
| 買權空方 OI | 9,937 | TAIFEX Proxy |
| 買權多空淨 OI | -1,119 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-21→2026-12-22) | -152 | TAIFEX Proxy snapshots (2026-12-21) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 6,290 | TAIFEX Proxy |
| 賣權空方 OI | 5,883 | TAIFEX Proxy |
| 賣權多空淨 OI | +407 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-21→2026-12-22) | -31 | TAIFEX Proxy snapshots (2026-12-21) |
- 資料日期：買權 2026-12-22／賣權 2026-12-22 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-22；多方 OI 60,714；空方 OI 82,642；淨 OI -21,928
- 賣權所有契約前十大基準：資料日期 2026-12-22；多方 OI 42,534；空方 OI 37,784；淨 OI +4,750

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | -2,031 | 2026-12-21→2026-12-22 | TAIFEX Proxy snapshots (2026-12-21) |
| 買權前十大 | -152 | 2026-12-21→2026-12-22 | TAIFEX Proxy snapshots (2026-12-21) |
| 賣權前十大 | -31 | 2026-12-21→2026-12-22 | TAIFEX Proxy snapshots (2026-12-21) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-22；本次報告產製時間：2026-12-23 08:59:51；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-22`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-21`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-21）：日期 `2026-12-21`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- 部分取得欄位 (0)：無
- 註記：同 T0 穩定：53 格新舊皆有值，沿用前版（不再靜默覆寫）；涉及資料列：二、重要市場／1. 美股指數／Nasdaq Composite、二、重要市場／1. 美股指數／Nasdaq 100、二、重要市場／1. 美股指數／費城半導體 SOX、二、重要市場／1. 美股指數／VIX、二、重要市場／2. 亞洲主要指數／日經225、二、重要市場／2. 亞洲主要指數／韓國KOSPI、二、重要市場／2. 亞洲主要指數／香港恆生、二、重要市場／2. 亞洲主要指數／上海綜合、二、重要市場／2. 亞洲主要指數／深圳成分、二、重要市場／3. 美股指數期貨／S&P500期貨、二、重要市場／3. 美股指數期貨／Nasdaq100期貨、二、重要市場／3. 美股指數期貨／道瓊期貨、二、重要市場／3. 美股指數期貨／Russell2000期貨、二、重要市場／4. 美國國債殖利率／美國 10 年期殖利率、二、重要市場／4. 美國國債殖利率／美國 30 年期殖利率、二、重要市場／5. 主要匯率／USD/TWD、二、重要市場／5. 主要匯率／DXY美元指數、二、重要市場／5. 主要匯率／USD/JPY、二、重要市場／5. 主要匯率／USD/KRW、二、重要市場／6. 台灣相關ADR／台積電ADR、二、重要市場／6. 台灣相關ADR／聯電ADR、二、重要市場／6. 台灣相關ADR／日月光ADR、二、重要市場／7. 原油黃金Bitcoin／WTI原油期貨、二、重要市場／7. 原油黃金Bitcoin／黃金期貨
- 註記：同 T0 年齡門檻：3 格因資料日期過期未沿用（維持 unavailable）；涉及資料列：二、重要市場／1. 美股指數／Dow Jones
- 真實缺失：3 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (3)：美股指數.Dow Jones(^DJI).price, 美股指數.Dow Jones(^DJI).change, 美股指數.Dow Jones(^DJI).pct（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-22；到期月份 202612W4；到期日 20261223；合約 32400:C:2;32400:P:739;32500:P:47;32600:C:1;32600:P:31;32700:P:30;32800:C:1;32800:P:63;32900:P:71;33000:C:1;33000:P:431;33100:C:1;33100:P:293;33200:C:1;33200:P:38;33300:C:1;33300:P:51;33400:C:1;33400:P:52;33500:C:3;33500:P:186;33600:P:73;33700:C:1;33700:P:81;33800:C:2;33800:P:49;33900:C:1;33900:P:18;34000:C:2;34000:P:434;34100:C:1;34100:P:125;34200:C:3;34200:P:70;34300:C:2;34300:P:37;34400:C:1;34400:P:58;34500:C:3;34500:P:278;34600:C:2;34600:P:71;34700:C:5;34700:P:100;34800:C:2;34800:P:220;34900:C:3;34900:P:135;35000:C:56;35000:P:1291;35050:C:1;35050:P:80;35100:C:3;35100:P:189;35150:C:1;35150:P:105;35200:C:3;35200:P:122;35250:C:2;35250:P:94;35300:C:15;35300:P:121;35350:C:6;35350:P:73;35400:C:3;35400:P:101;35450:C:3;35450:P:85;35500:C:69;35500:P:781;35550:C:3;35550:P:104;35600:P:161;35650:C:2;35650:P:72;35700:C:4;35700:P:170;35750:C:2;35750:P:118;35800:C:37;35800:P:281;35850:C:15;35850:P:112;35900:C:3600;35900:P:183;35950:C:24;35950:P:214;36000:C:18;36000:P:1810;36050:C:29;36050:P:121;36100:C:1900;36100:P:114;36150:C:5;36150:P:72;36200:C:38;36200:P:222;36250:C:8;36250:P:53;36300:C:12;36300:P:174;36350:C:3;36350:P:54;36400:C:7;36400:P:293;36450:C:3;36450:P:277;36500:C:20;36500:P:648;36550:C:3;36550:P:72;36600:C:13;36600:P:447;36650:C:10;36650:P:190;36700:C:20;36700:P:243;36750:C:5;36750:P:124;36800:C:11;36800:P:500;36850:C:8;36850:P:145;36900:C:18;36900:P:373;36950:C:15;36950:P:135;37000:C:65;37000:P:1832;37050:C:5;37050:P:105;37100:C:20;37100:P:277;37150:C:6;37150:P:80;37200:C:16;37200:P:271;37250:C:15;37250:P:111;37300:C:28;37300:P:253;37350:C:27;37350:P:178;37400:C:39;37400:P:393;37450:C:11;37450:P:121;37500:C:178;37500:P:1281;37550:C:22;37550:P:174;37600:C:43;37600:P:1666;37650:C:36;37650:P:159;37700:C:3807;37700:P:701;37750:C:21;37750:P:318;37800:C:3871;37800:P:977;37850:C:22;37850:P:214;37900:C:3749;37900:P:752;37950:C:19;37950:P:232;38000:C:246;38000:P:2802;38050:C:38;38050:P:150;38100:C:159;38100:P:287;38150:C:50;38150:P:378;38200:C:159;38200:P:455;38250:C:65;38250:P:214;38300:C:140;38300:P:405;38350:C:86;38350:P:143;38400:C:83;38400:P:641;38450:C:69;38450:P:223;38500:C:371;38500:P:1763;38550:C:99;38550:P:302;38600:C:225;38600:P:894;38650:C:116;38650:P:312;38700:C:241;38700:P:335;38750:C:128;38750:P:211;38800:C:438;38800:P:989;38850:C:184;38850:P:386;38900:C:326;38900:P:530;38950:C:223;38950:P:326;39000:C:1717;39000:P:1543;39050:C:153;39050:P:227;39100:C:529;39100:P:528;39150:C:272;39150:P:391;39200:C:777;39200:P:650;39250:C:219;39250:P:153;39300:C:738;39300:P:374;39350:C:209;39350:P:144;39400:C:767;39400:P:359;39450:C:242;39450:P:138;39500:C:1949;39500:P:605;39550:C:329;39550:P:142;39600:C:1008;39600:P:253;39650:C:293;39650:P:98;39700:C:671;39700:P:157;39750:C:266;39750:P:76;39800:C:962;39800:P:242;39850:C:305;39850:P:45;39900:C:804;39900:P:77;39950:C:329;39950:P:48;40000:C:5199;40000:P:175;40050:C:362;40050:P:59;40100:C:493;40100:P:75;40150:C:66;40150:P:2;40200:C:999;40200:P:40;40250:C:46;40250:P:3;40300:C:784;40300:P:18;40350:C:107;40400:C:756;40400:P:14;40450:C:135;40500:C:2172;40500:P:27;40550:C:42;40600:C:389;40600:P:11;40650:C:77;40650:P:2;40700:C:487;40700:P:11;40800:C:1101;40800:P:14;40900:C:646;40900:P:5;41000:C:3974;41000:P:6;41100:C:658;41100:P:3;41200:C:1343;41200:P:2;41300:C:581;41300:P:3;41400:C:467;41500:C:1480;41500:P:22;41600:C:567;41600:P:1;41700:C:341;41700:P:1;41800:C:426;41900:C:293;41900:P:12;42000:C:3434;42000:P:2;42100:C:394;42200:C:1025;42300:C:185;42400:C:137;42500:C:842;42600:C:97;42700:C:79;42800:C:228;42900:C:12786;43500:C:2
- 法人部位基準：資料日期 2026-12-22；外資期貨日淨 +2,373；外資選擇權日淨 -696；自營商期貨日淨 +13；自營商選擇權日淨 -3,837
- 牆位基準：資料日期 2026-12-22；到期月份 202612W4；Call Wall 42,900；Put Wall 38,000；Max Pain 38,000
- 比例基準：資料日期 2026-12-22；成交量比例 85.16；OI 比例 61.35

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-22；估值 1253 檔；8 檔採最近有效收盤價（價格日期 20261221 至 20261222）；Blave 同 T0 交叉驗證 158.9830%；差異 0.008 個百分點；門檻 <1.00 個百分點；PASS）`
- sbl_bal：`TWSE TWT72U（SLBNLB；上市+上櫃）`
- sbl_sale_bal_listed：`TWSE TWT93U（上市）`
- sbl_sale_bal_otc：`TPEx OpenAPI tpex_margin_sbl（上櫃）`
- sbl_sale_chg_listed：`TWSE TWT93U（上市）`
- sbl_sale_chg_otc：`TPEx OpenAPI tpex_margin_sbl（上櫃）`
- sbl_sale_bal：`TWSE TWT93U（上市） + TPEx OpenAPI tpex_margin_sbl（上櫃）`
- sbl_sale_chg：`TWSE TWT93U（上市） + TPEx OpenAPI tpex_margin_sbl（上櫃）`
- 期貨選擇權：`TAIFEX Proxy`
- 新聞：台股 Yahoo／國際 Fed＋CNBC＋MarketWatch；台股 Yahoo（不足時財訊快報備援）/ 國際 Fed 公告＋CNBC＋MarketWatch RSS；Fed 無摘要；investing 港股為主已退役；cnyes CSR、wantgoo JS 算繪、中央社/台灣央行路徑待查，未採用
- 美股/亞股/期貨/匯率/ADR/商品：`Yahoo Finance Chart API`；美債：`Yahoo Finance (備援)`
- 註記：重要市場新鮮度異常，已排除舊行情：美股指數 Dow Jones（^DJI，資料日期 2026-12-21；Dow Jones資料日期 2026-12-21 與美國最近已收盤交易日 2026-12-22 不一致（寧可缺失，不沿用過時數據，已排除））
<!-- QUOTE_STALE_SYMBOLS:^DJI -->
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；8 檔採最近有效收盤價（價格日期 20261221 至 20261222）。Blave 同 T0 交叉驗證 158.9830%；差異 0.008 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- 註記：上櫃借券賣出由 TPEx OpenAPI tpex_margin_sbl 備援補齊 (S47 未取得)
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-22）為真相來源，已種入 futures-institutional、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-22 與預期夜盤交易日 2026-12-23 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：GEX 來源：Worker 快照 bundle（傍晚收集，資料日期 2026-12-22，快照優先）
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-22，快照優先）
- TAIFEX 註記：選擇權 OI 前日變化採共同有效合約計算：主力=202612W4; 共同合約=314; 本日有效/識別合約=338/338（覆蓋率 92.9%，OI 缺值/無效 0）；前日有效/識別合約=314/314（覆蓋率 100.0%，OI 缺值/無效 0）；僅本日/僅前日有效合約=24 / 0，未補零
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | -158.1 | -105,166 | +2,373 | +2,206 | -696 | -231 | 趨勢偏空 | 趨勢偏空 | twse-proxy／TAIFEX Proxy |
| 投信 | -20.6 | +100,254 | -2,132 | +0 | +920 | +0 | 避險／對沖 | 趨勢偏多 | twse-proxy／TAIFEX Proxy |
| 自營商 | +0.1 | -3,277 | +13 | +40 | -3,837 | -4,677 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
