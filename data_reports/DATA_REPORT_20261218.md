# DATA_REPORT_20261218

- 報告日期：`2026-12-19`
- T0 交易日期：`2026-12-18`
- 首次資料產出時間：`2026-12-19 08:43:35`
- 本次更新開始時間：`2026-12-21 08:56:10`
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
| 加權指數 | 38,437.38 | 點 | twse-proxy |
| 開盤 | 39,030.44 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 39,409.04 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 38,131.29 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 38,437.38 | 點 | twse-proxy |
| 漲跌點數 | 170.15 | 點 | twse-proxy |
| 漲跌幅 | +0.44 | % | twse-proxy |
| 成交金額 | 10,597.0 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 600 | twse-proxy |
| 下跌家數 | 411 | twse-proxy |
| 平盤家數 | 69 | twse-proxy |
| 漲停家數 | 28 | twse-proxy |
| 跌停家數 | 2 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 388 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 413 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 76 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 22 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 4 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +207.7 | 億元 | twse-proxy /institutional |
| 投信 | -10.8 | 億元 | twse-proxy /institutional |
| 自營商 | +17.8 | 億元 | twse-proxy /institutional |
| 三大法人合計 | +214.7 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-18；估值 1254 檔；3 檔採最近有效收盤價（價格日期 20261209 至 20261218）；Blave 同 T0 交叉驗證 158.7730%；差異 0.001 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,512.2 | 億元 | 沿用前版（原來源：HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)） |
| 融資增減 | -24.9 | 億元 | 沿用前版（原來源：HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)） |
| 融券餘額 | 214,535 | 張 | 沿用前版（原來源：HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)） |
| 融券增減 | 2,188 | 張 | 沿用前版（原來源：HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)） |
| 融資維持率 | 158.77 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-18；估值 1254 檔；3 檔採最近有效收盤價（價格日期 20261209 至 20261218）；Blave 同 T0 交叉驗證 158.7730%；差異 0.001 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,302,315 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,370,304.885 | 1,974,182.759 | 19,344,487.644 | 張 |
| 借券賣出增減 | -63,571.661 | -16,126 | -79,697.661 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261218`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-21T08:56:23+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261218`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-21T08:56:22+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 10,597.0 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,904.9 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 12,502.0 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,301.33 | 104.73 | +1.46 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 24,888.18 | 468.00 | +1.92 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,826.76 | 420.47 | +1.53 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 49,574.63 | 600.84 | +1.23 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 10,194.41 | 14.38 | +0.14 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 17.39 | -2.99 | -14.67 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 60,482.35 | 716.39 | +1.20 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | Asia/Tokyo | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 韓國KOSPI | ^KS11 | 5,150.48 | -3.18 | -0.06 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | Asia/Seoul | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 香港恆生 | ^HSI | 22,006.64 | 133.97 | +0.61 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,619.74 | 3.70 | +0.10 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,722.55 | -90.68 | -0.84 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,373.00 | 176.75 | +2.46 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 28,126.00 | 740.25 | +2.70 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,017.00 | 1,047.00 | +2.14 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,709.10 | 38.50 | +1.44 | 2026-12-18 | 2026-12-19T00:43:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.81 | 0.00 | 18-DEC-26 | 2026-12-21T00:56:15+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.98 | 0.01 | 2026-12-18 | 2026-12-19T00:43:42+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.41 | 0.00 | 18-DEC-26 | 2026-12-21T00:56:15+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.37 | 0.01 | 2026-12-18 | 2026-12-19T00:43:42+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.07 | -0.03 | -0.08 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.44 | 0.39 | +0.37 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.78 | 0.28 | +0.18 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,344.02 | 5.22 | +0.39 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 355.06 | -2.01 | -0.56 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 13.38 | -0.30 | -2.19 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 33.46 | -0.38 | -1.12 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 81.05 | -0.46 | -0.56 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,675.10 | -59.50 | -1.59 | 2026-12-18 | 2026-12-19T00:43:40+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 45,876.60 | -1,170.24 | -2.49 | 2026-12-21 | 2026-12-21T00:56:13+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：台股爆兆元量守紅盤 營建機器人輪番攻漲停
  - 來源：Yahoo 台股；發布時間：2026-12-18T09:27:45Z；台北時間：2026-12-18 17:27
  - 摘要：台股3萬9得而復失，周線仍大漲逾1,600點！加權指數今(18)日早盤一度衝上39,409.04點，漲逾千點，隨後獲利了結賣壓出籠，盤中一度翻黑，終場上漲170.15點、漲幅0.44%，收在38,437.38點，周線上漲1,622.99點。
  - 原文連結：https://tw.stock.yahoo.com/news/3%E8%90%AC9%E6%9B%87%E8%8A%B1%E4%B8%80%E7%8F%BE%E5%8F%B0%E8%82%A1%E7%88%86%E5%85%86%E5%85%83%E9%87%8F%E5%AE%88%E4%BD%8F%E7%B4%85%E7%9B%A4%EF%BC%81%E7%87%9F%E5%BB%BA%E8%82%A1%E3%80%81%E6%A9%9F%E5%99%A8%E4%BA%BA%E8%BB%8D%E5%9C%98%E8%BC%AA%E7%95%AA%E4%BA%AE%E7%87%88-%E8%90%AC%E5%85%83%E7%B4%85%E5%8C%85%E6%8B%9A%E8%BE%B2%E6%9B%86%E5%B9%B4%E5%89%8D%E5%A0%B1%E5%88%B0%EF%BD%9Cyahoo%E8%B2%A1%E7%B6%93%E6%8E%83%E6%8F%8F-092745789.html
- 事件2：立院二讀通過先行動支 農曆年前普發一萬有望
  - 來源：Yahoo 台股；發布時間：2026-12-18T09:32:56Z；台北時間：2026-12-18 17:32
  - 摘要：年關將近，外界關注明年農曆春節前能否普發現金一萬元。立法院朝野黨團今天（18日）下午表決，二讀通過「116年度中央政府總預算普發現金先予動支案」，針對全民普發現金新台幣一萬元，金額為2357億1727萬元，立法院同意先行予以動支。出席的93
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%99%AE%E7%99%BC%E4%B8%80%E8%90%AC%E7%AB%8B%E9%99%A2%E9%80%9A%E9%81%8E-%E8%BE%B2%E6%9B%86%E5%B9%B4%E5%89%8D%E6%9C%89%E6%9C%9B%E6%8B%BF%E5%88%B0%E3%80%8Cai%E7%B4%85%E5%88%A9%E7%B4%85%E5%8C%85%E3%80%8D%E8%97%8D45%E5%B8%AD%E8%B4%8A%E6%88%90%E3%80%81%E7%99%BD8%E5%B8%AD%E5%85%A8%E5%8F%8D%E5%B0%8D%E3%80%81%E7%B6%A0%E5%85%A8%E6%A3%84%E6%AC%8A-085522687.html
- 事件3：最低工資明年破3萬！營利事業「符合要件」經濟部每人每月補貼1400元維期半年
  - 來源：Yahoo 台股；發布時間：2026-12-19T00:10:00Z；台北時間：2026-12-19 08:10
  - 摘要：勞動部已拍板明年最低工資將突破3萬元，月薪從今年29500元漲到30900元，調高1400元；時薪也從196元漲到205元，調高9元。為減輕營利事業因最低工資上調的負擔，經濟部已公布2027年薪資補貼方案，符合要件的營利事業，每人每月可獲補
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%9C%80%E4%BD%8E%E5%B7%A5%E8%B3%87%E6%98%8E%E5%B9%B4%E7%A0%B43%E8%90%AC-%E7%87%9F%E5%88%A9%E4%BA%8B%E6%A5%AD-%E7%AC%A6%E5%90%88%E8%A6%81%E4%BB%B6-%E7%B6%93%E6%BF%9F%E9%83%A8%E6%AF%8F%E4%BA%BA%E6%AF%8F%E6%9C%88%E8%A3%9C%E8%B2%BC1400%E5%85%83%E7%B6%AD%E6%9C%9F%E5%8D%8A%E5%B9%B4-001000152.html
- 事件4：國安基金僅5000億元難成「擋土牆」？謝金河贊成調高額度：銀彈不足如何守住攻擊？
  - 來源：Yahoo 台股；發布時間：2026-12-19T00:00:00Z；台北時間：2026-12-19 08:00
  - 摘要：[FTNN新聞網]記者王凱暄／綜合報導近期國安基金規模是否該調整引起市場、投資人廣泛討論，立法院財政委員會於本月17日就國安基金是否該擴增規模召開公聽會，...
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%9C%8B%E5%AE%89%E5%9F%BA%E9%87%91%E5%83%855000%E5%84%84%E5%85%83%E9%9B%A3%E6%88%90-%E6%93%8B%E5%9C%9F%E7%89%86-%E8%AC%9D%E9%87%91%E6%B2%B3%E8%B4%8A%E6%88%90%E8%AA%BF%E9%AB%98%E9%A1%8D%E5%BA%A6-%E9%8A%80%E5%BD%88%E4%B8%8D%E8%B6%B3%E5%A6%82%E4%BD%95%E5%AE%88%E4%BD%8F%E6%94%BB%E6%93%8A-000000826.html
- 事件5：同樣月租2萬元！四種出租方式比較　房東全年應稅租賃所得最多差11萬2,800元
  - 來源：Yahoo 台股；發布時間：2026-12-19T00:00:00Z；台北時間：2026-12-19 08:00
  - 摘要：同樣一間住宅，每月收租2萬元，出租一年都是24萬元，但房東最後要併入綜合所得總額的租賃所得，會因出租方式和適用資格而不同
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%90%8C%E6%A8%A3%E6%9C%88%E7%A7%9F2%E8%90%AC%E5%85%83%EF%BC%81%E5%9B%9B%E7%A8%AE%E5%87%BA%E7%A7%9F%E6%96%B9%E5%BC%8F%E6%AF%94%E8%BC%83-%E6%88%BF%E6%9D%B1%E5%85%A8%E5%B9%B4%E6%87%89%E7%A8%85%E7%A7%9F%E8%B3%83%E6%89%80%E5%BE%97%E6%9C%80%E5%A4%9A%E5%B7%AE11%E8%90%AC2800%E5%85%83-000000373.html
- 事件6：公司年末尾牙季留意！進貨當抽獎禮品留意報稅眉角 報錯當心挨罰
  - 來源：Yahoo 台股；發布時間：2026-12-19T00:00:00Z；台北時間：2026-12-19 08:00
  - 摘要：適逢歲末年終，許多公司行號為酬勞員工辛勞，紛紛籌辦尾牙聚餐、抽獎活動或採購年節禮品，犒賞員工或餽贈往來客戶。財政部北區國稅局提醒，這些貨品或勞務，其取得的進項稅額，依規定不得申報扣抵銷項稅額；若將原本預計拿來銷售的商品，轉作尾牙抽獎禮品或餽
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%85%AC%E5%8F%B8%E5%B9%B4%E6%9C%AB%E5%B0%BE%E7%89%99%E5%AD%A3%E7%95%99%E6%84%8F-%E9%80%B2%E8%B2%A8%E7%95%B6%E6%8A%BD%E7%8D%8E%E7%A6%AE%E5%93%81%E7%95%99%E6%84%8F%E5%A0%B1%E7%A8%85%E7%9C%89%E8%A7%92-%E5%A0%B1%E9%8C%AF%E7%95%B6%E5%BF%83%E6%8C%A8%E7%BD%B0-000000016.html
- 事件7：Federal Reserve Board invites comment on proposal to update more than 20 fixed-dollar thresholds across its banking regulations to reflect changes in the economy
  - 來源：Federal Reserve；發布時間：Thu, 17 Dec 2026 20:30:00 GMT；台北時間：2026-12-18 04:30
  - 摘要：Federal Reserve Board invites comment on proposal to update more than 20 fixed-dollar thresholds across its banking regulations to reflect changes in 
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261217a.htm
- 事件8：Federal Reserve Board issues enforcement action with former employee of Heritage State Bank
  - 來源：Federal Reserve；發布時間：Thu, 17 Dec 2026 16:00:00 GMT；台北時間：2026-12-18 00:00
  - 摘要：Federal Reserve Board issues enforcement action with former employee of Heritage State Bank
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/enforcement20261217a.htm
- 事件9：Federal Reserve Board announces termination of enforcement action with Peoples-Marion Bancorp, Inc. and The Peoples Bank
  - 來源：Federal Reserve；發布時間：Thu, 17 Dec 2026 16:00:00 GMT；台北時間：2026-12-18 00:00
  - 摘要：Federal Reserve Board announces termination of enforcement action with Peoples-Marion Bancorp, Inc. and The Peoples Bank
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/enforcement20261217b.htm
- 事件10：The Fed is rethinking how it signals interest rates. What could replace the ‘dot plot’?
  - 來源：CNBC；發布時間：Fri, 18 Dec 2026 17:11:02 GMT；台北時間：2026-12-19 01:11
  - 摘要：The central bank's famous "dot plot" faces an uncertain future.
  - 原文連結：https://www.cnbc.com/2026/12/18/fed-dot-plot-interest-rate-projections-2027.html
- 事件11：New York Fed President Williams says AI-driven inflation likely will require higher interest rates
  - 來源：CNBC；發布時間：Fri, 18 Dec 2026 19:54:20 GMT；台北時間：2026-12-19 03:54
  - 摘要：Williams told CNBC in a live interview that AI is creating demand in the economy that is driving up prices.
  - 原文連結：https://www.cnbc.com/2026/12/18/fed-williams-ai-inflation-interest-rates.html
- 事件12：Another hot IPO is fast-tracked into the Nasdaq 100 — plus, Micron moves up the AI food chain
  - 來源：CNBC；發布時間：Fri, 18 Dec 2026 19:31:31 GMT；台北時間：2026-12-19 03:31
  - 摘要：Every weekday, the Investing Club releases the Homestretch; an actionable afternoon update just in time for the last hour of trading.
  - 原文連結：https://www.cnbc.com/investingclub/2026/12/18/another-hot-ipo-fast-tracked-into-the-ndx-micron-moves-up-ai-food-chain.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-18

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 39,500 | 點 | TAIFEX Proxy |
| 最高價 | 39,667 | 點 | TAIFEX Proxy |
| 最低價 | 38,400 | 點 | TAIFEX Proxy |
| 收盤價 | 38,757 | 點 | TAIFEX Proxy |
| 漲跌點數 | +220 | 點 | TAIFEX Proxy |
| 漲跌幅 | +0.57 | % | TAIFEX Proxy |
| 成交量 | 71,265 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 39,667 / 38,400 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,670 | 點 | TAIFEX Proxy |
| 最高價 | 39,766 | 點 | TAIFEX Proxy |
| 最低價 | 38,651 | 點 | TAIFEX Proxy |
| 收盤價 | 39,571 | 點 | TAIFEX Proxy |
| 漲跌點數 | +842 | 點 | TAIFEX Proxy |
| 漲跌幅 | +2.17 | % | TAIFEX Proxy |
| 成交量 | 35,406 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 39,766 / 38,651 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 3,820 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資空方 OI | 108,451 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資多空淨 OI | -104,631 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信多方 OI | 103,940 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信空方 OI | 3,391 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信多空淨 OI | +100,549 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商多方 OI | 1,688 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商空方 OI | 3,859 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商多空淨 OI | -2,171 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計多方 OI | 109,448 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計空方 OI | 115,701 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計多空淨 OI | -6,253 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資多空淨 OI 變化 | -2,696 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信多空淨 OI 變化 | +773 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商多空淨 OI 變化 | -1,016 | 沿用前版（原來源：TAIFEX Proxy） |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 105,332 | TAIFEX Proxy |
| 前十大交易人空方 OI | 89,457 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +15,875 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-17→2026-12-18) | +745 | TAIFEX Proxy snapshots (2026-12-17) |
- 資料日期：2026-12-18 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-18；多方 OI 105,392；空方 OI 89,732；淨 OI +15,660

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 65,593 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 68,476 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -2,883 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 20,011 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 19,994 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +17 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -2,900 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | +773 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | +773 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | -1,021 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | -114 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -907 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | -3,131 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | -97 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -246.1 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | -7.5 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 38,757 | TAIFEX Proxy |
| 加權指數價格 | 38,437.38 | twse-proxy |
| 台指期與加權指數價差 | +319.62 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.83 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +319.62 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | +814 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 38,757 | 39,571 | -814 | TAIFEX Proxy |
| 成交量 | 71,265 | 35,406 | +35,859 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-2,939（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 65,593 | 68,476 | -2,883 | 20,011 | 19,994 | +17 | -2,900 | 3,820 | 108,451 | -104,631 | -2,696 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信 | 1,058 | 285 | +773 | 0 | 0 | +0 | +773 | 103,940 | 3,391 | +100,549 | +773 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 | 4,480 | 5,501 | -1,021 | 265 | 379 | -114 | -907 | 1,688 | 3,859 | -2,171 | -1,016 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計 | 71,131 | 74,262 | -3,131 | 20,276 | 20,373 | -97 | -3,034 | 109,448 | 115,701 | -6,253 | -2,939 | 沿用前版（原來源：TAIFEX Proxy） |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 105,332 | TAIFEX Proxy |
| 前十大交易人空方 OI | 89,457 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +15,875 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-17→2026-12-18) | +745 | TAIFEX Proxy snapshots (2026-12-17) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 33.19% | TAIFEX Proxy |
| 夜盤漲跌點數 | +842 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +17 | TAIFEX Proxy |
| 流量分類 | 劇本一 | 規則對應 |
| 分類條件 | 夜盤上漲＋外資偏多 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-18 | TAIFEX Proxy |
| 到期月份／到期日 | 202701 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-21 08:56:10 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 7,699 | TAIFEX Proxy |
| Call 總未平倉量 OI | 15,961 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-17→2026-12-18) | +780 | TAIFEX Proxy snapshot bundle (2026-12-17→2026-12-18) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 4,152 | TAIFEX Proxy |
| Put 總未平倉量 OI | 8,555 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-17→2026-12-18) | +1,035 | TAIFEX Proxy snapshot bundle (2026-12-17→2026-12-18) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.85 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.87 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.54 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-17→2026-12-18) | -11.04 | 百分點（pp） | 端點未提供 |
| Call／Put OI 比例變化 (2026-12-17→2026-12-18) | -18.86 | 百分點（pp） | 端點未提供 |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 132,810 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Call日賣 | 124,991 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Call日淨 | +7,819 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Put日買 | 150,574 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Put日賣 | 152,423 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Put日淨 | -1,849 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Call夜買 | 17,407 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Call夜賣 | 17,252 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Call夜淨 | +155 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Put夜買 | 14,341 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Put夜賣 | 15,009 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Put夜淨 | -668 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 日盤淨總量 | +9,668 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +7,664 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資 Put日夜淨增減 (日－夜) | -1,181 | 沿用前版（原來源：TAIFEX Proxy） |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 98,851 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Call日賣 | 111,371 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Call日淨 | -12,520 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Put日買 | 77,225 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Put日賣 | 92,230 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Put日淨 | -15,005 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Call夜買 | 7,636 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Call夜賣 | 8,180 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Call夜淨 | -544 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Put夜買 | 6,752 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Put夜賣 | 8,197 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Put夜淨 | -1,445 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 日盤淨總量 | +2,485 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | -11,976 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 Put日夜淨增減 (日－夜) | -13,560 | 沿用前版（原來源：TAIFEX Proxy） |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 42,000 | 1,221 | TAIFEX Proxy |
| Call OI 第2大履約價 | 50,000 | 952 | TAIFEX Proxy |
| Call OI 第3大履約價 | 44,000 | 926 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,000 | 1,221 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,000 | 1,221 | 7.65% | TAIFEX Proxy |
| C2 | 50,000 | 952 | 5.96% | TAIFEX Proxy |
| C3 | 44,000 | 926 | 5.8% | TAIFEX Proxy |
| C4 | 38,100 | 913 | 5.72% | TAIFEX Proxy |
| C5 | 43,000 | 822 | 5.15% | TAIFEX Proxy |
| C6 | 46,000 | 780 | 4.89% | TAIFEX Proxy |
| C7 | 40,000 | 631 | 3.95% | TAIFEX Proxy |
| C8 | 45,000 | 498 | 3.12% | TAIFEX Proxy |
| C9 | 38,000 | 492 | 3.08% | TAIFEX Proxy |
| C10 | 38,200 | 446 | 2.79% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 30,600 | 671 | TAIFEX Proxy |
| Put OI 第2大履約價 | 40,000 | 642 | TAIFEX Proxy |
| Put OI 第3大履約價 | 37,000 | 531 | TAIFEX Proxy |
| Put OI 最大履約價 | 30,600 | 671 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 30,600 | 671 | 7.84% | TAIFEX Proxy |
| P2 | 40,000 | 642 | 7.5% | TAIFEX Proxy |
| P3 | 37,000 | 531 | 6.21% | TAIFEX Proxy |
| P4 | 39,000 | 427 | 4.99% | TAIFEX Proxy |
| P5 | 36,000 | 422 | 4.93% | TAIFEX Proxy |
| P6 | 35,500 | 405 | 4.73% | TAIFEX Proxy |
| P7 | 36,500 | 347 | 4.06% | TAIFEX Proxy |
| P8 | 32,000 | 322 | 3.76% | TAIFEX Proxy |
| P9 | 35,000 | 301 | 3.52% | TAIFEX Proxy |
| P10 | 31,000 | 253 | 2.96% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 39,000 (+208) | TAIFEX Proxy snapshot bundle (2026-12-17→2026-12-18) |
| Call OI 減少最多的履約價（共同合約） | 40,000 (-254) | TAIFEX Proxy snapshot bundle (2026-12-17→2026-12-18) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 37,000 (+173) | TAIFEX Proxy snapshot bundle (2026-12-17→2026-12-18) |
| Put OI 減少最多的履約價（共同合約） | 36,500 (-14) | TAIFEX Proxy snapshot bundle (2026-12-17→2026-12-18) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-17→2026-12-18) | +0 | 本日 Chain 不完整（requested_expiry_not_found） |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 30,600 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-17→2026-12-18) | -9,400 | 本日 Chain 不完整（requested_expiry_not_found） |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 37,900.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612W4 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-23 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612W4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-23 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202701 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-18 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | 前一交易日 Proxy（2026-12-17；僅供歷史參考，不作當日正式 Flip） | options-market-structure-compact (proxy) |
| Gamma Flip 價位 | 37,039.39 | options-market-structure-compact (proxy) |
| Gamma Flip 來源到期月份 | 202612F3 | options-market-structure-compact (proxy) |
| Gamma Flip 來源到期日 | 2026-12-18 | options-market-structure-compact (proxy) |
| Gamma Flip 資料日期 | 2026-12-17 | TAIFEX Proxy (options-market-structure-compact (proxy)) |
| GEX 實際使用到期月份 | 202612W4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-23 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-18 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202701 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 40,553 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 40,553 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 10,400 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 10,336 | TAIFEX Gamma model（逐履約價） |
- 使用限制：此值為前一交易日 Proxy，並非 T0 正式 Gamma Flip；其到期月份可能與 T0 正式 GEX 不同，不得直接互相驗證或作為當日 Gamma 區域判斷。
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**Gamma Flip Proxy 零交叉搜尋診斷**
- 搜尋標的區間：34,440.51～42,093.95
- 搜尋步長／計算次數：10.00／261
- 起點／終點 Net GEX：-1,543,641,507.32／2,135,850.49
- 搜尋區間最低／最高 Net GEX：-1,577,598,491.27／2,135,850.49
- 正負號交叉次數：1
- 注意：本段診斷與上方 Proxy Flip 使用同一來源欄位；它不是正式 GEX 模型的零交叉結果，也不代表 Dealer 實際淨部位。

**正式 options-gamma-levels GEX 模型零交叉診斷（獨立於上方 Proxy Flip）**
- 搜尋標的區間：34,593.64～42,281.12
- 搜尋步長／計算次數：10.00／770
- 起點／終點 Net GEX：197,303,842.13／3,415,700,785.17
- 搜尋區間最低／最高 Net GEX：197,303,842.13／3,526,812,554.87
- 正負號交叉次數：0
- 結果僅適用於正式 GEX 模型；不可拿來驗證或否定上方 Proxy Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-18","chain_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":0},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":284,"delta_rows":284},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":202,"delta_rows":202},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":442,"delta_rows":442},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":168,"delta_rows":168}],"selected":{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**Gamma Flip Proxy 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-17","chain_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_expiry":"2026-12-18","delta_expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_expiry":"2026-12-18","delta_expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_expiry":"2026-12-18","delta_expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":446},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":226,"delta_rows":226},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":424,"delta_rows":424},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":152,"delta_rows":152}],"selected":{"contract_month":"202612F3","expiry":"2026-12-18","chain_expiry":"2026-12-18","delta_expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**TAIFEX Delta 原始資料與 Parser 階段診斷**
```json
{"requested_date":"2026-12-18","source":"taifex_csv","fallback_used":false,"csv_duration_ms":3284,"attempts":[{"source":"taifex_csv","duration_ms":3284,"http_status":200,"bytes":411643,"parser":{"requested_date":"2026-12-18","source_date":"2026-12-18","published_at":"2026/12/18 04:35:27 PM","input_lines":8316,"txo_rows":2862,"parsed_rows":2862,"invalid_rows":0,"call_rows":1431,"put_rows":1431},"accepted_txo_rows":2862}],"parser":{"requested_date":"2026-12-18","source_date":"2026-12-18","published_at":"2026/12/18 04:35:27 PM","input_lines":8316,"txo_rows":2862,"parsed_rows":2862,"invalid_rows":0,"call_rows":1431,"put_rows":1431},"final_rows":2862}
```

**Gamma Flip Proxy 擴大區間診斷（±15%）**
- 搜尋標的區間：32,527.15～44,007.31
- 搜尋步長／計算次數：10.00／1149
- 起點／終點 Net GEX：-751,262,270.89／339,729,691.86
- 搜尋區間最低／最高 Net GEX：-1,577,593,399.62／7,263,541,508.06
- 正負號交叉次數：1
- 擴大區間診斷 Flip：37,039.39

**正式 GEX 擴大區間診斷（±15%；獨立於上方 Proxy）**
- 搜尋標的區間：32,671.77～44,202.99
- 搜尋步長／計算次數：10.00／1154
- 起點／終點 Net GEX：-137,222,130.82／2,010,353,249.17
- 搜尋區間最低／最高 Net GEX：-137,222,130.82／3,526,814,869.82
- 正負號交叉次數：1
- 擴大區間 GEX Flip：33,911.01

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 2,533,716,936.64 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 4,360,574,050.09 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 157 | 資料日期：2026-12-18 |
| 正 Net GEX 最大履約價 | 37,900 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 38,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：37,900（567,837,399.96 NT$）、37,800（546,509,685.86 NT$）、37,700（512,029,419.87 NT$）、35,900（232,789,840.32 NT$）、40,000（162,322,264.51 NT$）
- 負 Net GEX Top 5：38,000（-82,704,113.94 NT$）、37,000（-71,009,236.76 NT$）、36,000（-40,121,733.85 NT$）、38,600（-18,486,897.60 NT$）、37,500（-17,867,773.96 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-18","gex_date":"2026-12-18","flip_source":"options-market-structure-compact (proxy)","flip_date":"2026-12-17","underlying":38437.38,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":2533716936.6442947,"gross_gex_1pct":4360574050.091688,"gamma_diagnostics":{"chain_rows":314,"delta_rows":314,"matched_strike_keys":314,"positive_oi_settlement_eligible":292,"invalid_oi":22,"invalid_settlement":0,"below_intrinsic":17,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":275},"formal_flip_diagnostics":{"search_lower_underlying":34593.642,"search_upper_underlying":42281.118,"step":10,"evaluations":770,"start_net_gex_1pct":197303842.1323817,"end_net_gex_1pct":3415700785.1686873,"min_net_gex_1pct":197303842.1323817,"max_net_gex_1pct":3526812554.865572,"zero_crossings":0,"found":false},"formal_wide_range_flip":{"lower_underlying":33901.773,"upper_underlying":33911.773,"estimated_underlying":33911.006341575805,"lower_net_gex_1pct":-1932560.6875318522,"upper_net_gex_1pct":160463.45943183044},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":32671.772999999997,"search_upper_underlying":44202.986999999994,"reference_underlying":38437.38,"step":10,"evaluations":1154,"start_net_gex_1pct":-137222130.8205204,"end_net_gex_1pct":2010353249.170638,"min_net_gex_1pct":-137222130.8205204,"max_net_gex_1pct":3526814869.8186655,"zero_crossings":1,"found":true,"selected_crossing_distance":4526.373658424192},"flip_diagnostics":{"search_lower_underlying":34440.507000000005,"search_upper_underlying":42093.95300000001,"step":10,"evaluations":261,"start_net_gex_1pct":-1543641507.3185596,"end_net_gex_1pct":2135850.4915907285,"min_net_gex_1pct":-1577598491.2723315,"max_net_gex_1pct":2135850.4915907285,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-market-structure-compact (proxy)","proxy_expiry_selection_diagnostics":{"requested_date":"2026-12-17","chain_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_expiry":"2026-12-18","delta_expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_expiry":"2026-12-18","delta_expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_expiry":"2026-12-18","delta_expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":446},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":226,"delta_rows":226},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":424,"delta_rows":424},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":152,"delta_rows":152}],"selected":{"contract_month":"202612F3","expiry":"2026-12-18","chain_expiry":"2026-12-18","delta_expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":37037.1455,"upper_underlying":37047.1455,"estimated_underlying":37039.39052226521,"lower_net_gex_1pct":-4339411.468069265,"upper_net_gex_1pct":14989623.861827787},"wide_range_flip_diagnostics":{"search_lower_underlying":32527.145500000002,"search_upper_underlying":44007.3145,"reference_underlying":38267.23,"step":10,"evaluations":1149,"start_net_gex_1pct":-751262270.8854786,"end_net_gex_1pct":339729691.8635159,"min_net_gex_1pct":-1577593399.6153007,"max_net_gex_1pct":7263541508.060909,"zero_crossings":1,"found":true,"selected_crossing_distance":1227.839477734793},"expiry_selection_diagnostics":{"requested_date":"2026-12-18","chain_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":0},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":284,"delta_rows":284},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":202,"delta_rows":202},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":442,"delta_rows":442},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":168,"delta_rows":168}],"selected":{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":41386.30812406965,"put_gex_1pct":-3137978.530814578,"net_gex_1pct":-3096592.2226905082,"gross_gex_1pct":3179364.8389386474,"call_oi":2,"put_oi":664},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-209806.22796867858,"net_gex_1pct":-209806.22796867858,"gross_gex_1pct":209806.22796867858,"call_oi":0,"put_oi":40},{"strike":32600.0,"call_gex_1pct":21723.880325637012,"put_gex_1pct":-322025.185845508,"net_gex_1pct":-300301.305519871,"gross_gex_1pct":343749.066171145,"call_oi":1,"put_oi":59},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-155026.20007837875,"net_gex_1pct":-155026.20007837875,"gross_gex_1pct":155026.20007837875,"call_oi":0,"put_oi":25},{"strike":32800.0,"call_gex_1pct":22834.533751842715,"put_gex_1pct":-351666.71359762823,"net_gex_1pct":-328832.1798457855,"gross_gex_1pct":374501.24734947097,"call_oi":1,"put_oi":55},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-425511.2982002606,"net_gex_1pct":-425511.2982002606,"gross_gex_1pct":425511.2982002606,"call_oi":0,"put_oi":64},{"strike":33000.0,"call_gex_1pct":24034.073013960166,"put_gex_1pct":-3144412.6335903537,"net_gex_1pct":-3120378.5605763933,"gross_gex_1pct":3168446.706604314,"call_oi":1,"put_oi":438},{"strike":33100.0,"call_gex_1pct":24670.335822202975,"put_gex_1pct":-1487013.221509343,"net_gex_1pct":-1462342.88568714,"gross_gex_1pct":1511683.557331546,"call_oi":1,"put_oi":190},{"strike":33200.0,"call_gex_1pct":25332.802920191723,"put_gex_1pct":-256940.85532699618,"net_gex_1pct":-231608.05240680446,"gross_gex_1pct":282273.6582471879,"call_oi":1,"put_oi":31},{"strike":33300.0,"call_gex_1pct":26023.015068805256,"put_gex_1pct":-399050.0142415847,"net_gex_1pct":-373026.99917277944,"gross_gex_1pct":425073.02931038995,"call_oi":1,"put_oi":44},{"strike":33400.0,"call_gex_1pct":26742.632660882216,"put_gex_1pct":-461939.97932162764,"net_gex_1pct":-435197.34666074545,"gross_gex_1pct":488682.61198250984,"call_oi":1,"put_oi":48},{"strike":33500.0,"call_gex_1pct":82480.34215259652,"put_gex_1pct":-683543.047931249,"net_gex_1pct":-601062.7057786525,"gross_gex_1pct":766023.3900838456,"call_oi":3,"put_oi":67},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-253335.77820490923,"net_gex_1pct":-253335.77820490923,"gross_gex_1pct":253335.77820490923,"call_oi":0,"put_oi":22},{"strike":33700.0,"call_gex_1pct":29558.118177236658,"put_gex_1pct":-3468645.1815997274,"net_gex_1pct":-3439087.063422491,"gross_gex_1pct":3498203.299776964,"call_oi":1,"put_oi":291},{"strike":33800.0,"call_gex_1pct":60840.20451318483,"put_gex_1pct":-443556.153782963,"net_gex_1pct":-382715.94926977815,"gross_gex_1pct":504396.35829614784,"call_oi":2,"put_oi":34},{"strike":33900.0,"call_gex_1pct":31321.943870009938,"put_gex_1pct":-461085.1673518558,"net_gex_1pct":-429763.22348184587,"gross_gex_1pct":492407.1112218657,"call_oi":1,"put_oi":33},{"strike":34000.0,"call_gex_1pct":64532.58818089232,"put_gex_1pct":-4136288.7636401933,"net_gex_1pct":-4071756.175459301,"gross_gex_1pct":4200821.351821085,"call_oi":2,"put_oi":273},{"strike":34100.0,"call_gex_1pct":33256.03808537128,"put_gex_1pct":-1529859.805944096,"net_gex_1pct":-1496603.7678587248,"gross_gex_1pct":1563115.8440294673,"call_oi":1,"put_oi":96},{"strike":34200.0,"call_gex_1pct":102882.96356653907,"put_gex_1pct":-441508.6474533598,"net_gex_1pct":-338625.68388682074,"gross_gex_1pct":544391.6110198989,"call_oi":3,"put_oi":26},{"strike":34300.0,"call_gex_1pct":70769.15702302914,"put_gex_1pct":-347426.6045118838,"net_gex_1pct":-276657.44748885464,"gross_gex_1pct":418195.761534913,"call_oi":2,"put_oi":19},{"strike":34400.0,"call_gex_1pct":36965.54146475672,"put_gex_1pct":-446882.1193810671,"net_gex_1pct":-409916.5779163104,"gross_gex_1pct":483847.6608458238,"call_oi":1,"put_oi":23},{"strike":34500.0,"call_gex_1pct":114520.52744491144,"put_gex_1pct":-3063106.5541312355,"net_gex_1pct":-2948586.026686324,"gross_gex_1pct":3177627.081576147,"call_oi":3,"put_oi":147},{"strike":34600.0,"call_gex_1pct":78890.75449871038,"put_gex_1pct":-1048281.2870016757,"net_gex_1pct":-969390.5325029653,"gross_gex_1pct":1127172.041500386,"call_oi":2,"put_oi":47},{"strike":34700.0,"call_gex_1pct":203930.25761015632,"put_gex_1pct":-1586072.5668978575,"net_gex_1pct":-1382142.3092877013,"gross_gex_1pct":1790002.8245080137,"call_oi":5,"put_oi":66},{"strike":34800.0,"call_gex_1pct":84401.88201498058,"put_gex_1pct":-2530655.713631314,"net_gex_1pct":-2446253.8316163337,"gross_gex_1pct":2615057.5956462948,"call_oi":2,"put_oi":98},{"strike":34900.0,"call_gex_1pct":131088.07060083776,"put_gex_1pct":-2585326.5132540064,"net_gex_1pct":-2454238.4426531685,"gross_gex_1pct":2716414.5838548443,"call_oi":3,"put_oi":94},{"strike":35000.0,"call_gex_1pct":2535563.6128076143,"put_gex_1pct":-18471722.88732024,"net_gex_1pct":-15936159.274512624,"gross_gex_1pct":21007286.500127852,"call_oi":56,"put_oi":631},{"strike":35050.0,"call_gex_1pct":46478.57682914706,"put_gex_1pct":-1523341.1410867216,"net_gex_1pct":-1476862.5642575745,"gross_gex_1pct":1569819.7179158686,"call_oi":1,"put_oi":50},{"strike":35100.0,"call_gex_1pct":141980.2495566278,"put_gex_1pct":-1291580.281322324,"net_gex_1pct":-1149600.0317656961,"gross_gex_1pct":1433560.5308789518,"call_oi":3,"put_oi":41},{"strike":35150.0,"call_gex_1pct":48200.1910244731,"put_gex_1pct":-1636835.6489634141,"net_gex_1pct":-1588635.457938941,"gross_gex_1pct":1685035.8399878873,"call_oi":1,"put_oi":50},{"strike":35200.0,"call_gex_1pct":147299.96473516882,"put_gex_1pct":-1995580.4389999197,"net_gex_1pct":-1848280.474264751,"gross_gex_1pct":2142880.4037350887,"call_oi":3,"put_oi":59},{"strike":35250.0,"call_gex_1pct":100054.58308978546,"put_gex_1pct":-2317045.869504632,"net_gex_1pct":-2216991.2864148463,"gross_gex_1pct":2417100.4525944176,"call_oi":2,"put_oi":66},{"strike":35300.0,"call_gex_1pct":764749.7632197709,"put_gex_1pct":-1993831.4266668803,"net_gex_1pct":-1229081.6634471095,"gross_gex_1pct":2758581.189886651,"call_oi":15,"put_oi":55},{"strike":35350.0,"call_gex_1pct":311816.1259268063,"put_gex_1pct":-4210157.565737585,"net_gex_1pct":-3898341.4398107785,"gross_gex_1pct":4521973.691664391,"call_oi":6,"put_oi":112},{"strike":35400.0,"call_gex_1pct":159837.54132676809,"put_gex_1pct":-1877531.8167069126,"net_gex_1pct":-1717694.2753801446,"gross_gex_1pct":2037369.3580336806,"call_oi":3,"put_oi":48},{"strike":35450.0,"call_gex_1pct":162971.31851499883,"put_gex_1pct":-2390155.232866686,"net_gex_1pct":-2227183.914351687,"gross_gex_1pct":2553126.551381685,"call_oi":3,"put_oi":59},{"strike":35500.0,"call_gex_1pct":3878154.257063699,"put_gex_1pct":-7926733.723592235,"net_gex_1pct":-4048579.466528536,"gross_gex_1pct":11804887.980655935,"call_oi":70,"put_oi":189},{"strike":35550.0,"call_gex_1pct":169548.19706533314,"put_gex_1pct":-1384284.6235072853,"net_gex_1pct":-1214736.4264419521,"gross_gex_1pct":1553832.8205726184,"call_oi":3,"put_oi":32},{"strike":35600.0,"call_gex_1pct":0.0,"put_gex_1pct":-2020874.9169890347,"net_gex_1pct":-2020874.9169890347,"gross_gex_1pct":2020874.9169890347,"call_oi":0,"put_oi":45},{"strike":35650.0,"call_gex_1pct":117713.9225025496,"put_gex_1pct":-2143159.4973810073,"net_gex_1pct":-2025445.5748784577,"gross_gex_1pct":2260873.4198835567,"call_oi":2,"put_oi":46},{"strike":35700.0,"call_gex_1pct":240350.84688966905,"put_gex_1pct":-3043411.735314324,"net_gex_1pct":-2803060.888424655,"gross_gex_1pct":3283762.582203993,"call_oi":4,"put_oi":63},{"strike":35750.0,"call_gex_1pct":61544.50713286004,"put_gex_1pct":-1444296.3275322113,"net_gex_1pct":-1382751.8203993512,"gross_gex_1pct":1505840.8346650715,"call_oi":1,"put_oi":29},{"strike":35800.0,"call_gex_1pct":2325534.505970987,"put_gex_1pct":-3371058.4496211233,"net_gex_1pct":-1045523.9436501362,"gross_gex_1pct":5696592.955592111,"call_oi":37,"put_oi":65},{"strike":35850.0,"call_gex_1pct":963098.6598181825,"put_gex_1pct":-1402544.483378716,"net_gex_1pct":-439445.8235605336,"gross_gex_1pct":2365643.1431968985,"call_oi":15,"put_oi":26},{"strike":35900.0,"call_gex_1pct":236195301.69572738,"put_gex_1pct":-3405461.371691229,"net_gex_1pct":232789840.32403615,"gross_gex_1pct":239600763.0674186,"call_oi":3600,"put_oi":61},{"strike":35950.0,"call_gex_1pct":1611515.4669856995,"put_gex_1pct":-4603121.949320262,"net_gex_1pct":-2991606.4823345626,"gross_gex_1pct":6214637.416305962,"call_oi":24,"put_oi":80},{"strike":36000.0,"call_gex_1pct":1372803.4138882817,"put_gex_1pct":-41494537.263202086,"net_gex_1pct":-40121733.8493138,"gross_gex_1pct":42867340.67709037,"call_oi":20,"put_oi":692},{"strike":36050.0,"call_gex_1pct":2035508.694513032,"put_gex_1pct":-2533878.8363645603,"net_gex_1pct":-498370.1418515283,"gross_gex_1pct":4569387.530877592,"call_oi":29,"put_oi":41},{"strike":36100.0,"call_gex_1pct":136391187.06321123,"put_gex_1pct":-3793819.2227977407,"net_gex_1pct":132597367.8404135,"gross_gex_1pct":140185006.28600898,"call_oi":1900,"put_oi":59},{"strike":36150.0,"call_gex_1pct":367184.2100391105,"put_gex_1pct":-1136000.1120006142,"net_gex_1pct":-768815.9019615037,"gross_gex_1pct":1503184.3220397248,"call_oi":5,"put_oi":17},{"strike":36200.0,"call_gex_1pct":2855831.92426633,"put_gex_1pct":-4626121.07943295,"net_gex_1pct":-1770289.1551666204,"gross_gex_1pct":7481953.00369928,"call_oi":38,"put_oi":67},{"strike":36250.0,"call_gex_1pct":615507.5942651962,"put_gex_1pct":-1930613.4446509029,"net_gex_1pct":-1315105.8503857066,"gross_gex_1pct":2546121.038916099,"call_oi":8,"put_oi":27},{"strike":36300.0,"call_gex_1pct":943845.181990747,"put_gex_1pct":-4079329.6906793844,"net_gex_1pct":-3135484.5086886375,"gross_gex_1pct":5023174.872670132,"call_oi":12,"put_oi":55},{"strike":36350.0,"call_gex_1pct":241685.0974296887,"put_gex_1pct":-844245.7255845597,"net_gex_1pct":-602560.628154871,"gross_gex_1pct":1085930.8230142484,"call_oi":3,"put_oi":11},{"strike":36400.0,"call_gex_1pct":576224.1529972713,"put_gex_1pct":-4792093.023822931,"net_gex_1pct":-4215868.8708256595,"gross_gex_1pct":5368317.176820202,"call_oi":7,"put_oi":60},{"strike":36450.0,"call_gex_1pct":253078.0895458246,"put_gex_1pct":-1566778.877330042,"net_gex_1pct":-1313700.7877842174,"gross_gex_1pct":1819856.9668758665,"call_oi":3,"put_oi":19},{"strike":36500.0,"call_gex_1pct":1470301.8764543477,"put_gex_1pct":-16130429.851464927,"net_gex_1pct":-14660127.97501058,"gross_gex_1pct":17600731.727919273,"call_oi":17,"put_oi":189},{"strike":36550.0,"call_gex_1pct":265057.87423817394,"put_gex_1pct":-1501120.9750868722,"net_gex_1pct":-1236063.1008486983,"gross_gex_1pct":1766178.8493250462,"call_oi":3,"put_oi":17},{"strike":36600.0,"call_gex_1pct":1178274.7590278438,"put_gex_1pct":-6302046.409658477,"net_gex_1pct":-5123771.650630632,"gross_gex_1pct":7480321.168686321,"call_oi":13,"put_oi":69},{"strike":36650.0,"call_gex_1pct":925650.7379521305,"put_gex_1pct":-1510332.2542011063,"net_gex_1pct":-584681.5162489758,"gross_gex_1pct":2435982.9921532366,"call_oi":10,"put_oi":16},{"strike":36700.0,"call_gex_1pct":2185439.0409178333,"put_gex_1pct":-5084625.8179351585,"net_gex_1pct":-2899186.777017325,"gross_gex_1pct":7270064.858852992,"call_oi":23,"put_oi":52},{"strike":36750.0,"call_gex_1pct":485116.1295508235,"put_gex_1pct":-2426479.192940607,"net_gex_1pct":-1941363.0633897837,"gross_gex_1pct":2911595.3224914307,"call_oi":5,"put_oi":24},{"strike":36800.0,"call_gex_1pct":1096313.3488272736,"put_gex_1pct":-8147210.990753695,"net_gex_1pct":-7050897.641926422,"gross_gex_1pct":9243524.339580968,"call_oi":11,"put_oi":78},{"strike":36850.0,"call_gex_1pct":814057.161679794,"put_gex_1pct":-1726855.452056709,"net_gex_1pct":-912798.290376915,"gross_gex_1pct":2540912.613736503,"call_oi":8,"put_oi":16},{"strike":36900.0,"call_gex_1pct":1973487.5350003093,"put_gex_1pct":-4792683.753159645,"net_gex_1pct":-2819196.2181593357,"gross_gex_1pct":6766171.288159954,"call_oi":19,"put_oi":43},{"strike":36950.0,"call_gex_1pct":1602018.0594681082,"put_gex_1pct":-3453081.975987404,"net_gex_1pct":-1851063.916519296,"gross_gex_1pct":5055100.035455512,"call_oi":15,"put_oi":30},{"strike":37000.0,"call_gex_1pct":7086365.070778786,"put_gex_1pct":-78095601.83196221,"net_gex_1pct":-71009236.76118343,"gross_gex_1pct":85181966.902741,"call_oi":65,"put_oi":657},{"strike":37050.0,"call_gex_1pct":556349.9535145473,"put_gex_1pct":-2319204.6319779865,"net_gex_1pct":-1762854.6784634392,"gross_gex_1pct":2875554.5854925336,"call_oi":5,"put_oi":19},{"strike":37100.0,"call_gex_1pct":3436228.0084270253,"put_gex_1pct":-6818523.128795976,"net_gex_1pct":-3382295.1203689505,"gross_gex_1pct":10254751.137223002,"call_oi":30,"put_oi":54},{"strike":37150.0,"call_gex_1pct":701543.649924209,"put_gex_1pct":-2339856.2423730753,"net_gex_1pct":-1638312.5924488665,"gross_gex_1pct":3041399.892297284,"call_oi":6,"put_oi":18},{"strike":37200.0,"call_gex_1pct":2864360.4412129056,"put_gex_1pct":-7904647.483661748,"net_gex_1pct":-5040287.042448842,"gross_gex_1pct":10769007.924874652,"call_oi":24,"put_oi":59},{"strike":37250.0,"call_gex_1pct":2070915.0493139492,"put_gex_1pct":-2341108.996896209,"net_gex_1pct":-270193.94758226,"gross_gex_1pct":4412024.046210159,"call_oi":17,"put_oi":17},{"strike":37300.0,"call_gex_1pct":3481490.5931458026,"put_gex_1pct":-11003848.499703912,"net_gex_1pct":-7522357.906558109,"gross_gex_1pct":14485339.092849715,"call_oi":28,"put_oi":78},{"strike":37350.0,"call_gex_1pct":3426683.4735153243,"put_gex_1pct":-1448601.7852182533,"net_gex_1pct":1978081.688297071,"gross_gex_1pct":4875285.258733578,"call_oi":27,"put_oi":10},{"strike":37400.0,"call_gex_1pct":4922864.169677983,"put_gex_1pct":-5851603.325732044,"net_gex_1pct":-928739.1560540609,"gross_gex_1pct":10774467.495410027,"call_oi":38,"put_oi":39},{"strike":37450.0,"call_gex_1pct":1454733.298903228,"put_gex_1pct":-1376988.4325485197,"net_gex_1pct":77744.86635470833,"gross_gex_1pct":2831721.731451748,"call_oi":11,"put_oi":9},{"strike":37500.0,"call_gex_1pct":19037493.67985765,"put_gex_1pct":-36905267.64051841,"net_gex_1pct":-17867773.960660763,"gross_gex_1pct":55942761.32037606,"call_oi":141,"put_oi":235},{"strike":37550.0,"call_gex_1pct":3032967.469691194,"put_gex_1pct":-3527873.9657309726,"net_gex_1pct":-494906.49603977846,"gross_gex_1pct":6560841.435422167,"call_oi":22,"put_oi":22},{"strike":37600.0,"call_gex_1pct":6053871.463752151,"put_gex_1pct":-10875635.557852631,"net_gex_1pct":-4821764.094100481,"gross_gex_1pct":16929507.021604784,"call_oi":43,"put_oi":66},{"strike":37650.0,"call_gex_1pct":4972022.876129023,"put_gex_1pct":-5220965.831461508,"net_gex_1pct":-248942.95533248503,"gross_gex_1pct":10192988.707590532,"call_oi":35,"put_oi":31},{"strike":37700.0,"call_gex_1pct":552480249.9744457,"put_gex_1pct":-40450830.10490044,"net_gex_1pct":512029419.8695453,"gross_gex_1pct":592931080.0793462,"call_oi":3808,"put_oi":233},{"strike":37750.0,"call_gex_1pct":3112368.452202901,"put_gex_1pct":-2641964.8490492986,"net_gex_1pct":470403.6031536022,"gross_gex_1pct":5754333.301252199,"call_oi":21,"put_oi":15},{"strike":37800.0,"call_gex_1pct":571062414.0791553,"put_gex_1pct":-24552728.21974047,"net_gex_1pct":546509685.8594148,"gross_gex_1pct":595615142.2988958,"call_oi":3820,"put_oi":136},{"strike":37850.0,"call_gex_1pct":1680211.5616514084,"put_gex_1pct":-7517525.843025298,"net_gex_1pct":-5837314.281373889,"gross_gex_1pct":9197737.404676706,"call_oi":11,"put_oi":41},{"strike":37900.0,"call_gex_1pct":586597817.3900161,"put_gex_1pct":-18760417.4322996,"net_gex_1pct":567837399.9577165,"gross_gex_1pct":605358234.8223157,"call_oi":3707,"put_oi":99},{"strike":37950.0,"call_gex_1pct":1876717.1018720705,"put_gex_1pct":-1136051.8002104606,"net_gex_1pct":740665.3016616099,"gross_gex_1pct":3012768.902082531,"call_oi":12,"put_oi":6},{"strike":38000.0,"call_gex_1pct":35727112.663386434,"put_gex_1pct":-118431226.60268465,"net_gex_1pct":-82704113.93929821,"gross_gex_1pct":154158339.26607108,"call_oi":225,"put_oi":611},{"strike":38050.0,"call_gex_1pct":3948832.578737621,"put_gex_1pct":-11492917.641361723,"net_gex_1pct":-7544085.0626241015,"gross_gex_1pct":15441750.220099345,"call_oi":25,"put_oi":58},{"strike":38100.0,"call_gex_1pct":25189797.033677597,"put_gex_1pct":-16729447.956444282,"net_gex_1pct":8460349.077233315,"gross_gex_1pct":41919244.99012188,"call_oi":156,"put_oi":85},{"strike":38150.0,"call_gex_1pct":5247190.490214412,"put_gex_1pct":-3002455.611895327,"net_gex_1pct":2244734.878319085,"gross_gex_1pct":8249646.10210974,"call_oi":32,"put_oi":15},{"strike":38200.0,"call_gex_1pct":9659427.032808982,"put_gex_1pct":-10680212.231217919,"net_gex_1pct":-1020785.1984089371,"gross_gex_1pct":20339639.264026903,"call_oi":58,"put_oi":52},{"strike":38250.0,"call_gex_1pct":8775950.729915952,"put_gex_1pct":-5159999.130303796,"net_gex_1pct":3615951.599612156,"gross_gex_1pct":13935949.860219749,"call_oi":53,"put_oi":25},{"strike":38300.0,"call_gex_1pct":20328326.98207974,"put_gex_1pct":-12696957.789596463,"net_gex_1pct":7631369.192483278,"gross_gex_1pct":33025284.771676205,"call_oi":120,"put_oi":61},{"strike":38350.0,"call_gex_1pct":9739103.542946171,"put_gex_1pct":-6625985.222594749,"net_gex_1pct":3113118.320351422,"gross_gex_1pct":16365088.76554092,"call_oi":57,"put_oi":31},{"strike":38400.0,"call_gex_1pct":12593525.212577146,"put_gex_1pct":-17603275.87148463,"net_gex_1pct":-5009750.658907484,"gross_gex_1pct":30196801.084061775,"call_oi":72,"put_oi":83},{"strike":38450.0,"call_gex_1pct":9145987.746711455,"put_gex_1pct":-5096741.941482306,"net_gex_1pct":4049245.805229149,"gross_gex_1pct":14242729.68819376,"call_oi":53,"put_oi":24},{"strike":38500.0,"call_gex_1pct":44234209.99263739,"put_gex_1pct":-35723468.67439293,"net_gex_1pct":8510741.318244457,"gross_gex_1pct":79957678.66703032,"call_oi":256,"put_oi":168},{"strike":38550.0,"call_gex_1pct":12897730.486438837,"put_gex_1pct":-3902975.848757437,"net_gex_1pct":8994754.6376814,"gross_gex_1pct":16800706.335196275,"call_oi":74,"put_oi":18},{"strike":38600.0,"call_gex_1pct":17230225.38130291,"put_gex_1pct":-35717122.97706029,"net_gex_1pct":-18486897.595757376,"gross_gex_1pct":52947348.358363196,"call_oi":98,"put_oi":163},{"strike":38650.0,"call_gex_1pct":2970575.284105053,"put_gex_1pct":-5169455.988604134,"net_gex_1pct":-2198880.704499081,"gross_gex_1pct":8140031.272709187,"call_oi":17,"put_oi":24},{"strike":38700.0,"call_gex_1pct":14935806.872819893,"put_gex_1pct":-5391106.08596662,"net_gex_1pct":9544700.786853272,"gross_gex_1pct":20326912.958786514,"call_oi":86,"put_oi":25},{"strike":38750.0,"call_gex_1pct":4833174.348274938,"put_gex_1pct":-4101534.381935902,"net_gex_1pct":731639.9663390359,"gross_gex_1pct":8934708.73021084,"call_oi":28,"put_oi":19},{"strike":38800.0,"call_gex_1pct":22119576.368809104,"put_gex_1pct":-26685967.63919699,"net_gex_1pct":-4566391.270387884,"gross_gex_1pct":48805544.008006096,"call_oi":128,"put_oi":128},{"strike":38850.0,"call_gex_1pct":6929654.350479154,"put_gex_1pct":-3185228.434404469,"net_gex_1pct":3744425.916074685,"gross_gex_1pct":10114882.784883622,"call_oi":40,"put_oi":15},{"strike":38900.0,"call_gex_1pct":6541636.568422801,"put_gex_1pct":-3579487.6437199237,"net_gex_1pct":2962148.924702877,"gross_gex_1pct":10121124.212142725,"call_oi":38,"put_oi":17},{"strike":38950.0,"call_gex_1pct":7536889.324676857,"put_gex_1pct":-1669817.4492554395,"net_gex_1pct":5867071.875421418,"gross_gex_1pct":9206706.773932297,"call_oi":44,"put_oi":8},{"strike":39000.0,"call_gex_1pct":170902276.1973427,"put_gex_1pct":-40953558.48647372,"net_gex_1pct":129948717.71086898,"gross_gex_1pct":211855834.6838164,"call_oi":1000,"put_oi":198},{"strike":39050.0,"call_gex_1pct":2865611.425100258,"put_gex_1pct":-204860.8228638235,"net_gex_1pct":2660750.602236435,"gross_gex_1pct":3070472.2479640814,"call_oi":17,"put_oi":1},{"strike":39100.0,"call_gex_1pct":24742417.10452652,"put_gex_1pct":-10138548.017401142,"net_gex_1pct":14603869.087125378,"gross_gex_1pct":34880965.12192766,"call_oi":148,"put_oi":50},{"strike":39150.0,"call_gex_1pct":4635145.608806363,"put_gex_1pct":-994783.0269552495,"net_gex_1pct":3640362.5818511136,"gross_gex_1pct":5629928.635761613,"call_oi":28,"put_oi":5},{"strike":39200.0,"call_gex_1pct":20948766.136420533,"put_gex_1pct":-2359094.873886546,"net_gex_1pct":18589671.262533985,"gross_gex_1pct":23307861.01030708,"call_oi":128,"put_oi":12},{"strike":39250.0,"call_gex_1pct":4852940.2111081295,"put_gex_1pct":-5237333.832207093,"net_gex_1pct":-384393.62109896354,"gross_gex_1pct":10090274.043315222,"call_oi":30,"put_oi":27},{"strike":39300.0,"call_gex_1pct":16365836.96349232,"put_gex_1pct":-1507959.659152676,"net_gex_1pct":14857877.304339645,"gross_gex_1pct":17873796.622644998,"call_oi":102,"put_oi":8},{"strike":39350.0,"call_gex_1pct":1920468.67566676,"put_gex_1pct":-370774.9703666032,"net_gex_1pct":1549693.7053001567,"gross_gex_1pct":2291243.646033363,"call_oi":12,"put_oi":2},{"strike":39400.0,"call_gex_1pct":32263137.225577228,"put_gex_1pct":-2697354.0076669157,"net_gex_1pct":29565783.217910312,"gross_gex_1pct":34960491.23324414,"call_oi":208,"put_oi":15},{"strike":39450.0,"call_gex_1pct":4423553.0910123475,"put_gex_1pct":-351849.6743117263,"net_gex_1pct":4071703.416700621,"gross_gex_1pct":4775402.765324074,"call_oi":29,"put_oi":2},{"strike":39500.0,"call_gex_1pct":62457293.42623534,"put_gex_1pct":-22620421.374264117,"net_gex_1pct":39836872.05197123,"gross_gex_1pct":85077714.80049945,"call_oi":417,"put_oi":133},{"strike":39550.0,"call_gex_1pct":8588680.33881845,"put_gex_1pct":-328361.1884967025,"net_gex_1pct":8260319.150321747,"gross_gex_1pct":8917041.527315153,"call_oi":58,"put_oi":2},{"strike":39600.0,"call_gex_1pct":12979827.08113158,"put_gex_1pct":-475150.75707008614,"net_gex_1pct":12504676.324061492,"gross_gex_1pct":13454977.838201666,"call_oi":90,"put_oi":3},{"strike":39650.0,"call_gex_1pct":3531707.8239206756,"put_gex_1pct":0.0,"net_gex_1pct":3531707.8239206756,"gross_gex_1pct":3531707.8239206756,"call_oi":25,"put_oi":0},{"strike":39700.0,"call_gex_1pct":6259179.85301813,"put_gex_1pct":0.0,"net_gex_1pct":6259179.85301813,"gross_gex_1pct":6259179.85301813,"call_oi":45,"put_oi":0},{"strike":39750.0,"call_gex_1pct":1620968.1523727912,"put_gex_1pct":0.0,"net_gex_1pct":1620968.1523727912,"gross_gex_1pct":1620968.1523727912,"call_oi":12,"put_oi":0},{"strike":39800.0,"call_gex_1pct":13319276.878492504,"put_gex_1pct":-257868.27097649348,"net_gex_1pct":13061408.607516011,"gross_gex_1pct":13577145.149468997,"call_oi":101,"put_oi":2},{"strike":39850.0,"call_gex_1pct":3990764.1218858575,"put_gex_1pct":0.0,"net_gex_1pct":3990764.1218858575,"gross_gex_1pct":3990764.1218858575,"call_oi":31,"put_oi":0},{"strike":39900.0,"call_gex_1pct":8160343.596774452,"put_gex_1pct":0.0,"net_gex_1pct":8160343.596774452,"gross_gex_1pct":8160343.596774452,"call_oi":65,"put_oi":0},{"strike":39950.0,"call_gex_1pct":1835324.6774864327,"put_gex_1pct":-192925.0584878489,"net_gex_1pct":1642399.6189985839,"gross_gex_1pct":2028249.7359742816,"call_oi":15,"put_oi":2},{"strike":40000.0,"call_gex_1pct":163516613.8797823,"put_gex_1pct":-1194349.3709458977,"net_gex_1pct":162322264.5088364,"gross_gex_1pct":164710963.2507282,"call_oi":1376,"put_oi":15},{"strike":40050.0,"call_gex_1pct":10392001.558624312,"put_gex_1pct":-106774.5043247254,"net_gex_1pct":10285227.054299587,"gross_gex_1pct":10498776.062949037,"call_oi":90,"put_oi":2},{"strike":40100.0,"call_gex_1pct":19825149.536188964,"put_gex_1pct":0.0,"net_gex_1pct":19825149.536188964,"gross_gex_1pct":19825149.536188964,"call_oi":177,"put_oi":0},{"strike":40200.0,"call_gex_1pct":20325649.601728376,"put_gex_1pct":0.0,"net_gex_1pct":20325649.601728376,"gross_gex_1pct":20325649.601728376,"call_oi":193,"put_oi":0},{"strike":40300.0,"call_gex_1pct":16533116.994301261,"put_gex_1pct":0.0,"net_gex_1pct":16533116.994301261,"gross_gex_1pct":16533116.994301261,"call_oi":168,"put_oi":0},{"strike":40400.0,"call_gex_1pct":12539923.310769608,"put_gex_1pct":0.0,"net_gex_1pct":12539923.310769608,"gross_gex_1pct":12539923.310769608,"call_oi":137,"put_oi":0},{"strike":40500.0,"call_gex_1pct":43060775.34098716,"put_gex_1pct":0.0,"net_gex_1pct":43060775.34098716,"gross_gex_1pct":43060775.34098716,"call_oi":510,"put_oi":0},{"strike":40600.0,"call_gex_1pct":7141894.96998806,"put_gex_1pct":0.0,"net_gex_1pct":7141894.96998806,"gross_gex_1pct":7141894.96998806,"call_oi":91,"put_oi":0},{"strike":40700.0,"call_gex_1pct":7013964.867132655,"put_gex_1pct":0.0,"net_gex_1pct":7013964.867132655,"gross_gex_1pct":7013964.867132655,"call_oi":99,"put_oi":0},{"strike":40800.0,"call_gex_1pct":13624353.730775824,"put_gex_1pct":0.0,"net_gex_1pct":13624353.730775824,"gross_gex_1pct":13624353.730775824,"call_oi":209,"put_oi":0},{"strike":40900.0,"call_gex_1pct":19394682.417184588,"put_gex_1pct":0.0,"net_gex_1pct":19394682.417184588,"gross_gex_1pct":19394682.417184588,"call_oi":333,"put_oi":0},{"strike":41000.0,"call_gex_1pct":78342310.73551261,"put_gex_1pct":0.0,"net_gex_1pct":78342310.73551261,"gross_gex_1pct":78342310.73551261,"call_oi":1487,"put_oi":0},{"strike":41100.0,"call_gex_1pct":16160786.581581172,"put_gex_1pct":0.0,"net_gex_1pct":16160786.581581172,"gross_gex_1pct":16160786.581581172,"call_oi":333,"put_oi":0},{"strike":41200.0,"call_gex_1pct":6064841.96905253,"put_gex_1pct":0.0,"net_gex_1pct":6064841.96905253,"gross_gex_1pct":6064841.96905253,"call_oi":146,"put_oi":0},{"strike":41300.0,"call_gex_1pct":5038603.919183983,"put_gex_1pct":0.0,"net_gex_1pct":5038603.919183983,"gross_gex_1pct":5038603.919183983,"call_oi":132,"put_oi":0},{"strike":41400.0,"call_gex_1pct":6339698.2559235105,"put_gex_1pct":0.0,"net_gex_1pct":6339698.2559235105,"gross_gex_1pct":6339698.2559235105,"call_oi":193,"put_oi":0},{"strike":41500.0,"call_gex_1pct":12113334.378591781,"put_gex_1pct":0.0,"net_gex_1pct":12113334.378591781,"gross_gex_1pct":12113334.378591781,"call_oi":397,"put_oi":0},{"strike":41600.0,"call_gex_1pct":4215711.99972918,"put_gex_1pct":0.0,"net_gex_1pct":4215711.99972918,"gross_gex_1pct":4215711.99972918,"call_oi":154,"put_oi":0},{"strike":41700.0,"call_gex_1pct":2896125.818923334,"put_gex_1pct":0.0,"net_gex_1pct":2896125.818923334,"gross_gex_1pct":2896125.818923334,"call_oi":122,"put_oi":0},{"strike":41800.0,"call_gex_1pct":2644795.6506901598,"put_gex_1pct":0.0,"net_gex_1pct":2644795.6506901598,"gross_gex_1pct":2644795.6506901598,"call_oi":119,"put_oi":0},{"strike":41900.0,"call_gex_1pct":2877586.0040742843,"put_gex_1pct":0.0,"net_gex_1pct":2877586.0040742843,"gross_gex_1pct":2877586.0040742843,"call_oi":142,"put_oi":0},{"strike":42000.0,"call_gex_1pct":15747278.611042472,"put_gex_1pct":0.0,"net_gex_1pct":15747278.611042472,"gross_gex_1pct":15747278.611042472,"call_oi":842,"put_oi":0},{"strike":42100.0,"call_gex_1pct":2002306.1937070154,"put_gex_1pct":0.0,"net_gex_1pct":2002306.1937070154,"gross_gex_1pct":2002306.1937070154,"call_oi":123,"put_oi":0},{"strike":42200.0,"call_gex_1pct":8177170.326922919,"put_gex_1pct":0.0,"net_gex_1pct":8177170.326922919,"gross_gex_1pct":8177170.326922919,"call_oi":566,"put_oi":0},{"strike":42300.0,"call_gex_1pct":920258.5806895446,"put_gex_1pct":0.0,"net_gex_1pct":920258.5806895446,"gross_gex_1pct":920258.5806895446,"call_oi":68,"put_oi":0},{"strike":42400.0,"call_gex_1pct":896950.6423203339,"put_gex_1pct":0.0,"net_gex_1pct":896950.6423203339,"gross_gex_1pct":896950.6423203339,"call_oi":73,"put_oi":0},{"strike":42500.0,"call_gex_1pct":5748631.419970822,"put_gex_1pct":0.0,"net_gex_1pct":5748631.419970822,"gross_gex_1pct":5748631.419970822,"call_oi":513,"put_oi":0},{"strike":42600.0,"call_gex_1pct":319020.87452831055,"put_gex_1pct":0.0,"net_gex_1pct":319020.87452831055,"gross_gex_1pct":319020.87452831055,"call_oi":31,"put_oi":0},{"strike":42700.0,"call_gex_1pct":129157.74599656294,"put_gex_1pct":0.0,"net_gex_1pct":129157.74599656294,"gross_gex_1pct":129157.74599656294,"call_oi":13,"put_oi":0},{"strike":42800.0,"call_gex_1pct":587319.3487333616,"put_gex_1pct":0.0,"net_gex_1pct":587319.3487333616,"gross_gex_1pct":587319.3487333616,"call_oi":71,"put_oi":0},{"strike":42900.0,"call_gex_1pct":66431086.86361329,"put_gex_1pct":0.0,"net_gex_1pct":66431086.86361329,"gross_gex_1pct":66431086.86361329,"call_oi":9515,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 38,800 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-17→2026-12-18) | +500 | 本日 Chain 不完整（requested_expiry_not_found） |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 285,233 | 275,565 | +9,668 | 32,416 | 31,593 | +823 | +8,845 | TAIFEX Proxy |
| 投信 | 320 | 19,020 | -18,700 | 0 | 0 | +0 | -18,700 | TAIFEX Proxy |
| 自營商 | 191,081 | 188,596 | +2,485 | 15,833 | 14,932 | +901 | +1,584 | TAIFEX Proxy |
| 三大法人合計 | 476,634 | 483,181 | -6,547 | 48,249 | 46,525 | +1,724 | -8,271 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 24.59 | 18.46 | +6.13 | 4.56 | 4.40 | +0.16 | +5.97 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信 | 0.01 | 9.35 | -9.33 | 0.00 | 0.00 | +0 | -9.33 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 | 17.45 | 12.92 | +4.53 | 2.67 | 2.16 | +0.52 | +4.02 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計 | 42.06 | 40.73 | +1.33 | 7.23 | 6.56 | +0.67 | +0.66 | 沿用前版（原來源：TAIFEX Proxy） |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 8,162 | TAIFEX Proxy |
| 買權空方 OI | 9,768 | TAIFEX Proxy |
| 買權多空淨 OI | -1,606 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-17→2026-12-18) | +377 | TAIFEX Proxy snapshots (2026-12-17) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 5,756 | TAIFEX Proxy |
| 賣權空方 OI | 5,550 | TAIFEX Proxy |
| 賣權多空淨 OI | +206 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-17→2026-12-18) | +137 | TAIFEX Proxy snapshots (2026-12-17) |
- 資料日期：買權 2026-12-18／賣權 2026-12-18 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-18；多方 OI 49,440；空方 OI 63,693；淨 OI -14,253
- 賣權所有契約前十大基準：資料日期 2026-12-18；多方 OI 20,010；空方 OI 17,970；淨 OI +2,040

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +745 | 2026-12-17→2026-12-18 | TAIFEX Proxy snapshots (2026-12-17) |
| 買權前十大 | +377 | 2026-12-17→2026-12-18 | TAIFEX Proxy snapshots (2026-12-17) |
| 賣權前十大 | +137 | 2026-12-17→2026-12-18 | TAIFEX Proxy snapshots (2026-12-17) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-18；本次報告產製時間：2026-12-21 08:56:10；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-18`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-17`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-17）：日期 `2026-12-17`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `無`
- 部分取得欄位 (0)：無
- 註記：同 T0 穩定：131 格新舊皆有值，沿用前版（不再靜默覆寫）；涉及資料列：一、現貨／4. 融資融券／融資餘額、一、現貨／4. 融資融券／融資增減、一、現貨／4. 融資融券／融券餘額、一、現貨／4. 融資融券／融券增減、二、重要市場／1. 美股指數／S&P 500、二、重要市場／1. 美股指數／Nasdaq Composite、二、重要市場／1. 美股指數／Nasdaq 100、二、重要市場／1. 美股指數／Dow Jones、二、重要市場／1. 美股指數／費城半導體 SOX、二、重要市場／1. 美股指數／VIX、二、重要市場／2. 亞洲主要指數／日經225、二、重要市場／2. 亞洲主要指數／韓國KOSPI、二、重要市場／2. 亞洲主要指數／香港恆生、二、重要市場／2. 亞洲主要指數／上海綜合、二、重要市場／2. 亞洲主要指數／深圳成分、二、重要市場／3. 美股指數期貨／S&P500期貨、二、重要市場／3. 美股指數期貨／Nasdaq100期貨、二、重要市場／3. 美股指數期貨／道瓊期貨、二、重要市場／3. 美股指數期貨／Russell2000期貨、二、重要市場／4. 美國國債殖利率／美國 10 年期殖利率、二、重要市場／4. 美國國債殖利率／美國 30 年期殖利率、二、重要市場／5. 主要匯率／USD/TWD、二、重要市場／5. 主要匯率／DXY美元指數、二、重要市場／5. 主要匯率／USD/JPY、二、重要市場／5. 主要匯率／USD/KRW、二、重要市場／6. 台灣相關ADR／台積電ADR、二、重要市場／6. 台灣相關ADR／聯電ADR、二、重要市場／6. 台灣相關ADR／日月光ADR、二、重要市場／7. 原油黃金Bitcoin／WTI原油期貨、二、重要市場／7. 原油黃金Bitcoin／黃金期貨、三、期貨／3．法人台指期多空未平倉部位／外資多方 OI、三、期貨／3．法人台指期多空未平倉部位／外資空方 OI、三、期貨／3．法人台指期多空未平倉部位／外資多空淨 OI、三、期貨／3．法人台指期多空未平倉部位／投信多方 OI、三、期貨／3．法人台指期多空未平倉部位／投信空方 OI、三、期貨／3．法人台指期多空未平倉部位／投信多空淨 OI、三、期貨／3．法人台指期多空未平倉部位／自營商多方 OI、三、期貨／3．法人台指期多空未平倉部位／自營商空方 OI、三、期貨／3．法人台指期多空未平倉部位／自營商多空淨 OI、三、期貨／3．法人台指期多空未平倉部位／三大法人合計多方 OI、三、期貨／3．法人台指期多空未平倉部位／三大法人合計空方 OI、三、期貨／3．法人台指期多空未平倉部位／三大法人合計多空淨 OI、三、期貨／3．法人台指期多空未平倉部位／外資多空淨 OI 變化、三、期貨／3．法人台指期多空未平倉部位／投信多空淨 OI 變化、三、期貨／3．法人台指期多空未平倉部位／自營商多空淨 OI 變化、三、期貨／7．日盤、夜盤與籌碼變化對照／7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)／外資、三、期貨／7．日盤、夜盤與籌碼變化對照／7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)／投信、三、期貨／7．日盤、夜盤與籌碼變化對照／7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)／自營商、三、期貨／7．日盤、夜盤與籌碼變化對照／7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)／三大法人合計、四、選擇權／4．Call／Put 比例與變化／Call／Put 成交量比例變化、四、選擇權／4．Call／Put 比例與變化／Call／Put OI 比例變化、四、選擇權／5．外資 Call／Put 部位／外資 Call日買、四、選擇權／5．外資 Call／Put 部位／外資 Call日賣、四、選擇權／5．外資 Call／Put 部位／外資 Call日淨、四、選擇權／5．外資 Call／Put 部位／外資 Put日買、四、選擇權／5．外資 Call／Put 部位／外資 Put日賣、四、選擇權／5．外資 Call／Put 部位／外資 Put日淨、四、選擇權／5．外資 Call／Put 部位／外資 Call夜買、四、選擇權／5．外資 Call／Put 部位／外資 Call夜賣、四、選擇權／5．外資 Call／Put 部位／外資 Call夜淨、四、選擇權／5．外資 Call／Put 部位／外資 Put夜買、四、選擇權／5．外資 Call／Put 部位／外資 Put夜賣、四、選擇權／5．外資 Call／Put 部位／外資 Put夜淨、四、選擇權／5．外資 Call／Put 部位／外資 Call日夜淨增減、四、選擇權／5．外資 Call／Put 部位／外資 Put日夜淨增減、四、選擇權／6．自營商 Call／Put 部位／自營商 Call日買、四、選擇權／6．自營商 Call／Put 部位／自營商 Call日賣、四、選擇權／6．自營商 Call／Put 部位／自營商 Call日淨、四、選擇權／6．自營商 Call／Put 部位／自營商 Put日買、四、選擇權／6．自營商 Call／Put 部位／自營商 Put日賣、四、選擇權／6．自營商 Call／Put 部位／自營商 Put日淨、四、選擇權／6．自營商 Call／Put 部位／自營商 Call夜買、四、選擇權／6．自營商 Call／Put 部位／自營商 Call夜賣、四、選擇權／6．自營商 Call／Put 部位／自營商 Call夜淨、四、選擇權／6．自營商 Call／Put 部位／自營商 Put夜買、四、選擇權／6．自營商 Call／Put 部位／自營商 Put夜賣、四、選擇權／6．自營商 Call／Put 部位／自營商 Put夜淨、四、選擇權／6．自營商 Call／Put 部位／自營商 Call日夜淨增減、四、選擇權／6．自營商 Call／Put 部位／自營商 Put日夜淨增減、四、選擇權／11．Call Wall／與前一交易日的變化、四、選擇權／12．Put Wall／與前一交易日的變化、四、選擇權／15．Max Pain／與前一交易日的變化、四、選擇權／16．選擇權法人日盤、夜盤交易／法人多空力道表（金額・億元；上游千元／1e5）／外資、四、選擇權／16．選擇權法人日盤、夜盤交易／法人多空力道表（金額・億元；上游千元／1e5）／投信、四、選擇權／16．選擇權法人日盤、夜盤交易／法人多空力道表（金額・億元；上游千元／1e5）／自營商、四、選擇權／16．選擇權法人日盤、夜盤交易／法人多空力道表（金額・億元；上游千元／1e5）／三大法人合計、六、期現選方向對照／外資、六、期現選方向對照／投信、六、期現選方向對照／自營商
- 真實缺失：0 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (0)：無（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-18；到期月份 202701；到期日 20270120；合約 30600:P:671;30700:P:48;30800:P:14;30900:P:16;31000:C:1;31000:P:253;31100:P:30;31200:P:22;31300:P:23;31400:P:3;31500:P:237;31600:P:28;31700:P:16;31800:C:7;31800:P:16;31900:P:6;32000:P:322;32100:P:1;32200:P:7;32300:P:13;32400:P:8;32500:P:29;32600:P:14;32700:C:1;32700:P:13;32800:P:9;32900:P:6;33000:C:1;33000:P:202;33100:P:30;33200:P:10;33300:P:2;33400:P:4;33500:P:24;33600:C:1;33600:P:24;33700:P:35;33800:P:32;33900:P:8;34000:C:4;34000:P:198;34100:C:1;34100:P:8;34200:P:4;34300:P:34;34400:P:17;34500:C:6;34500:P:220;34600:P:17;34700:P:15;34800:P:11;34900:P:3;35000:C:8;35000:P:301;35100:C:2;35100:P:4;35200:C:2;35200:P:26;35300:P:16;35400:P:55;35500:C:4;35500:P:405;35600:C:1;35600:P:13;35700:C:3;35700:P:64;35800:C:1;35800:P:15;35900:C:4;35900:P:41;36000:C:55;36000:P:422;36100:C:6;36100:P:123;36200:C:10;36200:P:42;36300:C:5;36300:P:15;36400:C:10;36400:P:49;36500:C:13;36500:P:347;36600:C:2;36600:P:40;36700:C:2;36700:P:54;36800:C:44;36800:P:50;36900:C:6;36900:P:42;37000:C:120;37000:P:531;37100:C:25;37100:P:45;37200:C:36;37200:P:78;37300:C:30;37300:P:27;37400:C:20;37400:P:18;37500:C:42;37500:P:34;37600:C:42;37600:P:26;37700:C:49;37700:P:16;37800:C:10;37800:P:32;37900:C:4;37900:P:22;38000:C:492;38000:P:110;38100:C:913;38100:P:40;38200:C:446;38200:P:16;38300:C:43;38300:P:21;38400:C:19;38400:P:18;38500:C:31;38500:P:22;38600:C:17;38600:P:39;38700:C:14;38700:P:6;38800:C:64;38800:P:30;38900:C:19;38900:P:113;39000:C:445;39000:P:427;39100:C:6;39100:P:25;39200:C:106;39200:P:13;39300:C:444;39300:P:15;39400:C:34;39400:P:24;39500:C:145;39500:P:206;39600:C:40;39600:P:14;39700:C:24;39700:P:22;39800:C:78;39800:P:23;39900:C:77;39900:P:5;40000:C:631;40000:P:642;40100:C:121;40100:P:11;40200:C:156;40200:P:12;40300:C:95;40300:P:14;40400:C:60;40400:P:19;40500:C:94;40500:P:25;40600:C:9;40600:P:16;40700:C:13;40700:P:28;40800:C:47;40800:P:37;40900:C:10;40900:P:12;41000:C:255;41000:P:97;41100:C:55;41100:P:8;41200:C:36;41200:P:13;41300:C:120;41300:P:75;41400:C:30;41400:P:12;41500:C:104;41500:P:7;41600:C:89;41600:P:5;41700:C:19;41700:P:2;41800:C:31;41800:P:3;41900:C:30;41900:P:90;42000:C:1221;42000:P:165;42100:C:93;42200:C:117;42200:P:5;42300:C:34;42300:P:5;42400:C:37;42500:C:122;42500:P:13;42600:C:53;42700:C:34;42700:P:1;42800:C:8;42900:C:27;42900:P:14;43000:C:822;43000:P:208;43100:C:76;43100:P:5;43200:C:70;43200:P:6;43300:C:57;43400:C:65;43500:C:117;43600:C:78;43600:P:1;43700:C:63;43800:C:72;43900:C:59;44000:C:926;44000:P:47;44100:C:31;44200:C:18;44300:C:52;44400:C:25;44500:C:117;44600:C:47;44700:C:42;44800:C:78;44900:C:126;45000:C:498;45000:P:25;45100:C:113;45100:P:40;45200:C:108;45200:P:24;45300:C:13;45400:C:43;45500:C:167;45600:C:25;45700:C:16;45800:C:29;45800:P:1;45900:C:21;46000:C:780;46000:P:2;46100:C:43;46100:P:1;46200:C:31;46200:P:1;46300:C:47;46400:C:13;46500:C:130;46600:C:23;46700:C:33;46800:C:20;46900:C:17;47000:C:290;47000:P:2;47100:C:11;47200:C:4;47300:C:7;47400:C:5;47500:C:25;47600:C:28;47700:C:4;47800:C:33;47900:C:4;48000:C:199;48100:C:8;48200:C:13;48300:C:36;48400:C:37;48400:P:1;48500:C:26;48600:C:18;48600:P:1;48700:C:6;48800:C:12;49000:C:189;49000:P:10;49100:C:6;49200:C:8;49300:C:21;49400:C:5;49500:C:32;49600:C:13;49600:P:1;49700:C:1;49800:C:14;49800:P:1;49900:C:34;50000:C:952;50100:C:6;50200:C:14;50300:C:7;50400:C:14;50500:C:50;50500:P:1;50600:C:6;50700:C:9;50800:C:25;50900:C:41;51000:C:98;51000:P:1;51100:C:8;51200:C:5;51300:C:5;51400:C:3;51500:C:9;51600:C:3;51700:C:3;51800:C:5;51900:C:3;52000:C:92;52100:C:4;52200:C:7;52300:C:5;52500:C:7;52700:C:1;52800:C:6;53000:C:19;53100:C:1;53200:C:4;53500:C:8;53600:C:5;53700:C:107;53800:C:20;53900:C:19;54000:C:53;54100:C:351
- 法人部位基準：資料日期 2026-12-18；外資期貨日淨 -2,883；外資選擇權日淨 +9,668；自營商期貨日淨 -1,021；自營商選擇權日淨 +2,485
- 牆位基準：資料日期 2026-12-18；到期月份 202701；Call Wall 42,000；Put Wall 30,600；Max Pain 38,800
- 比例基準：資料日期 2026-12-18；成交量比例 89.17；OI 比例 38.01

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-18；估值 1254 檔；3 檔採最近有效收盤價（價格日期 20261209 至 20261218）；Blave 同 T0 交叉驗證 158.7730%；差異 0.001 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；3 檔採最近有效收盤價（價格日期 20261209 至 20261218）。Blave 同 T0 交叉驗證 158.7730%；差異 0.001 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-18）為真相來源，已種入 futures-institutional、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-18 與預期夜盤交易日 2026-12-21 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：GEX 來源：Worker 快照 bundle（傍晚收集，資料日期 2026-12-18，快照優先）
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-18，快照優先）
- TAIFEX 註記：選擇權主到期 202612F3 已於 20261218 結算，換月至 202701（到期 2027-01-20），Call/Put Wall 與 Max Pain 以 chain OI 重算
- TAIFEX 註記：Gamma GEX 實際使用到期月份 202612W4（到期日 2026-12-23）與 Options Key Levels 主到期月份 202701 不同；GEX 數值應以實際使用到期月份為準；當日 Chain/Delta 無共同到期日，依最早未來共同到期日規則選用 202612W4；Key Levels 主到期月份仍獨立呈現
- TAIFEX 註記：主力到期月份已由 202612F3 換至 202701；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +207.7 | -104,631 | -2,883 | +17 | +9,668 | +823 | 避險／對沖 | 強避險 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 投信 | -10.8 | +100,549 | +773 | +0 | -18,700 | +0 | 避險／對沖 | 分歧 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 自營商 | +17.8 | -2,171 | -1,021 | -114 | +2,485 | +901 | 避險／對沖 | 強避險 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
