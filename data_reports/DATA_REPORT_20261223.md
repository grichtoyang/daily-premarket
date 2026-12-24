# DATA_REPORT_20261223

- 報告日期：`2026-12-24`
- T0 交易日期：`2026-12-23`
- 首次資料產出時間：`2026-12-24 08:32:34`
- 本次更新開始時間：`2026-12-24 08:32:34`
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
| 加權指數 | 37,271.13 | 點 | twse-proxy |
| 開盤 | 38,658.49 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 38,658.49 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 37,263.14 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 37,271.13 | 點 | twse-proxy |
| 漲跌點數 | -1,396.36 | 點 | twse-proxy |
| 漲跌幅 | -3.61 | % | twse-proxy |
| 成交金額 | 7,329.9 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 187 | twse-proxy |
| 下跌家數 | 830 | twse-proxy |
| 平盤家數 | 56 | twse-proxy |
| 漲停家數 | 13 | twse-proxy |
| 跌停家數 | 26 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 219 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 592 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 50 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 24 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 29 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +104.4 | 億元 | twse-proxy /institutional |
| 投信 | -95.1 | 億元 | twse-proxy /institutional |
| 自營商 | -58.7 | 億元 | twse-proxy /institutional |
| 三大法人合計 | -49.5 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-23；估值 1254 檔；7 檔採最近有效收盤價（價格日期 20261221 至 20261223）；Blave 同 T0 交叉驗證 151.6730%；差異 0.031 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,521.2 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | -44.7 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 251,562 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 13,647 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 151.70 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-23；估值 1254 檔；7 檔採最近有效收盤價（價格日期 20261221 至 20261223）；Blave 同 T0 交叉驗證 151.6730%；差異 0.031 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx OpenAPI tpex_margin_sbl（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 32,964,997 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,194,816.385 | 1,945,874.636 | 19,140,691.021 | 張 |
| 借券賣出增減 | -30,132.304 | -8,717.822 | -38,850.126 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx OpenAPI tpex_margin_sbl（上櫃）；增減來源：TPEx OpenAPI tpex_margin_sbl（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261223`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-24T08:32:57+08:00`；狀態：`available_after_schedule`
- TPEx OpenAPI tpex_margin_sbl（上櫃）：資料日期：`20261223`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-24T08:33:21+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 7,329.9 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,552.6 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 8,882.5 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,378.44 | 29.28 | +0.40 | 2026-12-23 | 2026-12-24T00:32:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 25,028.96 | 11.68 | +0.05 | 2026-12-23 | 2026-12-24T00:32:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,865.04 | -32.88 | -0.12 | 2026-12-23 | 2026-12-24T00:32:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 50,106.46 | 306.63 | +0.62 | 2026-12-23 | 2026-12-24T00:32:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,831.26 | -294.36 | -2.91 | 2026-12-23 | 2026-12-24T00:32:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 15.68 | -1.32 | -7.76 | 2026-12-23 | 2026-12-24T00:32:39+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 60,196.63 | -816.97 | -1.34 | 2026-12-23 | 2026-12-24T00:32:43+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,223.44 | 50.03 | +0.97 | 2026-12-23 | 2026-12-24T00:32:43+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 22,593.49 | 378.69 | +1.70 | 2026-12-23 | 2026-12-24T00:32:40+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,578.63 | -45.63 | -1.26 | 2026-12-23 | 2026-12-24T00:32:40+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,437.28 | -395.75 | -3.65 | 2026-12-23 | 2026-12-24T00:32:40+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,451.75 | 68.25 | +0.92 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 28,175.00 | 360.50 | +1.30 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,568.00 | 394.00 | +0.79 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,713.60 | 16.80 | +0.62 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.86 | 0.01 | 23-DEC-26 | 2026-12-24T00:32:44+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 5.03 | 0.02 | 2026-12-23 | 2026-12-24T00:32:44+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.45 | 0.01 | 23-DEC-26 | 2026-12-24T00:32:44+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.43 | 0.03 | 2026-12-23 | 2026-12-24T00:32:45+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.05 | -0.02 | -0.07 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.35 | 0.19 | +0.18 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.72 | 0.12 | +0.07 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,334.76 | -1.57 | -0.12 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 349.85 | -8.19 | -2.29 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.84 | -0.42 | -3.17 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 31.45 | -1.54 | -4.67 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 81.24 | -3.10 | -3.68 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,633.60 | 26.30 | +0.73 | 2026-12-23 | 2026-12-24T00:32:42+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 47,071.20 | -912.32 | -1.90 | 2026-12-24 | 2026-12-24T00:32:42+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：外資連四砍00406A 國家隊撿便宜買12萬張
  - 來源：Yahoo 台股；發布時間：2026-12-23T23:00:00Z；台北時間：2026-12-24 07:00
  - 摘要：[FTNN新聞網]記者周雅琦／綜合報導台股昨（23）日終場加權指數大跌1,396.36點，跌幅3.61%，收在37,271.13點。觀察盤後籌碼動向，投信、自營商雙雙賣超，外資...
  - 原文連結：https://tw.stock.yahoo.com/news/0050-00981a%E5%85%A8%E9%80%B2%E8%A3%9C%E8%B2%A8%E5%90%8D%E5%96%AE-%E5%9C%8B%E5%AE%B6%E9%9A%8A%E8%B1%AA%E6%92%92141%E5%84%84%E8%AD%B7%E7%9B%A4-%E5%A4%A7%E8%88%89%E6%8E%83%E8%B2%A8%E9%80%99-%E4%B8%BB%E5%8B%95%E5%BC%8Fetf-230000648.html
- 事件2：美中貿易休兵延長半年 美四大指數收漲、輝達強彈4.3%
  - 來源：Yahoo 台股；發布時間：2026-12-23T21:43:15Z；台北時間：2026-12-24 05:43
  - 摘要：美國延長與中國貿易休兵六個月至2027年7月10日，激勵美股尾盤走高，費半漲1.75%，輝達勁揚。 美國國會通過限制中國取得先進半導體技術法案，川普稱恐引發大規模貿易戰；中國則擬擴大稀土出口限制反制。 美國11月PCE年增3.8%、核心PC
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-%E7%BE%8E%E4%B8%AD%E8%B2%BF%E6%98%93%E4%BC%91%E5%85%B5%E5%BB%B6%E9%95%B7%E5%8D%8A%E5%B9%B4-%E9%81%93%E7%93%8A%E9%87%8D%E8%BF%945%E8%90%AC%E9%BB%9E-%E8%BC%9D%E9%81%94%E5%BC%B7%E5%BD%88%E9%80%BE4-anthropic%E9%A3%86%E8%BF%9111-214315592.html
- 事件3：波段跌幅逾22% 台泥宣布買回4.3萬張庫藏股
  - 來源：Yahoo 台股；發布時間：2026-12-23T13:55:27Z；台北時間：2026-12-23 21:55
  - 摘要：擁有超過50萬股東的台泥（1101）今（23）日晚間發布重訊，宣布董事會通過第8次庫藏股計畫，為維護公司信用及股東權益，將自明（24）日起至2027年2月23日止，自集中交易市場買回4.3萬張普通股，買回價格區間為每股16.42元至37.0
  - 原文連結：https://tw.stock.yahoo.com/news/50%E8%90%AC%E8%82%A1%E6%9D%B1%E7%9C%8B%E9%81%8E%E4%BE%86%EF%BC%81%E5%8F%B0%E6%B3%A5%E8%82%A1%E5%83%B9%E8%B7%8C%E5%88%B023%E5%85%83-%E5%AE%A3%E5%B8%83%E8%B2%B7%E5%9B%9E43%E8%90%AC%E5%BC%B5%E5%BA%AB%E8%97%8F%E8%82%A1-135527409.html
- 事件4：兩大未爆彈！標普降評輝達 五台廠恐掀庫存風暴
  - 來源：Yahoo 台股；發布時間：2026-12-23T11:13:00Z；台北時間：2026-12-23 19:13
  - 摘要：台股23日暴跌1396點！國際信評機構標普將輝達（NVDA）長期信評從AA降至AA-，展望維持負面，並揭露公司治理缺失與出口合規調查2大未爆彈。隨著303億美元台灣特定客戶遭檢視，鴻海、廣達、緯創、緯穎與技嘉等5大AI伺服器廠恐面臨庫存積壓
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%BC%9D%E9%81%94%E9%81%AD%E9%99%8D%E8%A9%95%E7%88%86%E6%96%B0%E5%8D%B1%E6%A9%9F-303%E5%84%84%E7%BE%8E%E5%85%83%E5%8F%B0%E7%81%A3%E8%A8%82%E5%96%AE%E8%97%8F%E9%A2%A8%E9%9A%AA-%E9%80%995%E5%8F%B0%E5%BB%A0%E6%81%90%E6%8E%80%E5%BA%AB%E5%AD%98%E9%A2%A8%E6%9A%B4-111300280.html
- 事件5：長榮航下訂波音客機、引擎 總價2316億將分期付款
  - 來源：Yahoo 台股；發布時間：2026-12-23T23:25:34Z；台北時間：2026-12-24 07:25
  - 摘要：長榮董事會通過一筆總額69.96億美元的重大採購案，分別向美國波音公司訂購16...
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%95%B7%E6%A6%AE%E8%88%AA%E4%B8%8B%E8%A8%8216%E6%9E%B6%E6%B3%A2%E9%9F%B3787-9%E5%AE%A2%E6%A9%9F%E8%88%874%E9%A1%86%E5%BC%95%E6%93%8E-%E7%B8%BD%E5%83%B9%E8%BF%9170%E5%84%84%E7%BE%8E%E5%85%83%E5%88%86%E6%9C%9F%E4%BB%98%E6%AC%BE-232534977.html
- 事件6：不打算一路抱股到年底 杜金龍擬出退場劇本
  - 來源：Yahoo 台股；發布時間：2026-12-23T23:00:03Z；台北時間：2026-12-24 07:00
  - 摘要：台股今（23日）再度重挫1,396點，收在37,271點，短短2個交易日狂瀉2,249點，投資人心慌意亂；資深股市名師杜金龍持股水位9成，雖然帳面也大縮水，但他在《錢鏡你家》節目中透露，仍維持2027年台股上看5萬3千點的樂觀看法。不過，他
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%9D%9C%E9%87%91%E9%BE%8D%E8%82%A1%E7%81%BD%E6%94%BB%E7%95%A51-%E8%82%A1%E7%81%BD%E6%95%A2%E8%B2%B7%E5%88%B099-9-%E6%BB%BF%E5%80%89-%E6%8F%AD%E6%98%8E%E5%B9%B4%E9%80%80%E5%A0%B4%E5%8A%87%E6%9C%AC-230003127.html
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
- 事件11：Bitcoin's four-year cycle faces a major test in 2027 as rate hikes, quantum concerns challenge institutional demand
  - 來源：CNBC；發布時間：Wed, 23 Dec 2026 21:02:02 GMT；台北時間：2026-12-24 05:02
  - 摘要：Bitcoin’s four-year cycle faces a test in 2027 as investors weigh a possible rebound, bets on Fed rate hikes and concerns about quantum computing.
  - 原文連結：https://www.cnbc.com/2026/12/23/bitcoin-four-year-cycle-2027-outlook.html
- 事件12：Stake in Golden State Warriors parent company being sold at roughly $11 billion valuation
  - 來源：CNBC；發布時間：Thu, 24 Dec 2026 00:27:47 GMT；台北時間：2026-12-24 08:27
  - 摘要：A 7% limited partner stake in the Golden State Group, which owns the NBA's Warriors and the WNBA's Valkyries, is being sold for roughly $700 million.
  - 原文連結：https://www.cnbc.com/2026/12/23/stake-in-golden-state-warriors-parent-company-being-sold-for-about-11-billion-valuation.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-23

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,926 | 點 | TAIFEX Proxy |
| 最高價 | 39,094 | 點 | TAIFEX Proxy |
| 最低價 | 37,305 | 點 | TAIFEX Proxy |
| 收盤價 | 37,391 | 點 | TAIFEX Proxy |
| 漲跌點數 | -1,535 | 點 | TAIFEX Proxy |
| 漲跌幅 | -3.94 | % | TAIFEX Proxy |
| 成交量 | 70,284 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 39,094 / 37,305 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 37,450 | 點 | TAIFEX Proxy |
| 最高價 | 38,203 | 點 | TAIFEX Proxy |
| 最低價 | 37,272 | 點 | TAIFEX Proxy |
| 收盤價 | 38,162 | 點 | TAIFEX Proxy |
| 漲跌點數 | +798 | 點 | TAIFEX Proxy |
| 漲跌幅 | +2.14 | % | TAIFEX Proxy |
| 成交量 | 36,025 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 38,203 / 37,272 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 6,379 | TAIFEX Proxy |
| 外資空方 OI | 104,982 | TAIFEX Proxy |
| 外資多空淨 OI | -98,603 | TAIFEX Proxy |
| 投信多方 OI | 100,258 | TAIFEX Proxy |
| 投信空方 OI | 3,893 | TAIFEX Proxy |
| 投信多空淨 OI | +96,365 | TAIFEX Proxy |
| 自營商多方 OI | 2,354 | TAIFEX Proxy |
| 自營商空方 OI | 4,437 | TAIFEX Proxy |
| 自營商多空淨 OI | -2,083 | TAIFEX Proxy |
| 三大法人合計多方 OI | 108,991 | TAIFEX Proxy |
| 三大法人合計空方 OI | 113,312 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -4,321 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | +6,563 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | -3,889 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | +1,194 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 98,888 | TAIFEX Proxy |
| 前十大交易人空方 OI | 87,639 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +11,249 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-22→2026-12-23) | -4,161 | TAIFEX Proxy snapshots (2026-12-22) |
- 資料日期：2026-12-23 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-23；多方 OI 98,947；空方 OI 88,191；淨 OI +10,756

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 64,460 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 57,522 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | +6,938 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 21,493 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 21,277 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +216 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | +6,722 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | -3,889 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | -3,889 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | +1,325 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | -82 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | +1,407 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | +4,374 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | +134 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | +335.8 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | +9.8 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 37,391 | TAIFEX Proxy |
| 加權指數價格 | 37,271.13 | twse-proxy |
| 台指期與加權指數價差 | +119.87 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.32 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +119.87 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | +771 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 37,391 | 38,162 | -771 | TAIFEX Proxy |
| 成交量 | 70,284 | 36,025 | +34,259 | TAIFEX Proxy |
- 台指期總 OI 前日變化：+3,868（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 64,460 | 57,522 | +6,938 | 21,493 | 21,277 | +216 | +6,722 | 6,379 | 104,982 | -98,603 | +6,563 | TAIFEX Proxy |
| 投信 | 380 | 4,269 | -3,889 | 0 | 0 | +0 | -3,889 | 100,258 | 3,893 | +96,365 | -3,889 | TAIFEX Proxy |
| 自營商 | 6,110 | 4,785 | +1,325 | 220 | 302 | -82 | +1,407 | 2,354 | 4,437 | -2,083 | +1,194 | TAIFEX Proxy |
| 三大法人合計 | 70,950 | 66,576 | +4,374 | 21,713 | 21,579 | +134 | +4,240 | 108,991 | 113,312 | -4,321 | +3,868 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 98,888 | TAIFEX Proxy |
| 前十大交易人空方 OI | 87,639 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +11,249 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-22→2026-12-23) | -4,161 | TAIFEX Proxy snapshots (2026-12-22) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 33.89% | TAIFEX Proxy |
| 夜盤漲跌點數 | +798 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +216 | TAIFEX Proxy |
| 流量分類 | 劇本一 | 規則對應 |
| 分類條件 | 夜盤上漲＋外資偏多 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-23 | TAIFEX Proxy |
| 到期月份／到期日 | 202701 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-24 08:32:34 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 5,939 | TAIFEX Proxy |
| Call 總未平倉量 OI | 18,438 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-22→2026-12-23) | +1,318 | TAIFEX Proxy snapshot bundle (2026-12-22→2026-12-23) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 4,272 | TAIFEX Proxy |
| Put 總未平倉量 OI | 10,734 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-22→2026-12-23) | +853 | TAIFEX Proxy snapshot bundle (2026-12-22→2026-12-23) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.39 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.72 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.58 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-22→2026-12-23) | -9.51 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-22→2026-12-23) | -15.89 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 142,997 | TAIFEX Proxy |
| 外資 Call日賣 | 137,096 | TAIFEX Proxy |
| 外資 Call日淨 | +5,901 | TAIFEX Proxy |
| 外資 Put日買 | 133,445 | TAIFEX Proxy |
| 外資 Put日賣 | 131,867 | TAIFEX Proxy |
| 外資 Put日淨 | +1,578 | TAIFEX Proxy |
| 外資 Call夜買 | 15,595 | TAIFEX Proxy |
| 外資 Call夜賣 | 16,156 | TAIFEX Proxy |
| 外資 Call夜淨 | -561 | TAIFEX Proxy |
| 外資 Put夜買 | 14,167 | TAIFEX Proxy |
| 外資 Put夜賣 | 14,158 | TAIFEX Proxy |
| 外資 Put夜淨 | +9 | TAIFEX Proxy |
| 外資 日盤淨總量 | +4,323 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +6,462 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | +1,569 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 80,099 | TAIFEX Proxy |
| 自營商 Call日賣 | 105,219 | TAIFEX Proxy |
| 自營商 Call日淨 | -25,120 | TAIFEX Proxy |
| 自營商 Put日買 | 57,695 | TAIFEX Proxy |
| 自營商 Put日賣 | 59,228 | TAIFEX Proxy |
| 自營商 Put日淨 | -1,533 | TAIFEX Proxy |
| 自營商 Call夜買 | 4,842 | TAIFEX Proxy |
| 自營商 Call夜賣 | 6,190 | TAIFEX Proxy |
| 自營商 Call夜淨 | -1,348 | TAIFEX Proxy |
| 自營商 Put夜買 | 3,382 | TAIFEX Proxy |
| 自營商 Put夜賣 | 4,074 | TAIFEX Proxy |
| 自營商 Put夜淨 | -692 | TAIFEX Proxy |
| 自營商 日盤淨總量 | -23,587 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | -23,772 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -841 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 42,000 | 1,439 | TAIFEX Proxy |
| Call OI 第2大履約價 | 44,000 | 1,024 | TAIFEX Proxy |
| Call OI 第3大履約價 | 43,000 | 1,003 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,000 | 1,439 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,000 | 1,439 | 7.8% | TAIFEX Proxy |
| C2 | 44,000 | 1,024 | 5.55% | TAIFEX Proxy |
| C3 | 43,000 | 1,003 | 5.44% | TAIFEX Proxy |
| C4 | 50,000 | 955 | 5.18% | TAIFEX Proxy |
| C5 | 38,100 | 907 | 4.92% | TAIFEX Proxy |
| C6 | 46,000 | 887 | 4.81% | TAIFEX Proxy |
| C7 | 40,000 | 759 | 4.12% | TAIFEX Proxy |
| C8 | 38,000 | 674 | 3.66% | TAIFEX Proxy |
| C9 | 45,000 | 612 | 3.32% | TAIFEX Proxy |
| C10 | 39,000 | 522 | 2.83% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 30,600 | 919 | TAIFEX Proxy |
| Put OI 第2大履約價 | 40,000 | 644 | TAIFEX Proxy |
| Put OI 第3大履約價 | 37,000 | 618 | TAIFEX Proxy |
| Put OI 最大履約價 | 30,600 | 919 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 30,600 | 919 | 8.56% | TAIFEX Proxy |
| P2 | 40,000 | 644 | 6.0% | TAIFEX Proxy |
| P3 | 37,000 | 618 | 5.76% | TAIFEX Proxy |
| P4 | 35,000 | 499 | 4.65% | TAIFEX Proxy |
| P5 | 36,000 | 475 | 4.43% | TAIFEX Proxy |
| P6 | 39,000 | 451 | 4.2% | TAIFEX Proxy |
| P7 | 35,500 | 419 | 3.9% | TAIFEX Proxy |
| P8 | 32,000 | 381 | 3.55% | TAIFEX Proxy |
| P9 | 38,000 | 368 | 3.43% | TAIFEX Proxy |
| P10 | 36,500 | 351 | 3.27% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 38,000 (+188) | TAIFEX Proxy snapshot bundle (2026-12-22→2026-12-23) |
| Call OI 減少最多的履約價（共同合約） | 47,000 (-18) | TAIFEX Proxy snapshot bundle (2026-12-22→2026-12-23) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 38,000 (+176) | TAIFEX Proxy snapshot bundle (2026-12-22→2026-12-23) |
| Put OI 減少最多的履約價（共同合約） | 36,000 (-42) | TAIFEX Proxy snapshot bundle (2026-12-22→2026-12-23) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-22→2026-12-23) | +0 | TAIFEX Proxy snapshots (2026-12-22) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 30,600 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-22→2026-12-23) | +0 | TAIFEX Proxy snapshots (2026-12-22) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 36,900.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612F4 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-28 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612F4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-28 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202701 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-23 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 35,624.04 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612F4 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-28 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-23 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612F4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-28 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-23 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202701 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 29,610 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 29,607 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 16,200 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 16,200 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：33,544.02～40,998.24
- 搜尋步長／計算次數：10.00／210
- 起點／終點 Net GEX：-735,297,550.36／11,912,051.67
- 搜尋區間最低／最高 Net GEX：-804,453,417.34／11,912,051.67
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-23","chain_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":338,"delta_rows":0},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":338,"delta_rows":338},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":256,"delta_rows":256},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":204,"delta_rows":204},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：31,680.46～42,861.80
- 搜尋步長／計算次數：10.00／1119
- 起點／終點 Net GEX：-354,649,131.96／1,067,373,384.44
- 搜尋區間最低／最高 Net GEX：-804,453,934.69／2,526,324,713.34
- 正負號交叉次數：1
- 擴大區間診斷 Flip：35,624.03

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 2,161,203,675.21 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 5,604,783,814.17 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 168 | 資料日期：2026-12-23 |
| 正 Net GEX 最大履約價 | 36,900 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 37,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：36,900（792,479,655.76 NT$）、36,800（787,987,425.48 NT$）、37,700（716,637,578.85 NT$）、37,900（679,448,359.72 NT$）、39,000（85,845,793.30 NT$）
- 負 Net GEX Top 5：37,000（-193,828,736.50 NT$）、36,000（-180,641,842.15 NT$）、37,500（-146,731,949.21 NT$）、37,600（-138,428,226.30 NT$）、37,100（-133,417,473.11 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-23","gex_date":"2026-12-23","flip_source":"options-gamma-levels","flip_date":"2026-12-23","underlying":37271.13,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":2161203675.2103705,"gross_gex_1pct":5604783814.169666,"gamma_diagnostics":{"chain_rows":338,"delta_rows":338,"matched_strike_keys":338,"positive_oi_settlement_eligible":277,"invalid_oi":61,"invalid_settlement":0,"below_intrinsic":3,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":274},"formal_flip_diagnostics":{"search_lower_underlying":33544.017,"search_upper_underlying":40998.243,"step":10,"evaluations":210,"start_net_gex_1pct":-735297550.3582131,"end_net_gex_1pct":11912051.674518257,"min_net_gex_1pct":-804453417.3374155,"max_net_gex_1pct":11912051.674518257,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":35620.4605,"upper_underlying":35630.4605,"estimated_underlying":35624.033883882665,"lower_net_gex_1pct":-4257137.473281208,"upper_net_gex_1pct":7656324.98434316},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":31680.460499999997,"search_upper_underlying":42861.799499999994,"reference_underlying":37271.13,"step":10,"evaluations":1119,"start_net_gex_1pct":-354649131.9611822,"end_net_gex_1pct":1067373384.4360875,"min_net_gex_1pct":-804453934.685157,"max_net_gex_1pct":2526324713.3350415,"zero_crossings":1,"found":true,"selected_crossing_distance":1647.0961161173327},"flip_diagnostics":{"search_lower_underlying":33544.017,"search_upper_underlying":40998.243,"step":10,"evaluations":210,"start_net_gex_1pct":-735297550.3582131,"end_net_gex_1pct":11912051.674518257,"min_net_gex_1pct":-804453417.3374155,"max_net_gex_1pct":11912051.674518257,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":35620.4605,"upper_underlying":35630.4605,"estimated_underlying":35624.033883882665,"lower_net_gex_1pct":-4257137.473281208,"upper_net_gex_1pct":7656324.98434316},"wide_range_flip_diagnostics":{"search_lower_underlying":31680.460499999997,"search_upper_underlying":42861.799499999994,"reference_underlying":37271.13,"step":10,"evaluations":1119,"start_net_gex_1pct":-354649131.9611822,"end_net_gex_1pct":1067373384.4360875,"min_net_gex_1pct":-804453934.685157,"max_net_gex_1pct":2526324713.3350415,"zero_crossings":1,"found":true,"selected_crossing_distance":1647.0961161173327},"expiry_selection_diagnostics":{"requested_date":"2026-12-23","chain_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":338,"delta_rows":0},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":338,"delta_rows":338},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":256,"delta_rows":256},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":204,"delta_rows":204},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-19658139.13993014,"net_gex_1pct":-19658139.13993014,"gross_gex_1pct":19658139.13993014,"call_oi":0,"put_oi":2164},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-433890.8266259463,"net_gex_1pct":-433890.8266259463,"gross_gex_1pct":433890.8266259463,"call_oi":0,"put_oi":41},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-59293.89033572446,"net_gex_1pct":-59293.89033572446,"gross_gex_1pct":59293.89033572446,"call_oi":0,"put_oi":5},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-52515.79516638308,"net_gex_1pct":-52515.79516638308,"gross_gex_1pct":52515.79516638308,"call_oi":0,"put_oi":4},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-216073.45353280116,"net_gex_1pct":-216073.45353280116,"gross_gex_1pct":216073.45353280116,"call_oi":0,"put_oi":15},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-227005.13520254224,"net_gex_1pct":-227005.13520254224,"gross_gex_1pct":227005.13520254224,"call_oi":0,"put_oi":15},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-1239367.219997056,"net_gex_1pct":-1239367.219997056,"gross_gex_1pct":1239367.219997056,"call_oi":0,"put_oi":77},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-963846.7826825727,"net_gex_1pct":-963846.7826825727,"gross_gex_1pct":963846.7826825727,"call_oi":0,"put_oi":57},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-222358.76552875416,"net_gex_1pct":-222358.76552875416,"gross_gex_1pct":222358.76552875416,"call_oi":0,"put_oi":12},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-203441.42798647442,"net_gex_1pct":-203441.42798647442,"gross_gex_1pct":203441.42798647442,"call_oi":0,"put_oi":10},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-110863.47607042154,"net_gex_1pct":-110863.47607042154,"gross_gex_1pct":110863.47607042154,"call_oi":0,"put_oi":5},{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-2272952.6410810673,"net_gex_1pct":-2272952.6410810673,"gross_gex_1pct":2272952.6410810673,"call_oi":0,"put_oi":94},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-289860.5610940487,"net_gex_1pct":-289860.5610940487,"gross_gex_1pct":289860.5610940487,"call_oi":0,"put_oi":11},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-482996.7161543815,"net_gex_1pct":-482996.7161543815,"gross_gex_1pct":482996.7161543815,"call_oi":0,"put_oi":17},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1244978.9796398093,"net_gex_1pct":-1244978.9796398093,"gross_gex_1pct":1244978.9796398093,"call_oi":0,"put_oi":40},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-8763557.47284612,"net_gex_1pct":-8763557.47284612,"gross_gex_1pct":8763557.47284612,"call_oi":0,"put_oi":268},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-20075346.571575865,"net_gex_1pct":-20075346.571575865,"gross_gex_1pct":20075346.571575865,"call_oi":0,"put_oi":586},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-253163.81006380336,"net_gex_1pct":-253163.81006380336,"gross_gex_1pct":253163.81006380336,"call_oi":0,"put_oi":7},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-1407705.9190838903,"net_gex_1pct":-1407705.9190838903,"gross_gex_1pct":1407705.9190838903,"call_oi":0,"put_oi":36},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-1265616.899976913,"net_gex_1pct":-1265616.899976913,"gross_gex_1pct":1265616.899976913,"call_oi":0,"put_oi":30},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-532748.8457886993,"net_gex_1pct":-532748.8457886993,"gross_gex_1pct":532748.8457886993,"call_oi":0,"put_oi":12},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-4435851.625112849,"net_gex_1pct":-4435851.625112849,"gross_gex_1pct":4435851.625112849,"call_oi":0,"put_oi":92},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-46756280.10878484,"net_gex_1pct":-46756280.10878484,"gross_gex_1pct":46756280.10878484,"call_oi":0,"put_oi":915},{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-2956784.0397091676,"net_gex_1pct":-2956784.0397091676,"gross_gex_1pct":2956784.0397091676,"call_oi":0,"put_oi":54},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1497423.2882995491,"net_gex_1pct":-1497423.2882995491,"gross_gex_1pct":1497423.2882995491,"call_oi":0,"put_oi":26},{"strike":34900.0,"call_gex_1pct":0.0,"put_gex_1pct":-2550116.4175687423,"net_gex_1pct":-2550116.4175687423,"gross_gex_1pct":2550116.4175687423,"call_oi":0,"put_oi":41},{"strike":35000.0,"call_gex_1pct":0.0,"put_gex_1pct":-28091868.68598757,"net_gex_1pct":-28091868.68598757,"gross_gex_1pct":28091868.68598757,"call_oi":0,"put_oi":427},{"strike":35050.0,"call_gex_1pct":0.0,"put_gex_1pct":-751960.7384454601,"net_gex_1pct":-751960.7384454601,"gross_gex_1pct":751960.7384454601,"call_oi":0,"put_oi":11},{"strike":35100.0,"call_gex_1pct":31950.66277047115,"put_gex_1pct":-1554237.11955135,"net_gex_1pct":-1522286.4567808788,"gross_gex_1pct":1586187.782321821,"call_oi":1,"put_oi":22},{"strike":35150.0,"call_gex_1pct":33114.09586395043,"put_gex_1pct":-510264.38684485375,"net_gex_1pct":-477150.2909809033,"gross_gex_1pct":543378.4827088042,"call_oi":1,"put_oi":7},{"strike":35200.0,"call_gex_1pct":95120.59988475619,"put_gex_1pct":-1950198.4114471436,"net_gex_1pct":-1855077.8115623875,"gross_gex_1pct":2045319.0113318998,"call_oi":2,"put_oi":26},{"strike":35300.0,"call_gex_1pct":51079.36762871258,"put_gex_1pct":-3200251.696383867,"net_gex_1pct":-3149172.3287551543,"gross_gex_1pct":3251331.0640125796,"call_oi":1,"put_oi":40},{"strike":35350.0,"call_gex_1pct":0.0,"put_gex_1pct":-495064.0862347643,"net_gex_1pct":-495064.0862347643,"gross_gex_1pct":495064.0862347643,"call_oi":0,"put_oi":6},{"strike":35400.0,"call_gex_1pct":63802.923966215516,"put_gex_1pct":-3823577.0956550348,"net_gex_1pct":-3759774.1716888193,"gross_gex_1pct":3887380.01962125,"call_oi":1,"put_oi":45},{"strike":35450.0,"call_gex_1pct":72216.70218325249,"put_gex_1pct":-5523934.111646077,"net_gex_1pct":-5451717.409462824,"gross_gex_1pct":5596150.813829329,"call_oi":1,"put_oi":63},{"strike":35500.0,"call_gex_1pct":449484.0972287432,"put_gex_1pct":-90878187.58498019,"net_gex_1pct":-90428703.48775144,"gross_gex_1pct":91327671.68220894,"call_oi":6,"put_oi":1006},{"strike":35550.0,"call_gex_1pct":82185.2748855926,"put_gex_1pct":-1396799.3712865664,"net_gex_1pct":-1314614.0964009739,"gross_gex_1pct":1478984.646172159,"call_oi":1,"put_oi":15},{"strike":35600.0,"call_gex_1pct":88533.69099417888,"put_gex_1pct":-2589095.0401385897,"net_gex_1pct":-2500561.349144411,"gross_gex_1pct":2677628.7311327686,"call_oi":1,"put_oi":27},{"strike":35650.0,"call_gex_1pct":91891.72635715372,"put_gex_1pct":-1678249.477639143,"net_gex_1pct":-1586357.7512819893,"gross_gex_1pct":1770141.2039962965,"call_oi":1,"put_oi":17},{"strike":35700.0,"call_gex_1pct":293465.9414617676,"put_gex_1pct":-92517217.91841377,"net_gex_1pct":-92223751.976952,"gross_gex_1pct":92810683.85987554,"call_oi":3,"put_oi":909},{"strike":35750.0,"call_gex_1pct":413160.4169117709,"put_gex_1pct":-1565632.2027246316,"net_gex_1pct":-1152471.7858128608,"gross_gex_1pct":1978792.6196364025,"call_oi":4,"put_oi":15},{"strike":35800.0,"call_gex_1pct":1192651.6835817695,"put_gex_1pct":-3428815.660657346,"net_gex_1pct":-2236163.9770755763,"gross_gex_1pct":4621467.344239116,"call_oi":11,"put_oi":32},{"strike":35850.0,"call_gex_1pct":1239309.34346658,"put_gex_1pct":-1656458.6260535375,"net_gex_1pct":-417149.28258695756,"gross_gex_1pct":2895767.969520117,"call_oi":11,"put_oi":15},{"strike":35900.0,"call_gex_1pct":353296.4927627523,"put_gex_1pct":-2726920.21181111,"net_gex_1pct":-2373623.7190483576,"gross_gex_1pct":3080216.7045738623,"call_oi":3,"put_oi":24},{"strike":35950.0,"call_gex_1pct":613445.6793965206,"put_gex_1pct":-4899013.137954009,"net_gex_1pct":-4285567.458557488,"gross_gex_1pct":5512458.817350529,"call_oi":5,"put_oi":42},{"strike":36000.0,"call_gex_1pct":254978.594729359,"put_gex_1pct":-180896820.74943843,"net_gex_1pct":-180641842.15470907,"gross_gex_1pct":181151799.3441678,"call_oi":2,"put_oi":1506},{"strike":36050.0,"call_gex_1pct":0.0,"put_gex_1pct":-2207007.6403172784,"net_gex_1pct":-2207007.6403172784,"gross_gex_1pct":2207007.6403172784,"call_oi":0,"put_oi":18},{"strike":36100.0,"call_gex_1pct":1087762.569269883,"put_gex_1pct":-5392611.46790941,"net_gex_1pct":-4304848.898639526,"gross_gex_1pct":6480374.037179293,"call_oi":8,"put_oi":43},{"strike":36150.0,"call_gex_1pct":424635.9860317039,"put_gex_1pct":-899379.5895147227,"net_gex_1pct":-474743.6034830188,"gross_gex_1pct":1324015.5755464267,"call_oi":3,"put_oi":7},{"strike":36200.0,"call_gex_1pct":877312.6348548179,"put_gex_1pct":-3948428.5206056507,"net_gex_1pct":-3071115.885750833,"gross_gex_1pct":4825741.1554604685,"call_oi":6,"put_oi":30},{"strike":36250.0,"call_gex_1pct":0.0,"put_gex_1pct":-2040663.5057361075,"net_gex_1pct":-2040663.5057361075,"gross_gex_1pct":2040663.5057361075,"call_oi":0,"put_oi":15},{"strike":36300.0,"call_gex_1pct":311395.1656762958,"put_gex_1pct":-4982809.379360319,"net_gex_1pct":-4671414.213684023,"gross_gex_1pct":5294204.545036615,"call_oi":2,"put_oi":36},{"strike":36350.0,"call_gex_1pct":160546.46544752733,"put_gex_1pct":-3940865.97061032,"net_gex_1pct":-3780319.5051627927,"gross_gex_1pct":4101412.4360578475,"call_oi":1,"put_oi":28},{"strike":36400.0,"call_gex_1pct":489907.9274136726,"put_gex_1pct":-6588960.8154295795,"net_gex_1pct":-6099052.888015907,"gross_gex_1pct":7078868.742843252,"call_oi":3,"put_oi":46},{"strike":36450.0,"call_gex_1pct":504516.65561316826,"put_gex_1pct":-2626657.1654784796,"net_gex_1pct":-2122140.5098653114,"gross_gex_1pct":3131173.8210916477,"call_oi":3,"put_oi":18},{"strike":36500.0,"call_gex_1pct":1706395.32040827,"put_gex_1pct":-64605337.924895555,"net_gex_1pct":-62898942.604487285,"gross_gex_1pct":66311733.245303825,"call_oi":10,"put_oi":430},{"strike":36550.0,"call_gex_1pct":175615.01299920972,"put_gex_1pct":-1520191.6571094787,"net_gex_1pct":-1344576.644110269,"gross_gex_1pct":1695806.6701086885,"call_oi":1,"put_oi":10},{"strike":36600.0,"call_gex_1pct":361530.01305829943,"put_gex_1pct":-5512303.183272783,"net_gex_1pct":-5150773.1702144835,"gross_gex_1pct":5873833.196331082,"call_oi":2,"put_oi":35},{"strike":36650.0,"call_gex_1pct":4060640.9141978477,"put_gex_1pct":-1429729.1181579574,"net_gex_1pct":2630911.7960398905,"gross_gex_1pct":5490370.032355805,"call_oi":22,"put_oi":9},{"strike":36700.0,"call_gex_1pct":747339.5012569274,"put_gex_1pct":-18985157.13984779,"net_gex_1pct":-18237817.63859086,"gross_gex_1pct":19732496.641104717,"call_oi":4,"put_oi":118},{"strike":36750.0,"call_gex_1pct":0.0,"put_gex_1pct":-2928355.603727562,"net_gex_1pct":-2928355.603727562,"gross_gex_1pct":2928355.603727562,"call_oi":0,"put_oi":18},{"strike":36800.0,"call_gex_1pct":801826477.4745778,"put_gex_1pct":-13839051.997130878,"net_gex_1pct":787987425.4774469,"gross_gex_1pct":815665529.4717087,"call_oi":4012,"put_oi":83},{"strike":36850.0,"call_gex_1pct":196765.20972110046,"put_gex_1pct":-2865982.970425572,"net_gex_1pct":-2669217.7607044713,"gross_gex_1pct":3062748.1801466723,"call_oi":1,"put_oi":17},{"strike":36900.0,"call_gex_1pct":796810263.3883885,"put_gex_1pct":-4330607.627564313,"net_gex_1pct":792479655.7608242,"gross_gex_1pct":801140871.0159528,"call_oi":4005,"put_oi":26},{"strike":36950.0,"call_gex_1pct":609000.9276955291,"put_gex_1pct":-2529280.895858247,"net_gex_1pct":-1920279.9681627178,"gross_gex_1pct":3138281.823553776,"call_oi":3,"put_oi":15},{"strike":37000.0,"call_gex_1pct":29346413.425399695,"put_gex_1pct":-223175149.92480054,"net_gex_1pct":-193828736.49940085,"gross_gex_1pct":252521563.35020024,"call_oi":147,"put_oi":1287},{"strike":37050.0,"call_gex_1pct":2282354.9558067485,"put_gex_1pct":-8187706.272337584,"net_gex_1pct":-5905351.316530835,"gross_gex_1pct":10470061.228144333,"call_oi":11,"put_oi":47},{"strike":37100.0,"call_gex_1pct":37816733.335787095,"put_gex_1pct":-171234206.44986355,"net_gex_1pct":-133417473.11407647,"gross_gex_1pct":209050939.78565064,"call_oi":182,"put_oi":966},{"strike":37150.0,"call_gex_1pct":1680446.9922989088,"put_gex_1pct":-2505239.457511025,"net_gex_1pct":-824792.4652121163,"gross_gex_1pct":4185686.449809934,"call_oi":8,"put_oi":14},{"strike":37200.0,"call_gex_1pct":9886024.758890513,"put_gex_1pct":-8639758.436523436,"net_gex_1pct":1246266.3223670777,"gross_gex_1pct":18525783.195413947,"call_oi":47,"put_oi":49},{"strike":37250.0,"call_gex_1pct":2503615.855069258,"put_gex_1pct":-1808993.246822946,"net_gex_1pct":694622.6082463118,"gross_gex_1pct":4312609.101892204,"call_oi":12,"put_oi":10},{"strike":37300.0,"call_gex_1pct":7450533.08335273,"put_gex_1pct":-5612591.212174133,"net_gex_1pct":1837941.8711785963,"gross_gex_1pct":13063124.295526862,"call_oi":36,"put_oi":32},{"strike":37350.0,"call_gex_1pct":12110356.93722775,"put_gex_1pct":-3186588.3961024308,"net_gex_1pct":8923768.54112532,"gross_gex_1pct":15296945.33333018,"call_oi":58,"put_oi":18},{"strike":37400.0,"call_gex_1pct":14631066.91185432,"put_gex_1pct":-14596559.50963405,"net_gex_1pct":34507.402220269665,"gross_gex_1pct":29227626.421488367,"call_oi":68,"put_oi":83},{"strike":37450.0,"call_gex_1pct":5796154.439264838,"put_gex_1pct":-2620620.6655762717,"net_gex_1pct":3175533.773688566,"gross_gex_1pct":8416775.10484111,"call_oi":28,"put_oi":15},{"strike":37500.0,"call_gex_1pct":22218990.476765834,"put_gex_1pct":-168950939.68352363,"net_gex_1pct":-146731949.20675778,"gross_gex_1pct":191169930.16028947,"call_oi":109,"put_oi":981},{"strike":37550.0,"call_gex_1pct":5325636.363888047,"put_gex_1pct":-2452128.0432019206,"net_gex_1pct":2873508.320686126,"gross_gex_1pct":7777764.407089967,"call_oi":26,"put_oi":14},{"strike":37600.0,"call_gex_1pct":19043468.238655142,"put_gex_1pct":-157471694.5341584,"net_gex_1pct":-138428226.29550326,"gross_gex_1pct":176515162.77281356,"call_oi":91,"put_oi":898},{"strike":37650.0,"call_gex_1pct":8525167.4467586,"put_gex_1pct":-1200543.2699521158,"net_gex_1pct":7324624.176806484,"gross_gex_1pct":9725710.716710716,"call_oi":42,"put_oi":7},{"strike":37700.0,"call_gex_1pct":730437346.9092759,"put_gex_1pct":-13799768.055162057,"net_gex_1pct":716637578.8541138,"gross_gex_1pct":744237114.964438,"call_oi":3629,"put_oi":81},{"strike":37750.0,"call_gex_1pct":5944206.481940251,"put_gex_1pct":-2030666.5446342856,"net_gex_1pct":3913539.9373059655,"gross_gex_1pct":7974873.026574536,"call_oi":29,"put_oi":12},{"strike":37800.0,"call_gex_1pct":19776584.63876825,"put_gex_1pct":-1501386.0121680596,"net_gex_1pct":18275198.626600187,"gross_gex_1pct":21277970.65093631,"call_oi":100,"put_oi":9},{"strike":37850.0,"call_gex_1pct":5042178.1305339765,"put_gex_1pct":-1490982.7957423443,"net_gex_1pct":3551195.3347916324,"gross_gex_1pct":6533160.926276321,"call_oi":26,"put_oi":9},{"strike":37900.0,"call_gex_1pct":691206075.5763744,"put_gex_1pct":-11757715.86047753,"net_gex_1pct":679448359.7158968,"gross_gex_1pct":702963791.436852,"call_oi":3617,"put_oi":72},{"strike":37950.0,"call_gex_1pct":6545956.222005713,"put_gex_1pct":-2593698.2474169317,"net_gex_1pct":3952257.974588781,"gross_gex_1pct":9139654.469422644,"call_oi":35,"put_oi":16},{"strike":38000.0,"call_gex_1pct":73290085.01489241,"put_gex_1pct":-36704489.779073656,"net_gex_1pct":36585595.23581876,"gross_gex_1pct":109994574.79396607,"call_oi":398,"put_oi":225},{"strike":38050.0,"call_gex_1pct":3052812.87986875,"put_gex_1pct":-3777870.470398486,"net_gex_1pct":-725057.5905297361,"gross_gex_1pct":6830683.350267236,"call_oi":17,"put_oi":24},{"strike":38100.0,"call_gex_1pct":6515310.479113075,"put_gex_1pct":-2002802.8545591785,"net_gex_1pct":4512507.6245538965,"gross_gex_1pct":8518113.333672253,"call_oi":37,"put_oi":13},{"strike":38150.0,"call_gex_1pct":12013156.908544559,"put_gex_1pct":-1206447.2186385025,"net_gex_1pct":10806709.689906057,"gross_gex_1pct":13219604.127183061,"call_oi":70,"put_oi":8},{"strike":38200.0,"call_gex_1pct":43137686.405447915,"put_gex_1pct":-11367869.31261695,"net_gex_1pct":31769817.092830963,"gross_gex_1pct":54505555.71806487,"call_oi":258,"put_oi":77},{"strike":38250.0,"call_gex_1pct":4426026.197497483,"put_gex_1pct":-2312631.172528413,"net_gex_1pct":2113395.02496907,"gross_gex_1pct":6738657.3700258965,"call_oi":27,"put_oi":16},{"strike":38300.0,"call_gex_1pct":9358308.132511405,"put_gex_1pct":-10188863.229672266,"net_gex_1pct":-830555.0971608609,"gross_gex_1pct":19547171.36218367,"call_oi":59,"put_oi":72},{"strike":38350.0,"call_gex_1pct":6779289.425898003,"put_gex_1pct":-1523987.1479071423,"net_gex_1pct":5255302.277990861,"gross_gex_1pct":8303276.573805146,"call_oi":44,"put_oi":11},{"strike":38400.0,"call_gex_1pct":14089084.12186476,"put_gex_1pct":-2576941.5749199,"net_gex_1pct":11512142.54694486,"gross_gex_1pct":16666025.69678466,"call_oi":94,"put_oi":19},{"strike":38450.0,"call_gex_1pct":5922336.60689648,"put_gex_1pct":-1327568.8736114623,"net_gex_1pct":4594767.733285017,"gross_gex_1pct":7249905.480507942,"call_oi":41,"put_oi":10},{"strike":38500.0,"call_gex_1pct":73616742.22130783,"put_gex_1pct":-116799579.67572252,"net_gex_1pct":-43182837.454414696,"gross_gex_1pct":190416321.89703035,"call_oi":525,"put_oi":899},{"strike":38550.0,"call_gex_1pct":5285893.21995831,"put_gex_1pct":-889804.75641378,"net_gex_1pct":4396088.46354453,"gross_gex_1pct":6175697.97637209,"call_oi":39,"put_oi":7},{"strike":38600.0,"call_gex_1pct":13357340.592052424,"put_gex_1pct":-1491944.0862547783,"net_gex_1pct":11865396.505797647,"gross_gex_1pct":14849284.678307202,"call_oi":102,"put_oi":12},{"strike":38650.0,"call_gex_1pct":2271133.3745651725,"put_gex_1pct":-2896398.350099412,"net_gex_1pct":-625264.9755342393,"gross_gex_1pct":5167531.724664584,"call_oi":18,"put_oi":24},{"strike":38700.0,"call_gex_1pct":11321224.903508725,"put_gex_1pct":-1534327.2241786644,"net_gex_1pct":9786897.67933006,"gross_gex_1pct":12855552.127687389,"call_oi":93,"put_oi":13},{"strike":38750.0,"call_gex_1pct":5154382.04574211,"put_gex_1pct":-461464.4590992488,"net_gex_1pct":4692917.586642861,"gross_gex_1pct":5615846.504841359,"call_oi":44,"put_oi":4},{"strike":38800.0,"call_gex_1pct":12300554.181538377,"put_gex_1pct":-1569792.0811465683,"net_gex_1pct":10730762.100391809,"gross_gex_1pct":13870346.262684945,"call_oi":109,"put_oi":14},{"strike":38850.0,"call_gex_1pct":5816958.01419013,"put_gex_1pct":-1643398.025139469,"net_gex_1pct":4173559.989050661,"gross_gex_1pct":7460356.039329599,"call_oi":54,"put_oi":15},{"strike":38900.0,"call_gex_1pct":7257154.975402975,"put_gex_1pct":-320906.6591759565,"net_gex_1pct":6936248.316227019,"gross_gex_1pct":7578061.634578932,"call_oi":70,"put_oi":3},{"strike":38950.0,"call_gex_1pct":5465085.697723111,"put_gex_1pct":-208163.94747329608,"net_gex_1pct":5256921.750249815,"gross_gex_1pct":5673249.645196407,"call_oi":55,"put_oi":2},{"strike":39000.0,"call_gex_1pct":88581863.99931037,"put_gex_1pct":-2736070.6951828958,"net_gex_1pct":85845793.30412748,"gross_gex_1pct":91317934.69449326,"call_oi":925,"put_oi":27},{"strike":39050.0,"call_gex_1pct":7326284.048989731,"put_gex_1pct":-98885.29948410443,"net_gex_1pct":7227398.749505626,"gross_gex_1pct":7425169.348473836,"call_oi":80,"put_oi":1},{"strike":39100.0,"call_gex_1pct":7401615.504151415,"put_gex_1pct":-963492.0274590563,"net_gex_1pct":6438123.476692359,"gross_gex_1pct":8365107.531610471,"call_oi":85,"put_oi":10},{"strike":39150.0,"call_gex_1pct":7679764.209121423,"put_gex_1pct":-1314987.391039285,"net_gex_1pct":6364776.818082138,"gross_gex_1pct":8994751.600160709,"call_oi":94,"put_oi":14},{"strike":39200.0,"call_gex_1pct":16695674.323457077,"put_gex_1pct":-1373731.5275896098,"net_gex_1pct":15321942.795867467,"gross_gex_1pct":18069405.85104669,"call_oi":214,"put_oi":15},{"strike":39250.0,"call_gex_1pct":2263643.478574231,"put_gex_1pct":-268025.555600372,"net_gex_1pct":1995617.9229738587,"gross_gex_1pct":2531669.034174603,"call_oi":30,"put_oi":3},{"strike":39300.0,"call_gex_1pct":7055616.662664524,"put_gex_1pct":-521993.5831467192,"net_gex_1pct":6533623.079517805,"gross_gex_1pct":7577610.245811244,"call_oi":99,"put_oi":6},{"strike":39350.0,"call_gex_1pct":3821133.7284741416,"put_gex_1pct":-424610.5889831448,"net_gex_1pct":3396523.139490997,"gross_gex_1pct":4245744.317457287,"call_oi":56,"put_oi":5},{"strike":39400.0,"call_gex_1pct":7732362.950341824,"put_gex_1pct":-746407.8575969385,"net_gex_1pct":6985955.092744886,"gross_gex_1pct":8478770.807938762,"call_oi":118,"put_oi":9},{"strike":39450.0,"call_gex_1pct":2245814.7664541877,"put_gex_1pct":-241919.0584791486,"net_gex_1pct":2003895.707975039,"gross_gex_1pct":2487733.824933336,"call_oi":36,"put_oi":3},{"strike":39500.0,"call_gex_1pct":19532333.698464416,"put_gex_1pct":-1339493.0500261222,"net_gex_1pct":18192840.648438293,"gross_gex_1pct":20871826.74849054,"call_oi":328,"put_oi":17},{"strike":39550.0,"call_gex_1pct":1499776.1548346558,"put_gex_1pct":-308093.2089569405,"net_gex_1pct":1191682.9458777152,"gross_gex_1pct":1807869.3637915964,"call_oi":27,"put_oi":4},{"strike":39600.0,"call_gex_1pct":16918355.573050376,"put_gex_1pct":-602592.4496526996,"net_gex_1pct":16315763.123397676,"gross_gex_1pct":17520948.022703074,"call_oi":315,"put_oi":8},{"strike":39650.0,"call_gex_1pct":1498664.0896823674,"put_gex_1pct":-147383.7863222594,"net_gex_1pct":1351280.303360108,"gross_gex_1pct":1646047.8760046267,"call_oi":30,"put_oi":2},{"strike":39700.0,"call_gex_1pct":5992623.833919316,"put_gex_1pct":-286091.4577397813,"net_gex_1pct":5706532.376179534,"gross_gex_1pct":6278715.291659097,"call_oi":127,"put_oi":4},{"strike":39750.0,"call_gex_1pct":1478707.0603212789,"put_gex_1pct":0.0,"net_gex_1pct":1478707.0603212789,"gross_gex_1pct":1478707.0603212789,"call_oi":33,"put_oi":0},{"strike":39800.0,"call_gex_1pct":5623063.416998042,"put_gex_1pct":-274161.70739839977,"net_gex_1pct":5348901.709599642,"gross_gex_1pct":5897225.1243964415,"call_oi":130,"put_oi":4},{"strike":39850.0,"call_gex_1pct":532567.7792329055,"put_gex_1pct":-604193.1719213498,"net_gex_1pct":-71625.39268844435,"gross_gex_1pct":1136760.9511542553,"call_oi":13,"put_oi":9},{"strike":39900.0,"call_gex_1pct":7004209.544079349,"put_gex_1pct":-65776.36691195802,"net_gex_1pct":6938433.177167391,"gross_gex_1pct":7069985.910991307,"call_oi":181,"put_oi":1},{"strike":39950.0,"call_gex_1pct":774409.4460143378,"put_gex_1pct":-451283.74572501815,"net_gex_1pct":323125.7002893197,"gross_gex_1pct":1225693.191739356,"call_oi":21,"put_oi":7},{"strike":40000.0,"call_gex_1pct":39934020.97775293,"put_gex_1pct":-2085873.1878147298,"net_gex_1pct":37848147.789938204,"gross_gex_1pct":42019894.16556766,"call_oi":1138,"put_oi":33},{"strike":40050.0,"call_gex_1pct":366706.32881222054,"put_gex_1pct":0.0,"net_gex_1pct":366706.32881222054,"gross_gex_1pct":366706.32881222054,"call_oi":11,"put_oi":0},{"strike":40100.0,"call_gex_1pct":3175514.210388135,"put_gex_1pct":-121633.3599588501,"net_gex_1pct":3053880.850429285,"gross_gex_1pct":3297147.5703469855,"call_oi":99,"put_oi":2},{"strike":40150.0,"call_gex_1pct":771351.8675037487,"put_gex_1pct":0.0,"net_gex_1pct":771351.8675037487,"gross_gex_1pct":771351.8675037487,"call_oi":25,"put_oi":0},{"strike":40200.0,"call_gex_1pct":2744400.020091103,"put_gex_1pct":0.0,"net_gex_1pct":2744400.020091103,"gross_gex_1pct":2744400.020091103,"call_oi":94,"put_oi":0},{"strike":40250.0,"call_gex_1pct":964304.4037122908,"put_gex_1pct":0.0,"net_gex_1pct":964304.4037122908,"gross_gex_1pct":964304.4037122908,"call_oi":35,"put_oi":0},{"strike":40300.0,"call_gex_1pct":1559073.0002552378,"put_gex_1pct":-334166.9583473311,"net_gex_1pct":1224906.0419079068,"gross_gex_1pct":1893239.9586025688,"call_oi":59,"put_oi":6},{"strike":40350.0,"call_gex_1pct":658516.5109377054,"put_gex_1pct":0.0,"net_gex_1pct":658516.5109377054,"gross_gex_1pct":658516.5109377054,"call_oi":26,"put_oi":0},{"strike":40400.0,"call_gex_1pct":569513.271060858,"put_gex_1pct":-53737.515697480674,"net_gex_1pct":515775.7553633774,"gross_gex_1pct":623250.7867583387,"call_oi":23,"put_oi":1},{"strike":40450.0,"call_gex_1pct":226856.03786204848,"put_gex_1pct":0.0,"net_gex_1pct":226856.03786204848,"gross_gex_1pct":226856.03786204848,"call_oi":10,"put_oi":0},{"strike":40500.0,"call_gex_1pct":4995024.684248326,"put_gex_1pct":-622820.2149690246,"net_gex_1pct":4372204.469279301,"gross_gex_1pct":5617844.899217351,"call_oi":233,"put_oi":12},{"strike":40550.0,"call_gex_1pct":367660.0024882722,"put_gex_1pct":0.0,"net_gex_1pct":367660.0024882722,"gross_gex_1pct":367660.0024882722,"call_oi":18,"put_oi":0},{"strike":40600.0,"call_gex_1pct":1292144.246717037,"put_gex_1pct":-100352.95094612983,"net_gex_1pct":1191791.295770907,"gross_gex_1pct":1392497.1976631668,"call_oi":65,"put_oi":2},{"strike":40650.0,"call_gex_1pct":1193013.6895858573,"put_gex_1pct":0.0,"net_gex_1pct":1193013.6895858573,"gross_gex_1pct":1193013.6895858573,"call_oi":62,"put_oi":0},{"strike":40700.0,"call_gex_1pct":1563528.1502275413,"put_gex_1pct":0.0,"net_gex_1pct":1563528.1502275413,"gross_gex_1pct":1563528.1502275413,"call_oi":86,"put_oi":0},{"strike":40800.0,"call_gex_1pct":1810983.4785034996,"put_gex_1pct":-188085.99914835158,"net_gex_1pct":1622897.479355148,"gross_gex_1pct":1999069.4776518513,"call_oi":111,"put_oi":4},{"strike":40900.0,"call_gex_1pct":2084383.0806965008,"put_gex_1pct":0.0,"net_gex_1pct":2084383.0806965008,"gross_gex_1pct":2084383.0806965008,"call_oi":134,"put_oi":0},{"strike":41000.0,"call_gex_1pct":4817506.0205666935,"put_gex_1pct":0.0,"net_gex_1pct":4817506.0205666935,"gross_gex_1pct":4817506.0205666935,"call_oi":327,"put_oi":0},{"strike":41100.0,"call_gex_1pct":1161899.7915382138,"put_gex_1pct":-42914.940683900255,"net_gex_1pct":1118984.8508543137,"gross_gex_1pct":1204814.732222114,"call_oi":86,"put_oi":1},{"strike":41200.0,"call_gex_1pct":869723.0695926627,"put_gex_1pct":0.0,"net_gex_1pct":869723.0695926627,"gross_gex_1pct":869723.0695926627,"call_oi":68,"put_oi":0},{"strike":41300.0,"call_gex_1pct":480871.67875673826,"put_gex_1pct":0.0,"net_gex_1pct":480871.67875673826,"gross_gex_1pct":480871.67875673826,"call_oi":39,"put_oi":0},{"strike":41400.0,"call_gex_1pct":612467.6629908802,"put_gex_1pct":-38542.15235174186,"net_gex_1pct":573925.5106391383,"gross_gex_1pct":651009.8153426221,"call_oi":55,"put_oi":1},{"strike":41500.0,"call_gex_1pct":5262268.658553768,"put_gex_1pct":0.0,"net_gex_1pct":5262268.658553768,"gross_gex_1pct":5262268.658553768,"call_oi":505,"put_oi":0},{"strike":41600.0,"call_gex_1pct":307976.546446147,"put_gex_1pct":0.0,"net_gex_1pct":307976.546446147,"gross_gex_1pct":307976.546446147,"call_oi":32,"put_oi":0},{"strike":41700.0,"call_gex_1pct":754013.9727533291,"put_gex_1pct":-35558.39597626091,"net_gex_1pct":718455.5767770682,"gross_gex_1pct":789572.36872959,"call_oi":82,"put_oi":1},{"strike":41800.0,"call_gex_1pct":507356.27144650556,"put_gex_1pct":-69310.92018805967,"net_gex_1pct":438045.3512584459,"gross_gex_1pct":576667.1916345652,"call_oi":60,"put_oi":2},{"strike":41900.0,"call_gex_1pct":250386.72709562178,"put_gex_1pct":0.0,"net_gex_1pct":250386.72709562178,"gross_gex_1pct":250386.72709562178,"call_oi":31,"put_oi":0},{"strike":42000.0,"call_gex_1pct":4126362.7793250373,"put_gex_1pct":-164847.90816792738,"net_gex_1pct":3961514.8711571097,"gross_gex_1pct":4291210.687492965,"call_oi":607,"put_oi":5},{"strike":42100.0,"call_gex_1pct":704842.6804566988,"put_gex_1pct":0.0,"net_gex_1pct":704842.6804566988,"gross_gex_1pct":704842.6804566988,"call_oi":111,"put_oi":0},{"strike":42200.0,"call_gex_1pct":369501.4805222144,"put_gex_1pct":0.0,"net_gex_1pct":369501.4805222144,"gross_gex_1pct":369501.4805222144,"call_oi":60,"put_oi":0},{"strike":42300.0,"call_gex_1pct":120615.678608833,"put_gex_1pct":-30704.745473178562,"net_gex_1pct":89910.93313565443,"gross_gex_1pct":151320.42408201157,"call_oi":21,"put_oi":1},{"strike":42400.0,"call_gex_1pct":176325.95591018704,"put_gex_1pct":-30011.888212494356,"net_gex_1pct":146314.0676976927,"gross_gex_1pct":206337.8441226814,"call_oi":33,"put_oi":1},{"strike":42500.0,"call_gex_1pct":304454.76536759955,"put_gex_1pct":0.0,"net_gex_1pct":304454.76536759955,"gross_gex_1pct":304454.76536759955,"call_oi":60,"put_oi":0},{"strike":42600.0,"call_gex_1pct":274552.10331500566,"put_gex_1pct":0.0,"net_gex_1pct":274552.10331500566,"gross_gex_1pct":274552.10331500566,"call_oi":57,"put_oi":0},{"strike":42700.0,"call_gex_1pct":138052.42461536507,"put_gex_1pct":0.0,"net_gex_1pct":138052.42461536507,"gross_gex_1pct":138052.42461536507,"call_oi":31,"put_oi":0},{"strike":42800.0,"call_gex_1pct":8487828.753348565,"put_gex_1pct":0.0,"net_gex_1pct":8487828.753348565,"gross_gex_1pct":8487828.753348565,"call_oi":1959,"put_oi":0},{"strike":42900.0,"call_gex_1pct":94399.59112858766,"put_gex_1pct":0.0,"net_gex_1pct":94399.59112858766,"gross_gex_1pct":94399.59112858766,"call_oi":26,"put_oi":0},{"strike":43000.0,"call_gex_1pct":74241.1373730637,"put_gex_1pct":0.0,"net_gex_1pct":74241.1373730637,"gross_gex_1pct":74241.1373730637,"call_oi":21,"put_oi":0},{"strike":43100.0,"call_gex_1pct":306516.2533076606,"put_gex_1pct":0.0,"net_gex_1pct":306516.2533076606,"gross_gex_1pct":306516.2533076606,"call_oi":89,"put_oi":0},{"strike":43200.0,"call_gex_1pct":120838.89497588582,"put_gex_1pct":0.0,"net_gex_1pct":120838.89497588582,"gross_gex_1pct":120838.89497588582,"call_oi":36,"put_oi":0},{"strike":43300.0,"call_gex_1pct":15798.194355658205,"put_gex_1pct":0.0,"net_gex_1pct":15798.194355658205,"gross_gex_1pct":15798.194355658205,"call_oi":5,"put_oi":0},{"strike":43400.0,"call_gex_1pct":120119.07032270641,"put_gex_1pct":0.0,"net_gex_1pct":120119.07032270641,"gross_gex_1pct":120119.07032270641,"call_oi":46,"put_oi":0},{"strike":43500.0,"call_gex_1pct":2829677.259240821,"put_gex_1pct":0.0,"net_gex_1pct":2829677.259240821,"gross_gex_1pct":2829677.259240821,"call_oi":1393,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 38,700 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-22→2026-12-23) | -300 | TAIFEX Proxy snapshots (2026-12-22) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 274,864 | 270,541 | +4,323 | 29,753 | 30,323 | -570 | +4,893 | TAIFEX Proxy |
| 投信 | 0 | 15,322 | -15,322 | 0 | 0 | +0 | -15,322 | TAIFEX Proxy |
| 自營商 | 139,327 | 162,914 | -23,587 | 8,916 | 9,572 | -656 | -22,931 | TAIFEX Proxy |
| 三大法人合計 | 414,191 | 448,777 | -34,586 | 38,669 | 39,895 | -1,226 | -33,360 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 22.10 | 19.11 | +3.00 | 4.00 | 4.08 | -0.08 | +3.07 | TAIFEX Proxy |
| 投信 | 0.00 | 6.72 | -6.72 | 0.00 | 0.00 | +0 | -6.72 | TAIFEX Proxy |
| 自營商 | 11.70 | 11.64 | +0.06 | 1.41 | 1.26 | +0.15 | -0.09 | TAIFEX Proxy |
| 三大法人合計 | 33.80 | 37.47 | -3.66 | 5.41 | 5.34 | +0.07 | -3.74 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 9,232 | TAIFEX Proxy |
| 買權空方 OI | 10,778 | TAIFEX Proxy |
| 買權多空淨 OI | -1,546 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-22→2026-12-23) | -427 | TAIFEX Proxy snapshots (2026-12-22) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 6,946 | TAIFEX Proxy |
| 賣權空方 OI | 6,348 | TAIFEX Proxy |
| 賣權多空淨 OI | +598 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-22→2026-12-23) | +191 | TAIFEX Proxy snapshots (2026-12-22) |
- 資料日期：買權 2026-12-23／賣權 2026-12-23 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-23；多方 OI 44,371；空方 OI 53,628；淨 OI -9,257
- 賣權所有契約前十大基準：資料日期 2026-12-23；多方 OI 22,291；空方 OI 19,956；淨 OI +2,335

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | -4,161 | 2026-12-22→2026-12-23 | TAIFEX Proxy snapshots (2026-12-22) |
| 買權前十大 | -427 | 2026-12-22→2026-12-23 | TAIFEX Proxy snapshots (2026-12-22) |
| 賣權前十大 | +191 | 2026-12-22→2026-12-23 | TAIFEX Proxy snapshots (2026-12-22) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-23；本次報告產製時間：2026-12-24 08:32:34；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-23`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-22`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-22）：日期 `2026-12-22`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- 部分取得欄位 (0)：無
- 真實缺失：0 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (0)：無（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-23；到期月份 202701；到期日 20270120；合約 30600:P:919;30700:P:56;30800:P:25;30900:P:10;31000:C:1;31000:P:346;31100:P:30;31200:P:23;31300:P:22;31400:P:5;31500:P:254;31600:P:29;31700:P:19;31800:C:7;31800:P:15;31900:P:7;32000:P:381;32100:P:4;32200:P:10;32300:P:20;32400:P:12;32500:P:32;32600:P:16;32700:C:1;32700:P:16;32800:P:26;32900:P:15;33000:C:1;33000:P:232;33100:P:18;33200:P:18;33300:P:29;33400:P:38;33500:P:154;33600:C:1;33600:P:27;33700:P:43;33800:C:16;33800:P:36;33900:P:24;34000:C:1;34000:P:256;34100:C:1;34100:P:10;34200:P:7;34300:P:49;34400:P:45;34500:C:6;34500:P:228;34600:P:25;34700:P:9;34800:P:9;34900:P:115;35000:C:9;35000:P:499;35100:C:2;35100:P:6;35200:C:2;35200:P:25;35300:P:18;35400:P:55;35500:C:4;35500:P:419;35600:C:1;35600:P:31;35700:C:3;35700:P:64;35800:C:1;35800:P:17;35900:C:4;35900:P:48;36000:C:57;36000:P:475;36100:C:1;36100:P:90;36200:C:9;36200:P:46;36300:C:2;36300:P:29;36400:C:7;36400:P:60;36500:C:12;36500:P:351;36600:C:2;36600:P:60;36700:C:2;36700:P:54;36800:C:43;36800:P:72;36900:C:5;36900:P:54;37000:C:111;37000:P:618;37100:C:23;37100:P:100;37200:C:33;37200:P:86;37300:C:33;37300:P:48;37400:C:27;37400:P:30;37500:C:45;37500:P:75;37600:C:50;37600:P:43;37700:C:45;37700:P:35;37800:C:29;37800:P:80;37900:C:9;37900:P:30;38000:C:674;38000:P:368;38100:C:907;38100:P:58;38200:C:445;38200:P:64;38300:C:44;38300:P:49;38400:C:27;38400:P:20;38500:C:48;38500:P:58;38600:C:39;38600:P:29;38700:C:52;38700:P:22;38800:C:69;38800:P:30;38900:C:34;38900:P:111;39000:C:522;39000:P:451;39100:C:28;39100:P:19;39200:C:120;39200:P:14;39300:C:484;39300:P:21;39400:C:40;39400:P:24;39500:C:169;39500:P:307;39600:C:60;39600:P:16;39700:C:22;39700:P:24;39800:C:76;39800:P:19;39900:C:109;39900:P:12;40000:C:759;40000:P:644;40100:C:132;40100:P:11;40200:C:171;40200:P:13;40300:C:206;40300:P:14;40400:C:72;40400:P:19;40500:C:133;40500:P:23;40600:C:13;40600:P:15;40700:C:43;40700:P:28;40800:C:46;40800:P:37;40900:C:18;40900:P:12;41000:C:500;41000:P:106;41100:C:61;41100:P:8;41200:C:26;41200:P:16;41300:C:126;41300:P:75;41400:C:29;41400:P:12;41500:C:117;41500:P:5;41600:C:90;41600:P:5;41700:C:19;41700:P:2;41800:C:33;41800:P:3;41900:C:31;41900:P:90;42000:C:1439;42000:P:166;42100:C:102;42200:C:57;42200:P:5;42300:C:28;42300:P:5;42400:C:35;42500:C:236;42500:P:12;42600:C:66;42700:C:31;42700:P:1;42800:C:11;42900:C:31;42900:P:14;43000:C:1003;43000:P:208;43100:C:80;43100:P:5;43200:C:69;43200:P:6;43300:C:62;43400:C:65;43500:C:153;43600:C:84;43600:P:1;43700:C:65;43800:C:76;43900:C:90;44000:C:1024;44000:P:63;44100:C:32;44200:C:20;44300:C:34;44400:C:37;44500:C:126;44600:C:44;44700:C:71;44800:C:87;44900:C:134;45000:C:612;45000:P:25;45100:C:122;45100:P:40;45200:C:120;45200:P:24;45300:C:32;45400:C:33;45500:C:219;45600:C:23;45700:C:16;45800:C:33;45800:P:1;45900:C:29;46000:C:887;46000:P:2;46100:C:56;46100:P:1;46200:C:25;46200:P:1;46300:C:47;46400:C:13;46500:C:109;46600:C:17;46700:C:37;46800:C:29;46900:C:17;47000:C:302;47000:P:2;47100:C:17;47200:C:4;47300:C:19;47400:C:20;47500:C:38;47600:C:42;47700:C:5;47800:C:33;47900:C:3;48000:C:242;48100:C:22;48200:C:17;48300:C:36;48400:C:39;48400:P:1;48500:C:26;48600:C:18;48600:P:1;48700:C:6;48800:C:11;49000:C:240;49000:P:10;49100:C:9;49200:C:16;49300:C:23;49400:C:5;49500:C:33;49600:C:15;49600:P:1;49700:C:1;49800:C:17;49800:P:1;49900:C:40;50000:C:955;50100:C:8;50200:C:15;50300:C:7;50400:C:14;50500:C:41;50500:P:1;50600:C:5;50700:C:9;50800:C:18;50900:C:41;51000:C:92;51000:P:1;51100:C:8;51200:C:5;51300:C:5;51400:C:3;51500:C:9;51600:C:3;51700:C:3;51800:C:5;51900:C:3;52000:C:92;52100:C:4;52200:C:7;52300:C:5;52500:C:7;52700:C:1;52800:C:6;53000:C:19;53100:C:2;53200:C:5;53500:C:8;53600:C:5;53700:C:107;53800:C:20;53900:C:22;54000:C:62;54100:C:450
- 法人部位基準：資料日期 2026-12-23；外資期貨日淨 +6,938；外資選擇權日淨 +4,323；自營商期貨日淨 +1,325；自營商選擇權日淨 -23,587
- 牆位基準：資料日期 2026-12-23；到期月份 202701；Call Wall 42,000；Put Wall 30,600；Max Pain 38,700
- 比例基準：資料日期 2026-12-23；成交量比例 75.65；OI 比例 45.46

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-23；估值 1254 檔；7 檔採最近有效收盤價（價格日期 20261221 至 20261223）；Blave 同 T0 交叉驗證 151.6730%；差異 0.031 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；7 檔採最近有效收盤價（價格日期 20261221 至 20261223）。Blave 同 T0 交叉驗證 151.6730%；差異 0.031 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- 註記：上櫃借券賣出由 TPEx OpenAPI tpex_margin_sbl 備援補齊 (S47 未取得)
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-23）為真相來源，已種入 futures-institutional、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-23 與預期夜盤交易日 2026-12-24 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：GEX 來源：Worker 快照 bundle（傍晚收集，資料日期 2026-12-23，快照優先）
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-23，快照優先）
- TAIFEX 註記：選擇權主到期 202612W4 已於 20261223 結算，換月至 202701（到期 2027-01-20），Call/Put Wall 與 Max Pain 以 chain OI 重算
- TAIFEX 註記：Gamma GEX 實際使用到期月份 202612F4（到期日 2026-12-28）與 Options Key Levels 主到期月份 202701 不同；GEX 數值應以實際使用到期月份為準；當日 Chain/Delta 無共同到期日，依最早未來共同到期日規則選用 202612F4；Key Levels 主到期月份仍獨立呈現
- TAIFEX 註記：主力到期月份已由 202612W4 換至 202701；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +104.4 | -98,603 | +6,938 | +216 | +4,323 | -570 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
| 投信 | -95.1 | +96,365 | -3,889 | +0 | -15,322 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | -58.7 | -2,083 | +1,325 | -82 | -23,587 | -656 | 趨勢偏空 | 趨勢偏空 | twse-proxy／TAIFEX Proxy |
