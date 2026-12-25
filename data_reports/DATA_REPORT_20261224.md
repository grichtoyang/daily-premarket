# DATA_REPORT_20261224

- 報告日期：`2026-12-25`
- T0 交易日期：`2026-12-24`
- 首次資料產出時間：`2026-12-25 08:55:33`
- 本次更新開始時間：`2026-12-25 09:45:53`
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
| 加權指數 | 38,040.02 | 點 | twse-proxy |
| 開盤 | 37,460.48 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 38,215.63 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 37,460.48 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 38,040.02 | 點 | twse-proxy |
| 漲跌點數 | 768.89 | 點 | twse-proxy |
| 漲跌幅 | +2.06 | % | twse-proxy |
| 成交金額 | 5,882.9 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 651 | twse-proxy |
| 下跌家數 | 321 | twse-proxy |
| 平盤家數 | 105 | twse-proxy |
| 漲停家數 | 18 | twse-proxy |
| 跌停家數 | 1 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 477 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 305 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 89 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 27 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 5 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +253.0 | 億元 | twse-proxy /institutional |
| 投信 | -49.9 | 億元 | twse-proxy /institutional |
| 自營商 | +20.7 | 億元 | twse-proxy /institutional |
| 三大法人合計 | +223.8 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-24；估值 1253 檔；9 檔採最近有效收盤價（價格日期 20261221 至 20261224）；Blave 同 T0 交叉驗證 154.4570%；差異 0.006 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,523.1 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +1.9 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 268,900 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 17,338 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 154.46 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-24；估值 1253 檔；9 檔採最近有效收盤價（價格日期 20261221 至 20261224）；Blave 同 T0 交叉驗證 154.4570%；差異 0.006 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,070,473 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,140,142.066 | 1,943,461.636 | 19,083,603.702 | 張 |
| 借券賣出增減 | -54,674.319 | -2,413 | -57,087.319 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261224`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-25T09:46:05+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261224`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-25T09:46:06+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 5,882.9 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,409.5 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 7,292.4 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,430.93 | 52.49 | +0.71 | 2026-12-24 | 2026-12-25T00:55:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 25,187.15 | 158.19 | +0.63 | 2026-12-24 | 2026-12-25T00:55:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 28,003.51 | 138.47 | +0.50 | 2026-12-24 | 2026-12-25T00:55:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 50,539.15 | 432.69 | +0.86 | 2026-12-24 | 2026-12-25T00:55:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,743.25 | -88.02 | -0.90 | 2026-12-24 | 2026-12-25T00:55:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 14.82 | -0.86 | -5.48 | 2026-12-24 | 2026-12-25T00:55:39+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 60,615.39 | 418.76 | +0.70 | 2026-12-24 | 2026-12-25T00:55:42+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,246.43 | 22.99 | +0.44 | 2026-12-24 | 2026-12-25T00:55:39+00:00 | Asia/Seoul | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 香港恆生 | ^HSI | 22,697.41 | 103.92 | +0.46 | 2026-12-24 | 2026-12-25T00:55:39+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,583.72 | 5.10 | +0.14 | 2026-12-24 | 2026-12-25T00:55:39+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,478.06 | 40.77 | +0.39 | 2026-12-24 | 2026-12-25T00:55:39+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,494.25 | 52.75 | +0.71 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 28,272.50 | 130.00 | +0.46 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,880.00 | 396.00 | +0.78 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,719.50 | 10.40 | +0.38 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.85 | -0.01 | 24-DEC-26 | 2026-12-25T01:46:00+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 5.03 | 0.00 | 2026-12-24 | 2026-12-25T00:55:43+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.46 | 0.01 | 24-DEC-26 | 2026-12-25T01:46:00+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.43 | 0.01 | 2026-12-24 | 2026-12-25T00:55:44+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 32.99 | -0.06 | -0.18 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.06 | -0.31 | -0.29 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.96 | 0.15 | +0.09 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,333.02 | -3.23 | -0.24 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 348.11 | -1.74 | -0.50 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.52 | -0.32 | -2.49 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 30.89 | -0.56 | -1.78 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 80.93 | -0.36 | -0.44 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,646.70 | 28.10 | +0.78 | 2026-12-24 | 2026-12-25T00:55:41+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 49,431.82 | 2,433.03 | +5.18 | 2026-12-25 | 2026-12-25T01:45:58+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：台股平安夜奪回3萬8 逾1500檔收紅股王卻掉隊
  - 來源：Yahoo 台股；發布時間：2026-12-24T09:12:50Z；台北時間：2026-12-24 17:12
  - 摘要：台股平安夜強彈近769點，重返3萬8！美中貿易休兵延長半年，加上美國總統川普暗示傾向否決晶片出口管制法案，激勵電子權值股回神，加權指數今(24)日開高震盪走揚，盤中一度大漲944.50點，隨後在3萬8關卡附近多空拉鋸，尾盤買盤進場拉抬，終場
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E5%B9%B3%E5%AE%89%E5%A4%9C%E9%A3%86768%E9%BB%9E%E5%A5%AA%E5%9B%9E3%E8%90%AC8%EF%BC%81%E5%8F%B0%E7%A9%8D%E6%BC%B255%E5%85%83%E9%A0%98%E9%80%BE1500%E6%AA%94%E6%94%B6%E7%B4%85%E3%80%81%E8%82%A1%E7%8E%8B%E5%8D%BB%E6%8E%89%E9%9A%8A%E5%A4%B1%E5%AE%88%E8%90%AC%E5%85%83%EF%BD%9Cyahoo%E8%B2%A1%E7%B6%93%E6%8E%83%E6%8F%8F-091250775.html
- 事件2：0050今年被超車！這檔報酬率衝27.07%　達人曝「抗跌關鍵」：不配息挺香的
  - 來源：Yahoo 台股；發布時間：2026-12-25T00:15:00Z；台北時間：2026-12-25 08:15
  - 摘要：[FTNN新聞網]記者陳宣穎／綜合報導今年台股ETF市場競爭熱絡，打著「加強版0050」名號登場的凱基台灣TOP50（009816），績效表現也成為投資人關注焦點。理財達...
  - 原文連結：https://tw.stock.yahoo.com/news/0050%E4%BB%8A%E5%B9%B4%E8%A2%AB%E8%B6%85%E8%BB%8A-%E9%80%99%E6%AA%94%E5%A0%B1%E9%85%AC%E7%8E%87%E8%A1%9D27-07-%E9%81%94%E4%BA%BA%E6%9B%9D-%E6%8A%97%E8%B7%8C%E9%97%9C%E9%8D%B5-001500235.html
- 事件3：你達標了嗎？今年每位股民平均賺進210萬　台股市值狂增逾30兆
  - 來源：Yahoo 台股；發布時間：2026-12-25T00:00:00Z；台北時間：2026-12-25 08:00
  - 摘要：[FTNN新聞網]記者周雅琦／綜合報導隨著年底逼近，台股2026年僅剩下4個交易日，統計至12月24日，上市公司總市值已達125兆2,138億元，較去年底大增30.59兆元，...
  - 原文連結：https://tw.stock.yahoo.com/news/%E4%BD%A0%E9%81%94%E6%A8%99%E4%BA%86%E5%97%8E-%E4%BB%8A%E5%B9%B4%E6%AF%8F%E4%BD%8D%E8%82%A1%E6%B0%91%E5%B9%B3%E5%9D%87%E8%B3%BA%E9%80%B2210%E8%90%AC-%E5%8F%B0%E8%82%A1%E5%B8%82%E5%80%BC%E7%8B%82%E5%A2%9E%E9%80%BE30%E5%85%86-000000238.html
- 事件4：台股跨年更精彩？郭哲榮曝「3大利多」準備V轉噴出
  - 來源：Yahoo 台股；發布時間：2026-12-25T00:00:00Z；台北時間：2026-12-25 08:00
  - 摘要：財經中心／李明融報導儘管時值聖誕假期、外資休兵導致市場觀望氣氛濃厚，台股昨（24）日卻展現強勁反彈氣勢，早盤開高走揚後盤中一度大漲944.5點、觸及38,215.63點，終場收漲768.89點（漲幅2.06%），報在38,040.02點，成
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E8%B7%A8%E5%B9%B4%E6%9B%B4%E7%B2%BE%E5%BD%A9-%E9%83%AD%E5%93%B2%E6%A6%AE%E6%9B%9D-3%E5%A4%A7%E5%88%A9%E5%A4%9A-%E6%BA%96%E5%82%99v%E8%BD%89%E5%99%B4%E5%87%BA-000000729.html
- 事件5：阮慕驊點出AI最大隱憂！台積電訂單滿到2027年　小心供應鏈從缺貨走向過剩
  - 來源：Yahoo 台股；發布時間：2026-12-24T23:45:00Z；台北時間：2026-12-25 07:45
  - 摘要：[FTNN新聞網]記者陳宣穎／綜合報導台積電（2330）2027年產能已經被客戶預訂一空，但AI供應鏈的高速成長能否延續至2028年，開始出現不同聲音。《天下雜誌》資...
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%98%AE%E6%85%95%E9%A9%8A%E9%BB%9E%E5%87%BAai%E6%9C%80%E5%A4%A7%E9%9A%B1%E6%86%82-%E5%8F%B0%E7%A9%8D%E9%9B%BB%E8%A8%82%E5%96%AE%E6%BB%BF%E5%88%B02027%E5%B9%B4-%E5%B0%8F%E5%BF%83%E4%BE%9B%E6%87%89%E9%8F%88%E5%BE%9E%E7%BC%BA%E8%B2%A8%E8%B5%B0%E5%90%91%E9%81%8E%E5%89%A9-234500644.html
- 事件6：退休後想當房仲賺佣金？先取得營業員資格 人脈不能取代專業
  - 來源：Yahoo 台股；發布時間：2026-12-24T23:38:00Z；台北時間：2026-12-25 07:38
  - 摘要：退休後希望增加收入，部分民眾會考慮投入房地產仲介工作，利用過往人脈及社區經驗開發客戶。不過，台灣房仲工作涉及法定資格、登錄及不動產交易責任，不能僅因擁有房地產經驗或社區人脈，就自行對外執行仲介業務
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%80%80%E4%BC%91%E5%BE%8C%E6%83%B3%E7%95%B6%E6%88%BF%E4%BB%B2%E8%B3%BA%E4%BD%A3%E9%87%91%EF%BC%9F%E5%85%88%E5%8F%96%E5%BE%97%E7%87%9F%E6%A5%AD%E5%93%A1%E8%B3%87%E6%A0%BC-%E4%BA%BA%E8%84%88%E4%B8%8D%E8%83%BD%E5%8F%96%E4%BB%A3%E5%B0%88%E6%A5%AD-233800861.html
- 事件7：Federal Reserve Board announces that its additional capital requirement for the largest and most complex banks will be maintained at 2026 levels through December 31, 2027, until its final rule revising the requirement takes effect
  - 來源：Federal Reserve；發布時間：Mon, 21 Dec 2026 21:00:00 GMT；台北時間：2026-12-22 05:00
  - 摘要：Federal Reserve Board announces that its additional capital requirement for the largest and most complex banks will be maintained at 2026 levels throu
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261221a.htm
- 事件8：Bitcoin's four-year cycle faces a major test in 2027 as rate hikes, quantum concerns challenge institutional demand
  - 來源：CNBC；發布時間：Wed, 23 Dec 2026 21:02:02 GMT；台北時間：2026-12-24 05:02
  - 摘要：Bitcoin’s four-year cycle faces a test in 2027 as investors weigh a possible rebound, bets on Fed rate hikes and concerns about quantum computing.
  - 原文連結：https://www.cnbc.com/2026/12/23/bitcoin-four-year-cycle-2027-outlook.html
- 事件9：Core inflation accelerated to a three-year high, Fed’s preferred measure shows
  - 來源：CNBC；發布時間：Wed, 23 Dec 2026 15:16:06 GMT；台北時間：2026-12-23 23:16
  - 摘要：Economists polled by Dow Jones expected November PCE inflation to be flat month over month but rise 3.7% year over year.
  - 原文連結：https://www.cnbc.com/2026/12/23/pce-inflation-november.html
- 事件10：The controversial Rosebank oil field in Britain highlights a global energy tension
  - 來源：CNBC；發布時間：Thu, 24 Dec 2026 06:07:43 GMT；台北時間：2026-12-24 14:07
  - 摘要：Rosebank oil field in the North Sea has become a test of how governments balance the economy and climate change.
  - 原文連結：https://www.cnbc.com/2026/12/24/rosebank-oil-field-uk-approval-north-sea.html
- 事件11：Christmas Eve rally lifts our stocks — and why we’re not sweating Meta’s glasses setback
  - 來源：CNBC；發布時間：Thu, 24 Dec 2026 16:44:04 GMT；台北時間：2026-12-25 00:44
  - 摘要：Every weekday, the Investing Club releases the Homestretch; an actionable afternoon update just in time for the last hour of trading.
  - 原文連結：https://www.cnbc.com/investingclub/2026/12/24/christmas-eve-rally-lifts-our-stocks-and-why-were-not-sweating-metas-glasses-setback.html
- 事件12：Stake in Golden State Warriors parent company being sold at roughly $11 billion valuation
  - 來源：CNBC；發布時間：Thu, 24 Dec 2026 00:27:47 GMT；台北時間：2026-12-24 08:27
  - 摘要：A 7% limited partner stake in the Golden State Group, which owns the NBA's Warriors and the WNBA's Valkyries, is being sold for roughly $700 million.
  - 原文連結：https://www.cnbc.com/2026/12/23/stake-in-golden-state-warriors-parent-company-being-sold-for-about-11-billion-valuation.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-24

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 37,935 | 點 | TAIFEX Proxy |
| 最高價 | 38,471 | 點 | TAIFEX Proxy |
| 最低價 | 37,777 | 點 | TAIFEX Proxy |
| 收盤價 | 38,306 | 點 | TAIFEX Proxy |
| 漲跌點數 | +942 | 點 | TAIFEX Proxy |
| 漲跌幅 | +2.52 | % | TAIFEX Proxy |
| 成交量 | 46,609 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 38,471 / 37,777 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | unavailable | 點 | 沿用前版（原來源：無夜盤節次） |
| 最高價 | unavailable | 點 | 沿用前版（原來源：無夜盤節次） |
| 最低價 | unavailable | 點 | 沿用前版（原來源：無夜盤節次） |
| 收盤價 | unavailable | 點 | 沿用前版（原來源：無夜盤節次） |
| 漲跌點數 | unavailable | 點 | 沿用前版（原來源：無夜盤節次） |
| 漲跌幅 | unavailable | % | 沿用前版（原來源：無夜盤節次） |
| 成交量 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 夜盤高點及低點 | unavailable / unavailable | 點 | 沿用前版（原來源：無夜盤節次） |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 6,071 | TAIFEX Proxy |
| 外資空方 OI | 105,555 | TAIFEX Proxy |
| 外資多空淨 OI | -99,484 | TAIFEX Proxy |
| 投信多方 OI | 102,353 | TAIFEX Proxy |
| 投信空方 OI | 3,736 | TAIFEX Proxy |
| 投信多空淨 OI | +98,617 | TAIFEX Proxy |
| 自營商多方 OI | 1,749 | TAIFEX Proxy |
| 自營商空方 OI | 4,420 | TAIFEX Proxy |
| 自營商多空淨 OI | -2,671 | TAIFEX Proxy |
| 三大法人合計多方 OI | 110,173 | TAIFEX Proxy |
| 三大法人合計空方 OI | 113,711 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -3,538 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -881 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | +2,252 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -588 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 101,932 | TAIFEX Proxy |
| 前十大交易人空方 OI | 87,050 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +14,882 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-23→2026-12-24) | +3,633 | TAIFEX Proxy snapshots (2026-12-23) |
- 資料日期：2026-12-24 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-24；多方 OI 101,991；空方 OI 87,648；淨 OI +14,343

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 50,158 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 51,625 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -1,467 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 外資夜盤空單交易量 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 外資夜盤多空淨交易量 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 外資日盤／夜盤交易量變化 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 投信日盤多空淨交易量 | +2,252 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 投信日盤／夜盤交易量變化 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 自營商日盤多空淨交易量 | -646 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 自營商日盤／夜盤交易量變化 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 三大法人日盤多空淨交易量 | +139 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | unavailable | 口 | 沿用前版（原來源：無夜盤節次） |
| 法人日盤交易金額淨額 | +9.6 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | unavailable | 億元 | 沿用前版（原來源：無夜盤節次） |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 38,306 | TAIFEX Proxy |
| 加權指數價格 | 38,040.02 | twse-proxy |
| 台指期與加權指數價差 | +265.98 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.70 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +265.98 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | unavailable | 沿用前版（原來源：無夜盤節次） |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 38,306 | unavailable | unavailable | 沿用前版（原來源：無夜盤節次） |
| 成交量 | 46,609 | unavailable | unavailable | 沿用前版（原來源：無夜盤節次） |
- 台指期總 OI 前日變化：+783（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 50,158 | 51,625 | -1,467 | unavailable | unavailable | unavailable | unavailable | 6,071 | 105,555 | -99,484 | -881 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信 | 2,283 | 31 | +2,252 | unavailable | unavailable | unavailable | unavailable | 102,353 | 3,736 | +98,617 | +2,252 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 | 1,875 | 2,521 | -646 | unavailable | unavailable | unavailable | unavailable | 1,749 | 4,420 | -2,671 | -588 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計 | 54,316 | 54,177 | +139 | unavailable | unavailable | unavailable | unavailable | 110,173 | 113,711 | -3,538 | +783 | 沿用前版（原來源：TAIFEX Proxy） |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 101,932 | TAIFEX Proxy |
| 前十大交易人空方 OI | 87,050 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +14,882 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-23→2026-12-24) | +3,633 | TAIFEX Proxy snapshots (2026-12-23) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | unavailable | 沿用前版（原來源：無夜盤節次） |
| 夜盤漲跌點數 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 外資夜盤多空淨交易量 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 流量分類 | unavailable | 沿用前版（原來源：規則對應） |
| 分類條件 | 次一曆日休市 | 沿用前版（原來源：規則對應） |
| 分類說明 | 假日前一晚無夜盤，不分類 | 沿用前版（原來源：規則對應） |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-24 | TAIFEX Proxy |
| 到期月份／到期日 | 202612F4 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-25 09:45:53 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 95,858 | TAIFEX Proxy |
| Call 總未平倉量 OI | 49,125 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-23→2026-12-24) | +19,515 | TAIFEX Proxy snapshot bundle (2026-12-23→2026-12-24) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 124,397 | TAIFEX Proxy |
| Put 總未平倉量 OI | 36,273 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-23→2026-12-24) | +20,073 | TAIFEX Proxy snapshot bundle (2026-12-23→2026-12-24) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 0.77 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.35 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.74 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-23→2026-12-24) | 49.59 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-23→2026-12-24) | 14.49 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | unavailable | unavailable |
| 外資 Call日賣 | unavailable | unavailable |
| 外資 Call日淨 | unavailable | unavailable |
| 外資 Put日買 | unavailable | unavailable |
| 外資 Put日賣 | unavailable | unavailable |
| 外資 Put日淨 | unavailable | unavailable |
| 外資 Call夜買 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 外資 Call夜賣 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 外資 Call夜淨 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 外資 Put夜買 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 外資 Put夜賣 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 外資 Put夜淨 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 外資 日盤淨總量 | -252 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | unavailable | 沿用前版（原來源：無夜盤節次） |
| 外資 Put日夜淨增減 (日－夜) | unavailable | 沿用前版（原來源：無夜盤節次） |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | unavailable | unavailable |
| 自營商 Call日賣 | unavailable | unavailable |
| 自營商 Call日淨 | unavailable | unavailable |
| 自營商 Put日買 | unavailable | unavailable |
| 自營商 Put日賣 | unavailable | unavailable |
| 自營商 Put日淨 | unavailable | unavailable |
| 自營商 Call夜買 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 自營商 Call夜賣 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 自營商 Call夜淨 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 自營商 Put夜買 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 自營商 Put夜賣 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 自營商 Put夜淨 | unavailable | 沿用前版（原來源：無夜盤節次） |
| 自營商 日盤淨總量 | +3,837 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | unavailable | 沿用前版（原來源：無夜盤節次） |
| 自營商 Put日夜淨增減 (日－夜) | unavailable | 沿用前版（原來源：無夜盤節次） |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 36,800 | 4,008 | TAIFEX Proxy |
| Call OI 第2大履約價 | 36,900 | 4,003 | TAIFEX Proxy |
| Call OI 第3大履約價 | 37,900 | 3,799 | TAIFEX Proxy |
| Call OI 最大履約價 | 36,800 | 4,008 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612F4)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 36,800 | 4,008 | 8.16% | TAIFEX Proxy |
| C2 | 36,900 | 4,003 | 8.15% | TAIFEX Proxy |
| C3 | 37,900 | 3,799 | 7.73% | TAIFEX Proxy |
| C4 | 37,700 | 3,673 | 7.48% | TAIFEX Proxy |
| C5 | 39,000 | 2,341 | 4.77% | TAIFEX Proxy |
| C6 | 40,000 | 2,192 | 4.46% | TAIFEX Proxy |
| C7 | 42,800 | 2,004 | 4.08% | TAIFEX Proxy |
| C8 | 38,000 | 1,996 | 4.06% | TAIFEX Proxy |
| C9 | 38,200 | 1,458 | 2.97% | TAIFEX Proxy |
| C10 | 42,000 | 1,401 | 2.85% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 36,000 | 2,697 | TAIFEX Proxy |
| Put OI 第2大履約價 | 32,400 | 2,522 | TAIFEX Proxy |
| Put OI 第3大履約價 | 37,500 | 2,081 | TAIFEX Proxy |
| Put OI 最大履約價 | 36,000 | 2,697 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612F4)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 36,000 | 2,697 | 7.44% | TAIFEX Proxy |
| P2 | 32,400 | 2,522 | 6.95% | TAIFEX Proxy |
| P3 | 37,500 | 2,081 | 5.74% | TAIFEX Proxy |
| P4 | 37,000 | 1,651 | 4.55% | TAIFEX Proxy |
| P5 | 34,000 | 1,441 | 3.97% | TAIFEX Proxy |
| P6 | 35,000 | 1,427 | 3.93% | TAIFEX Proxy |
| P7 | 36,500 | 1,302 | 3.59% | TAIFEX Proxy |
| P8 | 35,500 | 1,297 | 3.58% | TAIFEX Proxy |
| P9 | 37,100 | 1,154 | 3.18% | TAIFEX Proxy |
| P10 | 34,600 | 1,123 | 3.1% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 38,000 (+1,598) | TAIFEX Proxy snapshot bundle (2026-12-23→2026-12-24) |
| Call OI 減少最多的履約價（共同合約） | 43,500 (-83) | TAIFEX Proxy snapshot bundle (2026-12-23→2026-12-24) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 36,000 (+1,191) | TAIFEX Proxy snapshot bundle (2026-12-23→2026-12-24) |
| Put OI 減少最多的履約價（共同合約） | 40,500 (-2) | TAIFEX Proxy snapshot bundle (2026-12-23→2026-12-24) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 36,800 | TAIFEX Proxy |
| 對應到期月份 | 202612F4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-23→2026-12-24) | +0 | TAIFEX Proxy snapshots (2026-12-23) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 36,000 | TAIFEX Proxy |
| 對應到期月份 | 202612F4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-23→2026-12-24) | +3,600 | TAIFEX Proxy snapshots (2026-12-23) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 37,900.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612F4 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-28 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612F4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-28 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612F4 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-24 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 37,010.42 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612F4 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-28 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-24 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612F4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-28 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-24 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612F4 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 49,125 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 49,125 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 36,273 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 36,115 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：34,236.02～41,844.02
- 搜尋步長／計算次數：10.00／279
- 起點／終點 Net GEX：-2,221,770,628.11／15,053,223.79
- 搜尋區間最低／最高 Net GEX：-2,469,534,143.10／15,053,223.79
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-24","chain_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":338,"delta_rows":338},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":292,"delta_rows":292},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":256,"delta_rows":256},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：32,334.02～43,746.02
- 搜尋步長／計算次數：10.00／1142
- 起點／終點 Net GEX：-867,206,077.12／1,269,874,604.03
- 搜尋區間最低／最高 Net GEX：-2,469,537,016.01／5,413,788,770.49
- 正負號交叉次數：1
- 擴大區間診斷 Flip：37,010.42

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 3,140,156,925.17 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 11,181,545,167.53 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 169 | 資料日期：2026-12-24 |
| 正 Net GEX 最大履約價 | 37,900 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 37,500 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：37,900（937,679,972.05 NT$）、37,700（812,724,436.30 NT$）、36,900（539,946,300.72 NT$）、36,800（470,182,036.92 NT$）、39,000（429,330,889.38 NT$）
- 負 Net GEX Top 5：37,500（-375,996,640.13 NT$）、37,000（-247,863,507.58 NT$）、37,100（-173,622,083.95 NT$）、36,000（-144,644,958.71 NT$）、37,600（-141,312,284.52 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-24","gex_date":"2026-12-24","flip_source":"options-gamma-levels","flip_date":"2026-12-24","underlying":38040.02,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":3140156925.1749063,"gross_gex_1pct":11181545167.53002,"gamma_diagnostics":{"chain_rows":338,"delta_rows":338,"matched_strike_keys":338,"positive_oi_settlement_eligible":280,"invalid_oi":58,"invalid_settlement":0,"below_intrinsic":28,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":252},"formal_flip_diagnostics":{"search_lower_underlying":34236.018,"search_upper_underlying":41844.022,"step":10,"evaluations":279,"start_net_gex_1pct":-2221770628.1074166,"end_net_gex_1pct":15053223.789209258,"min_net_gex_1pct":-2469534143.0979156,"max_net_gex_1pct":15053223.789209258,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":37004.01699999999,"upper_underlying":37014.01699999999,"estimated_underlying":37010.42331725113,"lower_net_gex_1pct":-17218762.46390134,"upper_net_gex_1pct":9659023.616449906},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":32334.016999999996,"search_upper_underlying":43746.022999999994,"reference_underlying":38040.02,"step":10,"evaluations":1142,"start_net_gex_1pct":-867206077.119179,"end_net_gex_1pct":1269874604.029738,"min_net_gex_1pct":-2469537016.0111575,"max_net_gex_1pct":5413788770.492673,"zero_crossings":1,"found":true,"selected_crossing_distance":1029.5966827488664},"flip_diagnostics":{"search_lower_underlying":34236.018,"search_upper_underlying":41844.022,"step":10,"evaluations":279,"start_net_gex_1pct":-2221770628.1074166,"end_net_gex_1pct":15053223.789209258,"min_net_gex_1pct":-2469534143.0979156,"max_net_gex_1pct":15053223.789209258,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":37004.01699999999,"upper_underlying":37014.01699999999,"estimated_underlying":37010.42331725113,"lower_net_gex_1pct":-17218762.46390134,"upper_net_gex_1pct":9659023.616449906},"wide_range_flip_diagnostics":{"search_lower_underlying":32334.016999999996,"search_upper_underlying":43746.022999999994,"reference_underlying":38040.02,"step":10,"evaluations":1142,"start_net_gex_1pct":-867206077.119179,"end_net_gex_1pct":1269874604.029738,"min_net_gex_1pct":-2469537016.0111575,"max_net_gex_1pct":5413788770.492673,"zero_crossings":1,"found":true,"selected_crossing_distance":1029.5966827488664},"expiry_selection_diagnostics":{"requested_date":"2026-12-24","chain_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":338,"delta_rows":338},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":292,"delta_rows":292},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":256,"delta_rows":256},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-1476791.4487257074,"net_gex_1pct":-1476791.4487257074,"gross_gex_1pct":1476791.4487257074,"call_oi":0,"put_oi":2522},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-127222.33261495712,"net_gex_1pct":-127222.33261495712,"gross_gex_1pct":127222.33261495712,"call_oi":0,"put_oi":210},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-13796.669130435228,"net_gex_1pct":-13796.669130435228,"gross_gex_1pct":13796.669130435228,"call_oi":0,"put_oi":22},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-21434.799220787263,"net_gex_1pct":-21434.799220787263,"gross_gex_1pct":21434.799220787263,"call_oi":0,"put_oi":33},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-18175.188417001613,"net_gex_1pct":-18175.188417001613,"gross_gex_1pct":18175.188417001613,"call_oi":0,"put_oi":27},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-30714.48071108703,"net_gex_1pct":-30714.48071108703,"gross_gex_1pct":30714.48071108703,"call_oi":0,"put_oi":44},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-269454.18036732613,"net_gex_1pct":-269454.18036732613,"gross_gex_1pct":269454.18036732613,"call_oi":0,"put_oi":372},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-77467.2141405284,"net_gex_1pct":-77467.2141405284,"gross_gex_1pct":77467.2141405284,"call_oi":0,"put_oi":103},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-70333.29561441675,"net_gex_1pct":-70333.29561441675,"gross_gex_1pct":70333.29561441675,"call_oi":0,"put_oi":90},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-27627.821512368926,"net_gex_1pct":-27627.821512368926,"gross_gex_1pct":27627.821512368926,"call_oi":0,"put_oi":34},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-165728.75985680957,"net_gex_1pct":-165728.75985680957,"gross_gex_1pct":165728.75985680957,"call_oi":0,"put_oi":196},{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-501073.7644746234,"net_gex_1pct":-501073.7644746234,"gross_gex_1pct":501073.7644746234,"call_oi":0,"put_oi":425},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-146184.26304006783,"net_gex_1pct":-146184.26304006783,"gross_gex_1pct":146184.26304006783,"call_oi":0,"put_oi":119},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-187031.2294040215,"net_gex_1pct":-187031.2294040215,"gross_gex_1pct":187031.2294040215,"call_oi":0,"put_oi":146},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-304850.88902721665,"net_gex_1pct":-304850.88902721665,"gross_gex_1pct":304850.88902721665,"call_oi":0,"put_oi":228},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-575497.145036923,"net_gex_1pct":-575497.145036923,"gross_gex_1pct":575497.145036923,"call_oi":0,"put_oi":412},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-2104867.9365535947,"net_gex_1pct":-2104867.9365535947,"gross_gex_1pct":2104867.9365535947,"call_oi":0,"put_oi":1441},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-262070.54076213524,"net_gex_1pct":-262070.54076213524,"gross_gex_1pct":262070.54076213524,"call_oi":0,"put_oi":140},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-284358.452979314,"net_gex_1pct":-284358.452979314,"gross_gex_1pct":284358.452979314,"call_oi":0,"put_oi":145},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-920555.982190364,"net_gex_1pct":-920555.982190364,"gross_gex_1pct":920555.982190364,"call_oi":0,"put_oi":305},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-815080.5635063536,"net_gex_1pct":-815080.5635063536,"gross_gex_1pct":815080.5635063536,"call_oi":0,"put_oi":203},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-3267017.465507669,"net_gex_1pct":-3267017.465507669,"gross_gex_1pct":3267017.465507669,"call_oi":0,"put_oi":688},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-6736366.803896332,"net_gex_1pct":-6736366.803896332,"gross_gex_1pct":6736366.803896332,"call_oi":0,"put_oi":1123},{"strike":34700.0,"call_gex_1pct":37467.79252478328,"put_gex_1pct":-2030559.5674522275,"net_gex_1pct":-1993091.7749274443,"gross_gex_1pct":2068027.3599770106,"call_oi":1,"put_oi":264},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-2713682.0580142303,"net_gex_1pct":-2713682.0580142303,"gross_gex_1pct":2713682.0580142303,"call_oi":0,"put_oi":335},{"strike":34900.0,"call_gex_1pct":40809.851485831445,"put_gex_1pct":-1549726.274877831,"net_gex_1pct":-1508916.4233919997,"gross_gex_1pct":1590536.1263636625,"call_oi":1,"put_oi":140},{"strike":35000.0,"call_gex_1pct":42662.66051189875,"put_gex_1pct":-17231266.57766813,"net_gex_1pct":-17188603.91715623,"gross_gex_1pct":17273929.23818003,"call_oi":1,"put_oi":1427},{"strike":35050.0,"call_gex_1pct":0.0,"put_gex_1pct":-1766479.5688983903,"net_gex_1pct":-1766479.5688983903,"gross_gex_1pct":1766479.5688983903,"call_oi":0,"put_oi":121},{"strike":35100.0,"call_gex_1pct":44653.62179954396,"put_gex_1pct":-2361131.874966012,"net_gex_1pct":-2316478.253166468,"gross_gex_1pct":2405785.496765556,"call_oi":1,"put_oi":149},{"strike":35150.0,"call_gex_1pct":45705.50349096926,"put_gex_1pct":-872994.5429344526,"net_gex_1pct":-827289.0394434833,"gross_gex_1pct":918700.046425422,"call_oi":1,"put_oi":52},{"strike":35200.0,"call_gex_1pct":93595.38696055369,"put_gex_1pct":-1807819.686086377,"net_gex_1pct":-1714224.2991258232,"gross_gex_1pct":1901415.0730469306,"call_oi":2,"put_oi":100},{"strike":35250.0,"call_gex_1pct":49854.477972361165,"put_gex_1pct":-410434.446952345,"net_gex_1pct":-360579.9689799839,"gross_gex_1pct":460288.92492470617,"call_oi":1,"put_oi":21},{"strike":35300.0,"call_gex_1pct":51057.972794132125,"put_gex_1pct":-7391341.933333787,"net_gex_1pct":-7340283.960539655,"gross_gex_1pct":7442399.906127919,"call_oi":1,"put_oi":349},{"strike":35350.0,"call_gex_1pct":0.0,"put_gex_1pct":-592846.3623302057,"net_gex_1pct":-592846.3623302057,"gross_gex_1pct":592846.3623302057,"call_oi":0,"put_oi":27},{"strike":35400.0,"call_gex_1pct":53610.46471387473,"put_gex_1pct":-3417351.970843618,"net_gex_1pct":-3363741.506129743,"gross_gex_1pct":3470962.4355574925,"call_oi":1,"put_oi":131},{"strike":35450.0,"call_gex_1pct":54965.07770614938,"put_gex_1pct":-3332371.5100932047,"net_gex_1pct":-3277406.4323870554,"gross_gex_1pct":3387336.587799354,"call_oi":1,"put_oi":124},{"strike":35500.0,"call_gex_1pct":394632.2642004562,"put_gex_1pct":-35925987.37688594,"net_gex_1pct":-35531355.11268549,"gross_gex_1pct":36320619.6410864,"call_oi":7,"put_oi":1297},{"strike":35550.0,"call_gex_1pct":57846.72145402738,"put_gex_1pct":-1822738.9836363634,"net_gex_1pct":-1764892.262182336,"gross_gex_1pct":1880585.7050903908,"call_oi":1,"put_oi":61},{"strike":35600.0,"call_gex_1pct":59380.77357742939,"put_gex_1pct":-4620889.858303843,"net_gex_1pct":-4561509.084726414,"gross_gex_1pct":4680270.631881272,"call_oi":1,"put_oi":144},{"strike":35650.0,"call_gex_1pct":60982.133739774916,"put_gex_1pct":-1821738.2555212113,"net_gex_1pct":-1760756.1217814365,"gross_gex_1pct":1882720.3892609861,"call_oi":1,"put_oi":54},{"strike":35700.0,"call_gex_1pct":187965.19946127821,"put_gex_1pct":-37272656.7151708,"net_gex_1pct":-37084691.51570952,"gross_gex_1pct":37460621.91463208,"call_oi":3,"put_oi":1034},{"strike":35750.0,"call_gex_1pct":257616.78013241504,"put_gex_1pct":-2688781.668974193,"net_gex_1pct":-2431164.8888417776,"gross_gex_1pct":2946398.449106608,"call_oi":4,"put_oi":70},{"strike":35800.0,"call_gex_1pct":728579.9319798948,"put_gex_1pct":-8062590.796726357,"net_gex_1pct":-7334010.864746463,"gross_gex_1pct":8791170.728706252,"call_oi":11,"put_oi":190},{"strike":35850.0,"call_gex_1pct":768700.4160884954,"put_gex_1pct":-4482973.642628343,"net_gex_1pct":-3714273.2265398474,"gross_gex_1pct":5251674.058716838,"call_oi":11,"put_oi":101},{"strike":35900.0,"call_gex_1pct":215704.2243997344,"put_gex_1pct":-5618144.069588737,"net_gex_1pct":-5402439.845189002,"gross_gex_1pct":5833848.293988471,"call_oi":3,"put_oi":121},{"strike":35950.0,"call_gex_1pct":370094.172218045,"put_gex_1pct":-6069046.620697282,"net_gex_1pct":-5698952.448479237,"gross_gex_1pct":6439140.7929153275,"call_oi":5,"put_oi":119},{"strike":36000.0,"call_gex_1pct":228723.1051716437,"put_gex_1pct":-144873681.81640598,"net_gex_1pct":-144644958.71123433,"gross_gex_1pct":145102404.92157763,"call_oi":3,"put_oi":2697},{"strike":36050.0,"call_gex_1pct":0.0,"put_gex_1pct":-4656304.762586805,"net_gex_1pct":-4656304.762586805,"gross_gex_1pct":4656304.762586805,"call_oi":0,"put_oi":83},{"strike":36100.0,"call_gex_1pct":648245.4700180419,"put_gex_1pct":-13565138.582512397,"net_gex_1pct":-12916893.112494355,"gross_gex_1pct":14213384.05253044,"call_oi":8,"put_oi":228},{"strike":36150.0,"call_gex_1pct":334461.9981383998,"put_gex_1pct":-6214582.275073546,"net_gex_1pct":-5880120.276935146,"gross_gex_1pct":6549044.273211946,"call_oi":4,"put_oi":98},{"strike":36200.0,"call_gex_1pct":526019.6390017266,"put_gex_1pct":-12534373.303435352,"net_gex_1pct":-12008353.664433625,"gross_gex_1pct":13060392.942437079,"call_oi":6,"put_oi":187},{"strike":36250.0,"call_gex_1pct":0.0,"put_gex_1pct":-5319738.568594754,"net_gex_1pct":-5319738.568594754,"gross_gex_1pct":5319738.568594754,"call_oi":0,"put_oi":74},{"strike":36300.0,"call_gex_1pct":187098.14788384025,"put_gex_1pct":-15353510.834789056,"net_gex_1pct":-15166412.686905216,"gross_gex_1pct":15540608.982672896,"call_oi":2,"put_oi":200},{"strike":36350.0,"call_gex_1pct":96740.44526520539,"put_gex_1pct":-9325368.378290137,"net_gex_1pct":-9228627.933024932,"gross_gex_1pct":9422108.823555343,"call_oi":1,"put_oi":115},{"strike":36400.0,"call_gex_1pct":500592.36627627694,"put_gex_1pct":-23012655.863517255,"net_gex_1pct":-22512063.49724098,"gross_gex_1pct":23513248.22979353,"call_oi":5,"put_oi":268},{"strike":36450.0,"call_gex_1pct":522651.6519207483,"put_gex_1pct":-5159820.563503688,"net_gex_1pct":-4637168.91158294,"gross_gex_1pct":5682472.215424436,"call_oi":5,"put_oi":57},{"strike":36500.0,"call_gex_1pct":2057371.1771944857,"put_gex_1pct":-124851346.35299584,"net_gex_1pct":-122793975.17580135,"gross_gex_1pct":126908717.53019033,"call_oi":19,"put_oi":1302},{"strike":36550.0,"call_gex_1pct":449073.45156666974,"put_gex_1pct":-4553317.247168778,"net_gex_1pct":-4104243.795602109,"gross_gex_1pct":5002390.6987354485,"call_oi":4,"put_oi":45},{"strike":36600.0,"call_gex_1pct":584280.760216513,"put_gex_1pct":-75911166.2516921,"net_gex_1pct":-75326885.49147558,"gross_gex_1pct":76495447.01190862,"call_oi":5,"put_oi":706},{"strike":36650.0,"call_gex_1pct":2668490.881500795,"put_gex_1pct":-6668886.954756336,"net_gex_1pct":-4000396.0732555413,"gross_gex_1pct":9337377.836257132,"call_oi":22,"put_oi":59},{"strike":36700.0,"call_gex_1pct":1890437.9015316518,"put_gex_1pct":-19890784.840651337,"net_gex_1pct":-18000346.939119685,"gross_gex_1pct":21781222.74218299,"call_oi":15,"put_oi":166},{"strike":36750.0,"call_gex_1pct":1178142.8871124063,"put_gex_1pct":-24908155.47238396,"net_gex_1pct":-23730012.585271556,"gross_gex_1pct":26086298.359496366,"call_oi":9,"put_oi":197},{"strike":36800.0,"call_gex_1pct":545891080.9692789,"put_gex_1pct":-75709044.04736015,"net_gex_1pct":470182036.92191875,"gross_gex_1pct":621600125.0166391,"call_oi":4008,"put_oi":569},{"strike":36850.0,"call_gex_1pct":2259783.620901797,"put_gex_1pct":-19252900.399704177,"net_gex_1pct":-16993116.77880238,"gross_gex_1pct":21512684.020605974,"call_oi":16,"put_oi":137},{"strike":36900.0,"call_gex_1pct":589152426.1583272,"put_gex_1pct":-49206125.441080265,"net_gex_1pct":539946300.717247,"gross_gex_1pct":638358551.5994074,"call_oi":4003,"put_oi":333},{"strike":36950.0,"call_gex_1pct":1829405.042736066,"put_gex_1pct":-15084052.50866833,"net_gex_1pct":-13254647.465932263,"gross_gex_1pct":16913457.551404394,"call_oi":12,"put_oi":97},{"strike":37000.0,"call_gex_1pct":22439098.842234306,"put_gex_1pct":-270302606.421274,"net_gex_1pct":-247863507.5790397,"gross_gex_1pct":292741705.2635083,"call_oi":141,"put_oi":1651},{"strike":37050.0,"call_gex_1pct":5271602.5679598395,"put_gex_1pct":-20637190.519333895,"net_gex_1pct":-15365587.951374056,"gross_gex_1pct":25908793.087293737,"call_oi":32,"put_oi":120},{"strike":37100.0,"call_gex_1pct":34076777.32824553,"put_gex_1pct":-207698861.28249115,"net_gex_1pct":-173622083.95424563,"gross_gex_1pct":241775638.61073667,"call_oi":200,"put_oi":1154},{"strike":37150.0,"call_gex_1pct":4101634.7872089227,"put_gex_1pct":-18777897.616488848,"net_gex_1pct":-14676262.829279926,"gross_gex_1pct":22879532.40369777,"call_oi":23,"put_oi":100},{"strike":37200.0,"call_gex_1pct":15125249.900013218,"put_gex_1pct":-136852708.0305117,"net_gex_1pct":-121727458.13049848,"gross_gex_1pct":151977957.93052492,"call_oi":82,"put_oi":693},{"strike":37250.0,"call_gex_1pct":9917046.138073137,"put_gex_1pct":-34309892.863694504,"net_gex_1pct":-24392846.725621365,"gross_gex_1pct":44226939.00176764,"call_oi":52,"put_oi":166},{"strike":37300.0,"call_gex_1pct":22868030.360414617,"put_gex_1pct":-61037417.430777095,"net_gex_1pct":-38169387.07036248,"gross_gex_1pct":83905447.79119171,"call_oi":116,"put_oi":283},{"strike":37350.0,"call_gex_1pct":38217303.17390242,"put_gex_1pct":-30410748.523672942,"net_gex_1pct":7806554.65022948,"gross_gex_1pct":68628051.69757536,"call_oi":186,"put_oi":137},{"strike":37400.0,"call_gex_1pct":35037449.35258266,"put_gex_1pct":-94609493.91873395,"net_gex_1pct":-59572044.56615129,"gross_gex_1pct":129646943.27131662,"call_oi":162,"put_oi":407},{"strike":37450.0,"call_gex_1pct":17637766.7687852,"put_gex_1pct":-29390187.904117428,"net_gex_1pct":-11752421.135332227,"gross_gex_1pct":47027954.67290263,"call_oi":81,"put_oi":123},{"strike":37500.0,"call_gex_1pct":141835629.5876486,"put_gex_1pct":-517832269.7145501,"net_gex_1pct":-375996640.1269015,"gross_gex_1pct":659667899.3021986,"call_oi":642,"put_oi":2081},{"strike":37550.0,"call_gex_1pct":17760172.996692333,"put_gex_1pct":-54566652.19506219,"net_gex_1pct":-36806479.19836986,"gross_gex_1pct":72326825.19175452,"call_oi":77,"put_oi":210},{"strike":37600.0,"call_gex_1pct":141014837.57817224,"put_gex_1pct":-282327122.0972883,"net_gex_1pct":-141312284.51911607,"gross_gex_1pct":423341959.6754606,"call_oi":597,"put_oi":1071},{"strike":37650.0,"call_gex_1pct":17415298.095663883,"put_gex_1pct":-48443166.79011736,"net_gex_1pct":-31027868.694453478,"gross_gex_1pct":65858464.88578124,"call_oi":72,"put_oi":178},{"strike":37700.0,"call_gex_1pct":909812673.8006631,"put_gex_1pct":-97088237.49578129,"net_gex_1pct":812724436.3048818,"gross_gex_1pct":1006900911.2964444,"call_oi":3673,"put_oi":348},{"strike":37750.0,"call_gex_1pct":25624471.879101783,"put_gex_1pct":-42461738.702516,"net_gex_1pct":-16837266.823414214,"gross_gex_1pct":68086210.58161777,"call_oi":101,"put_oi":147},{"strike":37800.0,"call_gex_1pct":99810907.91841309,"put_gex_1pct":-129540760.68145876,"net_gex_1pct":-29729852.76304567,"gross_gex_1pct":229351668.59987184,"call_oi":384,"put_oi":443},{"strike":37850.0,"call_gex_1pct":23974567.85939117,"put_gex_1pct":-39862885.499309115,"net_gex_1pct":-15888317.639917944,"gross_gex_1pct":63837453.35870029,"call_oi":90,"put_oi":134},{"strike":37900.0,"call_gex_1pct":1035116381.5690458,"put_gex_1pct":-97436409.51484385,"net_gex_1pct":937679972.054202,"gross_gex_1pct":1132552791.0838897,"call_oi":3799,"put_oi":316},{"strike":37950.0,"call_gex_1pct":27027352.157914635,"put_gex_1pct":-39679855.329966895,"net_gex_1pct":-12652503.17205226,"gross_gex_1pct":66707207.48788153,"call_oi":100,"put_oi":133},{"strike":38000.0,"call_gex_1pct":544023505.9620466,"put_gex_1pct":-277375050.681537,"net_gex_1pct":266648455.28050965,"gross_gex_1pct":821398556.6435835,"call_oi":1996,"put_oi":873},{"strike":38050.0,"call_gex_1pct":20324433.218859624,"put_gex_1pct":-30567417.138871,"net_gex_1pct":-10242983.920011375,"gross_gex_1pct":50891850.35773063,"call_oi":72,"put_oi":99},{"strike":38100.0,"call_gex_1pct":67431512.21251889,"put_gex_1pct":-79039180.93397057,"net_gex_1pct":-11607668.721451685,"gross_gex_1pct":146470693.14648944,"call_oi":245,"put_oi":244},{"strike":38150.0,"call_gex_1pct":28797241.35913408,"put_gex_1pct":-14795165.358695364,"net_gex_1pct":14002076.000438718,"gross_gex_1pct":43592406.71782944,"call_oi":102,"put_oi":46},{"strike":38200.0,"call_gex_1pct":403265721.1824183,"put_gex_1pct":-67923995.8191685,"net_gex_1pct":335341725.3632498,"gross_gex_1pct":471189717.0015868,"call_oi":1458,"put_oi":208},{"strike":38250.0,"call_gex_1pct":45181423.043335915,"put_gex_1pct":-12500870.668415722,"net_gex_1pct":32680552.374920193,"gross_gex_1pct":57682293.71175164,"call_oi":162,"put_oi":39},{"strike":38300.0,"call_gex_1pct":65337330.560330555,"put_gex_1pct":-34436385.36993865,"net_gex_1pct":30900945.190391906,"gross_gex_1pct":99773715.93026921,"call_oi":238,"put_oi":113},{"strike":38350.0,"call_gex_1pct":37711911.09382479,"put_gex_1pct":-8563626.537925607,"net_gex_1pct":29148284.55589918,"gross_gex_1pct":46275537.6317504,"call_oi":136,"put_oi":27},{"strike":38400.0,"call_gex_1pct":75828383.08751123,"put_gex_1pct":-21595535.260123268,"net_gex_1pct":54232847.82738796,"gross_gex_1pct":97423918.3476345,"call_oi":278,"put_oi":70},{"strike":38450.0,"call_gex_1pct":44256319.37392895,"put_gex_1pct":-8203073.574475356,"net_gex_1pct":36053245.799453594,"gross_gex_1pct":52459392.948404305,"call_oi":165,"put_oi":27},{"strike":38500.0,"call_gex_1pct":280287994.6586352,"put_gex_1pct":-276960988.95419645,"net_gex_1pct":3327005.704438746,"gross_gex_1pct":557248983.6128316,"call_oi":1075,"put_oi":916},{"strike":38550.0,"call_gex_1pct":32056858.58632408,"put_gex_1pct":-5792424.220886717,"net_gex_1pct":26264434.365437366,"gross_gex_1pct":37849282.807210796,"call_oi":122,"put_oi":20},{"strike":38600.0,"call_gex_1pct":95269486.76825827,"put_gex_1pct":-54659345.050950564,"net_gex_1pct":40610141.71730771,"gross_gex_1pct":149928831.81920883,"call_oi":376,"put_oi":195},{"strike":38650.0,"call_gex_1pct":28102306.4804453,"put_gex_1pct":-6222504.951442451,"net_gex_1pct":21879801.52900285,"gross_gex_1pct":34324811.43188775,"call_oi":115,"put_oi":23},{"strike":38700.0,"call_gex_1pct":59675643.641140975,"put_gex_1pct":-7541521.737791861,"net_gex_1pct":52134121.90334912,"gross_gex_1pct":67217165.37893283,"call_oi":251,"put_oi":29},{"strike":38750.0,"call_gex_1pct":21038724.358530227,"put_gex_1pct":-2718935.2663005404,"net_gex_1pct":18319789.092229687,"gross_gex_1pct":23757659.624830768,"call_oi":92,"put_oi":11},{"strike":38800.0,"call_gex_1pct":69314999.13691731,"put_gex_1pct":-5632129.62971356,"net_gex_1pct":63682869.50720375,"gross_gex_1pct":74947128.76663087,"call_oi":313,"put_oi":24},{"strike":38850.0,"call_gex_1pct":20198199.09733467,"put_gex_1pct":-4628022.666805232,"net_gex_1pct":15570176.43052944,"gross_gex_1pct":24826221.764139906,"call_oi":95,"put_oi":21},{"strike":38900.0,"call_gex_1pct":50025483.78544667,"put_gex_1pct":-2871447.2722178693,"net_gex_1pct":47154036.513228804,"gross_gex_1pct":52896931.05766454,"call_oi":244,"put_oi":14},{"strike":38950.0,"call_gex_1pct":20786002.77656045,"put_gex_1pct":-1693487.3268836502,"net_gex_1pct":19092515.4496768,"gross_gex_1pct":22479490.103444103,"call_oi":106,"put_oi":9},{"strike":39000.0,"call_gex_1pct":437077530.50029075,"put_gex_1pct":-7746641.119049999,"net_gex_1pct":429330889.3812407,"gross_gex_1pct":444824171.6193408,"call_oi":2341,"put_oi":46},{"strike":39050.0,"call_gex_1pct":22754495.84133052,"put_gex_1pct":-430357.6424959861,"net_gex_1pct":22324138.198834535,"gross_gex_1pct":23184853.483826507,"call_oi":128,"put_oi":3},{"strike":39100.0,"call_gex_1pct":37815810.86837784,"put_gex_1pct":-5770301.458867404,"net_gex_1pct":32045509.409510437,"gross_gex_1pct":43586112.32724524,"call_oi":224,"put_oi":54},{"strike":39150.0,"call_gex_1pct":20641828.88355952,"put_gex_1pct":-1405175.8720439675,"net_gex_1pct":19236653.011515554,"gross_gex_1pct":22047004.75560349,"call_oi":129,"put_oi":14},{"strike":39200.0,"call_gex_1pct":95986525.30625843,"put_gex_1pct":-36224.0783544583,"net_gex_1pct":95950301.22790396,"gross_gex_1pct":96022749.38461289,"call_oi":637,"put_oi":18},{"strike":39250.0,"call_gex_1pct":28315951.478813462,"put_gex_1pct":0.0,"net_gex_1pct":28315951.478813462,"gross_gex_1pct":28315951.478813462,"call_oi":201,"put_oi":0},{"strike":39300.0,"call_gex_1pct":104721302.69276802,"put_gex_1pct":0.0,"net_gex_1pct":104721302.69276802,"gross_gex_1pct":104721302.69276802,"call_oi":788,"put_oi":0},{"strike":39350.0,"call_gex_1pct":17099205.838467676,"put_gex_1pct":0.0,"net_gex_1pct":17099205.838467676,"gross_gex_1pct":17099205.838467676,"call_oi":138,"put_oi":0},{"strike":39400.0,"call_gex_1pct":91590783.83300932,"put_gex_1pct":0.0,"net_gex_1pct":91590783.83300932,"gross_gex_1pct":91590783.83300932,"call_oi":779,"put_oi":0},{"strike":39450.0,"call_gex_1pct":7708802.562916838,"put_gex_1pct":0.0,"net_gex_1pct":7708802.562916838,"gross_gex_1pct":7708802.562916838,"call_oi":70,"put_oi":0},{"strike":39500.0,"call_gex_1pct":89306651.87104216,"put_gex_1pct":0.0,"net_gex_1pct":89306651.87104216,"gross_gex_1pct":89306651.87104216,"call_oi":873,"put_oi":0},{"strike":39550.0,"call_gex_1pct":6742055.522719803,"put_gex_1pct":0.0,"net_gex_1pct":6742055.522719803,"gross_gex_1pct":6742055.522719803,"call_oi":70,"put_oi":0},{"strike":39600.0,"call_gex_1pct":42178843.97159498,"put_gex_1pct":0.0,"net_gex_1pct":42178843.97159498,"gross_gex_1pct":42178843.97159498,"call_oi":477,"put_oi":0},{"strike":39650.0,"call_gex_1pct":9531737.191347793,"put_gex_1pct":0.0,"net_gex_1pct":9531737.191347793,"gross_gex_1pct":9531737.191347793,"call_oi":117,"put_oi":0},{"strike":39700.0,"call_gex_1pct":27587419.03282542,"put_gex_1pct":0.0,"net_gex_1pct":27587419.03282542,"gross_gex_1pct":27587419.03282542,"call_oi":361,"put_oi":0},{"strike":39750.0,"call_gex_1pct":9387178.32053905,"put_gex_1pct":0.0,"net_gex_1pct":9387178.32053905,"gross_gex_1pct":9387178.32053905,"call_oi":130,"put_oi":0},{"strike":39800.0,"call_gex_1pct":23374621.44363803,"put_gex_1pct":0.0,"net_gex_1pct":23374621.44363803,"gross_gex_1pct":23374621.44363803,"call_oi":350,"put_oi":0},{"strike":39850.0,"call_gex_1pct":17242213.216302443,"put_gex_1pct":0.0,"net_gex_1pct":17242213.216302443,"gross_gex_1pct":17242213.216302443,"call_oi":271,"put_oi":0},{"strike":39900.0,"call_gex_1pct":25044942.633925345,"put_gex_1pct":0.0,"net_gex_1pct":25044942.633925345,"gross_gex_1pct":25044942.633925345,"call_oi":429,"put_oi":0},{"strike":39950.0,"call_gex_1pct":4817481.440888543,"put_gex_1pct":0.0,"net_gex_1pct":4817481.440888543,"gross_gex_1pct":4817481.440888543,"call_oi":88,"put_oi":0},{"strike":40000.0,"call_gex_1pct":115833956.65416136,"put_gex_1pct":0.0,"net_gex_1pct":115833956.65416136,"gross_gex_1pct":115833956.65416136,"call_oi":2192,"put_oi":0},{"strike":40050.0,"call_gex_1pct":4920787.420007007,"put_gex_1pct":0.0,"net_gex_1pct":4920787.420007007,"gross_gex_1pct":4920787.420007007,"call_oi":107,"put_oi":0},{"strike":40100.0,"call_gex_1pct":8851898.355248569,"put_gex_1pct":0.0,"net_gex_1pct":8851898.355248569,"gross_gex_1pct":8851898.355248569,"call_oi":208,"put_oi":0},{"strike":40150.0,"call_gex_1pct":3013360.9124178444,"put_gex_1pct":0.0,"net_gex_1pct":3013360.9124178444,"gross_gex_1pct":3013360.9124178444,"call_oi":75,"put_oi":0},{"strike":40200.0,"call_gex_1pct":9872876.985352732,"put_gex_1pct":0.0,"net_gex_1pct":9872876.985352732,"gross_gex_1pct":9872876.985352732,"call_oi":254,"put_oi":0},{"strike":40250.0,"call_gex_1pct":1995941.148141658,"put_gex_1pct":0.0,"net_gex_1pct":1995941.148141658,"gross_gex_1pct":1995941.148141658,"call_oi":55,"put_oi":0},{"strike":40300.0,"call_gex_1pct":22321876.312104627,"put_gex_1pct":0.0,"net_gex_1pct":22321876.312104627,"gross_gex_1pct":22321876.312104627,"call_oi":635,"put_oi":0},{"strike":40350.0,"call_gex_1pct":1080620.0657010002,"put_gex_1pct":0.0,"net_gex_1pct":1080620.0657010002,"gross_gex_1pct":1080620.0657010002,"call_oi":35,"put_oi":0},{"strike":40400.0,"call_gex_1pct":1347087.5652441417,"put_gex_1pct":0.0,"net_gex_1pct":1347087.5652441417,"gross_gex_1pct":1347087.5652441417,"call_oi":45,"put_oi":0},{"strike":40450.0,"call_gex_1pct":486747.0696556325,"put_gex_1pct":0.0,"net_gex_1pct":486747.0696556325,"gross_gex_1pct":486747.0696556325,"call_oi":17,"put_oi":0},{"strike":40500.0,"call_gex_1pct":15104486.76292512,"put_gex_1pct":0.0,"net_gex_1pct":15104486.76292512,"gross_gex_1pct":15104486.76292512,"call_oi":610,"put_oi":0},{"strike":40550.0,"call_gex_1pct":381015.49900079326,"put_gex_1pct":0.0,"net_gex_1pct":381015.49900079326,"gross_gex_1pct":381015.49900079326,"call_oi":16,"put_oi":0},{"strike":40600.0,"call_gex_1pct":3734164.41964427,"put_gex_1pct":0.0,"net_gex_1pct":3734164.41964427,"gross_gex_1pct":3734164.41964427,"call_oi":163,"put_oi":0},{"strike":40650.0,"call_gex_1pct":1366800.1880272934,"put_gex_1pct":0.0,"net_gex_1pct":1366800.1880272934,"gross_gex_1pct":1366800.1880272934,"call_oi":62,"put_oi":0},{"strike":40700.0,"call_gex_1pct":1557886.77531494,"put_gex_1pct":0.0,"net_gex_1pct":1557886.77531494,"gross_gex_1pct":1557886.77531494,"call_oi":86,"put_oi":0},{"strike":40800.0,"call_gex_1pct":2517128.1372758443,"put_gex_1pct":0.0,"net_gex_1pct":2517128.1372758443,"gross_gex_1pct":2517128.1372758443,"call_oi":149,"put_oi":0},{"strike":40900.0,"call_gex_1pct":2492636.7901365226,"put_gex_1pct":0.0,"net_gex_1pct":2492636.7901365226,"gross_gex_1pct":2492636.7901365226,"call_oi":158,"put_oi":0},{"strike":41000.0,"call_gex_1pct":10080711.86695549,"put_gex_1pct":0.0,"net_gex_1pct":10080711.86695549,"gross_gex_1pct":10080711.86695549,"call_oi":846,"put_oi":0},{"strike":41100.0,"call_gex_1pct":1928415.58459146,"put_gex_1pct":0.0,"net_gex_1pct":1928415.58459146,"gross_gex_1pct":1928415.58459146,"call_oi":179,"put_oi":0},{"strike":41200.0,"call_gex_1pct":6169694.61290651,"put_gex_1pct":0.0,"net_gex_1pct":6169694.61290651,"gross_gex_1pct":6169694.61290651,"call_oi":618,"put_oi":0},{"strike":41300.0,"call_gex_1pct":1887265.590310035,"put_gex_1pct":0.0,"net_gex_1pct":1887265.590310035,"gross_gex_1pct":1887265.590310035,"call_oi":204,"put_oi":0},{"strike":41400.0,"call_gex_1pct":1642854.6435470476,"put_gex_1pct":0.0,"net_gex_1pct":1642854.6435470476,"gross_gex_1pct":1642854.6435470476,"call_oi":186,"put_oi":0},{"strike":41500.0,"call_gex_1pct":5315743.270990692,"put_gex_1pct":0.0,"net_gex_1pct":5315743.270990692,"gross_gex_1pct":5315743.270990692,"call_oi":777,"put_oi":0},{"strike":41600.0,"call_gex_1pct":698862.9694369419,"put_gex_1pct":0.0,"net_gex_1pct":698862.9694369419,"gross_gex_1pct":698862.9694369419,"call_oi":117,"put_oi":0},{"strike":41700.0,"call_gex_1pct":448522.62479598366,"put_gex_1pct":0.0,"net_gex_1pct":448522.62479598366,"gross_gex_1pct":448522.62479598366,"call_oi":93,"put_oi":0},{"strike":41800.0,"call_gex_1pct":293234.2518329056,"put_gex_1pct":0.0,"net_gex_1pct":293234.2518329056,"gross_gex_1pct":293234.2518329056,"call_oi":68,"put_oi":0},{"strike":41900.0,"call_gex_1pct":425280.48554017843,"put_gex_1pct":0.0,"net_gex_1pct":425280.48554017843,"gross_gex_1pct":425280.48554017843,"call_oi":153,"put_oi":0},{"strike":42000.0,"call_gex_1pct":3202102.598878266,"put_gex_1pct":0.0,"net_gex_1pct":3202102.598878266,"gross_gex_1pct":3202102.598878266,"call_oi":1401,"put_oi":0},{"strike":42100.0,"call_gex_1pct":272311.4327603063,"put_gex_1pct":0.0,"net_gex_1pct":272311.4327603063,"gross_gex_1pct":272311.4327603063,"call_oi":124,"put_oi":0},{"strike":42200.0,"call_gex_1pct":175309.4874237635,"put_gex_1pct":0.0,"net_gex_1pct":175309.4874237635,"gross_gex_1pct":175309.4874237635,"call_oi":83,"put_oi":0},{"strike":42300.0,"call_gex_1pct":240644.8049147705,"put_gex_1pct":0.0,"net_gex_1pct":240644.8049147705,"gross_gex_1pct":240644.8049147705,"call_oi":145,"put_oi":0},{"strike":42400.0,"call_gex_1pct":92732.11429652569,"put_gex_1pct":0.0,"net_gex_1pct":92732.11429652569,"gross_gex_1pct":92732.11429652569,"call_oi":58,"put_oi":0},{"strike":42500.0,"call_gex_1pct":702978.5093737474,"put_gex_1pct":0.0,"net_gex_1pct":702978.5093737474,"gross_gex_1pct":702978.5093737474,"call_oi":456,"put_oi":0},{"strike":42600.0,"call_gex_1pct":200840.1672307182,"put_gex_1pct":0.0,"net_gex_1pct":200840.1672307182,"gross_gex_1pct":200840.1672307182,"call_oi":135,"put_oi":0},{"strike":42700.0,"call_gex_1pct":64657.33064990273,"put_gex_1pct":0.0,"net_gex_1pct":64657.33064990273,"gross_gex_1pct":64657.33064990273,"call_oi":45,"put_oi":0},{"strike":42800.0,"call_gex_1pct":2783079.15586936,"put_gex_1pct":0.0,"net_gex_1pct":2783079.15586936,"gross_gex_1pct":2783079.15586936,"call_oi":2004,"put_oi":0},{"strike":42900.0,"call_gex_1pct":1002.3719448627537,"put_gex_1pct":0.0,"net_gex_1pct":1002.3719448627537,"gross_gex_1pct":1002.3719448627537,"call_oi":1,"put_oi":0},{"strike":43000.0,"call_gex_1pct":20369.723765029794,"put_gex_1pct":0.0,"net_gex_1pct":20369.723765029794,"gross_gex_1pct":20369.723765029794,"call_oi":21,"put_oi":0},{"strike":43100.0,"call_gex_1pct":83596.99780944607,"put_gex_1pct":0.0,"net_gex_1pct":83596.99780944607,"gross_gex_1pct":83596.99780944607,"call_oi":89,"put_oi":0},{"strike":43200.0,"call_gex_1pct":20161.641696359726,"put_gex_1pct":0.0,"net_gex_1pct":20161.641696359726,"gross_gex_1pct":20161.641696359726,"call_oi":37,"put_oi":0},{"strike":43300.0,"call_gex_1pct":2640.7615282037036,"put_gex_1pct":0.0,"net_gex_1pct":2640.7615282037036,"gross_gex_1pct":2640.7615282037036,"call_oi":5,"put_oi":0},{"strike":43400.0,"call_gex_1pct":23562.462368040447,"put_gex_1pct":0.0,"net_gex_1pct":23562.462368040447,"gross_gex_1pct":23562.462368040447,"call_oi":46,"put_oi":0},{"strike":43500.0,"call_gex_1pct":651173.2331870684,"put_gex_1pct":0.0,"net_gex_1pct":651173.2331870684,"gross_gex_1pct":651173.2331870684,"call_oi":1310,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 37,350 | TAIFEX Proxy |
| 對應到期月份 | 202612F4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-23→2026-12-24) | +450 | TAIFEX Proxy snapshots (2026-12-23) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 91,691 | 91,943 | -252 | unavailable | unavailable | unavailable | unavailable | 沿用前版（原來源：TAIFEX Proxy） |
| 投信 | 615 | 2,738 | -2,123 | unavailable | unavailable | unavailable | unavailable | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 | 52,851 | 49,014 | +3,837 | unavailable | unavailable | unavailable | unavailable | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計 | 145,157 | 143,695 | +1,462 | unavailable | unavailable | unavailable | unavailable | 沿用前版（原來源：TAIFEX Proxy） |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable |
| 投信 | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable |
| 自營商 | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable |
| 三大法人合計 | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable | unavailable |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 9,779 | TAIFEX Proxy |
| 買權空方 OI | 11,433 | TAIFEX Proxy |
| 買權多空淨 OI | -1,654 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-23→2026-12-24) | -108 | TAIFEX Proxy snapshots (2026-12-23) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 7,639 | TAIFEX Proxy |
| 賣權空方 OI | 7,163 | TAIFEX Proxy |
| 賣權多空淨 OI | +476 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-23→2026-12-24) | -122 | TAIFEX Proxy snapshots (2026-12-23) |
- 資料日期：買權 2026-12-24／賣權 2026-12-24 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-24；多方 OI 52,242；空方 OI 64,280；淨 OI -12,038
- 賣權所有契約前十大基準：資料日期 2026-12-24；多方 OI 32,742；空方 OI 28,305；淨 OI +4,437

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +3,633 | 2026-12-23→2026-12-24 | TAIFEX Proxy snapshots (2026-12-23) |
| 買權前十大 | -108 | 2026-12-23→2026-12-24 | TAIFEX Proxy snapshots (2026-12-23) |
| 賣權前十大 | -122 | 2026-12-23→2026-12-24 | TAIFEX Proxy snapshots (2026-12-23) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-24；本次報告產製時間：2026-12-25 09:45:53；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-24`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-23`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-23）：日期 `2026-12-23`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- 部分取得欄位 (0)：無
- 註記：同 T0 保護：46 格沿用前版有值（本次抓取缺失不覆寫）
- 註記：同 T0 穩定：51 格新舊皆有值，沿用前版（不再靜默覆寫）；涉及資料列：二、重要市場／1. 美股指數／S&P 500、二、重要市場／1. 美股指數／Nasdaq Composite、二、重要市場／1. 美股指數／Nasdaq 100、二、重要市場／1. 美股指數／Dow Jones、二、重要市場／1. 美股指數／費城半導體 SOX、二、重要市場／1. 美股指數／VIX、二、重要市場／2. 亞洲主要指數／日經225、二、重要市場／2. 亞洲主要指數／韓國KOSPI、二、重要市場／2. 亞洲主要指數／香港恆生、二、重要市場／2. 亞洲主要指數／上海綜合、二、重要市場／2. 亞洲主要指數／深圳成分、二、重要市場／3. 美股指數期貨／S&P500期貨、二、重要市場／3. 美股指數期貨／Nasdaq100期貨、二、重要市場／3. 美股指數期貨／道瓊期貨、二、重要市場／3. 美股指數期貨／Russell2000期貨、二、重要市場／4. 美國國債殖利率／美國 10 年期殖利率、二、重要市場／4. 美國國債殖利率／美國 30 年期殖利率、二、重要市場／5. 主要匯率／USD/TWD、二、重要市場／5. 主要匯率／DXY美元指數、二、重要市場／5. 主要匯率／USD/JPY、二、重要市場／5. 主要匯率／USD/KRW、二、重要市場／6. 台灣相關ADR／台積電ADR、二、重要市場／6. 台灣相關ADR／聯電ADR、二、重要市場／6. 台灣相關ADR／日月光ADR、二、重要市場／7. 原油黃金Bitcoin／WTI原油期貨、二、重要市場／7. 原油黃金Bitcoin／黃金期貨、三、期貨／7．日盤、夜盤與籌碼變化對照／7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)／流量分類、三、期貨／7．日盤、夜盤與籌碼變化對照／7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)／分類條件、三、期貨／7．日盤、夜盤與籌碼變化對照／7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)／分類說明、四、選擇權／16．選擇權法人日盤、夜盤交易／外資、四、選擇權／16．選擇權法人日盤、夜盤交易／投信、四、選擇權／16．選擇權法人日盤、夜盤交易／自營商、四、選擇權／16．選擇權法人日盤、夜盤交易／三大法人合計、六、期現選方向對照／外資、六、期現選方向對照／投信、六、期現選方向對照／自營商
- 真實缺失：136 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (8)：futures.futures.night.open, futures.futures.night.high, futures.futures.night.low, futures.futures.night.close, futures.futures.night.change, futures.futures.night.pct, futures.futures.night.vol, futures.opt_split（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-24；到期月份 202612F4；到期日 20261228；合約 32400:P:2522;32500:P:210;32600:P:22;32700:P:33;32800:P:27;32900:P:44;33000:P:372;33100:P:103;33200:P:90;33300:P:34;33400:P:196;33500:P:425;33600:P:119;33700:P:146;33800:P:228;33900:P:412;34000:P:1441;34100:P:140;34200:P:145;34300:P:305;34400:P:203;34500:P:688;34600:P:1123;34700:C:1;34700:P:264;34800:P:335;34900:C:1;34900:P:140;35000:C:1;35000:P:1427;35050:P:121;35100:C:1;35100:P:149;35150:C:1;35150:P:52;35200:C:2;35200:P:100;35250:C:1;35250:P:21;35300:C:1;35300:P:349;35350:P:27;35400:C:1;35400:P:131;35450:C:1;35450:P:124;35500:C:7;35500:P:1297;35550:C:1;35550:P:61;35600:C:1;35600:P:144;35650:C:1;35650:P:54;35700:C:3;35700:P:1034;35750:C:4;35750:P:70;35800:C:11;35800:P:190;35850:C:11;35850:P:101;35900:C:3;35900:P:121;35950:C:5;35950:P:119;36000:C:3;36000:P:2697;36050:P:83;36100:C:8;36100:P:228;36150:C:4;36150:P:98;36200:C:6;36200:P:187;36250:P:74;36300:C:2;36300:P:200;36350:C:1;36350:P:115;36400:C:5;36400:P:268;36450:C:5;36450:P:57;36500:C:19;36500:P:1302;36550:C:4;36550:P:45;36600:C:5;36600:P:706;36650:C:22;36650:P:59;36700:C:15;36700:P:166;36750:C:9;36750:P:197;36800:C:4008;36800:P:569;36850:C:16;36850:P:137;36900:C:4003;36900:P:333;36950:C:12;36950:P:97;37000:C:141;37000:P:1651;37050:C:32;37050:P:120;37100:C:200;37100:P:1154;37150:C:23;37150:P:100;37200:C:82;37200:P:693;37250:C:52;37250:P:166;37300:C:116;37300:P:283;37350:C:186;37350:P:137;37400:C:162;37400:P:407;37450:C:81;37450:P:123;37500:C:642;37500:P:2081;37550:C:77;37550:P:210;37600:C:597;37600:P:1071;37650:C:72;37650:P:178;37700:C:3673;37700:P:348;37750:C:101;37750:P:147;37800:C:384;37800:P:443;37850:C:90;37850:P:134;37900:C:3799;37900:P:316;37950:C:100;37950:P:133;38000:C:1996;38000:P:873;38050:C:72;38050:P:99;38100:C:245;38100:P:244;38150:C:102;38150:P:46;38200:C:1458;38200:P:208;38250:C:162;38250:P:39;38300:C:238;38300:P:113;38350:C:136;38350:P:27;38400:C:278;38400:P:70;38450:C:165;38450:P:27;38500:C:1075;38500:P:916;38550:C:122;38550:P:20;38600:C:376;38600:P:195;38650:C:115;38650:P:23;38700:C:251;38700:P:29;38750:C:92;38750:P:11;38800:C:313;38800:P:24;38850:C:95;38850:P:21;38900:C:244;38900:P:14;38950:C:106;38950:P:9;39000:C:2341;39000:P:46;39050:C:128;39050:P:3;39100:C:224;39100:P:54;39150:C:129;39150:P:14;39200:C:637;39200:P:18;39250:C:201;39250:P:3;39300:C:788;39300:P:5;39350:C:138;39350:P:5;39400:C:779;39400:P:9;39450:C:70;39450:P:3;39500:C:873;39500:P:26;39550:C:70;39550:P:4;39600:C:477;39600:P:8;39650:C:117;39650:P:2;39700:C:361;39700:P:4;39750:C:130;39800:C:350;39800:P:4;39850:C:271;39850:P:9;39900:C:429;39900:P:1;39950:C:88;39950:P:6;40000:C:2192;40000:P:32;40050:C:107;40100:C:208;40100:P:2;40150:C:75;40200:C:254;40250:C:55;40300:C:635;40300:P:6;40350:C:35;40400:C:45;40400:P:1;40450:C:17;40500:C:610;40500:P:10;40550:C:16;40600:C:163;40600:P:2;40650:C:62;40700:C:86;40800:C:149;40800:P:4;40900:C:158;41000:C:846;41100:C:179;41100:P:1;41200:C:618;41300:C:204;41400:C:186;41400:P:1;41500:C:777;41600:C:117;41700:C:93;41700:P:1;41800:C:68;41800:P:2;41900:C:153;42000:C:1401;42000:P:5;42100:C:124;42200:C:83;42300:C:145;42300:P:1;42400:C:58;42400:P:1;42500:C:456;42600:C:135;42700:C:45;42800:C:2004;42900:C:1;43000:C:21;43100:C:89;43200:C:37;43300:C:5;43400:C:46;43500:C:1310
- 法人部位基準：資料日期 2026-12-24；外資期貨日淨 -1,467；外資選擇權日淨 -252；自營商期貨日淨 -646；自營商選擇權日淨 +3,837
- 牆位基準：資料日期 2026-12-24；到期月份 202612F4；Call Wall 36,800；Put Wall 36,000；Max Pain 37,350
- 比例基準：資料日期 2026-12-24；成交量比例 125.24；OI 比例 59.95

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-24；估值 1253 檔；9 檔採最近有效收盤價（價格日期 20261221 至 20261224）；Blave 同 T0 交叉驗證 154.4570%；差異 0.006 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；9 檔採最近有效收盤價（價格日期 20261221 至 20261224）。Blave 同 T0 交叉驗證 154.4570%；差異 0.006 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-24）為真相來源，已種入 futures-institutional、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-25 與預期夜盤歸屬日 2026-12-28 不一致（假日前夜盤歸屬次一交易日，曆日/fetch-day 不是節次證明），視為上一節或歸屬日未公布，不採用，誠實缺失
- TAIFEX 註記：GEX 來源：Worker 快照 bundle（傍晚收集，資料日期 2026-12-24，快照優先）
- TAIFEX 註記：夜盤開高低收未取得 (proxy 與官方皆無)，僅有夜盤成交量
- TAIFEX 註記：期貨三大法人 OI 來源：TAIFEX OpenAPI MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate 備援（資料日期 2026-12-24）
- TAIFEX 註記：期貨三大法人 OI 變化基準：前日 DATA_REPORT 存檔（資料日期 2026-12-23，OI history 端點 unavailable）
- TAIFEX 註記：期貨三大法人 OI 部分欄位缺值；對應合計標 unavailable
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-24，快照優先）
- TAIFEX 註記：選擇權日盤買賣權拆分未取得
- TAIFEX 註記：主力到期月份已由 202612W4 換至 202612F4；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +253.0 | -99,484 | -1,467 | unavailable | -252 | unavailable | 資料不足 | 資料不足 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 投信 | -49.9 | +98,617 | +2,252 | unavailable | -2,123 | unavailable | 資料不足 | 資料不足 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 自營商 | +20.7 | -2,671 | -646 | unavailable | +3,837 | unavailable | 資料不足 | 資料不足 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
