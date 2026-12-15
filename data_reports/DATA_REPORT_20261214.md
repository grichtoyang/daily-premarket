# DATA_REPORT_20261214

- 報告日期：`2026-12-15`
- T0 交易日期：`2026-12-14`
- 首次資料產出時間：`2026-12-15 08:32:13`
- 本次更新開始時間：`2026-12-15 09:04:44`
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
| 加權指數 | 37,028.17 | 點 | twse-proxy |
| 開盤 | 37,321.96 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 37,811.58 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 36,908.37 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 37,028.17 | 點 | twse-proxy |
| 漲跌點數 | 213.78 | 點 | twse-proxy |
| 漲跌幅 | +0.58 | % | twse-proxy |
| 成交金額 | 6,390.8 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 354 | twse-proxy |
| 下跌家數 | 656 | twse-proxy |
| 平盤家數 | 70 | twse-proxy |
| 漲停家數 | 11 | twse-proxy |
| 跌停家數 | 2 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 280 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 512 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 77 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 21 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 5 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +249.1 | 億元 | twse-proxy /institutional |
| 投信 | -20.8 | 億元 | twse-proxy /institutional |
| 自營商 | +1.5 | 億元 | twse-proxy /institutional |
| 三大法人合計 | +229.8 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-14；估值 1253 檔；4 檔採最近有效收盤價（價格日期 20261209 至 20261214）；Blave 同 T0 交叉驗證 149.5200%；差異 0.027 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,495.0 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | -59.8 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 240,166 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 12,536 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 149.55 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-14；估值 1253 檔；4 檔採最近有效收盤價（價格日期 20261209 至 20261214）；Blave 同 T0 交叉驗證 149.5200%；差異 0.027 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx OpenAPI tpex_margin_sbl（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,736,999 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,659,613.77 | 1,996,144.123 | 19,655,757.893 | 張 |
| 借券賣出增減 | +36,525.294 | -4,125 | +32,400.294 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx OpenAPI tpex_margin_sbl（上櫃）；增減來源：TPEx OpenAPI tpex_margin_sbl（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261214`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-15T09:05:06+08:00`；狀態：`available_after_schedule`
- TPEx OpenAPI tpex_margin_sbl（上櫃）：資料日期：`20261214`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-15T09:05:41+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 6,390.8 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,321.5 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 7,712.2 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 6,984.58 | -81.59 | -1.15 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 23,308.75 | -279.21 | -1.18 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 25,951.63 | -361.22 | -1.37 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 48,499.55 | -494.33 | -1.01 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 8,886.08 | -281.76 | -3.07 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 24.61 | 1.36 | +5.85 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 58,683.56 | 1,118.95 | +1.94 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,131.24 | 66.92 | +1.32 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 22,332.37 | 104.96 | +0.47 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,632.59 | 3.49 | +0.10 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,748.88 | 64.52 | +0.60 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,079.25 | 10.50 | +0.15 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 26,363.75 | 41.25 | +0.16 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 49,061.00 | 29.00 | +0.06 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,649.50 | 3.10 | +0.12 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.72 | -0.02 | 14-DEC-26 | 2026-12-15T01:05:47+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.86 | -0.02 | 2026-12-14 | 2026-12-15T00:32:29+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.28 | -0.02 | 14-DEC-26 | 2026-12-15T01:05:47+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.24 | -0.03 | 2026-12-14 | 2026-12-15T00:32:29+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.05 | 0.01 | +0.03 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 105.93 | 0.42 | +0.40 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.85 | 0.44 | +0.27 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,326.68 | 3.36 | +0.25 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 323.20 | -7.77 | -2.35 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.41 | -0.73 | -5.56 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 30.02 | -1.18 | -3.78 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 77.36 | 0.16 | +0.21 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,698.20 | -45.50 | -1.22 | 2026-12-14 | 2026-12-15T00:32:27+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 45,576.53 | -2,009.24 | -4.22 | 2026-12-15 | 2026-12-15T01:05:45+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：｜退休宅挑選攻略｜
  - 來源：Yahoo 台股；發布時間：2026-12-09T07:21:08Z；台北時間：2026-12-09 15:21
  - 摘要：當孩子長大搬出家裡，是不是就是換屋的時機？退休宅又要怎麼換比較好呢？當步入退休階段或家中人口減少，面對老舊爬梯公寓與過大閒置空間，「以大換小」換至電梯大樓成為提升晚年生活品質的重要決策。本文就為你整理評估換退休宅的4大關鍵重點，幫助你可以正
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%80%80%E4%BC%91%E5%AE%85%E6%80%8E%E9%BA%BC%E9%81%B8%EF%BC%9F-4-%E5%A4%A7%E8%A9%95%E4%BC%B0%E6%A2%9D%E4%BB%B6%E3%80%81%E5%9D%AA%E6%95%B8%E6%8C%91%E9%81%B8%E8%88%87%E4%BB%A5%E5%A4%A7%E6%8F%9B%E5%B0%8F%E7%AF%80%E7%A8%85%E5%85%A8%E6%94%BB%E7%95%A5%EF%BC%81-072108625.html
- 事件2：史上最低！「瑤池金母」配息較預估縮水66%
  - 來源：Yahoo 台股；發布時間：2026-12-14T09:04:18Z；台北時間：2026-12-14 17:04
  - 摘要：逾103萬名受益人關注！被稱為「瑤池金母」基金經理人陳瑤釧操盤的「統一台股增長主動式ETF基金」（00981A）即將除息，統一投信今（14）日公布實際配息金額，每受益權單位實際配發新台幣0.16元，較先前公告的預估配息0.47元大砍0.31
  - 原文連結：https://tw.stock.yahoo.com/news/103%E8%90%AC%E8%82%A1%E6%B0%91%E5%BF%83%E7%A2%8E%EF%BC%81%E3%80%8C%E7%91%A4%E6%B1%A0%E9%87%91%E6%AF%8D%E3%80%8D00981a%E9%85%8D%E6%81%AF%E8%85%B0%E6%96%AC%E5%89%A9016%E5%85%83-%E5%8F%B2%E4%B8%8A%E6%9C%80%E4%BD%8E-090418228.html
- 事件3：聯電高點回檔超過五成 達人：行情退潮留一大批冤魂
  - 來源：Yahoo 台股；發布時間：2026-12-14T12:14:00Z；台北時間：2026-12-14 20:14
  - 摘要：聯電今年股東人數大增逾32萬人，股價卻從185.5元高點大幅回檔逾五成，跌至82.5元，讓許多高檔追價的股民慘遭套牢。投資達人指出，聯電今年雖受AI行情推升吸引人氣，但面對籌碼鬆動與業外收益基期影響，明年EPS成長恐受限。專家建議，8字頭價
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%82%A1%E6%9D%B1%E6%95%B8%E7%8B%82%E9%A3%8632-5%E8%90%AC-%E9%80%99%E6%AA%94%E8%82%A1%E5%83%B9%E5%8D%BB%E5%B4%A950-%E5%B0%88%E5%AE%B6%E6%8F%AD%E6%AE%98%E9%85%B7%E7%9C%9F%E7%9B%B8-%E5%A4%A7%E6%89%B9%E5%86%A4%E9%AD%82-121400171.html
- 事件4：美股四大指數盡墨 費半摔逾3%、Meta慘跌4%
  - 來源：Yahoo 台股；發布時間：2026-12-14T21:44:06Z；台北時間：2026-12-15 05:44
  - 摘要：美股週一開高走低，道瓊跌494點、標普500失守7000點，科技股與金融股遭拋售 AI投資回報疑慮升溫，Nscale停建Anthropic資料中心；Anthropic閉鎖期週二屆滿，約3.03億股可售 AI驅動網攻波及NASA等近80個機構
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-%E7%A7%91%E6%8A%80%E8%82%A1-%E9%8A%80%E8%A1%8C%E8%82%A1%E9%9B%99%E6%AE%BA-%E9%81%93%E7%93%8A%E6%8C%AB%E8%BF%91500%E9%BB%9E-%E8%B2%BB%E5%8D%8A%E6%91%94%E9%80%BE3-214406507.html
- 事件5：金融三業前11月遭罰近2億 台中銀吞3200萬最大單
  - 來源：Yahoo 台股；發布時間：2026-12-14T18:44:41Z；台北時間：2026-12-15 02:44
  - 摘要：前11月金融三業遭罰1億9千萬元，台中銀行最高被罰3200萬元(圖/卡優新聞網)
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%87%91%E8%9E%8D%E6%A5%AD%E5%89%8D11%E6%9C%88%E9%81%AD%E7%BD%B01-92%E5%84%84-%E5%8F%B0%E4%B8%AD%E9%8A%803200%E8%90%AC%E5%90%9E%E6%9C%80%E5%A4%A7%E5%96%AE-184441268.html
- 事件6：小摩示警：AI基建支出明年恐見頂 小消息也能掀估值波動
  - 來源：Yahoo 台股；發布時間：2026-12-14T15:05:43Z；台北時間：2026-12-14 23:05
  - 摘要：小摩併購主管 Bouckaert 指出，AI 基建支出最快明年觸頂，之後高檔維持3至4年。 微軟、Alphabet、亞馬遜、Meta、甲骨文今年資本支出估7,800億美元；融資限制恐壓抑後續擴張。 他示警AI股估值倚賴高成長，若成長放緩恐引
  - 原文連結：https://tw.stock.yahoo.com/news/ai%E6%B4%BE%E5%B0%8D%E6%98%8E%E5%B9%B4%E5%96%8A%E5%81%9C-%E5%B0%8F%E6%91%A9-%E5%9F%BA%E5%BB%BA%E6%94%AF%E5%87%BA%E6%81%90%E8%A6%8B%E9%A0%82-%E5%B0%8F%E6%B6%88%E6%81%AF%E4%B9%9F%E8%83%BD%E6%8E%80%E4%BC%B0%E5%80%BC%E5%B7%A8%E6%B5%AA-150543400.html
- 事件7：Federal Reserve Board issues enforcement actions with former employee of BancFirst, former employee of Bank of Hawaii, and former employee of Frost Bank
  - 來源：Federal Reserve；發布時間：Fri, 11 Dec 2026 16:00:00 GMT；台北時間：2026-12-12 00:00
  - 摘要：Federal Reserve Board issues enforcement actions with former employee of BancFirst, former employee of Bank of Hawaii, and former employee of Frost Ba
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/enforcement20261211a.htm
- 事件8：Federal Reserve issues FOMC statement
  - 來源：Federal Reserve；發布時間：Wed, 9 Dec 2026 19:00:00 GMT；台北時間：2026-12-10 03:00
  - 摘要：Federal Reserve issues FOMC statement
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm
- 事件9：Federal Reserve Board and Federal Open Market Committee release economic projections from the December 8-9 FOMC meeting
  - 來源：Federal Reserve；發布時間：Wed, 9 Dec 2026 19:00:00 GMT；台北時間：2026-12-10 03:00
  - 摘要：Federal Reserve Board and Federal Open Market Committee release economic projections from the December 8-9 FOMC meeting
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209b.htm
- 事件10：Fed's Warsh may not be able to avoid the Cook case much longer
  - 來源：CNBC；發布時間：Mon, 14 Dec 2026 13:08:20 GMT；台北時間：2026-12-14 21:08
  - 摘要：The Lisa Cook case tested Jerome Powell. It's about to be Kevin Warsh's turn.
  - 原文連結：https://www.cnbc.com/2026/12/13/lisa-cook-white-house-hearing-kevin-warsh-fed.html
- 事件11：St. Louis Fed President Musalem sees 'a few more' rate hikes to control inflation
  - 來源：CNBC；發布時間：Mon, 14 Dec 2026 14:31:33 GMT；台北時間：2026-12-14 22:31
  - 摘要：Musalem spoke Monday to CNBC and voiced a hawkish tone on inflation.
  - 原文連結：https://www.cnbc.com/2026/12/14/fed-alberto-musalem-interest-rate-hikes-inflation.html
- 事件12：Jim Cramer says Wall Street is taking a Goldilocks approach to picking stocks
  - 來源：CNBC；發布時間：Mon, 14 Dec 2026 23:41:07 GMT；台北時間：2026-12-15 07:41
  - 摘要：Jim Cramer used the fairy tale of Goldilocks and the Three Bears to explain why investors are becoming particular about the stocks they're willing to 
  - 原文連結：https://www.cnbc.com/2026/12/14/cramer-wall-street-is-taking-a-goldilocks-approach-to-picking-stocks.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202612 (日盤成交量最大者)；交易日期：2026-12-14

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 37,600 | 點 | TAIFEX Proxy |
| 最高價 | 37,829 | 點 | TAIFEX Proxy |
| 最低價 | 36,987 | 點 | TAIFEX Proxy |
| 收盤價 | 37,066 | 點 | TAIFEX Proxy |
| 漲跌點數 | +544 | 點 | TAIFEX Proxy |
| 漲跌幅 | +1.49 | % | TAIFEX Proxy |
| 成交量 | 116,120 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 37,829 / 36,987 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 37,300 | 點 | TAIFEX Proxy |
| 最高價 | 37,719 | 點 | TAIFEX Proxy |
| 最低價 | 36,593 | 點 | TAIFEX Proxy |
| 收盤價 | 36,630 | 點 | TAIFEX Proxy |
| 漲跌點數 | -474 | 點 | TAIFEX Proxy |
| 漲跌幅 | -1.28 | % | TAIFEX Proxy |
| 成交量 | 37,622 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 37,719 / 36,593 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 13,603 | TAIFEX Proxy |
| 外資空方 OI | 105,535 | TAIFEX Proxy |
| 外資多空淨 OI | -91,932 | TAIFEX Proxy |
| 投信多方 OI | 100,965 | TAIFEX Proxy |
| 投信空方 OI | 3,890 | TAIFEX Proxy |
| 投信多空淨 OI | +97,075 | TAIFEX Proxy |
| 自營商多方 OI | 2,269 | TAIFEX Proxy |
| 自營商空方 OI | 4,504 | TAIFEX Proxy |
| 自營商多空淨 OI | -2,235 | TAIFEX Proxy |
| 三大法人合計多方 OI | 116,837 | TAIFEX Proxy |
| 三大法人合計空方 OI | 113,929 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | +2,908 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | +4,721 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | +2,340 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -2,631 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 44,160 | TAIFEX Proxy |
| 前十大交易人空方 OI | 36,571 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +7,589 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-11→2026-12-14) | -2,377 | 前日報告基準 DATA_REPORT_20261211.md（2026-12-11 官方值） |
- 資料日期：2026-12-14 (TypeOfTraders=0 全部交易人；契約月份 202612)

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 130,666 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 127,215 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | +3,451 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 21,974 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 22,173 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -199 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | +3,650 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | +2,340 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | +2,340 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | -2,608 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | +101 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -2,709 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | +3,183 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | -98 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | +236.0 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | -7.6 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 37,066 | TAIFEX Proxy |
| 加權指數價格 | 37,028.17 | twse-proxy |
| 台指期與加權指數價差 | +37.83 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.10 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +37.83 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | -436 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 37,066 | 36,630 | +436 | TAIFEX Proxy |
| 成交量 | 116,120 | 37,622 | +78,498 | TAIFEX Proxy |
- 台指期總 OI 前日變化：+4,430（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 130,666 | 127,215 | +3,451 | 21,974 | 22,173 | -199 | +3,650 | 13,603 | 105,535 | -91,932 | +4,721 | TAIFEX Proxy |
| 投信 | 48,264 | 45,924 | +2,340 | 0 | 0 | +0 | +2,340 | 100,965 | 3,890 | +97,075 | +2,340 | TAIFEX Proxy |
| 自營商 | 5,932 | 8,540 | -2,608 | 712 | 611 | +101 | -2,709 | 2,269 | 4,504 | -2,235 | -2,631 | TAIFEX Proxy |
| 三大法人合計 | 184,862 | 181,679 | +3,183 | 22,686 | 22,784 | -98 | +3,281 | 116,837 | 113,929 | +2,908 | +4,430 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 44,160 | TAIFEX Proxy |
| 前十大交易人空方 OI | 36,571 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +7,589 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-11→2026-12-14) | -2,377 | 前日報告基準 DATA_REPORT_20261211.md（2026-12-11 官方值） |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 24.47% | TAIFEX Proxy |
| 夜盤漲跌點數 | -474 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -199 | TAIFEX Proxy |
| 流量分類 | 劇本三 | 規則對應 |
| 分類條件 | 夜盤下跌＋外資偏空 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-14 | TAIFEX Proxy |
| 到期月份／到期日 | 202612 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-15 09:04:44 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 105,465 | TAIFEX Proxy |
| Call 總未平倉量 OI | 105,633 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-11→2026-12-14) | +25,459 | TAIFEX Proxy snapshot bundle (2026-12-11→2026-12-14) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 122,245 | TAIFEX Proxy |
| Put 總未平倉量 OI | 72,733 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-11→2026-12-14) | +20,230 | TAIFEX Proxy snapshot bundle (2026-12-11→2026-12-14) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 0.86 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.45 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.69 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-11→2026-12-14) | 28.63 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-11→2026-12-14) | 4.92 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 32,561 | TAIFEX Proxy |
| 外資 Call日賣 | 28,981 | TAIFEX Proxy |
| 外資 Call日淨 | +3,580 | TAIFEX Proxy |
| 外資 Put日買 | 43,211 | TAIFEX Proxy |
| 外資 Put日賣 | 44,874 | TAIFEX Proxy |
| 外資 Put日淨 | -1,663 | TAIFEX Proxy |
| 外資 Call夜買 | 22,879 | TAIFEX Proxy |
| 外資 Call夜賣 | 23,067 | TAIFEX Proxy |
| 外資 Call夜淨 | -188 | TAIFEX Proxy |
| 外資 Put夜買 | 31,127 | TAIFEX Proxy |
| 外資 Put夜賣 | 31,768 | TAIFEX Proxy |
| 外資 Put夜淨 | -641 | TAIFEX Proxy |
| 外資 日盤淨總量 | +5,243 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +3,768 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | -1,022 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 26,778 | TAIFEX Proxy |
| 自營商 Call日賣 | 24,773 | TAIFEX Proxy |
| 自營商 Call日淨 | +2,005 | TAIFEX Proxy |
| 自營商 Put日買 | 25,936 | TAIFEX Proxy |
| 自營商 Put日賣 | 31,194 | TAIFEX Proxy |
| 自營商 Put日淨 | -5,258 | TAIFEX Proxy |
| 自營商 Call夜買 | 9,520 | TAIFEX Proxy |
| 自營商 Call夜賣 | 11,475 | TAIFEX Proxy |
| 自營商 Call夜淨 | -1,955 | TAIFEX Proxy |
| 自營商 Put夜買 | 14,352 | TAIFEX Proxy |
| 自營商 Put夜賣 | 14,598 | TAIFEX Proxy |
| 自營商 Put夜淨 | -246 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +7,263 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | +3,960 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -5,012 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 36,500 | 5,487 | TAIFEX Proxy |
| Call OI 第2大履約價 | 46,000 | 5,104 | TAIFEX Proxy |
| Call OI 第3大履約價 | 40,000 | 4,949 | TAIFEX Proxy |
| Call OI 最大履約價 | 36,500 | 5,487 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 36,500 | 5,487 | 5.19% | TAIFEX Proxy |
| C2 | 46,000 | 5,104 | 4.83% | TAIFEX Proxy |
| C3 | 40,000 | 4,949 | 4.69% | TAIFEX Proxy |
| C4 | 36,700 | 4,662 | 4.41% | TAIFEX Proxy |
| C5 | 36,400 | 3,752 | 3.55% | TAIFEX Proxy |
| C6 | 36,600 | 3,658 | 3.46% | TAIFEX Proxy |
| C7 | 38,000 | 3,287 | 3.11% | TAIFEX Proxy |
| C8 | 50,000 | 2,764 | 2.62% | TAIFEX Proxy |
| C9 | 49,000 | 2,750 | 2.6% | TAIFEX Proxy |
| C10 | 37,900 | 2,532 | 2.4% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 28,000 | 6,436 | TAIFEX Proxy |
| Put OI 第2大履約價 | 25,200 | 5,096 | TAIFEX Proxy |
| Put OI 第3大履約價 | 30,000 | 4,699 | TAIFEX Proxy |
| Put OI 最大履約價 | 28,000 | 6,436 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 28,000 | 6,436 | 8.85% | TAIFEX Proxy |
| P2 | 25,200 | 5,096 | 7.01% | TAIFEX Proxy |
| P3 | 30,000 | 4,699 | 6.46% | TAIFEX Proxy |
| P4 | 49,800 | 3,399 | 4.67% | TAIFEX Proxy |
| P5 | 36,000 | 3,160 | 4.34% | TAIFEX Proxy |
| P6 | 35,000 | 2,706 | 3.72% | TAIFEX Proxy |
| P7 | 34,000 | 2,215 | 3.05% | TAIFEX Proxy |
| P8 | 36,500 | 1,905 | 2.62% | TAIFEX Proxy |
| P9 | 37,000 | 1,887 | 2.59% | TAIFEX Proxy |
| P10 | 33,000 | 1,656 | 2.28% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 36,500 (+3,584) | TAIFEX Proxy snapshot bundle (2026-12-11→2026-12-14) |
| Call OI 減少最多的履約價（共同合約） | 44,000 (-40) | TAIFEX Proxy snapshot bundle (2026-12-11→2026-12-14) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 36,000 (+1,944) | TAIFEX Proxy snapshot bundle (2026-12-11→2026-12-14) |
| Put OI 減少最多的履約價（共同合約） | 25,200 (-153) | TAIFEX Proxy snapshot bundle (2026-12-11→2026-12-14) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 36,500 | TAIFEX Proxy |
| 對應到期月份 | 202612 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-11→2026-12-14) | -9,500 | TAIFEX Proxy snapshots (2026-12-11) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 28,000 | TAIFEX Proxy |
| 對應到期月份 | 202612 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-11→2026-12-14) | +0 | TAIFEX Proxy snapshots (2026-12-11) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 36,700.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-16 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-16 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-14 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 35,845.65 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-16 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-14 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-16 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-14 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 105,633 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 105,633 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 72,733 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 59,332 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：33,325.35～40,730.99
- 搜尋步長／計算次數：10.00／254
- 起點／終點 Net GEX：-2,020,893,574.82／19,118,133.46
- 搜尋區間最低／最高 Net GEX：-2,034,036,012.30／19,118,133.46
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-14","chain_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612","expiry":"2026-12-16","chain_rows":744,"delta_rows":744},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":418,"delta_rows":418},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":286,"delta_rows":286},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":282,"delta_rows":282},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：31,473.94～42,582.40
- 搜尋步長／計算次數：10.00／1112
- 起點／終點 Net GEX：-1,718,976,582.08／5,110,327,944.42
- 搜尋區間最低／最高 Net GEX：-2,034,034,987.17／7,542,000,357.09
- 正負號交叉次數：1
- 擴大區間診斷 Flip：35,845.65

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 2,881,781,900.40 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 10,808,905,399.03 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 371 | 資料日期：2026-12-14 |
| 正 Net GEX 最大履約價 | 36,700 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 36,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：36,700（792,141,242.94 NT$）、36,500（594,789,256.14 NT$）、36,600（559,790,618.85 NT$）、36,400（530,546,630.36 NT$）、37,900（419,871,933.25 NT$）
- 負 Net GEX Top 5：36,000（-450,455,606.07 NT$）、37,000（-236,615,915.29 NT$）、35,000（-187,288,364.03 NT$）、35,500（-141,598,927.73 NT$）、34,000（-74,855,910.12 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-14","gex_date":"2026-12-14","flip_source":"options-gamma-levels","flip_date":"2026-12-14","underlying":37028.17,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":2881781900.399728,"gross_gex_1pct":10808905399.03367,"gamma_diagnostics":{"chain_rows":744,"delta_rows":744,"matched_strike_keys":744,"positive_oi_settlement_eligible":626,"invalid_oi":118,"invalid_settlement":0,"below_intrinsic":152,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":474},"formal_flip_diagnostics":{"search_lower_underlying":33325.353,"search_upper_underlying":40730.987,"step":10,"evaluations":254,"start_net_gex_1pct":-2020893574.8244035,"end_net_gex_1pct":19118133.461514063,"min_net_gex_1pct":-2034036012.2956288,"max_net_gex_1pct":19118133.461514063,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":35843.9445,"upper_underlying":35853.9445,"estimated_underlying":35845.64792834021,"lower_net_gex_1pct":-3354301.569083302,"upper_net_gex_1pct":16337172.91153096},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":31473.944499999998,"search_upper_underlying":42582.39549999999,"reference_underlying":37028.17,"step":10,"evaluations":1112,"start_net_gex_1pct":-1718976582.0804915,"end_net_gex_1pct":5110327944.4190645,"min_net_gex_1pct":-2034034987.1720986,"max_net_gex_1pct":7542000357.089738,"zero_crossings":1,"found":true,"selected_crossing_distance":1182.5220716597905},"flip_diagnostics":{"search_lower_underlying":33325.353,"search_upper_underlying":40730.987,"step":10,"evaluations":254,"start_net_gex_1pct":-2020893574.8244035,"end_net_gex_1pct":19118133.461514063,"min_net_gex_1pct":-2034036012.2956288,"max_net_gex_1pct":19118133.461514063,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":35843.9445,"upper_underlying":35853.9445,"estimated_underlying":35845.64792834021,"lower_net_gex_1pct":-3354301.569083302,"upper_net_gex_1pct":16337172.91153096},"wide_range_flip_diagnostics":{"search_lower_underlying":31473.944499999998,"search_upper_underlying":42582.39549999999,"reference_underlying":37028.17,"step":10,"evaluations":1112,"start_net_gex_1pct":-1718976582.0804915,"end_net_gex_1pct":5110327944.4190645,"min_net_gex_1pct":-2034034987.1720986,"max_net_gex_1pct":7542000357.089738,"zero_crossings":1,"found":true,"selected_crossing_distance":1182.5220716597905},"expiry_selection_diagnostics":{"requested_date":"2026-12-14","chain_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612","expiry":"2026-12-16","chain_rows":744,"delta_rows":744},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":418,"delta_rows":418},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":286,"delta_rows":286},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":282,"delta_rows":282},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":25200.0,"call_gex_1pct":5037.530579203759,"put_gex_1pct":-369628.1330113605,"net_gex_1pct":-364590.60243215674,"gross_gex_1pct":374665.6635905642,"call_oi":1,"put_oi":5096},{"strike":25400.0,"call_gex_1pct":5201.892118903586,"put_gex_1pct":-12954.375575044862,"net_gex_1pct":-7752.483456141275,"gross_gex_1pct":18156.267693948448,"call_oi":1,"put_oi":172},{"strike":25600.0,"call_gex_1pct":0.0,"put_gex_1pct":-5789.953187115479,"net_gex_1pct":-5789.953187115479,"gross_gex_1pct":5789.953187115479,"call_oi":0,"put_oi":74},{"strike":25800.0,"call_gex_1pct":0.0,"put_gex_1pct":-3903.4704444754916,"net_gex_1pct":-3903.4704444754916,"gross_gex_1pct":3903.4704444754916,"call_oi":0,"put_oi":48},{"strike":26000.0,"call_gex_1pct":11479.629226434168,"put_gex_1pct":-31712.23623180788,"net_gex_1pct":-20232.607005373713,"gross_gex_1pct":43191.86545824205,"call_oi":2,"put_oi":375},{"strike":26200.0,"call_gex_1pct":0.0,"put_gex_1pct":-7126.810497796512,"net_gex_1pct":-7126.810497796512,"gross_gex_1pct":7126.810497796512,"call_oi":0,"put_oi":81},{"strike":26400.0,"call_gex_1pct":0.0,"put_gex_1pct":-5495.588381138644,"net_gex_1pct":-5495.588381138644,"gross_gex_1pct":5495.588381138644,"call_oi":0,"put_oi":60},{"strike":26600.0,"call_gex_1pct":6355.191915390267,"put_gex_1pct":-56288.01108728477,"net_gex_1pct":-49932.8191718945,"gross_gex_1pct":62643.20300267504,"call_oi":1,"put_oi":590},{"strike":26800.0,"call_gex_1pct":763300.5915620142,"put_gex_1pct":-29332.26706203582,"net_gex_1pct":733968.3244999783,"gross_gex_1pct":792632.85862405,"call_oi":116,"put_oi":295},{"strike":27000.0,"call_gex_1pct":20448.601410457406,"put_gex_1pct":-126387.87236499874,"net_gex_1pct":-105939.27095454134,"gross_gex_1pct":146836.47377545614,"call_oi":3,"put_oi":721},{"strike":27200.0,"call_gex_1pct":0.0,"put_gex_1pct":-14446.446573481639,"net_gex_1pct":-14446.446573481639,"gross_gex_1pct":14446.446573481639,"call_oi":0,"put_oi":79},{"strike":27400.0,"call_gex_1pct":0.0,"put_gex_1pct":-15653.167074107085,"net_gex_1pct":-15653.167074107085,"gross_gex_1pct":15653.167074107085,"call_oi":0,"put_oi":82},{"strike":27600.0,"call_gex_1pct":0.0,"put_gex_1pct":-8973.442007549673,"net_gex_1pct":-8973.442007549673,"gross_gex_1pct":8973.442007549673,"call_oi":0,"put_oi":45},{"strike":27800.0,"call_gex_1pct":0.0,"put_gex_1pct":-65664.85476324717,"net_gex_1pct":-65664.85476324717,"gross_gex_1pct":65664.85476324717,"call_oi":0,"put_oi":315},{"strike":28000.0,"call_gex_1pct":8190.663645277318,"put_gex_1pct":-1403611.477203982,"net_gex_1pct":-1395420.8135587047,"gross_gex_1pct":1411802.1408492592,"call_oi":1,"put_oi":6436},{"strike":28200.0,"call_gex_1pct":8511.29909449021,"put_gex_1pct":-72613.07082531753,"net_gex_1pct":-64101.77173082731,"gross_gex_1pct":81124.36991980774,"call_oi":1,"put_oi":318},{"strike":28400.0,"call_gex_1pct":8849.925855223537,"put_gex_1pct":-79680.85115816376,"net_gex_1pct":-70830.92530294022,"gross_gex_1pct":88530.7770133873,"call_oi":1,"put_oi":333},{"strike":28600.0,"call_gex_1pct":9207.9568621652,"put_gex_1pct":-57471.235019119544,"net_gex_1pct":-48263.278156954344,"gross_gex_1pct":66679.19188128474,"call_oi":1,"put_oi":229},{"strike":28800.0,"call_gex_1pct":9586.95046736143,"put_gex_1pct":-72189.41033529397,"net_gex_1pct":-62602.45986793254,"gross_gex_1pct":81776.3608026554,"call_oi":1,"put_oi":274},{"strike":29000.0,"call_gex_1pct":119863.5501452979,"put_gex_1pct":-180787.02422549092,"net_gex_1pct":-60923.47408019303,"gross_gex_1pct":300650.5743707888,"call_oi":12,"put_oi":653},{"strike":29200.0,"call_gex_1pct":10414.901327668402,"put_gex_1pct":-147205.86505449956,"net_gex_1pct":-136790.96372683116,"gross_gex_1pct":157620.76638216796,"call_oi":1,"put_oi":375},{"strike":29400.0,"call_gex_1pct":10867.886207478858,"put_gex_1pct":-93393.76770098589,"net_gex_1pct":-82525.88149350703,"gross_gex_1pct":104261.65390846475,"call_oi":1,"put_oi":226},{"strike":29600.0,"call_gex_1pct":11349.943343973251,"put_gex_1pct":-89283.22811237203,"net_gex_1pct":-77933.28476839878,"gross_gex_1pct":100633.17145634528,"call_oi":1,"put_oi":205},{"strike":29800.0,"call_gex_1pct":11863.706702724467,"put_gex_1pct":-221047.81760158492,"net_gex_1pct":-209184.11089886044,"gross_gex_1pct":232911.5243043094,"call_oi":1,"put_oi":481},{"strike":30000.0,"call_gex_1pct":62060.62411724083,"put_gex_1pct":-2808735.400854104,"net_gex_1pct":-2746674.7767368634,"gross_gex_1pct":2870796.024971345,"call_oi":5,"put_oi":4699},{"strike":30200.0,"call_gex_1pct":0.0,"put_gex_1pct":-111781.55022381898,"net_gex_1pct":-111781.55022381898,"gross_gex_1pct":111781.55022381898,"call_oi":0,"put_oi":119},{"strike":30400.0,"call_gex_1pct":0.0,"put_gex_1pct":-238902.53490635526,"net_gex_1pct":-238902.53490635526,"gross_gex_1pct":238902.53490635526,"call_oi":0,"put_oi":219},{"strike":30600.0,"call_gex_1pct":14300.567231454339,"put_gex_1pct":-373469.9956655552,"net_gex_1pct":-359169.4284341008,"gross_gex_1pct":387770.56289700954,"call_oi":1,"put_oi":323},{"strike":30700.0,"call_gex_1pct":0.0,"put_gex_1pct":-136615.333554408,"net_gex_1pct":-136615.333554408,"gross_gex_1pct":136615.333554408,"call_oi":0,"put_oi":87},{"strike":30800.0,"call_gex_1pct":15025.231815678064,"put_gex_1pct":-187779.46475608816,"net_gex_1pct":-172754.2329404101,"gross_gex_1pct":202804.69657176622,"call_oi":1,"put_oi":110},{"strike":30900.0,"call_gex_1pct":0.0,"put_gex_1pct":-101668.90265239251,"net_gex_1pct":-101668.90265239251,"gross_gex_1pct":101668.90265239251,"call_oi":0,"put_oi":55},{"strike":31000.0,"call_gex_1pct":173866.15197165098,"put_gex_1pct":-2279139.560892869,"net_gex_1pct":-2105273.408921218,"gross_gex_1pct":2453005.7128645196,"call_oi":11,"put_oi":1052},{"strike":31100.0,"call_gex_1pct":0.0,"put_gex_1pct":-90455.80018917406,"net_gex_1pct":-90455.80018917406,"gross_gex_1pct":90455.80018917406,"call_oi":0,"put_oi":39},{"strike":31200.0,"call_gex_1pct":0.0,"put_gex_1pct":-135801.89067807284,"net_gex_1pct":-135801.89067807284,"gross_gex_1pct":135801.89067807284,"call_oi":0,"put_oi":53},{"strike":31300.0,"call_gex_1pct":0.0,"put_gex_1pct":-195231.67819034343,"net_gex_1pct":-195231.67819034343,"gross_gex_1pct":195231.67819034343,"call_oi":0,"put_oi":64},{"strike":31400.0,"call_gex_1pct":18345.874652746585,"put_gex_1pct":-176584.74356875446,"net_gex_1pct":-158238.86891600786,"gross_gex_1pct":194930.61822150106,"call_oi":1,"put_oi":50},{"strike":31500.0,"call_gex_1pct":0.0,"put_gex_1pct":-588144.0117925016,"net_gex_1pct":-588144.0117925016,"gross_gex_1pct":588144.0117925016,"call_oi":0,"put_oi":158},{"strike":31600.0,"call_gex_1pct":19367.63823889631,"put_gex_1pct":-517111.3453247896,"net_gex_1pct":-497743.70708589326,"gross_gex_1pct":536478.9835636859,"call_oi":1,"put_oi":127},{"strike":31700.0,"call_gex_1pct":0.0,"put_gex_1pct":-273573.8405792652,"net_gex_1pct":-273573.8405792652,"gross_gex_1pct":273573.8405792652,"call_oi":0,"put_oi":65},{"strike":31800.0,"call_gex_1pct":0.0,"put_gex_1pct":-641018.1730032935,"net_gex_1pct":-641018.1730032935,"gross_gex_1pct":641018.1730032935,"call_oi":0,"put_oi":126},{"strike":31900.0,"call_gex_1pct":0.0,"put_gex_1pct":-1147325.8649085937,"net_gex_1pct":-1147325.8649085937,"gross_gex_1pct":1147325.8649085937,"call_oi":0,"put_oi":218},{"strike":32000.0,"call_gex_1pct":86756.34986494808,"put_gex_1pct":-7668488.492679514,"net_gex_1pct":-7581732.142814565,"gross_gex_1pct":7755244.8425444625,"call_oi":4,"put_oi":1389},{"strike":32100.0,"call_gex_1pct":0.0,"put_gex_1pct":-616690.9002128264,"net_gex_1pct":-616690.9002128264,"gross_gex_1pct":616690.9002128264,"call_oi":0,"put_oi":93},{"strike":32200.0,"call_gex_1pct":23012.98856464067,"put_gex_1pct":-1146534.8617749792,"net_gex_1pct":-1123521.8732103384,"gross_gex_1pct":1169547.85033962,"call_oi":1,"put_oi":150},{"strike":32300.0,"call_gex_1pct":0.0,"put_gex_1pct":-1753386.287522258,"net_gex_1pct":-1753386.287522258,"gross_gex_1pct":1753386.287522258,"call_oi":0,"put_oi":213},{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-1413049.2881222866,"net_gex_1pct":-1413049.2881222866,"gross_gex_1pct":1413049.2881222866,"call_oi":0,"put_oi":162},{"strike":32500.0,"call_gex_1pct":100981.01803195654,"put_gex_1pct":-3679968.0766631747,"net_gex_1pct":-3578987.058631218,"gross_gex_1pct":3780949.0946951313,"call_oi":4,"put_oi":388},{"strike":32600.0,"call_gex_1pct":26064.32044675218,"put_gex_1pct":-1277936.6563726536,"net_gex_1pct":-1251872.3359259013,"gross_gex_1pct":1304000.9768194058,"call_oi":1,"put_oi":119},{"strike":32700.0,"call_gex_1pct":296179.01126503194,"put_gex_1pct":-1183960.4863785733,"net_gex_1pct":-887781.4751135414,"gross_gex_1pct":1480139.4976436053,"call_oi":11,"put_oi":101},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-2779406.87478612,"net_gex_1pct":-2779406.87478612,"gross_gex_1pct":2779406.87478612,"call_oi":0,"put_oi":223},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-4730077.734259195,"net_gex_1pct":-4730077.734259195,"gross_gex_1pct":4730077.734259195,"call_oi":0,"put_oi":325},{"strike":33000.0,"call_gex_1pct":119170.68019247791,"put_gex_1pct":-25895403.0338889,"net_gex_1pct":-25776232.35369642,"gross_gex_1pct":26014573.714081377,"call_oi":4,"put_oi":1656},{"strike":33100.0,"call_gex_1pct":215989.01967065386,"put_gex_1pct":-4677095.194118663,"net_gex_1pct":-4461106.174448009,"gross_gex_1pct":4893084.213789317,"call_oi":7,"put_oi":275},{"strike":33200.0,"call_gex_1pct":32948.137604944975,"put_gex_1pct":-7590725.139861802,"net_gex_1pct":-7557777.002256856,"gross_gex_1pct":7623673.277466747,"call_oi":1,"put_oi":407},{"strike":33300.0,"call_gex_1pct":136626.2553571225,"put_gex_1pct":-3501278.5062561394,"net_gex_1pct":-3364652.250899017,"gross_gex_1pct":3637904.761613262,"call_oi":4,"put_oi":178},{"strike":33400.0,"call_gex_1pct":35436.508109161834,"put_gex_1pct":-3506376.589349633,"net_gex_1pct":-3470940.0812404715,"gross_gex_1pct":3541813.0974587947,"call_oi":1,"put_oi":162},{"strike":33500.0,"call_gex_1pct":367940.83792702266,"put_gex_1pct":-9888464.247079639,"net_gex_1pct":-9520523.409152616,"gross_gex_1pct":10256405.085006662,"call_oi":10,"put_oi":418},{"strike":33600.0,"call_gex_1pct":38236.10080393252,"put_gex_1pct":-3115500.6817546436,"net_gex_1pct":-3077264.580950711,"gross_gex_1pct":3153736.782558576,"call_oi":1,"put_oi":123},{"strike":33700.0,"call_gex_1pct":874943.655414646,"put_gex_1pct":-2436689.7164087123,"net_gex_1pct":-1561746.0609940663,"gross_gex_1pct":3311633.3718233583,"call_oi":22,"put_oi":92},{"strike":33800.0,"call_gex_1pct":634788.4071345153,"put_gex_1pct":-4140444.0765259,"net_gex_1pct":-3505655.669391385,"gross_gex_1pct":4775232.483660416,"call_oi":15,"put_oi":143},{"strike":33900.0,"call_gex_1pct":176308.07653533467,"put_gex_1pct":-5943644.535506449,"net_gex_1pct":-5767336.458971114,"gross_gex_1pct":6119952.6120417835,"call_oi":4,"put_oi":191},{"strike":34000.0,"call_gex_1pct":327209.4920561093,"put_gex_1pct":-75183119.61227377,"net_gex_1pct":-74855910.12021765,"gross_gex_1pct":75510329.10432988,"call_oi":7,"put_oi":2215},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-4470223.293030275,"net_gex_1pct":-4470223.293030275,"gross_gex_1pct":4470223.293030275,"call_oi":0,"put_oi":123},{"strike":34200.0,"call_gex_1pct":254605.5720416194,"put_gex_1pct":-8394528.793053117,"net_gex_1pct":-8139923.221011497,"gross_gex_1pct":8649134.365094736,"call_oi":5,"put_oi":214},{"strike":34300.0,"call_gex_1pct":372690.5849818158,"put_gex_1pct":-15163370.250287436,"net_gex_1pct":-14790679.66530562,"gross_gex_1pct":15536060.835269252,"call_oi":7,"put_oi":363},{"strike":34400.0,"call_gex_1pct":334433.69124096626,"put_gex_1pct":-11794758.40687212,"net_gex_1pct":-11460324.715631153,"gross_gex_1pct":12129192.098113086,"call_oi":6,"put_oi":265},{"strike":34500.0,"call_gex_1pct":295420.38295610144,"put_gex_1pct":-57474394.1699571,"net_gex_1pct":-57178973.787001,"gross_gex_1pct":57769814.552913204,"call_oi":5,"put_oi":1177},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-19698552.387079522,"net_gex_1pct":-19698552.387079522,"gross_gex_1pct":19698552.387079522,"call_oi":0,"put_oi":371},{"strike":34700.0,"call_gex_1pct":260530.28991563828,"put_gex_1pct":-11732437.289268082,"net_gex_1pct":-11471906.999352444,"gross_gex_1pct":11992967.57918372,"call_oi":4,"put_oi":208},{"strike":34800.0,"call_gex_1pct":69016.11458466701,"put_gex_1pct":-18554320.66171815,"net_gex_1pct":-18485304.547133483,"gross_gex_1pct":18623336.776302814,"call_oi":1,"put_oi":303},{"strike":34900.0,"call_gex_1pct":218128.0621499789,"put_gex_1pct":-12181862.105039606,"net_gex_1pct":-11963734.042889627,"gross_gex_1pct":12399990.167189585,"call_oi":3,"put_oi":185},{"strike":35000.0,"call_gex_1pct":7624617.214146329,"put_gex_1pct":-194912981.24197116,"net_gex_1pct":-187288364.02782485,"gross_gex_1pct":202537598.45611748,"call_oi":99,"put_oi":2706},{"strike":35100.0,"call_gex_1pct":81501.93153449176,"put_gex_1pct":-15957315.689698165,"net_gex_1pct":-15875813.758163674,"gross_gex_1pct":16038817.621232657,"call_oi":1,"put_oi":207},{"strike":35200.0,"call_gex_1pct":603665.3795689201,"put_gex_1pct":-20673484.075578466,"net_gex_1pct":-20069818.696009547,"gross_gex_1pct":21277149.455147386,"call_oi":7,"put_oi":248},{"strike":35300.0,"call_gex_1pct":274011.0004799635,"put_gex_1pct":-15934948.583032759,"net_gex_1pct":-15660937.582552796,"gross_gex_1pct":16208959.583512722,"call_oi":3,"put_oi":178},{"strike":35400.0,"call_gex_1pct":677070.0705225078,"put_gex_1pct":-20811783.51386749,"net_gex_1pct":-20134713.44334498,"gross_gex_1pct":21488853.58439,"call_oi":7,"put_oi":216},{"strike":35500.0,"call_gex_1pct":3278260.640569853,"put_gex_1pct":-144877188.37508437,"net_gex_1pct":-141598927.7345145,"gross_gex_1pct":148155449.01565424,"call_oi":32,"put_oi":1394},{"strike":35600.0,"call_gex_1pct":1302637.0906199245,"put_gex_1pct":-22219245.339226417,"net_gex_1pct":-20916608.24860649,"gross_gex_1pct":23521882.429846343,"call_oi":12,"put_oi":199},{"strike":35700.0,"call_gex_1pct":4374052.468384294,"put_gex_1pct":-26859524.022117473,"net_gex_1pct":-22485471.553733177,"gross_gex_1pct":31233576.49050177,"call_oi":38,"put_oi":224},{"strike":35750.0,"call_gex_1pct":0.0,"put_gex_1pct":-3850505.078769207,"net_gex_1pct":-3850505.078769207,"gross_gex_1pct":3850505.078769207,"call_oi":0,"put_oi":31},{"strike":35800.0,"call_gex_1pct":3511654.1038760375,"put_gex_1pct":-38016718.39584506,"net_gex_1pct":-34505064.29196902,"gross_gex_1pct":41528372.4997211,"call_oi":29,"put_oi":295},{"strike":35850.0,"call_gex_1pct":626672.8514165601,"put_gex_1pct":-4925980.330761666,"net_gex_1pct":-4299307.4793451065,"gross_gex_1pct":5552653.182178226,"call_oi":5,"put_oi":37},{"strike":35900.0,"call_gex_1pct":3470557.777146856,"put_gex_1pct":-37342284.20056602,"net_gex_1pct":-33871726.42341917,"gross_gex_1pct":40812841.97771288,"call_oi":27,"put_oi":272},{"strike":35950.0,"call_gex_1pct":0.0,"put_gex_1pct":-8485655.91800935,"net_gex_1pct":-8485655.91800935,"gross_gex_1pct":8485655.91800935,"call_oi":0,"put_oi":60},{"strike":36000.0,"call_gex_1pct":12026222.29980628,"put_gex_1pct":-462481828.37259537,"net_gex_1pct":-450455606.0727891,"gross_gex_1pct":474508050.67240167,"call_oi":88,"put_oi":3160},{"strike":36050.0,"call_gex_1pct":138521.83855994666,"put_gex_1pct":-7618318.845633289,"net_gex_1pct":-7479797.007073342,"gross_gex_1pct":7756840.684193236,"call_oi":1,"put_oi":50},{"strike":36100.0,"call_gex_1pct":6106110.360547841,"put_gex_1pct":-49380126.52822653,"net_gex_1pct":-43274016.16767869,"gross_gex_1pct":55486236.88877437,"call_oi":43,"put_oi":314},{"strike":36150.0,"call_gex_1pct":0.0,"put_gex_1pct":-10211061.772790954,"net_gex_1pct":-10211061.772790954,"gross_gex_1pct":10211061.772790954,"call_oi":0,"put_oi":63},{"strike":36200.0,"call_gex_1pct":6352988.0772567075,"put_gex_1pct":-43029706.95315852,"net_gex_1pct":-36676718.87590181,"gross_gex_1pct":49382695.03041523,"call_oi":42,"put_oi":258},{"strike":36250.0,"call_gex_1pct":775871.7234739044,"put_gex_1pct":-8040456.626156172,"net_gex_1pct":-7264584.902682267,"gross_gex_1pct":8816328.349630076,"call_oi":5,"put_oi":47},{"strike":36300.0,"call_gex_1pct":10986541.735440595,"put_gex_1pct":-54108639.60696183,"net_gex_1pct":-43122097.871521235,"gross_gex_1pct":65095181.34240243,"call_oi":70,"put_oi":308},{"strike":36350.0,"call_gex_1pct":2432836.7308609365,"put_gex_1pct":-6242806.86167022,"net_gex_1pct":-3809970.130809284,"gross_gex_1pct":8675643.592531156,"call_oi":15,"put_oi":35},{"strike":36400.0,"call_gex_1pct":634196854.5406392,"put_gex_1pct":-103650224.17660113,"net_gex_1pct":530546630.36403805,"gross_gex_1pct":737847078.7172403,"call_oi":3752,"put_oi":555},{"strike":36450.0,"call_gex_1pct":2882412.2903870633,"put_gex_1pct":-21491741.46846334,"net_gex_1pct":-18609329.178076275,"gross_gex_1pct":24374153.758850403,"call_oi":17,"put_oi":114},{"strike":36500.0,"call_gex_1pct":970803626.4012294,"put_gex_1pct":-376014370.2639093,"net_gex_1pct":594789256.13732,"gross_gex_1pct":1346817996.6651387,"call_oi":5487,"put_oi":1905},{"strike":36550.0,"call_gex_1pct":1759175.3705635879,"put_gex_1pct":-6093919.815823223,"net_gex_1pct":-4334744.445259635,"gross_gex_1pct":7853095.186386812,"call_oi":10,"put_oi":31},{"strike":36600.0,"call_gex_1pct":660993009.8110741,"put_gex_1pct":-101202390.96566847,"net_gex_1pct":559790618.8454057,"gross_gex_1pct":762195400.7767426,"call_oi":3658,"put_oi":493},{"strike":36650.0,"call_gex_1pct":3156909.618996419,"put_gex_1pct":-21395394.39250841,"net_gex_1pct":-18238484.77351199,"gross_gex_1pct":24552304.01150483,"call_oi":17,"put_oi":103},{"strike":36700.0,"call_gex_1pct":890192348.9823756,"put_gex_1pct":-98051106.04029015,"net_gex_1pct":792141242.9420855,"gross_gex_1pct":988243455.0226657,"call_oi":4662,"put_oi":453},{"strike":36750.0,"call_gex_1pct":2843714.8887440907,"put_gex_1pct":-17355530.660846647,"net_gex_1pct":-14511815.772102557,"gross_gex_1pct":20199245.549590737,"call_oi":15,"put_oi":81},{"strike":36800.0,"call_gex_1pct":56156500.19266357,"put_gex_1pct":-116547515.28879519,"net_gex_1pct":-60391015.096131615,"gross_gex_1pct":172704015.48145875,"call_oi":288,"put_oi":542},{"strike":36850.0,"call_gex_1pct":3940806.879430618,"put_gex_1pct":-25705866.239570614,"net_gex_1pct":-21765059.360139996,"gross_gex_1pct":29646673.119001232,"call_oi":20,"put_oi":117},{"strike":36900.0,"call_gex_1pct":33828217.395062834,"put_gex_1pct":-76196885.03188977,"net_gex_1pct":-42368667.63682693,"gross_gex_1pct":110025102.4269526,"call_oi":173,"put_oi":333},{"strike":36950.0,"call_gex_1pct":6779405.074748686,"put_gex_1pct":-26149649.55188019,"net_gex_1pct":-19370244.4771315,"gross_gex_1pct":32929054.626628876,"call_oi":34,"put_oi":111},{"strike":37000.0,"call_gex_1pct":190058688.56467748,"put_gex_1pct":-426674603.85300475,"net_gex_1pct":-236615915.28832728,"gross_gex_1pct":616733292.4176822,"call_oi":917,"put_oi":1887},{"strike":37050.0,"call_gex_1pct":9662554.112950232,"put_gex_1pct":-30951843.305810604,"net_gex_1pct":-21289289.192860372,"gross_gex_1pct":40614397.418760836,"call_oi":47,"put_oi":135},{"strike":37100.0,"call_gex_1pct":41753481.955329865,"put_gex_1pct":-96232430.36465092,"net_gex_1pct":-54478948.409321055,"gross_gex_1pct":137985912.3199808,"call_oi":199,"put_oi":413},{"strike":37150.0,"call_gex_1pct":9590785.69509521,"put_gex_1pct":-34431578.150341794,"net_gex_1pct":-24840792.455246583,"gross_gex_1pct":44022363.845437005,"call_oi":46,"put_oi":146},{"strike":37200.0,"call_gex_1pct":50553876.1680586,"put_gex_1pct":-77710257.6319878,"net_gex_1pct":-27156381.4639292,"gross_gex_1pct":128264133.80004638,"call_oi":238,"put_oi":322},{"strike":37250.0,"call_gex_1pct":15708040.45330015,"put_gex_1pct":-20349309.14307054,"net_gex_1pct":-4641268.689770391,"gross_gex_1pct":36057349.59637069,"call_oi":73,"put_oi":87},{"strike":37300.0,"call_gex_1pct":50869200.67108284,"put_gex_1pct":-55379324.28769848,"net_gex_1pct":-4510123.616615638,"gross_gex_1pct":106248524.95878132,"call_oi":244,"put_oi":234},{"strike":37350.0,"call_gex_1pct":14148724.536266638,"put_gex_1pct":-11842414.550028604,"net_gex_1pct":2306309.9862380344,"gross_gex_1pct":25991139.08629524,"call_oi":66,"put_oi":50},{"strike":37400.0,"call_gex_1pct":45948988.591083944,"put_gex_1pct":-45949222.16739511,"net_gex_1pct":-233.57631116360426,"gross_gex_1pct":91898210.75847906,"call_oi":220,"put_oi":196},{"strike":37450.0,"call_gex_1pct":11412557.79761966,"put_gex_1pct":-8672906.133139342,"net_gex_1pct":2739651.6644803174,"gross_gex_1pct":20085463.930759,"call_oi":54,"put_oi":37},{"strike":37500.0,"call_gex_1pct":150164861.91742334,"put_gex_1pct":-117043609.17569058,"net_gex_1pct":33121252.74173276,"gross_gex_1pct":267208471.0931139,"call_oi":724,"put_oi":505},{"strike":37550.0,"call_gex_1pct":23373369.810578674,"put_gex_1pct":-14963264.284918126,"net_gex_1pct":8410105.525660548,"gross_gex_1pct":38336634.0954968,"call_oi":114,"put_oi":66},{"strike":37600.0,"call_gex_1pct":71766394.2067293,"put_gex_1pct":-69825470.51381372,"net_gex_1pct":1940923.6929155737,"gross_gex_1pct":141591864.72054303,"call_oi":353,"put_oi":303},{"strike":37650.0,"call_gex_1pct":17515920.431621242,"put_gex_1pct":-11679188.477061568,"net_gex_1pct":5836731.9545596745,"gross_gex_1pct":29195108.90868281,"call_oi":90,"put_oi":51},{"strike":37700.0,"call_gex_1pct":51672216.149451315,"put_gex_1pct":-26270340.791345045,"net_gex_1pct":25401875.35810627,"gross_gex_1pct":77942556.94079636,"call_oi":268,"put_oi":121},{"strike":37750.0,"call_gex_1pct":20961015.71474102,"put_gex_1pct":-6974094.432355359,"net_gex_1pct":13986921.282385662,"gross_gex_1pct":27935110.14709638,"call_oi":109,"put_oi":33},{"strike":37800.0,"call_gex_1pct":74934333.74500935,"put_gex_1pct":-32266224.687305782,"net_gex_1pct":42668109.05770357,"gross_gex_1pct":107200558.43231513,"call_oi":397,"put_oi":154},{"strike":37850.0,"call_gex_1pct":16166022.738264425,"put_gex_1pct":-4573488.002280732,"net_gex_1pct":11592534.735983692,"gross_gex_1pct":20739510.740545157,"call_oi":89,"put_oi":23},{"strike":37900.0,"call_gex_1pct":448263193.04877526,"put_gex_1pct":-28391259.793825686,"net_gex_1pct":419871933.25494957,"gross_gex_1pct":476654452.84260094,"call_oi":2532,"put_oi":148},{"strike":37950.0,"call_gex_1pct":18918480.09202432,"put_gex_1pct":-4057048.631955825,"net_gex_1pct":14861431.460068494,"gross_gex_1pct":22975528.723980144,"call_oi":108,"put_oi":22},{"strike":38000.0,"call_gex_1pct":555303418.8259155,"put_gex_1pct":-254852969.25021783,"net_gex_1pct":300450449.57569766,"gross_gex_1pct":810156388.0761333,"call_oi":3287,"put_oi":1460},{"strike":38050.0,"call_gex_1pct":22281093.39951858,"put_gex_1pct":-4265465.607889302,"net_gex_1pct":18015627.791629277,"gross_gex_1pct":26546559.00740788,"call_oi":137,"put_oi":26},{"strike":38100.0,"call_gex_1pct":39236146.54887915,"put_gex_1pct":-14798355.089730075,"net_gex_1pct":24437791.45914907,"gross_gex_1pct":54034501.63860922,"call_oi":250,"put_oi":97},{"strike":38150.0,"call_gex_1pct":17759652.628892355,"put_gex_1pct":-4350773.701544955,"net_gex_1pct":13408878.9273474,"gross_gex_1pct":22110426.33043731,"call_oi":117,"put_oi":30},{"strike":38200.0,"call_gex_1pct":238605158.531373,"put_gex_1pct":-19229035.921432,"net_gex_1pct":219376122.609941,"gross_gex_1pct":257834194.45280498,"call_oi":1634,"put_oi":145},{"strike":38250.0,"call_gex_1pct":11352503.435107138,"put_gex_1pct":-2708108.159147961,"net_gex_1pct":8644395.275959177,"gross_gex_1pct":14060611.5942551,"call_oi":81,"put_oi":23},{"strike":38300.0,"call_gex_1pct":87457276.35687836,"put_gex_1pct":-6385787.8135526925,"net_gex_1pct":81071488.54332566,"gross_gex_1pct":93843064.17043105,"call_oi":652,"put_oi":88},{"strike":38350.0,"call_gex_1pct":56348666.6156217,"put_gex_1pct":-2131552.352466022,"net_gex_1pct":54217114.26315568,"gross_gex_1pct":58480218.968087725,"call_oi":440,"put_oi":31},{"strike":38400.0,"call_gex_1pct":37636918.33739072,"put_gex_1pct":0.0,"net_gex_1pct":37636918.33739072,"gross_gex_1pct":37636918.33739072,"call_oi":308,"put_oi":0},{"strike":38450.0,"call_gex_1pct":15209101.408674756,"put_gex_1pct":0.0,"net_gex_1pct":15209101.408674756,"gross_gex_1pct":15209101.408674756,"call_oi":130,"put_oi":0},{"strike":38500.0,"call_gex_1pct":192532344.91585565,"put_gex_1pct":0.0,"net_gex_1pct":192532344.91585565,"gross_gex_1pct":192532344.91585565,"call_oi":1735,"put_oi":0},{"strike":38550.0,"call_gex_1pct":13928749.469021402,"put_gex_1pct":0.0,"net_gex_1pct":13928749.469021402,"gross_gex_1pct":13928749.469021402,"call_oi":133,"put_oi":0},{"strike":38600.0,"call_gex_1pct":87878722.78479622,"put_gex_1pct":0.0,"net_gex_1pct":87878722.78479622,"gross_gex_1pct":87878722.78479622,"call_oi":877,"put_oi":0},{"strike":38650.0,"call_gex_1pct":14821824.803840753,"put_gex_1pct":0.0,"net_gex_1pct":14821824.803840753,"gross_gex_1pct":14821824.803840753,"call_oi":157,"put_oi":0},{"strike":38700.0,"call_gex_1pct":71230602.83752169,"put_gex_1pct":0.0,"net_gex_1pct":71230602.83752169,"gross_gex_1pct":71230602.83752169,"call_oi":792,"put_oi":0},{"strike":38750.0,"call_gex_1pct":11315273.536690513,"put_gex_1pct":0.0,"net_gex_1pct":11315273.536690513,"gross_gex_1pct":11315273.536690513,"call_oi":133,"put_oi":0},{"strike":38800.0,"call_gex_1pct":39741710.73690308,"put_gex_1pct":0.0,"net_gex_1pct":39741710.73690308,"gross_gex_1pct":39741710.73690308,"call_oi":501,"put_oi":0},{"strike":38850.0,"call_gex_1pct":10606373.127568826,"put_gex_1pct":0.0,"net_gex_1pct":10606373.127568826,"gross_gex_1pct":10606373.127568826,"call_oi":144,"put_oi":0},{"strike":38900.0,"call_gex_1pct":60353568.30400095,"put_gex_1pct":0.0,"net_gex_1pct":60353568.30400095,"gross_gex_1pct":60353568.30400095,"call_oi":861,"put_oi":0},{"strike":38950.0,"call_gex_1pct":9332449.700574264,"put_gex_1pct":0.0,"net_gex_1pct":9332449.700574264,"gross_gex_1pct":9332449.700574264,"call_oi":140,"put_oi":0},{"strike":39000.0,"call_gex_1pct":141894853.2104272,"put_gex_1pct":0.0,"net_gex_1pct":141894853.2104272,"gross_gex_1pct":141894853.2104272,"call_oi":2270,"put_oi":0},{"strike":39050.0,"call_gex_1pct":5454506.409803517,"put_gex_1pct":0.0,"net_gex_1pct":5454506.409803517,"gross_gex_1pct":5454506.409803517,"call_oi":95,"put_oi":0},{"strike":39100.0,"call_gex_1pct":38810804.004897416,"put_gex_1pct":0.0,"net_gex_1pct":38810804.004897416,"gross_gex_1pct":38810804.004897416,"call_oi":704,"put_oi":0},{"strike":39150.0,"call_gex_1pct":9563238.346935323,"put_gex_1pct":0.0,"net_gex_1pct":9563238.346935323,"gross_gex_1pct":9563238.346935323,"call_oi":184,"put_oi":0},{"strike":39200.0,"call_gex_1pct":44087959.12416697,"put_gex_1pct":0.0,"net_gex_1pct":44087959.12416697,"gross_gex_1pct":44087959.12416697,"call_oi":912,"put_oi":0},{"strike":39250.0,"call_gex_1pct":8297350.772406952,"put_gex_1pct":0.0,"net_gex_1pct":8297350.772406952,"gross_gex_1pct":8297350.772406952,"call_oi":179,"put_oi":0},{"strike":39300.0,"call_gex_1pct":23710195.325823992,"put_gex_1pct":0.0,"net_gex_1pct":23710195.325823992,"gross_gex_1pct":23710195.325823992,"call_oi":547,"put_oi":0},{"strike":39350.0,"call_gex_1pct":4928149.1357486425,"put_gex_1pct":0.0,"net_gex_1pct":4928149.1357486425,"gross_gex_1pct":4928149.1357486425,"call_oi":126,"put_oi":0},{"strike":39400.0,"call_gex_1pct":12798669.41008843,"put_gex_1pct":0.0,"net_gex_1pct":12798669.41008843,"gross_gex_1pct":12798669.41008843,"call_oi":337,"put_oi":0},{"strike":39450.0,"call_gex_1pct":2659455.5244556656,"put_gex_1pct":0.0,"net_gex_1pct":2659455.5244556656,"gross_gex_1pct":2659455.5244556656,"call_oi":76,"put_oi":0},{"strike":39500.0,"call_gex_1pct":33805238.06880695,"put_gex_1pct":0.0,"net_gex_1pct":33805238.06880695,"gross_gex_1pct":33805238.06880695,"call_oi":994,"put_oi":0},{"strike":39550.0,"call_gex_1pct":4101515.3830252797,"put_gex_1pct":0.0,"net_gex_1pct":4101515.3830252797,"gross_gex_1pct":4101515.3830252797,"call_oi":132,"put_oi":0},{"strike":39600.0,"call_gex_1pct":15456567.284502411,"put_gex_1pct":0.0,"net_gex_1pct":15456567.284502411,"gross_gex_1pct":15456567.284502411,"call_oi":526,"put_oi":0},{"strike":39650.0,"call_gex_1pct":2163664.357722028,"put_gex_1pct":0.0,"net_gex_1pct":2163664.357722028,"gross_gex_1pct":2163664.357722028,"call_oi":78,"put_oi":0},{"strike":39700.0,"call_gex_1pct":6553526.4061393095,"put_gex_1pct":0.0,"net_gex_1pct":6553526.4061393095,"gross_gex_1pct":6553526.4061393095,"call_oi":248,"put_oi":0},{"strike":39750.0,"call_gex_1pct":1333094.416311321,"put_gex_1pct":0.0,"net_gex_1pct":1333094.416311321,"gross_gex_1pct":1333094.416311321,"call_oi":53,"put_oi":0},{"strike":39800.0,"call_gex_1pct":8587765.766128248,"put_gex_1pct":0.0,"net_gex_1pct":8587765.766128248,"gross_gex_1pct":8587765.766128248,"call_oi":366,"put_oi":0},{"strike":39850.0,"call_gex_1pct":862006.8552354558,"put_gex_1pct":0.0,"net_gex_1pct":862006.8552354558,"gross_gex_1pct":862006.8552354558,"call_oi":39,"put_oi":0},{"strike":39900.0,"call_gex_1pct":3894587.70926483,"put_gex_1pct":0.0,"net_gex_1pct":3894587.70926483,"gross_gex_1pct":3894587.70926483,"call_oi":189,"put_oi":0},{"strike":39950.0,"call_gex_1pct":1922333.1137275442,"put_gex_1pct":0.0,"net_gex_1pct":1922333.1137275442,"gross_gex_1pct":1922333.1137275442,"call_oi":98,"put_oi":0},{"strike":40000.0,"call_gex_1pct":93120047.10385586,"put_gex_1pct":0.0,"net_gex_1pct":93120047.10385586,"gross_gex_1pct":93120047.10385586,"call_oi":4949,"put_oi":0},{"strike":40050.0,"call_gex_1pct":1537734.463627696,"put_gex_1pct":0.0,"net_gex_1pct":1537734.463627696,"gross_gex_1pct":1537734.463627696,"call_oi":86,"put_oi":0},{"strike":40100.0,"call_gex_1pct":4890934.940991229,"put_gex_1pct":0.0,"net_gex_1pct":4890934.940991229,"gross_gex_1pct":4890934.940991229,"call_oi":294,"put_oi":0},{"strike":40150.0,"call_gex_1pct":954727.029005834,"put_gex_1pct":0.0,"net_gex_1pct":954727.029005834,"gross_gex_1pct":954727.029005834,"call_oi":60,"put_oi":0},{"strike":40200.0,"call_gex_1pct":8335170.047794406,"put_gex_1pct":0.0,"net_gex_1pct":8335170.047794406,"gross_gex_1pct":8335170.047794406,"call_oi":548,"put_oi":0},{"strike":40250.0,"call_gex_1pct":573176.4467512186,"put_gex_1pct":0.0,"net_gex_1pct":573176.4467512186,"gross_gex_1pct":573176.4467512186,"call_oi":39,"put_oi":0},{"strike":40300.0,"call_gex_1pct":3368338.4256618875,"put_gex_1pct":0.0,"net_gex_1pct":3368338.4256618875,"gross_gex_1pct":3368338.4256618875,"call_oi":240,"put_oi":0},{"strike":40350.0,"call_gex_1pct":338067.31439354114,"put_gex_1pct":0.0,"net_gex_1pct":338067.31439354114,"gross_gex_1pct":338067.31439354114,"call_oi":27,"put_oi":0},{"strike":40400.0,"call_gex_1pct":3832749.7330876472,"put_gex_1pct":0.0,"net_gex_1pct":3832749.7330876472,"gross_gex_1pct":3832749.7330876472,"call_oi":313,"put_oi":0},{"strike":40450.0,"call_gex_1pct":1255999.694342655,"put_gex_1pct":0.0,"net_gex_1pct":1255999.694342655,"gross_gex_1pct":1255999.694342655,"call_oi":108,"put_oi":0},{"strike":40500.0,"call_gex_1pct":12146481.769260986,"put_gex_1pct":0.0,"net_gex_1pct":12146481.769260986,"gross_gex_1pct":12146481.769260986,"call_oi":1084,"put_oi":0},{"strike":40550.0,"call_gex_1pct":796304.931801977,"put_gex_1pct":0.0,"net_gex_1pct":796304.931801977,"gross_gex_1pct":796304.931801977,"call_oi":75,"put_oi":0},{"strike":40600.0,"call_gex_1pct":2148778.2481140094,"put_gex_1pct":0.0,"net_gex_1pct":2148778.2481140094,"gross_gex_1pct":2148778.2481140094,"call_oi":214,"put_oi":0},{"strike":40650.0,"call_gex_1pct":407420.82501118013,"put_gex_1pct":0.0,"net_gex_1pct":407420.82501118013,"gross_gex_1pct":407420.82501118013,"call_oi":43,"put_oi":0},{"strike":40700.0,"call_gex_1pct":955612.4222962899,"put_gex_1pct":0.0,"net_gex_1pct":955612.4222962899,"gross_gex_1pct":955612.4222962899,"call_oi":105,"put_oi":0},{"strike":40750.0,"call_gex_1pct":1736596.242888012,"put_gex_1pct":0.0,"net_gex_1pct":1736596.242888012,"gross_gex_1pct":1736596.242888012,"call_oi":203,"put_oi":0},{"strike":40800.0,"call_gex_1pct":5550104.422275503,"put_gex_1pct":0.0,"net_gex_1pct":5550104.422275503,"gross_gex_1pct":5550104.422275503,"call_oi":662,"put_oi":0},{"strike":40850.0,"call_gex_1pct":281376.80752397474,"put_gex_1pct":0.0,"net_gex_1pct":281376.80752397474,"gross_gex_1pct":281376.80752397474,"call_oi":35,"put_oi":0},{"strike":40900.0,"call_gex_1pct":439101.41514028603,"put_gex_1pct":0.0,"net_gex_1pct":439101.41514028603,"gross_gex_1pct":439101.41514028603,"call_oi":57,"put_oi":0},{"strike":40950.0,"call_gex_1pct":582643.1128769044,"put_gex_1pct":0.0,"net_gex_1pct":582643.1128769044,"gross_gex_1pct":582643.1128769044,"call_oi":81,"put_oi":0},{"strike":41000.0,"call_gex_1pct":13745169.627959281,"put_gex_1pct":0.0,"net_gex_1pct":13745169.627959281,"gross_gex_1pct":13745169.627959281,"call_oi":1948,"put_oi":0},{"strike":41050.0,"call_gex_1pct":215788.72286334937,"put_gex_1pct":0.0,"net_gex_1pct":215788.72286334937,"gross_gex_1pct":215788.72286334937,"call_oi":32,"put_oi":0},{"strike":41100.0,"call_gex_1pct":2189463.806145614,"put_gex_1pct":0.0,"net_gex_1pct":2189463.806145614,"gross_gex_1pct":2189463.806145614,"call_oi":361,"put_oi":0},{"strike":41150.0,"call_gex_1pct":428614.3452212179,"put_gex_1pct":0.0,"net_gex_1pct":428614.3452212179,"gross_gex_1pct":428614.3452212179,"call_oi":72,"put_oi":0},{"strike":41200.0,"call_gex_1pct":2252018.412824024,"put_gex_1pct":0.0,"net_gex_1pct":2252018.412824024,"gross_gex_1pct":2252018.412824024,"call_oi":398,"put_oi":0},{"strike":41250.0,"call_gex_1pct":284553.5414818118,"put_gex_1pct":0.0,"net_gex_1pct":284553.5414818118,"gross_gex_1pct":284553.5414818118,"call_oi":53,"put_oi":0},{"strike":41300.0,"call_gex_1pct":938592.5271277864,"put_gex_1pct":0.0,"net_gex_1pct":938592.5271277864,"gross_gex_1pct":938592.5271277864,"call_oi":178,"put_oi":0},{"strike":41350.0,"call_gex_1pct":189785.47888836608,"put_gex_1pct":0.0,"net_gex_1pct":189785.47888836608,"gross_gex_1pct":189785.47888836608,"call_oi":38,"put_oi":0},{"strike":41400.0,"call_gex_1pct":412190.96640802117,"put_gex_1pct":0.0,"net_gex_1pct":412190.96640802117,"gross_gex_1pct":412190.96640802117,"call_oi":84,"put_oi":0},{"strike":41450.0,"call_gex_1pct":125378.21694361231,"put_gex_1pct":0.0,"net_gex_1pct":125378.21694361231,"gross_gex_1pct":125378.21694361231,"call_oi":26,"put_oi":0},{"strike":41500.0,"call_gex_1pct":4441254.470778209,"put_gex_1pct":0.0,"net_gex_1pct":4441254.470778209,"gross_gex_1pct":4441254.470778209,"call_oi":937,"put_oi":0},{"strike":41550.0,"call_gex_1pct":149114.27236031552,"put_gex_1pct":0.0,"net_gex_1pct":149114.27236031552,"gross_gex_1pct":149114.27236031552,"call_oi":32,"put_oi":0},{"strike":41600.0,"call_gex_1pct":1017207.0445145747,"put_gex_1pct":0.0,"net_gex_1pct":1017207.0445145747,"gross_gex_1pct":1017207.0445145747,"call_oi":222,"put_oi":0},{"strike":41650.0,"call_gex_1pct":288406.9268009741,"put_gex_1pct":0.0,"net_gex_1pct":288406.9268009741,"gross_gex_1pct":288406.9268009741,"call_oi":64,"put_oi":0},{"strike":41700.0,"call_gex_1pct":639419.0181194019,"put_gex_1pct":0.0,"net_gex_1pct":639419.0181194019,"gross_gex_1pct":639419.0181194019,"call_oi":150,"put_oi":0},{"strike":41750.0,"call_gex_1pct":410993.65205289633,"put_gex_1pct":0.0,"net_gex_1pct":410993.65205289633,"gross_gex_1pct":410993.65205289633,"call_oi":98,"put_oi":0},{"strike":41800.0,"call_gex_1pct":685029.3230259691,"put_gex_1pct":0.0,"net_gex_1pct":685029.3230259691,"gross_gex_1pct":685029.3230259691,"call_oi":166,"put_oi":0},{"strike":41850.0,"call_gex_1pct":52797.354064444975,"put_gex_1pct":0.0,"net_gex_1pct":52797.354064444975,"gross_gex_1pct":52797.354064444975,"call_oi":13,"put_oi":0},{"strike":41900.0,"call_gex_1pct":2262700.7635965487,"put_gex_1pct":0.0,"net_gex_1pct":2262700.7635965487,"gross_gex_1pct":2262700.7635965487,"call_oi":566,"put_oi":0},{"strike":41950.0,"call_gex_1pct":47228.75339728139,"put_gex_1pct":0.0,"net_gex_1pct":47228.75339728139,"gross_gex_1pct":47228.75339728139,"call_oi":12,"put_oi":0},{"strike":42000.0,"call_gex_1pct":7182833.738999457,"put_gex_1pct":0.0,"net_gex_1pct":7182833.738999457,"gross_gex_1pct":7182833.738999457,"call_oi":1933,"put_oi":0},{"strike":42050.0,"call_gex_1pct":745024.3640403567,"put_gex_1pct":0.0,"net_gex_1pct":745024.3640403567,"gross_gex_1pct":745024.3640403567,"call_oi":213,"put_oi":0},{"strike":42100.0,"call_gex_1pct":1676553.4293492325,"put_gex_1pct":0.0,"net_gex_1pct":1676553.4293492325,"gross_gex_1pct":1676553.4293492325,"call_oi":511,"put_oi":0},{"strike":42150.0,"call_gex_1pct":79688.18521654364,"put_gex_1pct":0.0,"net_gex_1pct":79688.18521654364,"gross_gex_1pct":79688.18521654364,"call_oi":26,"put_oi":0},{"strike":42200.0,"call_gex_1pct":1419300.9879588524,"put_gex_1pct":0.0,"net_gex_1pct":1419300.9879588524,"gross_gex_1pct":1419300.9879588524,"call_oi":531,"put_oi":0},{"strike":42250.0,"call_gex_1pct":155369.29598414642,"put_gex_1pct":0.0,"net_gex_1pct":155369.29598414642,"gross_gex_1pct":155369.29598414642,"call_oi":59,"put_oi":0},{"strike":42300.0,"call_gex_1pct":690227.7491712819,"put_gex_1pct":0.0,"net_gex_1pct":690227.7491712819,"gross_gex_1pct":690227.7491712819,"call_oi":266,"put_oi":0},{"strike":42350.0,"call_gex_1pct":95257.7134528064,"put_gex_1pct":0.0,"net_gex_1pct":95257.7134528064,"gross_gex_1pct":95257.7134528064,"call_oi":40,"put_oi":0},{"strike":42400.0,"call_gex_1pct":384936.3788622582,"put_gex_1pct":0.0,"net_gex_1pct":384936.3788622582,"gross_gex_1pct":384936.3788622582,"call_oi":164,"put_oi":0},{"strike":42450.0,"call_gex_1pct":43960.71371734688,"put_gex_1pct":0.0,"net_gex_1pct":43960.71371734688,"gross_gex_1pct":43960.71371734688,"call_oi":19,"put_oi":0},{"strike":42500.0,"call_gex_1pct":3742803.480173336,"put_gex_1pct":0.0,"net_gex_1pct":3742803.480173336,"gross_gex_1pct":3742803.480173336,"call_oi":1778,"put_oi":0},{"strike":42550.0,"call_gex_1pct":639266.6793583297,"put_gex_1pct":0.0,"net_gex_1pct":639266.6793583297,"gross_gex_1pct":639266.6793583297,"call_oi":308,"put_oi":0},{"strike":42600.0,"call_gex_1pct":880083.6013791226,"put_gex_1pct":0.0,"net_gex_1pct":880083.6013791226,"gross_gex_1pct":880083.6013791226,"call_oi":430,"put_oi":0},{"strike":42650.0,"call_gex_1pct":34315.120181088074,"put_gex_1pct":0.0,"net_gex_1pct":34315.120181088074,"gross_gex_1pct":34315.120181088074,"call_oi":17,"put_oi":0},{"strike":42700.0,"call_gex_1pct":274248.08131744614,"put_gex_1pct":0.0,"net_gex_1pct":274248.08131744614,"gross_gex_1pct":274248.08131744614,"call_oi":151,"put_oi":0},{"strike":42750.0,"call_gex_1pct":21499.098431279286,"put_gex_1pct":0.0,"net_gex_1pct":21499.098431279286,"gross_gex_1pct":21499.098431279286,"call_oi":12,"put_oi":0},{"strike":42800.0,"call_gex_1pct":871389.9802074915,"put_gex_1pct":0.0,"net_gex_1pct":871389.9802074915,"gross_gex_1pct":871389.9802074915,"call_oi":493,"put_oi":0},{"strike":42850.0,"call_gex_1pct":33135.93594452943,"put_gex_1pct":0.0,"net_gex_1pct":33135.93594452943,"gross_gex_1pct":33135.93594452943,"call_oi":19,"put_oi":0},{"strike":42900.0,"call_gex_1pct":109776.5752008549,"put_gex_1pct":0.0,"net_gex_1pct":109776.5752008549,"gross_gex_1pct":109776.5752008549,"call_oi":71,"put_oi":0},{"strike":42950.0,"call_gex_1pct":6103.4319521517355,"put_gex_1pct":0.0,"net_gex_1pct":6103.4319521517355,"gross_gex_1pct":6103.4319521517355,"call_oi":4,"put_oi":0},{"strike":43000.0,"call_gex_1pct":3249969.3479272146,"put_gex_1pct":0.0,"net_gex_1pct":3249969.3479272146,"gross_gex_1pct":3249969.3479272146,"call_oi":2158,"put_oi":0},{"strike":43050.0,"call_gex_1pct":222988.707226531,"put_gex_1pct":0.0,"net_gex_1pct":222988.707226531,"gross_gex_1pct":222988.707226531,"call_oi":150,"put_oi":0},{"strike":43100.0,"call_gex_1pct":296453.11550282745,"put_gex_1pct":0.0,"net_gex_1pct":296453.11550282745,"gross_gex_1pct":296453.11550282745,"call_oi":202,"put_oi":0},{"strike":43150.0,"call_gex_1pct":178226.0770390676,"put_gex_1pct":0.0,"net_gex_1pct":178226.0770390676,"gross_gex_1pct":178226.0770390676,"call_oi":123,"put_oi":0},{"strike":43200.0,"call_gex_1pct":190059.85743887068,"put_gex_1pct":0.0,"net_gex_1pct":190059.85743887068,"gross_gex_1pct":190059.85743887068,"call_oi":151,"put_oi":0},{"strike":43250.0,"call_gex_1pct":259772.40631115303,"put_gex_1pct":0.0,"net_gex_1pct":259772.40631115303,"gross_gex_1pct":259772.40631115303,"call_oi":209,"put_oi":0},{"strike":43300.0,"call_gex_1pct":359661.54316752957,"put_gex_1pct":0.0,"net_gex_1pct":359661.54316752957,"gross_gex_1pct":359661.54316752957,"call_oi":293,"put_oi":0},{"strike":43400.0,"call_gex_1pct":285035.4270787726,"put_gex_1pct":0.0,"net_gex_1pct":285035.4270787726,"gross_gex_1pct":285035.4270787726,"call_oi":238,"put_oi":0},{"strike":43500.0,"call_gex_1pct":337825.2687053984,"put_gex_1pct":0.0,"net_gex_1pct":337825.2687053984,"gross_gex_1pct":337825.2687053984,"call_oi":289,"put_oi":0},{"strike":43600.0,"call_gex_1pct":181105.92795131874,"put_gex_1pct":0.0,"net_gex_1pct":181105.92795131874,"gross_gex_1pct":181105.92795131874,"call_oi":186,"put_oi":0},{"strike":43700.0,"call_gex_1pct":204465.10392734775,"put_gex_1pct":0.0,"net_gex_1pct":204465.10392734775,"gross_gex_1pct":204465.10392734775,"call_oi":215,"put_oi":0},{"strike":43800.0,"call_gex_1pct":191412.92070131854,"put_gex_1pct":0.0,"net_gex_1pct":191412.92070131854,"gross_gex_1pct":191412.92070131854,"call_oi":206,"put_oi":0},{"strike":43900.0,"call_gex_1pct":186182.435312638,"put_gex_1pct":0.0,"net_gex_1pct":186182.435312638,"gross_gex_1pct":186182.435312638,"call_oi":205,"put_oi":0},{"strike":44000.0,"call_gex_1pct":1466107.1483958717,"put_gex_1pct":0.0,"net_gex_1pct":1466107.1483958717,"gross_gex_1pct":1466107.1483958717,"call_oi":1651,"put_oi":0},{"strike":44100.0,"call_gex_1pct":107232.25261068551,"put_gex_1pct":0.0,"net_gex_1pct":107232.25261068551,"gross_gex_1pct":107232.25261068551,"call_oi":152,"put_oi":0},{"strike":44200.0,"call_gex_1pct":112497.08902208625,"put_gex_1pct":0.0,"net_gex_1pct":112497.08902208625,"gross_gex_1pct":112497.08902208625,"call_oi":163,"put_oi":0},{"strike":44300.0,"call_gex_1pct":130353.951630059,"put_gex_1pct":0.0,"net_gex_1pct":130353.951630059,"gross_gex_1pct":130353.951630059,"call_oi":193,"put_oi":0},{"strike":44400.0,"call_gex_1pct":179840.0916789432,"put_gex_1pct":0.0,"net_gex_1pct":179840.0916789432,"gross_gex_1pct":179840.0916789432,"call_oi":272,"put_oi":0},{"strike":44500.0,"call_gex_1pct":1168636.196521865,"put_gex_1pct":0.0,"net_gex_1pct":1168636.196521865,"gross_gex_1pct":1168636.196521865,"call_oi":1805,"put_oi":0},{"strike":44600.0,"call_gex_1pct":71028.86917143058,"put_gex_1pct":0.0,"net_gex_1pct":71028.86917143058,"gross_gex_1pct":71028.86917143058,"call_oi":112,"put_oi":0},{"strike":44700.0,"call_gex_1pct":24233.885163419585,"put_gex_1pct":0.0,"net_gex_1pct":24233.885163419585,"gross_gex_1pct":24233.885163419585,"call_oi":39,"put_oi":0},{"strike":44800.0,"call_gex_1pct":48799.2579840733,"put_gex_1pct":0.0,"net_gex_1pct":48799.2579840733,"gross_gex_1pct":48799.2579840733,"call_oi":108,"put_oi":0},{"strike":44900.0,"call_gex_1pct":243597.6332841119,"put_gex_1pct":0.0,"net_gex_1pct":243597.6332841119,"gross_gex_1pct":243597.6332841119,"call_oi":550,"put_oi":0},{"strike":45000.0,"call_gex_1pct":666588.7129660082,"put_gex_1pct":0.0,"net_gex_1pct":666588.7129660082,"gross_gex_1pct":666588.7129660082,"call_oi":1535,"put_oi":0},{"strike":45100.0,"call_gex_1pct":25979.688531030137,"put_gex_1pct":0.0,"net_gex_1pct":25979.688531030137,"gross_gex_1pct":25979.688531030137,"call_oi":61,"put_oi":0},{"strike":45200.0,"call_gex_1pct":17547.708093498084,"put_gex_1pct":0.0,"net_gex_1pct":17547.708093498084,"gross_gex_1pct":17547.708093498084,"call_oi":42,"put_oi":0},{"strike":45300.0,"call_gex_1pct":14758.776165868914,"put_gex_1pct":0.0,"net_gex_1pct":14758.776165868914,"gross_gex_1pct":14758.776165868914,"call_oi":36,"put_oi":0},{"strike":45400.0,"call_gex_1pct":23740.16159932122,"put_gex_1pct":0.0,"net_gex_1pct":23740.16159932122,"gross_gex_1pct":23740.16159932122,"call_oi":59,"put_oi":0},{"strike":45500.0,"call_gex_1pct":54907.895318821706,"put_gex_1pct":0.0,"net_gex_1pct":54907.895318821706,"gross_gex_1pct":54907.895318821706,"call_oi":139,"put_oi":0},{"strike":45600.0,"call_gex_1pct":13964.098157593591,"put_gex_1pct":0.0,"net_gex_1pct":13964.098157593591,"gross_gex_1pct":13964.098157593591,"call_oi":36,"put_oi":0},{"strike":45700.0,"call_gex_1pct":10286.419437032846,"put_gex_1pct":0.0,"net_gex_1pct":10286.419437032846,"gross_gex_1pct":10286.419437032846,"call_oi":27,"put_oi":0},{"strike":45800.0,"call_gex_1pct":24701.98487882936,"put_gex_1pct":0.0,"net_gex_1pct":24701.98487882936,"gross_gex_1pct":24701.98487882936,"call_oi":66,"put_oi":0},{"strike":45900.0,"call_gex_1pct":18756.02057344164,"put_gex_1pct":0.0,"net_gex_1pct":18756.02057344164,"gross_gex_1pct":18756.02057344164,"call_oi":51,"put_oi":0},{"strike":46000.0,"call_gex_1pct":1844831.9394963903,"put_gex_1pct":0.0,"net_gex_1pct":1844831.9394963903,"gross_gex_1pct":1844831.9394963903,"call_oi":5104,"put_oi":0},{"strike":46100.0,"call_gex_1pct":14923.200960272789,"put_gex_1pct":0.0,"net_gex_1pct":14923.200960272789,"gross_gex_1pct":14923.200960272789,"call_oi":42,"put_oi":0},{"strike":46200.0,"call_gex_1pct":15721.018968690692,"put_gex_1pct":0.0,"net_gex_1pct":15721.018968690692,"gross_gex_1pct":15721.018968690692,"call_oi":45,"put_oi":0},{"strike":46300.0,"call_gex_1pct":29203.14126335836,"put_gex_1pct":0.0,"net_gex_1pct":29203.14126335836,"gross_gex_1pct":29203.14126335836,"call_oi":85,"put_oi":0},{"strike":46400.0,"call_gex_1pct":24669.541254969317,"put_gex_1pct":0.0,"net_gex_1pct":24669.541254969317,"gross_gex_1pct":24669.541254969317,"call_oi":73,"put_oi":0},{"strike":46500.0,"call_gex_1pct":232727.17998816507,"put_gex_1pct":0.0,"net_gex_1pct":232727.17998816507,"gross_gex_1pct":232727.17998816507,"call_oi":700,"put_oi":0},{"strike":46600.0,"call_gex_1pct":36967.48321259967,"put_gex_1pct":0.0,"net_gex_1pct":36967.48321259967,"gross_gex_1pct":36967.48321259967,"call_oi":113,"put_oi":0},{"strike":46700.0,"call_gex_1pct":13522.684528195428,"put_gex_1pct":0.0,"net_gex_1pct":13522.684528195428,"gross_gex_1pct":13522.684528195428,"call_oi":42,"put_oi":0},{"strike":46800.0,"call_gex_1pct":34545.41899412909,"put_gex_1pct":0.0,"net_gex_1pct":34545.41899412909,"gross_gex_1pct":34545.41899412909,"call_oi":109,"put_oi":0},{"strike":46900.0,"call_gex_1pct":29018.42287288815,"put_gex_1pct":0.0,"net_gex_1pct":29018.42287288815,"gross_gex_1pct":29018.42287288815,"call_oi":93,"put_oi":0},{"strike":47000.0,"call_gex_1pct":187730.11627902486,"put_gex_1pct":0.0,"net_gex_1pct":187730.11627902486,"gross_gex_1pct":187730.11627902486,"call_oi":611,"put_oi":0},{"strike":47100.0,"call_gex_1pct":3933.7925616827824,"put_gex_1pct":0.0,"net_gex_1pct":3933.7925616827824,"gross_gex_1pct":3933.7925616827824,"call_oi":13,"put_oi":0},{"strike":47200.0,"call_gex_1pct":17884.085256019425,"put_gex_1pct":0.0,"net_gex_1pct":17884.085256019425,"gross_gex_1pct":17884.085256019425,"call_oi":60,"put_oi":0},{"strike":47300.0,"call_gex_1pct":3817.4802940742497,"put_gex_1pct":0.0,"net_gex_1pct":3817.4802940742497,"gross_gex_1pct":3817.4802940742497,"call_oi":13,"put_oi":0},{"strike":47400.0,"call_gex_1pct":28934.80978510706,"put_gex_1pct":0.0,"net_gex_1pct":28934.80978510706,"gross_gex_1pct":28934.80978510706,"call_oi":100,"put_oi":0},{"strike":47500.0,"call_gex_1pct":45624.2419542278,"put_gex_1pct":0.0,"net_gex_1pct":45624.2419542278,"gross_gex_1pct":45624.2419542278,"call_oi":160,"put_oi":0},{"strike":47600.0,"call_gex_1pct":17706.708551428495,"put_gex_1pct":0.0,"net_gex_1pct":17706.708551428495,"gross_gex_1pct":17706.708551428495,"call_oi":63,"put_oi":0},{"strike":47700.0,"call_gex_1pct":15792.796932565303,"put_gex_1pct":0.0,"net_gex_1pct":15792.796932565303,"gross_gex_1pct":15792.796932565303,"call_oi":57,"put_oi":0},{"strike":47800.0,"call_gex_1pct":7921.969441267848,"put_gex_1pct":0.0,"net_gex_1pct":7921.969441267848,"gross_gex_1pct":7921.969441267848,"call_oi":29,"put_oi":0},{"strike":47900.0,"call_gex_1pct":57645.14992734075,"put_gex_1pct":0.0,"net_gex_1pct":57645.14992734075,"gross_gex_1pct":57645.14992734075,"call_oi":214,"put_oi":0},{"strike":48000.0,"call_gex_1pct":217309.06259845477,"put_gex_1pct":0.0,"net_gex_1pct":217309.06259845477,"gross_gex_1pct":217309.06259845477,"call_oi":818,"put_oi":0},{"strike":48100.0,"call_gex_1pct":5764.787687300825,"put_gex_1pct":0.0,"net_gex_1pct":5764.787687300825,"gross_gex_1pct":5764.787687300825,"call_oi":22,"put_oi":0},{"strike":48200.0,"call_gex_1pct":23523.264610326933,"put_gex_1pct":0.0,"net_gex_1pct":23523.264610326933,"gross_gex_1pct":23523.264610326933,"call_oi":91,"put_oi":0},{"strike":48300.0,"call_gex_1pct":16832.7119785014,"put_gex_1pct":0.0,"net_gex_1pct":16832.7119785014,"gross_gex_1pct":16832.7119785014,"call_oi":66,"put_oi":0},{"strike":48400.0,"call_gex_1pct":15603.180993852478,"put_gex_1pct":0.0,"net_gex_1pct":15603.180993852478,"gross_gex_1pct":15603.180993852478,"call_oi":62,"put_oi":0},{"strike":48500.0,"call_gex_1pct":330821.1815826457,"put_gex_1pct":0.0,"net_gex_1pct":330821.1815826457,"gross_gex_1pct":330821.1815826457,"call_oi":1332,"put_oi":0},{"strike":48600.0,"call_gex_1pct":10295.829369194591,"put_gex_1pct":0.0,"net_gex_1pct":10295.829369194591,"gross_gex_1pct":10295.829369194591,"call_oi":42,"put_oi":0},{"strike":48700.0,"call_gex_1pct":7743.536621281798,"put_gex_1pct":0.0,"net_gex_1pct":7743.536621281798,"gross_gex_1pct":7743.536621281798,"call_oi":32,"put_oi":0},{"strike":48800.0,"call_gex_1pct":14811.936058603793,"put_gex_1pct":0.0,"net_gex_1pct":14811.936058603793,"gross_gex_1pct":14811.936058603793,"call_oi":62,"put_oi":0},{"strike":48900.0,"call_gex_1pct":3066.5267927661057,"put_gex_1pct":0.0,"net_gex_1pct":3066.5267927661057,"gross_gex_1pct":3066.5267927661057,"call_oi":13,"put_oi":0},{"strike":49000.0,"call_gex_1pct":640576.488367123,"put_gex_1pct":0.0,"net_gex_1pct":640576.488367123,"gross_gex_1pct":640576.488367123,"call_oi":2750,"put_oi":0},{"strike":49100.0,"call_gex_1pct":2530.5598900808477,"put_gex_1pct":0.0,"net_gex_1pct":2530.5598900808477,"gross_gex_1pct":2530.5598900808477,"call_oi":11,"put_oi":0},{"strike":49200.0,"call_gex_1pct":9543.523660753419,"put_gex_1pct":0.0,"net_gex_1pct":9543.523660753419,"gross_gex_1pct":9543.523660753419,"call_oi":42,"put_oi":0},{"strike":49300.0,"call_gex_1pct":2244.6263592710625,"put_gex_1pct":0.0,"net_gex_1pct":2244.6263592710625,"gross_gex_1pct":2244.6263592710625,"call_oi":10,"put_oi":0},{"strike":49400.0,"call_gex_1pct":6209.189871414011,"put_gex_1pct":0.0,"net_gex_1pct":6209.189871414011,"gross_gex_1pct":6209.189871414011,"call_oi":28,"put_oi":0},{"strike":49500.0,"call_gex_1pct":11612.697015936687,"put_gex_1pct":0.0,"net_gex_1pct":11612.697015936687,"gross_gex_1pct":11612.697015936687,"call_oi":53,"put_oi":0},{"strike":49600.0,"call_gex_1pct":3680.723199643839,"put_gex_1pct":0.0,"net_gex_1pct":3680.723199643839,"gross_gex_1pct":3680.723199643839,"call_oi":17,"put_oi":0},{"strike":49700.0,"call_gex_1pct":4065.4702968176375,"put_gex_1pct":0.0,"net_gex_1pct":4065.4702968176375,"gross_gex_1pct":4065.4702968176375,"call_oi":19,"put_oi":0},{"strike":49800.0,"call_gex_1pct":20090.879953233143,"put_gex_1pct":0.0,"net_gex_1pct":20090.879953233143,"gross_gex_1pct":20090.879953233143,"call_oi":95,"put_oi":0},{"strike":49900.0,"call_gex_1pct":27384.78282236747,"put_gex_1pct":0.0,"net_gex_1pct":27384.78282236747,"gross_gex_1pct":27384.78282236747,"call_oi":131,"put_oi":0},{"strike":50000.0,"call_gex_1pct":571192.4853400318,"put_gex_1pct":0.0,"net_gex_1pct":571192.4853400318,"gross_gex_1pct":571192.4853400318,"call_oi":2764,"put_oi":0},{"strike":50100.0,"call_gex_1pct":10624.22685357914,"put_gex_1pct":0.0,"net_gex_1pct":10624.22685357914,"gross_gex_1pct":10624.22685357914,"call_oi":52,"put_oi":0},{"strike":50200.0,"call_gex_1pct":3232.257520832477,"put_gex_1pct":0.0,"net_gex_1pct":3232.257520832477,"gross_gex_1pct":3232.257520832477,"call_oi":16,"put_oi":0},{"strike":50300.0,"call_gex_1pct":7790.840984111343,"put_gex_1pct":0.0,"net_gex_1pct":7790.840984111343,"gross_gex_1pct":7790.840984111343,"call_oi":39,"put_oi":0},{"strike":50400.0,"call_gex_1pct":10273.016359173324,"put_gex_1pct":0.0,"net_gex_1pct":10273.016359173324,"gross_gex_1pct":10273.016359173324,"call_oi":52,"put_oi":0},{"strike":50500.0,"call_gex_1pct":20907.101772030142,"put_gex_1pct":0.0,"net_gex_1pct":20907.101772030142,"gross_gex_1pct":20907.101772030142,"call_oi":107,"put_oi":0},{"strike":50600.0,"call_gex_1pct":3865.408313757315,"put_gex_1pct":0.0,"net_gex_1pct":3865.408313757315,"gross_gex_1pct":3865.408313757315,"call_oi":20,"put_oi":0},{"strike":50700.0,"call_gex_1pct":4014.942301945481,"put_gex_1pct":0.0,"net_gex_1pct":4014.942301945481,"gross_gex_1pct":4014.942301945481,"call_oi":21,"put_oi":0},{"strike":50800.0,"call_gex_1pct":2458.876534335626,"put_gex_1pct":0.0,"net_gex_1pct":2458.876534335626,"gross_gex_1pct":2458.876534335626,"call_oi":13,"put_oi":0},{"strike":50900.0,"call_gex_1pct":4117.063435907018,"put_gex_1pct":0.0,"net_gex_1pct":4117.063435907018,"gross_gex_1pct":4117.063435907018,"call_oi":22,"put_oi":0},{"strike":51000.0,"call_gex_1pct":26294.342881790606,"put_gex_1pct":0.0,"net_gex_1pct":26294.342881790606,"gross_gex_1pct":26294.342881790606,"call_oi":142,"put_oi":0},{"strike":51100.0,"call_gex_1pct":2382.1191135155314,"put_gex_1pct":0.0,"net_gex_1pct":2382.1191135155314,"gross_gex_1pct":2382.1191135155314,"call_oi":13,"put_oi":0},{"strike":51200.0,"call_gex_1pct":2357.4697358737944,"put_gex_1pct":0.0,"net_gex_1pct":2357.4697358737944,"gross_gex_1pct":2357.4697358737944,"call_oi":13,"put_oi":0},{"strike":51300.0,"call_gex_1pct":1794.8221065507169,"put_gex_1pct":0.0,"net_gex_1pct":1794.8221065507169,"gross_gex_1pct":1794.8221065507169,"call_oi":10,"put_oi":0},{"strike":51400.0,"call_gex_1pct":4619.009594736541,"put_gex_1pct":0.0,"net_gex_1pct":4619.009594736541,"gross_gex_1pct":4619.009594736541,"call_oi":26,"put_oi":0},{"strike":51500.0,"call_gex_1pct":5627.487880892548,"put_gex_1pct":0.0,"net_gex_1pct":5627.487880892548,"gross_gex_1pct":5627.487880892548,"call_oi":32,"put_oi":0},{"strike":51600.0,"call_gex_1pct":1566.8616390004938,"put_gex_1pct":0.0,"net_gex_1pct":1566.8616390004938,"gross_gex_1pct":1566.8616390004938,"call_oi":9,"put_oi":0},{"strike":51700.0,"call_gex_1pct":6894.545956256825,"put_gex_1pct":0.0,"net_gex_1pct":6894.545956256825,"gross_gex_1pct":6894.545956256825,"call_oi":40,"put_oi":0},{"strike":51800.0,"call_gex_1pct":3242.577323573645,"put_gex_1pct":0.0,"net_gex_1pct":3242.577323573645,"gross_gex_1pct":3242.577323573645,"call_oi":19,"put_oi":0},{"strike":51900.0,"call_gex_1pct":1182.9295970509868,"put_gex_1pct":0.0,"net_gex_1pct":1182.9295970509868,"gross_gex_1pct":1182.9295970509868,"call_oi":7,"put_oi":0},{"strike":52000.0,"call_gex_1pct":180399.9197332641,"put_gex_1pct":0.0,"net_gex_1pct":180399.9197332641,"gross_gex_1pct":180399.9197332641,"call_oi":1078,"put_oi":0},{"strike":52100.0,"call_gex_1pct":3977.5688034501427,"put_gex_1pct":0.0,"net_gex_1pct":3977.5688034501427,"gross_gex_1pct":3977.5688034501427,"call_oi":24,"put_oi":0},{"strike":52200.0,"call_gex_1pct":1641.447746492578,"put_gex_1pct":0.0,"net_gex_1pct":1641.447746492578,"gross_gex_1pct":1641.447746492578,"call_oi":10,"put_oi":0},{"strike":52300.0,"call_gex_1pct":2276.182063436235,"put_gex_1pct":0.0,"net_gex_1pct":2276.182063436235,"gross_gex_1pct":2276.182063436235,"call_oi":14,"put_oi":0},{"strike":52400.0,"call_gex_1pct":7891.468319967465,"put_gex_1pct":0.0,"net_gex_1pct":7891.468319967465,"gross_gex_1pct":7891.468319967465,"call_oi":49,"put_oi":0},{"strike":52500.0,"call_gex_1pct":42916.79290204319,"put_gex_1pct":0.0,"net_gex_1pct":42916.79290204319,"gross_gex_1pct":42916.79290204319,"call_oi":269,"put_oi":0},{"strike":52600.0,"call_gex_1pct":7586.815538744987,"put_gex_1pct":0.0,"net_gex_1pct":7586.815538744987,"gross_gex_1pct":7586.815538744987,"call_oi":48,"put_oi":0},{"strike":52700.0,"call_gex_1pct":7203.59181411664,"put_gex_1pct":0.0,"net_gex_1pct":7203.59181411664,"gross_gex_1pct":7203.59181411664,"call_oi":46,"put_oi":0},{"strike":52800.0,"call_gex_1pct":6982.42109387183,"put_gex_1pct":0.0,"net_gex_1pct":6982.42109387183,"gross_gex_1pct":6982.42109387183,"call_oi":45,"put_oi":0},{"strike":52900.0,"call_gex_1pct":6457.642135180002,"put_gex_1pct":0.0,"net_gex_1pct":6457.642135180002,"gross_gex_1pct":6457.642135180002,"call_oi":42,"put_oi":0},{"strike":53000.0,"call_gex_1pct":205692.35105338396,"put_gex_1pct":0.0,"net_gex_1pct":205692.35105338396,"gross_gex_1pct":205692.35105338396,"call_oi":1350,"put_oi":0},{"strike":53100.0,"call_gex_1pct":5284.9425642025135,"put_gex_1pct":0.0,"net_gex_1pct":5284.9425642025135,"gross_gex_1pct":5284.9425642025135,"call_oi":35,"put_oi":0},{"strike":53200.0,"call_gex_1pct":8530.269294281574,"put_gex_1pct":0.0,"net_gex_1pct":8530.269294281574,"gross_gex_1pct":8530.269294281574,"call_oi":57,"put_oi":0},{"strike":53300.0,"call_gex_1pct":2224.9602486568183,"put_gex_1pct":0.0,"net_gex_1pct":2224.9602486568183,"gross_gex_1pct":2224.9602486568183,"call_oi":15,"put_oi":0},{"strike":53400.0,"call_gex_1pct":2058.3975238153503,"put_gex_1pct":0.0,"net_gex_1pct":2058.3975238153503,"gross_gex_1pct":2058.3975238153503,"call_oi":14,"put_oi":0},{"strike":53500.0,"call_gex_1pct":2623.4373992437568,"put_gex_1pct":0.0,"net_gex_1pct":2623.4373992437568,"gross_gex_1pct":2623.4373992437568,"call_oi":18,"put_oi":0},{"strike":53600.0,"call_gex_1pct":1878.3000589392718,"put_gex_1pct":0.0,"net_gex_1pct":1878.3000589392718,"gross_gex_1pct":1878.3000589392718,"call_oi":13,"put_oi":0},{"strike":53700.0,"call_gex_1pct":840.358985533864,"put_gex_1pct":0.0,"net_gex_1pct":840.358985533864,"gross_gex_1pct":840.358985533864,"call_oi":10,"put_oi":0},{"strike":53800.0,"call_gex_1pct":1083.0379343412628,"put_gex_1pct":0.0,"net_gex_1pct":1083.0379343412628,"gross_gex_1pct":1083.0379343412628,"call_oi":13,"put_oi":0},{"strike":53900.0,"call_gex_1pct":825.9647986972728,"put_gex_1pct":0.0,"net_gex_1pct":825.9647986972728,"gross_gex_1pct":825.9647986972728,"call_oi":10,"put_oi":0},{"strike":54000.0,"call_gex_1pct":30136.72264020329,"put_gex_1pct":0.0,"net_gex_1pct":30136.72264020329,"gross_gex_1pct":30136.72264020329,"call_oi":368,"put_oi":0},{"strike":54100.0,"call_gex_1pct":649.6059381413118,"put_gex_1pct":0.0,"net_gex_1pct":649.6059381413118,"gross_gex_1pct":649.6059381413118,"call_oi":8,"put_oi":0},{"strike":54200.0,"call_gex_1pct":1368.8174961729067,"put_gex_1pct":0.0,"net_gex_1pct":1368.8174961729067,"gross_gex_1pct":1368.8174961729067,"call_oi":17,"put_oi":0},{"strike":54300.0,"call_gex_1pct":239.54054938527716,"put_gex_1pct":0.0,"net_gex_1pct":239.54054938527716,"gross_gex_1pct":239.54054938527716,"call_oi":3,"put_oi":0},{"strike":54400.0,"call_gex_1pct":554.2953403710317,"put_gex_1pct":0.0,"net_gex_1pct":554.2953403710317,"gross_gex_1pct":554.2953403710317,"call_oi":7,"put_oi":0},{"strike":54500.0,"call_gex_1pct":1020.9298339811285,"put_gex_1pct":0.0,"net_gex_1pct":1020.9298339811285,"gross_gex_1pct":1020.9298339811285,"call_oi":13,"put_oi":0},{"strike":54600.0,"call_gex_1pct":778.9069332548976,"put_gex_1pct":0.0,"net_gex_1pct":778.9069332548976,"gross_gex_1pct":778.9069332548976,"call_oi":10,"put_oi":0},{"strike":54700.0,"call_gex_1pct":231.77321530748463,"put_gex_1pct":0.0,"net_gex_1pct":231.77321530748463,"gross_gex_1pct":231.77321530748463,"call_oi":3,"put_oi":0},{"strike":54800.0,"call_gex_1pct":229.9020208612422,"put_gex_1pct":0.0,"net_gex_1pct":229.9020208612422,"gross_gex_1pct":229.9020208612422,"call_oi":3,"put_oi":0},{"strike":54900.0,"call_gex_1pct":304.0772454353762,"put_gex_1pct":0.0,"net_gex_1pct":304.0772454353762,"gross_gex_1pct":304.0772454353762,"call_oi":4,"put_oi":0},{"strike":55000.0,"call_gex_1pct":14856.453392146295,"put_gex_1pct":0.0,"net_gex_1pct":14856.453392146295,"gross_gex_1pct":14856.453392146295,"call_oi":197,"put_oi":0},{"strike":55100.0,"call_gex_1pct":748.1630189871845,"put_gex_1pct":0.0,"net_gex_1pct":748.1630189871845,"gross_gex_1pct":748.1630189871845,"call_oi":10,"put_oi":0},{"strike":55200.0,"call_gex_1pct":296.9105466865018,"put_gex_1pct":0.0,"net_gex_1pct":296.9105466865018,"gross_gex_1pct":296.9105466865018,"call_oi":4,"put_oi":0},{"strike":55300.0,"call_gex_1pct":736.4730432290334,"put_gex_1pct":0.0,"net_gex_1pct":736.4730432290334,"gross_gex_1pct":736.4730432290334,"call_oi":10,"put_oi":0},{"strike":55400.0,"call_gex_1pct":1096.1271022034236,"put_gex_1pct":0.0,"net_gex_1pct":1096.1271022034236,"gross_gex_1pct":1096.1271022034236,"call_oi":15,"put_oi":0},{"strike":55500.0,"call_gex_1pct":507.576885113744,"put_gex_1pct":0.0,"net_gex_1pct":507.576885113744,"gross_gex_1pct":507.576885113744,"call_oi":7,"put_oi":0},{"strike":55600.0,"call_gex_1pct":431.7280686188919,"put_gex_1pct":0.0,"net_gex_1pct":431.7280686188919,"gross_gex_1pct":431.7280686188919,"call_oi":6,"put_oi":0},{"strike":55700.0,"call_gex_1pct":214.21821315567593,"put_gex_1pct":0.0,"net_gex_1pct":214.21821315567593,"gross_gex_1pct":214.21821315567593,"call_oi":3,"put_oi":0},{"strike":55800.0,"call_gex_1pct":992.1101901964222,"put_gex_1pct":0.0,"net_gex_1pct":992.1101901964222,"gross_gex_1pct":992.1101901964222,"call_oi":14,"put_oi":0},{"strike":55900.0,"call_gex_1pct":1125.3017681643823,"put_gex_1pct":0.0,"net_gex_1pct":1125.3017681643823,"gross_gex_1pct":1125.3017681643823,"call_oi":16,"put_oi":0},{"strike":56000.0,"call_gex_1pct":1884.7341953515577,"put_gex_1pct":0.0,"net_gex_1pct":1884.7341953515577,"gross_gex_1pct":1884.7341953515577,"call_oi":27,"put_oi":0},{"strike":56100.0,"call_gex_1pct":277.1428178986259,"put_gex_1pct":0.0,"net_gex_1pct":277.1428178986259,"gross_gex_1pct":277.1428178986259,"call_oi":4,"put_oi":0},{"strike":56200.0,"call_gex_1pct":343.86714258047664,"put_gex_1pct":0.0,"net_gex_1pct":343.86714258047664,"gross_gex_1pct":343.86714258047664,"call_oi":5,"put_oi":0},{"strike":56400.0,"call_gex_1pct":67.76932276050036,"put_gex_1pct":0.0,"net_gex_1pct":67.76932276050036,"gross_gex_1pct":67.76932276050036,"call_oi":1,"put_oi":0},{"strike":56500.0,"call_gex_1pct":13926.38851571709,"put_gex_1pct":0.0,"net_gex_1pct":13926.38851571709,"gross_gex_1pct":13926.38851571709,"call_oi":207,"put_oi":0},{"strike":56600.0,"call_gex_1pct":15228.493398436325,"put_gex_1pct":0.0,"net_gex_1pct":15228.493398436325,"gross_gex_1pct":15228.493398436325,"call_oi":228,"put_oi":0},{"strike":56700.0,"call_gex_1pct":13328.792159110846,"put_gex_1pct":0.0,"net_gex_1pct":13328.792159110846,"gross_gex_1pct":13328.792159110846,"call_oi":201,"put_oi":0},{"strike":56800.0,"call_gex_1pct":26401.601728693848,"put_gex_1pct":0.0,"net_gex_1pct":26401.601728693848,"gross_gex_1pct":26401.601728693848,"call_oi":401,"put_oi":0},{"strike":56900.0,"call_gex_1pct":13139.881501903023,"put_gex_1pct":0.0,"net_gex_1pct":13139.881501903023,"gross_gex_1pct":13139.881501903023,"call_oi":201,"put_oi":0},{"strike":57000.0,"call_gex_1pct":36285.642788458725,"put_gex_1pct":0.0,"net_gex_1pct":36285.642788458725,"gross_gex_1pct":36285.642788458725,"call_oi":559,"put_oi":0},{"strike":57100.0,"call_gex_1pct":29070.006015565996,"put_gex_1pct":0.0,"net_gex_1pct":29070.006015565996,"gross_gex_1pct":29070.006015565996,"call_oi":451,"put_oi":0},{"strike":57200.0,"call_gex_1pct":32899.93389270052,"put_gex_1pct":0.0,"net_gex_1pct":32899.93389270052,"gross_gex_1pct":32899.93389270052,"call_oi":514,"put_oi":0},{"strike":57300.0,"call_gex_1pct":30510.83178516294,"put_gex_1pct":0.0,"net_gex_1pct":30510.83178516294,"gross_gex_1pct":30510.83178516294,"call_oi":480,"put_oi":0},{"strike":57400.0,"call_gex_1pct":107125.522637374,"put_gex_1pct":0.0,"net_gex_1pct":107125.522637374,"gross_gex_1pct":107125.522637374,"call_oi":1697,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 37,000 | TAIFEX Proxy |
| 對應到期月份 | 202612 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-11→2026-12-14) | -900 | TAIFEX Proxy snapshots (2026-12-11) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 77,435 | 72,192 | +5,243 | 54,647 | 54,194 | +453 | +4,790 | TAIFEX Proxy |
| 投信 | 0 | 5,094 | -5,094 | 0 | 0 | +0 | -5,094 | TAIFEX Proxy |
| 自營商 | 57,972 | 50,709 | +7,263 | 24,118 | 25,827 | -1,709 | +8,972 | TAIFEX Proxy |
| 三大法人合計 | 135,407 | 127,995 | +7,412 | 78,765 | 80,021 | -1,256 | +8,668 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 12.27 | 10.48 | +1.78 | 6.38 | 6.30 | +0.08 | +1.70 | TAIFEX Proxy |
| 投信 | 0.00 | 2.14 | -2.14 | 0.00 | 0.00 | +0 | -2.14 | TAIFEX Proxy |
| 自營商 | 7.99 | 6.27 | +1.72 | 2.55 | 2.63 | -0.08 | +1.80 | TAIFEX Proxy |
| 三大法人合計 | 20.26 | 18.89 | +1.36 | 8.93 | 8.93 | -0.00 | +1.36 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 54,298 | TAIFEX Proxy |
| 買權空方 OI | 66,696 | TAIFEX Proxy |
| 買權多空淨 OI | -12,398 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-11→2026-12-14) | -1,844 | TAIFEX Proxy snapshots (2026-12-11) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 41,416 | TAIFEX Proxy |
| 賣權空方 OI | 30,876 | TAIFEX Proxy |
| 賣權多空淨 OI | +10,540 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-11→2026-12-14) | +6,322 | TAIFEX Proxy snapshots (2026-12-11) |
- 資料日期：買權 2026-12-14／賣權 2026-12-14 (TypeOfTraders=0 全部交易人；契約月份 202612)

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | -2,377 | — | 歷史快照／比較資料不可用 |
| 買權前十大 | -1,844 | 2026-12-11→2026-12-14 | TAIFEX Proxy snapshots (2026-12-11) |
| 賣權前十大 | +6,322 | 2026-12-11→2026-12-14 | TAIFEX Proxy snapshots (2026-12-11) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-14；本次報告產製時間：2026-12-15 09:04:44；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-14`；collection_status `partial`；coverage.complete `false`
- Worker KV Bundle：available `top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `top10fut`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-11`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-11）：日期 `2026-12-11`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `無`
- 部分取得欄位 (0)：無
- 註記：同 T0 穩定：56 格新舊皆有值，沿用前版（不再靜默覆寫）；涉及資料列：二、重要市場／1. 美股指數／S&P 500、二、重要市場／1. 美股指數／Nasdaq Composite、二、重要市場／1. 美股指數／Nasdaq 100、二、重要市場／1. 美股指數／Dow Jones、二、重要市場／1. 美股指數／費城半導體 SOX、二、重要市場／1. 美股指數／VIX、二、重要市場／2. 亞洲主要指數／日經225、二、重要市場／2. 亞洲主要指數／韓國KOSPI、二、重要市場／2. 亞洲主要指數／香港恆生、二、重要市場／2. 亞洲主要指數／上海綜合、二、重要市場／2. 亞洲主要指數／深圳成分、二、重要市場／3. 美股指數期貨／S&P500期貨、二、重要市場／3. 美股指數期貨／Nasdaq100期貨、二、重要市場／3. 美股指數期貨／道瓊期貨、二、重要市場／3. 美股指數期貨／Russell2000期貨、二、重要市場／4. 美國國債殖利率／美國 10 年期殖利率、二、重要市場／4. 美國國債殖利率／美國 30 年期殖利率、二、重要市場／5. 主要匯率／USD/TWD、二、重要市場／5. 主要匯率／DXY美元指數、二、重要市場／5. 主要匯率／USD/JPY、二、重要市場／5. 主要匯率／USD/KRW、二、重要市場／6. 台灣相關ADR／台積電ADR、二、重要市場／6. 台灣相關ADR／聯電ADR、二、重要市場／6. 台灣相關ADR／日月光ADR、二、重要市場／7. 原油黃金Bitcoin／WTI原油期貨、二、重要市場／7. 原油黃金Bitcoin／黃金期貨、四、選擇權／17．選擇權前十大／大戶流向（全日；前十大無日夜拆分）／期貨前十大
- 未取得欄位 (0)：無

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-14；估值 1253 檔；4 檔採最近有效收盤價（價格日期 20261209 至 20261214）；Blave 同 T0 交叉驗證 149.5200%；差異 0.027 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；4 檔採最近有效收盤價（價格日期 20261209 至 20261214）。Blave 同 T0 交叉驗證 149.5200%；差異 0.027 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- 註記：上櫃借券賣出由 TPEx OpenAPI tpex_margin_sbl 備援補齊 (S47 未取得)
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-14 與預期夜盤交易日 2026-12-15 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 OI 前日變化採共同有效合約計算：主力=202612; 共同合約=708; 本日有效/識別合約=744/744（覆蓋率 95.2%，OI 缺值/無效 0）；前日有效/識別合約=708/708（覆蓋率 100.0%，OI 缺值/無效 0）；僅本日/僅前日有效合約=36 / 0，未補零
- TAIFEX 註記：主力到期月份已由 202612F2 換至 202612；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +249.1 | -91,932 | +3,451 | -199 | +5,243 | +453 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
| 投信 | -20.8 | +97,075 | +2,340 | +0 | -5,094 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | +1.5 | -2,235 | -2,608 | +101 | +7,263 | -1,709 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
