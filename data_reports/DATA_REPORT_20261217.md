# DATA_REPORT_20261217

- 報告日期：`2026-12-18`
- T0 交易日期：`2026-12-17`
- 首次資料產出時間：`2026-12-18 08:29:16`
- 本次更新開始時間：`2026-12-18 10:34:00`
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
| 加權指數 | 38,267.23 | 點 | twse-proxy |
| 開盤 | 37,487.85 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 38,411.45 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 37,487.85 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 38,267.23 | 點 | twse-proxy |
| 漲跌點數 | 1,400.71 | 點 | twse-proxy |
| 漲跌幅 | +3.80 | % | twse-proxy |
| 成交金額 | 7,648.7 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 841 | twse-proxy |
| 下跌家數 | 189 | twse-proxy |
| 平盤家數 | 48 | twse-proxy |
| 漲停家數 | 66 | twse-proxy |
| 跌停家數 | 2 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 705 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 119 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 52 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 56 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 0 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | -96.2 | 億元 | twse-proxy /institutional |
| 投信 | +195.1 | 億元 | twse-proxy /institutional |
| 自營商 | +56.9 | 億元 | twse-proxy /institutional |
| 三大法人合計 | +155.8 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-17；估值 1252 檔；6 檔採最近有效收盤價（價格日期 20261209 至 20261217）；Blave 同 T0 交叉驗證 160.5910%；差異 0.029 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,537.2 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +61.6 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 212,347 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 19,536 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 160.62 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-17；估值 1252 檔；6 檔採最近有效收盤價（價格日期 20261209 至 20261217）；Blave 同 T0 交叉驗證 160.5910%；差異 0.029 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,404,126 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,433,876.546 | 1,990,308.759 | 19,424,185.305 | 張 |
| 借券賣出增減 | +20,710.836 | -6,103.086 | +14,607.75 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261217`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-18T10:34:15+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261217`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-18T10:34:33+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 7,648.7 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,351.5 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 9,000.1 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,196.60 | 222.52 | +3.19 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 24,420.18 | 971.68 | +4.14 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,406.29 | 1,153.62 | +4.39 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 48,973.79 | 1,057.37 | +2.21 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 10,180.03 | 810.10 | +8.65 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 20.38 | -3.39 | -14.26 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 59,765.96 | 1,732.85 | +2.99 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | Asia/Tokyo | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 韓國KOSPI | ^KS11 | 5,153.66 | 113.97 | +2.26 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | Asia/Seoul | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 香港恆生 | ^HSI | 21,872.67 | -84.14 | -0.38 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 上海綜合 | 000001.SS | 3,616.04 | -6.10 | -0.17 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | Asia/Shanghai | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 深圳成分 | 399001.SZ | 10,813.23 | 7.04 | +0.07 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | Asia/Shanghai | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,222.00 | 249.75 | +3.58 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 27,405.75 | 1,156.75 | +4.41 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 49,257.00 | 1,321.00 | +2.76 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,681.10 | 74.10 | +2.84 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.81 | 0.10 | 17-DEC-26 | 2026-12-18T02:34:05+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.97 | 0.08 | 2026-12-17 | 2026-12-18T02:34:05+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.41 | 0.08 | 17-DEC-26 | 2026-12-18T02:34:05+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.36 | 0.07 | 2026-12-17 | 2026-12-18T02:34:05+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.09 | 0.02 | +0.07 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 105.94 | -0.68 | -0.64 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.18 | -0.96 | -0.59 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,341.02 | -12.18 | -0.90 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 357.07 | 23.67 | +7.10 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 13.68 | 0.93 | +7.29 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 33.84 | 2.72 | +8.74 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 80.63 | 2.29 | +2.92 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,713.50 | 74.70 | +2.05 | 2026-12-17 | 2026-12-18T02:34:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 44,417.54 | 429.00 | +0.98 | 2026-12-18 | 2026-12-18T02:34:03+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：00919僅花3天填息 162萬人息利雙收
  - 來源：Yahoo 台股；發布時間：2026-12-18T01:48:11Z；台北時間：2026-12-18 09:48
  - 摘要：受到前一交易日美國科技股大漲、延續反彈氣勢下，台股於今（18）日開盤便直衝39,000點，最高一度來到39,409點，台股ETF表現亦多走揚，其中16日才進行除息的國民台股高息ETF群益台灣精選高息（00919）也於早盤上揚至25.96元，
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%83%85%E8%8A%B13%E5%A4%A9%EF%BC%8100919%E5%A1%AB%E6%81%AF%E9%81%94%E9%99%A3-162%E8%90%AC%E6%8A%95%E8%B3%87%E4%BA%BA%E6%81%AF%E5%88%A9%E9%9B%99%E6%94%B6-014525301.html
- 事件2：1萬2新股紅包抽籤名額破萬 神達控股增資啟動
  - 來源：Yahoo 台股；發布時間：2026-12-17T23:57:00Z；台北時間：2026-12-18 07:57
  - 摘要：[FTNN新聞網]記者張書翰／綜合報導為充實營運資金，AI伺服器與電子大廠神達（3706）近期辦理現金增資發行新股，預計將增資12億元、發行新股120000張，其中10%...
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%8A%BD%E4%B8%AD%E5%B0%B1%E8%B3%BA1%E8%90%AC2%E5%A4%A7%E7%B4%85%E5%8C%85-%E7%A5%9E%E9%81%94%E6%8E%A7%E8%82%A1%E5%A2%9E%E8%B3%87%E5%95%9F%E5%8B%95-%E7%A0%B4%E8%90%AC%E5%90%8D%E9%A1%8D%E6%8A%BD%E8%B5%B7%E4%BE%86-235700003.html
- 事件3：房市管制再鬆綁激勵 營建股九檔亮燈漲停
  - 來源：Yahoo 台股；發布時間：2026-12-18T01:16:02Z；台北時間：2026-12-18 09:16
  - 摘要：營建股全面大漲！央行昨（17）日宣布升息半碼，同步鬆綁房市信用管制，激勵營建股今（18）日早盤全面走揚，包括興富發（2542）、華固（2548）等9檔個股攻上漲停。資深台股分析師李永年表示，除了房市信用管制放寬，年底也是建商入帳旺季，預期營
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%A4%AE%E8%A1%8C%E9%AC%86%E7%B6%81%E4%BF%A1%E7%94%A8%E7%AE%A1%E5%88%B6%EF%BC%81%E8%88%88%E5%AF%8C%E7%99%BC%E3%80%81%E8%8F%AF%E5%9B%BA%E7%AD%899%E6%AA%94%E7%87%9F%E5%BB%BA%E8%82%A1%E9%A3%86%E6%BC%B2%E5%81%9C-%E5%88%86%E6%9E%90%E5%B8%AB%EF%BC%9A%E5%B9%B4%E5%BA%95%E5%89%8D%E6%9C%89%E6%9C%9B%E7%B6%AD%E6%8C%81%E9%AB%98%E6%AA%94%E9%9C%87%E7%9B%AA-012838674.html
- 事件4：聯發科、日月光漲4% 台股早盤一度漲返3萬9
  - 來源：Yahoo 台股；發布時間：2026-12-18T01:07:00Z；台北時間：2026-12-18 09:07
  - 摘要：[FTNN新聞網]記者陳宣穎／綜合報導受惠AI與半導體族群強勢反彈、晶片出口管制疑慮降溫，以及美國就業數據亮眼帶動，美股週四（17日）四大指數強勢反彈，道瓊...
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E9%87%8D%E8%BF%943%E8%90%AC9-%E5%8F%B0%E7%A9%8D%E9%9B%BB%E8%A1%9D%E4%B8%8A2160%E5%85%83-%E8%81%AF%E7%99%BC%E7%A7%91-%E6%97%A5%E6%9C%88%E5%85%89%E9%A3%86%E6%BC%B24-010700616.html
- 事件5：美光庫藏股額度增 財報公布股價仍跌逾7%
  - 來源：Yahoo 台股；發布時間：2026-12-18T00:53:29Z；台北時間：2026-12-18 08:53
  - 摘要：據美國財經媒體《CNBC》的報導，美光上年同期營收為136.4億美元。倫敦證券交易所集團（LSEG）彙整的分析師原先預估，本季營收為621.2億美元、調整後每股盈餘為38.34美元，美光實際公布的調整後每股盈餘為39.93美元。反映營收扣除
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E5%85%89q1%E7%87%9F%E6%94%B6%E5%B9%B4%E5%A2%9E%E9%80%BE4%E5%80%8D-%E8%B2%A1%E5%A0%B1%E5%85%AC%E5%B8%83%E5%BE%8C%E8%82%A1%E5%83%B9%E5%8D%BB%E8%B7%8C%E9%80%BE7-005329656.html
- 事件6：鴻海子公司出事！輝達晶片遭竊至少10人涉案
  - 來源：Yahoo 台股；發布時間：2026-12-17T16:05:39Z；台北時間：2026-12-18 00:05
  - 摘要：輝達（NVIDIA）近期深陷晶片走私、轉運風暴，台灣也傳出相關爭議。據《TVBS新聞網》報導，鴻海集團旗下鴻佰科技新竹湖口廠有近百片輝達晶片失竊，初步了解涉案嫌犯至少10人，包含主管與員工，失竊晶片疑似被銷往香港及中國大陸。鴻海17日回應，
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%B4%BB%E4%BD%B0%E7%88%86%E5%85%A7%E9%AC%BC-%E8%BF%91%E7%99%BE%E7%89%87%E8%BC%9D%E9%81%94%E6%99%B6%E7%89%87%E9%81%AD%E5%81%B7%E9%81%8B-%E7%96%91%E9%8A%B7%E5%BE%80%E4%B8%AD%E6%B8%AF-%E9%80%BE10%E5%90%8D%E4%B8%BB%E7%AE%A1%E5%93%A1%E5%B7%A5%E6%B6%89%E6%A1%88-%E9%B4%BB%E6%B5%B7-160539214.html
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
- 事件10：Federal Reserve Board issues enforcement actions with former employee of BancFirst, former employee of Bank of Hawaii, and former employee of Frost Bank
  - 來源：Federal Reserve；發布時間：Fri, 11 Dec 2026 16:00:00 GMT；台北時間：2026-12-12 00:00
  - 摘要：Federal Reserve Board issues enforcement actions with former employee of BancFirst, former employee of Bank of Hawaii, and former employee of Frost Ba
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/enforcement20261211a.htm
- 事件11：Japan core inflation surges to highest in a year as markets brace for BOJ decision
  - 來源：CNBC；發布時間：Fri, 18 Dec 2026 02:27:51 GMT；台北時間：2026-12-18 10:27
  - 摘要：Headline inflation climbed to 2.5% from 2.3%, while the so called "core-core" inflation metric — which excludes fresh food and energy — held steady at
  - 原文連結：https://www.cnbc.com/2026/12/18/japan-november-inflation-boj-rates.html
- 事件12：Cyberattacks disrupt unemployment claims and payments. Here’s where workers face delays
  - 來源：CNBC；發布時間：Thu, 17 Dec 2026 21:14:42 GMT；台北時間：2026-12-18 05:14
  - 摘要：Some states are still working to restore full service for unemployment benefits. Here's where payments may be affected.
  - 原文連結：https://www.cnbc.com/2026/12/17/cyberattacks-unemployment-benefits.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-17

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,089 | 點 | TAIFEX Proxy |
| 最高價 | 38,575 | 點 | TAIFEX Proxy |
| 最低價 | 37,651 | 點 | TAIFEX Proxy |
| 收盤價 | 38,529 | 點 | TAIFEX Proxy |
| 漲跌點數 | +1,615 | 點 | TAIFEX Proxy |
| 漲跌幅 | +4.38 | % | TAIFEX Proxy |
| 成交量 | 60,438 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 38,575 / 37,651 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,535 | 點 | TAIFEX Proxy |
| 最高價 | 40,111 | 點 | TAIFEX Proxy |
| 最低價 | 38,533 | 點 | TAIFEX Proxy |
| 收盤價 | 40,075 | 點 | TAIFEX Proxy |
| 漲跌點數 | +1,538 | 點 | TAIFEX Proxy |
| 漲跌幅 | +3.99 | % | TAIFEX Proxy |
| 成交量 | 39,465 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 40,111 / 38,533 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 4,781 | TAIFEX Proxy |
| 外資空方 OI | 106,716 | TAIFEX Proxy |
| 外資多空淨 OI | -101,935 | TAIFEX Proxy |
| 投信多方 OI | 103,167 | TAIFEX Proxy |
| 投信空方 OI | 3,391 | TAIFEX Proxy |
| 投信多空淨 OI | +99,776 | TAIFEX Proxy |
| 自營商多方 OI | 2,129 | TAIFEX Proxy |
| 自營商空方 OI | 3,284 | TAIFEX Proxy |
| 自營商多空淨 OI | -1,155 | TAIFEX Proxy |
| 三大法人合計多方 OI | 110,077 | TAIFEX Proxy |
| 三大法人合計空方 OI | 113,391 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -3,314 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -2,364 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | +4,950 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -1,275 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 104,488 | TAIFEX Proxy |
| 前十大交易人空方 OI | 89,358 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +15,130 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-16→2026-12-17) | +2,572 | TAIFEX Proxy snapshots (2026-12-16) |
- 資料日期：2026-12-17 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-17；多方 OI 104,547；空方 OI 89,594；淨 OI +14,953

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 60,966 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 63,375 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -2,409 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 21,901 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 22,763 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -862 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -1,547 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | +4,950 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | +4,950 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | -1,243 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | -51 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -1,192 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | +1,298 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | -913 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | +100.7 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | -72.3 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 38,529 | TAIFEX Proxy |
| 加權指數價格 | 38,267.23 | twse-proxy |
| 台指期與加權指數價差 | +261.77 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.68 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +261.77 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | +1,546 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 38,529 | 40,075 | -1,546 | TAIFEX Proxy |
| 成交量 | 60,438 | 39,465 | +20,973 | TAIFEX Proxy |
- 台指期總 OI 前日變化：+1,311（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 60,966 | 63,375 | -2,409 | 21,901 | 22,763 | -862 | -1,547 | 4,781 | 106,716 | -101,935 | -2,364 | TAIFEX Proxy |
| 投信 | 5,162 | 212 | +4,950 | 0 | 0 | +0 | +4,950 | 103,167 | 3,391 | +99,776 | +4,950 | TAIFEX Proxy |
| 自營商 | 2,941 | 4,184 | -1,243 | 681 | 732 | -51 | -1,192 | 2,129 | 3,284 | -1,155 | -1,275 | TAIFEX Proxy |
| 三大法人合計 | 69,069 | 67,771 | +1,298 | 22,582 | 23,495 | -913 | +2,211 | 110,077 | 113,391 | -3,314 | +1,311 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 104,488 | TAIFEX Proxy |
| 前十大交易人空方 OI | 89,358 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +15,130 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-16→2026-12-17) | +2,572 | TAIFEX Proxy snapshots (2026-12-16) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 39.50% | TAIFEX Proxy |
| 夜盤漲跌點數 | +1,538 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -862 | TAIFEX Proxy |
| 流量分類 | 劇本二 | 規則對應 |
| 分類條件 | 夜盤上漲＋外資偏空 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-17 | TAIFEX Proxy |
| 到期月份／到期日 | 202612F3 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-18 10:34:00 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 135,914 | TAIFEX Proxy |
| Call 總未平倉量 OI | 57,388 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-16→2026-12-17) | +23,422 | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 142,394 | TAIFEX Proxy |
| Put 總未平倉量 OI | 38,717 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-16→2026-12-17) | +28,064 | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 0.95 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.48 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.67 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-16→2026-12-17) | 7.03 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-16→2026-12-17) | 23.21 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 42,934 | TAIFEX Proxy |
| 外資 Call日賣 | 41,256 | TAIFEX Proxy |
| 外資 Call日淨 | +1,678 | TAIFEX Proxy |
| 外資 Put日買 | 49,055 | TAIFEX Proxy |
| 外資 Put日賣 | 49,376 | TAIFEX Proxy |
| 外資 Put日淨 | -321 | TAIFEX Proxy |
| 外資 Call夜買 | 40,811 | TAIFEX Proxy |
| 外資 Call夜賣 | 40,762 | TAIFEX Proxy |
| 外資 Call夜淨 | +49 | TAIFEX Proxy |
| 外資 Put夜買 | 43,114 | TAIFEX Proxy |
| 外資 Put夜賣 | 44,951 | TAIFEX Proxy |
| 外資 Put夜淨 | -1,837 | TAIFEX Proxy |
| 外資 日盤淨總量 | +1,999 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +1,629 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | +1,516 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 38,100 | TAIFEX Proxy |
| 自營商 Call日賣 | 34,803 | TAIFEX Proxy |
| 自營商 Call日淨 | +3,297 | TAIFEX Proxy |
| 自營商 Put日買 | 33,884 | TAIFEX Proxy |
| 自營商 Put日賣 | 37,449 | TAIFEX Proxy |
| 自營商 Put日淨 | -3,565 | TAIFEX Proxy |
| 自營商 Call夜買 | 22,294 | TAIFEX Proxy |
| 自營商 Call夜賣 | 22,631 | TAIFEX Proxy |
| 自營商 Call夜淨 | -337 | TAIFEX Proxy |
| 自營商 Put夜買 | 16,643 | TAIFEX Proxy |
| 自營商 Put夜賣 | 25,536 | TAIFEX Proxy |
| 自營商 Put夜淨 | -8,893 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +6,862 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | +3,634 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | +5,328 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 40,500 | 5,770 | TAIFEX Proxy |
| Call OI 第2大履約價 | 36,500 | 3,785 | TAIFEX Proxy |
| Call OI 第3大履約價 | 36,400 | 3,669 | TAIFEX Proxy |
| Call OI 最大履約價 | 40,500 | 5,770 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612F3)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 40,500 | 5,770 | 10.05% | TAIFEX Proxy |
| C2 | 36,500 | 3,785 | 6.6% | TAIFEX Proxy |
| C3 | 36,400 | 3,669 | 6.39% | TAIFEX Proxy |
| C4 | 36,000 | 3,654 | 6.37% | TAIFEX Proxy |
| C5 | 35,900 | 3,609 | 6.29% | TAIFEX Proxy |
| C6 | 40,000 | 3,098 | 5.4% | TAIFEX Proxy |
| C7 | 36,600 | 2,699 | 4.7% | TAIFEX Proxy |
| C8 | 39,000 | 2,088 | 3.64% | TAIFEX Proxy |
| C9 | 39,100 | 1,854 | 3.23% | TAIFEX Proxy |
| C10 | 37,000 | 1,547 | 2.7% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 35,000 | 2,659 | TAIFEX Proxy |
| Put OI 第2大履約價 | 36,000 | 2,508 | TAIFEX Proxy |
| Put OI 第3大履約價 | 37,000 | 1,974 | TAIFEX Proxy |
| Put OI 最大履約價 | 35,000 | 2,659 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612F3)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 35,000 | 2,659 | 6.87% | TAIFEX Proxy |
| P2 | 36,000 | 2,508 | 6.48% | TAIFEX Proxy |
| P3 | 37,000 | 1,974 | 5.1% | TAIFEX Proxy |
| P4 | 34,000 | 1,937 | 5.0% | TAIFEX Proxy |
| P5 | 36,500 | 1,508 | 3.89% | TAIFEX Proxy |
| P6 | 35,500 | 1,468 | 3.79% | TAIFEX Proxy |
| P7 | 38,000 | 1,177 | 3.04% | TAIFEX Proxy |
| P8 | 32,400 | 1,115 | 2.88% | TAIFEX Proxy |
| P9 | 35,900 | 1,069 | 2.76% | TAIFEX Proxy |
| P10 | 37,500 | 1,047 | 2.7% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 40,500 (+3,404) | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |
| Call OI 減少最多的履約價（共同合約） | 35,850 (-5) | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 37,000 (+1,900) | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |
| Put OI 減少最多的履約價（共同合約） | 40,000 (-1) | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 40,500 | TAIFEX Proxy |
| 對應到期月份 | 202612F3 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-16→2026-12-17) | +4,000 | TAIFEX Proxy snapshots (2026-12-16) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 35,000 | TAIFEX Proxy |
| 對應到期月份 | 202612F3 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-16→2026-12-17) | +1,000 | TAIFEX Proxy snapshots (2026-12-16) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 39,000.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612F3 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-18 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612F3 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-18 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612F3 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-17 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 37,039.39 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612F3 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-18 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-17 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612F3 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-18 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-17 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612F3 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 57,388 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 57,388 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 38,717 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 38,644 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：34,440.51～42,093.95
- 搜尋步長／計算次數：10.00／261
- 起點／終點 Net GEX：-1,543,641,507.32／2,135,850.49
- 搜尋區間最低／最高 Net GEX：-1,577,598,491.27／2,135,850.49
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-17","chain_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":446},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":226,"delta_rows":226},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":424,"delta_rows":424},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":152,"delta_rows":152}],"selected":{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：32,527.15～44,007.31
- 搜尋步長／計算次數：10.00／1149
- 起點／終點 Net GEX：-751,262,270.89／339,729,691.86
- 搜尋區間最低／最高 Net GEX：-1,577,593,399.62／7,263,541,508.06
- 正負號交叉次數：1
- 擴大區間診斷 Flip：37,039.39

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 3,938,335,324.27 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 10,582,753,981.35 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 204 | 資料日期：2026-12-17 |
| 正 Net GEX 最大履約價 | 39,000 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 37,500 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：39,000（442,410,354.03 NT$）、39,100（382,445,372.40 NT$）、36,400（282,347,178.45 NT$）、38,500（274,039,312.98 NT$）、36,500（253,337,176.13 NT$）
- 負 Net GEX Top 5：37,500（-70,638,378.79 NT$）、37,400（-48,451,034.27 NT$）、37,000（-37,303,109.80 NT$）、37,450（-30,590,005.17 NT$）、37,800（-30,458,829.12 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-17","gex_date":"2026-12-17","flip_source":"options-gamma-levels","flip_date":"2026-12-17","underlying":38267.23,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":3938335324.269565,"gross_gex_1pct":10582753981.350489,"gamma_diagnostics":{"chain_rows":446,"delta_rows":446,"matched_strike_keys":446,"positive_oi_settlement_eligible":320,"invalid_oi":126,"invalid_settlement":0,"below_intrinsic":21,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":299},"formal_flip_diagnostics":{"search_lower_underlying":34440.507000000005,"search_upper_underlying":42093.95300000001,"step":10,"evaluations":261,"start_net_gex_1pct":-1543641507.3185596,"end_net_gex_1pct":2135850.4915907285,"min_net_gex_1pct":-1577598491.2723315,"max_net_gex_1pct":2135850.4915907285,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":37037.1455,"upper_underlying":37047.1455,"estimated_underlying":37039.39052226521,"lower_net_gex_1pct":-4339411.468069265,"upper_net_gex_1pct":14989623.861827787},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":32527.145500000002,"search_upper_underlying":44007.3145,"reference_underlying":38267.23,"step":10,"evaluations":1149,"start_net_gex_1pct":-751262270.8854786,"end_net_gex_1pct":339729691.8635159,"min_net_gex_1pct":-1577593399.6153007,"max_net_gex_1pct":7263541508.060909,"zero_crossings":1,"found":true,"selected_crossing_distance":1227.839477734793},"flip_diagnostics":{"search_lower_underlying":34440.507000000005,"search_upper_underlying":42093.95300000001,"step":10,"evaluations":261,"start_net_gex_1pct":-1543641507.3185596,"end_net_gex_1pct":2135850.4915907285,"min_net_gex_1pct":-1577598491.2723315,"max_net_gex_1pct":2135850.4915907285,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":37037.1455,"upper_underlying":37047.1455,"estimated_underlying":37039.39052226521,"lower_net_gex_1pct":-4339411.468069265,"upper_net_gex_1pct":14989623.861827787},"wide_range_flip_diagnostics":{"search_lower_underlying":32527.145500000002,"search_upper_underlying":44007.3145,"reference_underlying":38267.23,"step":10,"evaluations":1149,"start_net_gex_1pct":-751262270.8854786,"end_net_gex_1pct":339729691.8635159,"min_net_gex_1pct":-1577593399.6153007,"max_net_gex_1pct":7263541508.060909,"zero_crossings":1,"found":true,"selected_crossing_distance":1227.839477734793},"expiry_selection_diagnostics":{"requested_date":"2026-12-17","chain_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":446},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":226,"delta_rows":226},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":424,"delta_rows":424},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":152,"delta_rows":152}],"selected":{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":16870.923141220548,"put_gex_1pct":-613424.6026406188,"net_gex_1pct":-596553.6794993982,"gross_gex_1pct":630295.5257818394,"call_oi":1,"put_oi":1115},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-87550.54399236412,"net_gex_1pct":-87550.54399236412,"gross_gex_1pct":87550.54399236412,"call_oi":0,"put_oi":154},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-32327.471164697865,"net_gex_1pct":-32327.471164697865,"gross_gex_1pct":32327.471164697865,"call_oi":0,"put_oi":55},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-38912.30012840776,"net_gex_1pct":-38912.30012840776,"gross_gex_1pct":38912.30012840776,"call_oi":0,"put_oi":64},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-97537.53263252175,"net_gex_1pct":-97537.53263252175,"gross_gex_1pct":97537.53263252175,"call_oi":0,"put_oi":155},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-74323.04715378335,"net_gex_1pct":-74323.04715378335,"gross_gex_1pct":74323.04715378335,"call_oi":0,"put_oi":85},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-345109.6601231723,"net_gex_1pct":-345109.6601231723,"gross_gex_1pct":345109.6601231723,"call_oi":0,"put_oi":381},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-393399.93913445063,"net_gex_1pct":-393399.93913445063,"gross_gex_1pct":393399.93913445063,"call_oi":0,"put_oi":419},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-330125.3431450359,"net_gex_1pct":-330125.3431450359,"gross_gex_1pct":330125.3431450359,"call_oi":0,"put_oi":339},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-174850.05139069454,"net_gex_1pct":-174850.05139069454,"gross_gex_1pct":174850.05139069454,"call_oi":0,"put_oi":173},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-175295.0631434537,"net_gex_1pct":-175295.0631434537,"gross_gex_1pct":175295.0631434537,"call_oi":0,"put_oi":167},{"strike":33500.0,"call_gex_1pct":346510.87128247455,"put_gex_1pct":-492003.89597191976,"net_gex_1pct":-145493.0246894452,"gross_gex_1pct":838514.7672543942,"call_oi":15,"put_oi":451},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-152038.56324322507,"net_gex_1pct":-152038.56324322507,"gross_gex_1pct":152038.56324322507,"call_oi":0,"put_oi":134},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-171240.25413391928,"net_gex_1pct":-171240.25413391928,"gross_gex_1pct":171240.25413391928,"call_oi":0,"put_oi":145},{"strike":33800.0,"call_gex_1pct":381304.4628838792,"put_gex_1pct":-182068.6200184214,"net_gex_1pct":199235.8428654578,"gross_gex_1pct":563373.0829023006,"call_oi":15,"put_oi":148},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-227009.72287929032,"net_gex_1pct":-227009.72287929032,"gross_gex_1pct":227009.72287929032,"call_oi":0,"put_oi":177},{"strike":34000.0,"call_gex_1pct":1086944.148243911,"put_gex_1pct":-2592254.535057712,"net_gex_1pct":-1505310.3868138008,"gross_gex_1pct":3679198.683301623,"call_oi":40,"put_oi":1937},{"strike":34100.0,"call_gex_1pct":28121.781125331345,"put_gex_1pct":-283738.2142364676,"net_gex_1pct":-255616.43311113626,"gross_gex_1pct":311859.99536179897,"call_oi":1,"put_oi":203},{"strike":34200.0,"call_gex_1pct":495083.8223406831,"put_gex_1pct":-724735.5798477422,"net_gex_1pct":-229651.75750705914,"gross_gex_1pct":1219819.4021884254,"call_oi":17,"put_oi":405},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-286439.09724635835,"net_gex_1pct":-286439.09724635835,"gross_gex_1pct":286439.09724635835,"call_oi":0,"put_oi":153},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-325477.35600540676,"net_gex_1pct":-325477.35600540676,"gross_gex_1pct":325477.35600540676,"call_oi":0,"put_oi":166},{"strike":34500.0,"call_gex_1pct":389816.49744162883,"put_gex_1pct":-1665132.4047100309,"net_gex_1pct":-1275315.9072684022,"gross_gex_1pct":2054948.9021516596,"call_oi":12,"put_oi":810},{"strike":34600.0,"call_gex_1pct":303681.98497376585,"put_gex_1pct":-653044.4646530299,"net_gex_1pct":-349362.47967926407,"gross_gex_1pct":956726.4496267957,"call_oi":9,"put_oi":229},{"strike":34700.0,"call_gex_1pct":35078.70119350249,"put_gex_1pct":-1232276.932996528,"net_gex_1pct":-1197198.2318030256,"gross_gex_1pct":1267355.6341900304,"call_oi":1,"put_oi":339},{"strike":34800.0,"call_gex_1pct":1825026.9477756694,"put_gex_1pct":-1797524.6368487813,"net_gex_1pct":27502.310926888138,"gross_gex_1pct":3622551.5846244507,"call_oi":50,"put_oi":435},{"strike":34900.0,"call_gex_1pct":114047.56416742658,"put_gex_1pct":-2088048.2030681064,"net_gex_1pct":-1974000.6389006798,"gross_gex_1pct":2202095.767235533,"call_oi":3,"put_oi":421},{"strike":35000.0,"call_gex_1pct":1981675.8858884643,"put_gex_1pct":-13898999.885736337,"net_gex_1pct":-11917323.999847872,"gross_gex_1pct":15880675.771624802,"call_oi":50,"put_oi":2659},{"strike":35050.0,"call_gex_1pct":202419.01529933282,"put_gex_1pct":-1177561.2080786321,"net_gex_1pct":-975142.1927792993,"gross_gex_1pct":1379980.223377965,"call_oi":5,"put_oi":197},{"strike":35100.0,"call_gex_1pct":206817.59398781485,"put_gex_1pct":-1316507.2415003746,"net_gex_1pct":-1109689.6475125598,"gross_gex_1pct":1523324.8354881895,"call_oi":5,"put_oi":188},{"strike":35150.0,"call_gex_1pct":84548.23706756033,"put_gex_1pct":-263289.903652351,"net_gex_1pct":-178741.66658479068,"gross_gex_1pct":347838.1407199113,"call_oi":2,"put_oi":34},{"strike":35200.0,"call_gex_1pct":561822.9543054531,"put_gex_1pct":-3259209.897266253,"net_gex_1pct":-2697386.9429607997,"gross_gex_1pct":3821032.851571706,"call_oi":13,"put_oi":396},{"strike":35250.0,"call_gex_1pct":839691.023362901,"put_gex_1pct":-951990.8550618106,"net_gex_1pct":-112299.83169890963,"gross_gex_1pct":1791681.8784247115,"call_oi":19,"put_oi":109},{"strike":35300.0,"call_gex_1pct":1627459.9727183804,"put_gex_1pct":-3989222.744471356,"net_gex_1pct":-2361762.7717529754,"gross_gex_1pct":5616682.717189737,"call_oi":36,"put_oi":431},{"strike":35350.0,"call_gex_1pct":508836.9237255458,"put_gex_1pct":-725003.1634251879,"net_gex_1pct":-216166.23969964212,"gross_gex_1pct":1233840.0871507337,"call_oi":11,"put_oi":74},{"strike":35400.0,"call_gex_1pct":236741.5855126116,"put_gex_1pct":-2614377.0820288802,"net_gex_1pct":-2377635.4965162687,"gross_gex_1pct":2851118.667541492,"call_oi":5,"put_oi":246},{"strike":35450.0,"call_gex_1pct":48480.61824259281,"put_gex_1pct":-1003658.4151036085,"net_gex_1pct":-955177.7968610157,"gross_gex_1pct":1052139.0333462013,"call_oi":1,"put_oi":82},{"strike":35500.0,"call_gex_1pct":2929769.5645098933,"put_gex_1pct":-18879679.038179055,"net_gex_1pct":-15949909.473669162,"gross_gex_1pct":21809448.60268895,"call_oi":59,"put_oi":1468},{"strike":35550.0,"call_gex_1pct":949422.7123089101,"put_gex_1pct":-3020085.4308719956,"net_gex_1pct":-2070662.7185630854,"gross_gex_1pct":3969508.143180906,"call_oi":18,"put_oi":212},{"strike":35600.0,"call_gex_1pct":810598.7345248722,"put_gex_1pct":-4864919.042062686,"net_gex_1pct":-4054320.3075378137,"gross_gex_1pct":5675517.776587558,"call_oi":15,"put_oi":311},{"strike":35650.0,"call_gex_1pct":775408.5375676798,"put_gex_1pct":-1129074.106686603,"net_gex_1pct":-353665.5691189233,"gross_gex_1pct":1904482.6442542828,"call_oi":14,"put_oi":68},{"strike":35700.0,"call_gex_1pct":1590062.9648479256,"put_gex_1pct":-3447252.7426802292,"net_gex_1pct":-1857189.7778323037,"gross_gex_1pct":5037315.707528155,"call_oi":28,"put_oi":180},{"strike":35750.0,"call_gex_1pct":931969.5501087575,"put_gex_1pct":-1188832.9258656632,"net_gex_1pct":-256863.37575690576,"gross_gex_1pct":2120802.4759744206,"call_oi":16,"put_oi":56},{"strike":35800.0,"call_gex_1pct":5558632.862503829,"put_gex_1pct":-12346116.86055088,"net_gex_1pct":-6787483.998047051,"gross_gex_1pct":17904749.72305471,"call_oi":93,"put_oi":548},{"strike":35850.0,"call_gex_1pct":674940.3200845474,"put_gex_1pct":-3957030.332397955,"net_gex_1pct":-3282090.012313408,"gross_gex_1pct":4631970.652482502,"call_oi":11,"put_oi":163},{"strike":35900.0,"call_gex_1pct":227425112.96131742,"put_gex_1pct":-28275602.81322164,"net_gex_1pct":199149510.1480958,"gross_gex_1pct":255700715.77453905,"call_oi":3609,"put_oi":1069},{"strike":35950.0,"call_gex_1pct":258993.48241331428,"put_gex_1pct":-1834308.5547649346,"net_gex_1pct":-1575315.0723516203,"gross_gex_1pct":2093302.0371782489,"call_oi":4,"put_oi":64},{"strike":36000.0,"call_gex_1pct":243209666.87476003,"put_gex_1pct":-78852740.97074428,"net_gex_1pct":164356925.90401575,"gross_gex_1pct":322062407.8455043,"call_oi":3654,"put_oi":2508},{"strike":36050.0,"call_gex_1pct":1711394.08552536,"put_gex_1pct":-2780854.0354456883,"net_gex_1pct":-1069459.9499203283,"gross_gex_1pct":4492248.120971048,"call_oi":25,"put_oi":85},{"strike":36100.0,"call_gex_1pct":3522091.834556782,"put_gex_1pct":-13169739.305059137,"net_gex_1pct":-9647647.470502354,"gross_gex_1pct":16691831.13961592,"call_oi":50,"put_oi":368},{"strike":36150.0,"call_gex_1pct":2248252.720299574,"put_gex_1pct":-7281169.188297765,"net_gex_1pct":-5032916.467998192,"gross_gex_1pct":9529421.908597339,"call_oi":31,"put_oi":188},{"strike":36200.0,"call_gex_1pct":5229692.084696165,"put_gex_1pct":-18348320.119913764,"net_gex_1pct":-13118628.035217598,"gross_gex_1pct":23578012.20460993,"call_oi":70,"put_oi":448},{"strike":36250.0,"call_gex_1pct":847066.8902463693,"put_gex_1pct":-4186220.7359256414,"net_gex_1pct":-3339153.845679272,"gross_gex_1pct":5033287.626172011,"call_oi":11,"put_oi":95},{"strike":36300.0,"call_gex_1pct":8351212.866238258,"put_gex_1pct":-15277246.036995886,"net_gex_1pct":-6926033.170757628,"gross_gex_1pct":23628458.903234143,"call_oi":103,"put_oi":334},{"strike":36350.0,"call_gex_1pct":2926761.3709047413,"put_gex_1pct":-5299716.675180824,"net_gex_1pct":-2372955.304276082,"gross_gex_1pct":8226478.046085564,"call_oi":35,"put_oi":102},{"strike":36400.0,"call_gex_1pct":316630193.7069193,"put_gex_1pct":-34283015.25366724,"net_gex_1pct":282347178.4532521,"gross_gex_1pct":350913208.96058655,"call_oi":3669,"put_oi":627},{"strike":36450.0,"call_gex_1pct":2317153.2109059663,"put_gex_1pct":-10416920.993092116,"net_gex_1pct":-8099767.78218615,"gross_gex_1pct":12734074.203998081,"call_oi":26,"put_oi":181},{"strike":36500.0,"call_gex_1pct":348601708.4482561,"put_gex_1pct":-95264532.31777678,"net_gex_1pct":253337176.13047928,"gross_gex_1pct":443866240.7660329,"call_oi":3785,"put_oi":1508},{"strike":36550.0,"call_gex_1pct":3905262.1631402834,"put_gex_1pct":-13604158.232291257,"net_gex_1pct":-9698896.069150973,"gross_gex_1pct":17509420.39543154,"call_oi":41,"put_oi":203},{"strike":36600.0,"call_gex_1pct":266077790.73945424,"put_gex_1pct":-51764271.98533908,"net_gex_1pct":214313518.75411516,"gross_gex_1pct":317842062.7247933,"call_oi":2699,"put_oi":717},{"strike":36650.0,"call_gex_1pct":3613609.679200887,"put_gex_1pct":-21905794.389945764,"net_gex_1pct":-18292184.710744876,"gross_gex_1pct":25519404.06914665,"call_oi":35,"put_oi":279},{"strike":36700.0,"call_gex_1pct":14867033.533139253,"put_gex_1pct":-40878807.79866512,"net_gex_1pct":-26011774.26552587,"gross_gex_1pct":55745841.33180437,"call_oi":139,"put_oi":477},{"strike":36750.0,"call_gex_1pct":10091764.343592374,"put_gex_1pct":-18432504.63243968,"net_gex_1pct":-8340740.288847307,"gross_gex_1pct":28524268.976032056,"call_oi":91,"put_oi":206},{"strike":36800.0,"call_gex_1pct":32916151.865312528,"put_gex_1pct":-52560106.9756919,"net_gex_1pct":-19643955.11037937,"gross_gex_1pct":85476258.84100443,"call_oi":286,"put_oi":547},{"strike":36850.0,"call_gex_1pct":13691099.731272494,"put_gex_1pct":-30435840.239707276,"net_gex_1pct":-16744740.508434782,"gross_gex_1pct":44126939.97097977,"call_oi":114,"put_oi":296},{"strike":36900.0,"call_gex_1pct":17345114.689298112,"put_gex_1pct":-37084018.2136745,"net_gex_1pct":-19738903.52437639,"gross_gex_1pct":54429132.90297261,"call_oi":139,"put_oi":340},{"strike":36950.0,"call_gex_1pct":11032406.50783055,"put_gex_1pct":-24997332.448041517,"net_gex_1pct":-13964925.940210966,"gross_gex_1pct":36029738.95587207,"call_oi":85,"put_oi":215},{"strike":37000.0,"call_gex_1pct":208990635.7275679,"put_gex_1pct":-246293745.5235498,"net_gex_1pct":-37303109.795981884,"gross_gex_1pct":455284381.2511177,"call_oi":1547,"put_oi":1974},{"strike":37050.0,"call_gex_1pct":17026760.845454294,"put_gex_1pct":-41913507.51836723,"net_gex_1pct":-24886746.672912937,"gross_gex_1pct":58940268.36382152,"call_oi":121,"put_oi":316},{"strike":37100.0,"call_gex_1pct":29674058.229742195,"put_gex_1pct":-42210739.7873105,"net_gex_1pct":-12536681.557568308,"gross_gex_1pct":71884798.0170527,"call_oi":203,"put_oi":299},{"strike":37150.0,"call_gex_1pct":12353257.12123652,"put_gex_1pct":-16410571.891963428,"net_gex_1pct":-4057314.770726908,"gross_gex_1pct":28763829.013199948,"call_oi":81,"put_oi":110},{"strike":37200.0,"call_gex_1pct":45724883.982330345,"put_gex_1pct":-75462074.51580858,"net_gex_1pct":-29737190.533478238,"gross_gex_1pct":121186958.49813893,"call_oi":289,"put_oi":476},{"strike":37250.0,"call_gex_1pct":24310333.127731334,"put_gex_1pct":-17936327.83643568,"net_gex_1pct":6374005.291295655,"gross_gex_1pct":42246660.964167014,"call_oi":147,"put_oi":107},{"strike":37300.0,"call_gex_1pct":59207324.420712575,"put_gex_1pct":-60967378.44710339,"net_gex_1pct":-1760054.0263908133,"gross_gex_1pct":120174702.86781597,"call_oi":342,"put_oi":342},{"strike":37350.0,"call_gex_1pct":27114649.8942127,"put_gex_1pct":-26203694.641728517,"net_gex_1pct":910955.2524841838,"gross_gex_1pct":53318344.53594121,"call_oi":151,"put_oi":139},{"strike":37400.0,"call_gex_1pct":36844685.97664515,"put_gex_1pct":-85295720.25087738,"net_gex_1pct":-48451034.27423223,"gross_gex_1pct":122140406.22752252,"call_oi":198,"put_oi":429},{"strike":37450.0,"call_gex_1pct":17464732.272956308,"put_gex_1pct":-48054737.44370906,"net_gex_1pct":-30590005.170752753,"gross_gex_1pct":65519469.71666537,"call_oi":90,"put_oi":230},{"strike":37500.0,"call_gex_1pct":159189563.35283417,"put_gex_1pct":-229827942.13988328,"net_gex_1pct":-70638378.78704911,"gross_gex_1pct":389017505.49271744,"call_oi":798,"put_oi":1047},{"strike":37550.0,"call_gex_1pct":23080069.273749884,"put_gex_1pct":-31152665.242949363,"net_gex_1pct":-8072595.969199479,"gross_gex_1pct":54232734.51669925,"call_oi":110,"put_oi":135},{"strike":37600.0,"call_gex_1pct":64987101.40543262,"put_gex_1pct":-80072510.21642293,"net_gex_1pct":-15085408.810990311,"gross_gex_1pct":145059611.62185556,"call_oi":299,"put_oi":329},{"strike":37650.0,"call_gex_1pct":29494032.024689857,"put_gex_1pct":-18399921.963328466,"net_gex_1pct":11094110.061361391,"gross_gex_1pct":47893953.98801832,"call_oi":131,"put_oi":72},{"strike":37700.0,"call_gex_1pct":184488633.70209542,"put_gex_1pct":-94033698.99699749,"net_gex_1pct":90454934.70509793,"gross_gex_1pct":278522332.6990929,"call_oi":814,"put_oi":354},{"strike":37750.0,"call_gex_1pct":52165901.541142605,"put_gex_1pct":-75871874.67742985,"net_gex_1pct":-23705973.13628725,"gross_gex_1pct":128037776.21857247,"call_oi":218,"put_oi":277},{"strike":37800.0,"call_gex_1pct":88213117.74985372,"put_gex_1pct":-118671946.86655103,"net_gex_1pct":-30458829.11669731,"gross_gex_1pct":206885064.61640474,"call_oi":367,"put_oi":414},{"strike":37850.0,"call_gex_1pct":40691630.65999149,"put_gex_1pct":-64896612.42001699,"net_gex_1pct":-24204981.7600255,"gross_gex_1pct":105588243.08000848,"call_oi":160,"put_oi":220},{"strike":37900.0,"call_gex_1pct":75964791.07195939,"put_gex_1pct":-100266666.01913083,"net_gex_1pct":-24301874.947171435,"gross_gex_1pct":176231457.0910902,"call_oi":288,"put_oi":328},{"strike":37950.0,"call_gex_1pct":47084116.64201754,"put_gex_1pct":-36142479.81695948,"net_gex_1pct":10941636.825058065,"gross_gex_1pct":83226596.45897701,"call_oi":174,"put_oi":115},{"strike":38000.0,"call_gex_1pct":373970192.4351953,"put_gex_1pct":-383439275.66306156,"net_gex_1pct":-9469083.227866232,"gross_gex_1pct":757409468.0982568,"call_oi":1363,"put_oi":1177},{"strike":38050.0,"call_gex_1pct":63551957.91063374,"put_gex_1pct":-46969618.998068705,"net_gex_1pct":16582338.912565038,"gross_gex_1pct":110521576.90870245,"call_oi":223,"put_oi":139},{"strike":38100.0,"call_gex_1pct":69073991.62803388,"put_gex_1pct":-83134989.62745072,"net_gex_1pct":-14060997.999416843,"gross_gex_1pct":152208981.25548458,"call_oi":242,"put_oi":242},{"strike":38150.0,"call_gex_1pct":77460743.84911576,"put_gex_1pct":-42350919.34327307,"net_gex_1pct":35109824.505842686,"gross_gex_1pct":119811663.19238883,"call_oi":267,"put_oi":122},{"strike":38200.0,"call_gex_1pct":130943946.6437273,"put_gex_1pct":-107277861.24129379,"net_gex_1pct":23666085.402433515,"gross_gex_1pct":238221807.8850211,"call_oi":453,"put_oi":304},{"strike":38250.0,"call_gex_1pct":53569492.902147435,"put_gex_1pct":-45992338.10907035,"net_gex_1pct":7577154.793077081,"gross_gex_1pct":99561831.01121779,"call_oi":186,"put_oi":127},{"strike":38300.0,"call_gex_1pct":110230791.41566591,"put_gex_1pct":-77720809.33200195,"net_gex_1pct":32509982.083663955,"gross_gex_1pct":187951600.74766785,"call_oi":369,"put_oi":213},{"strike":38350.0,"call_gex_1pct":69698341.58669202,"put_gex_1pct":-30848558.139533367,"net_gex_1pct":38849783.44715865,"gross_gex_1pct":100546899.72622539,"call_oi":236,"put_oi":81},{"strike":38400.0,"call_gex_1pct":115897633.92769119,"put_gex_1pct":-46968131.03638786,"net_gex_1pct":68929502.89130333,"gross_gex_1pct":162865764.96407905,"call_oi":385,"put_oi":128},{"strike":38450.0,"call_gex_1pct":42411093.83261111,"put_gex_1pct":-25834333.80933486,"net_gex_1pct":16576760.023276247,"gross_gex_1pct":68245427.64194596,"call_oi":140,"put_oi":71},{"strike":38500.0,"call_gex_1pct":330638579.73494744,"put_gex_1pct":-56599266.75619827,"net_gex_1pct":274039312.97874916,"gross_gex_1pct":387237846.49114573,"call_oi":1082,"put_oi":155},{"strike":38550.0,"call_gex_1pct":39734744.978778124,"put_gex_1pct":-10885116.980967773,"net_gex_1pct":28849627.99781035,"gross_gex_1pct":50619861.9597459,"call_oi":133,"put_oi":29},{"strike":38600.0,"call_gex_1pct":169814635.4236642,"put_gex_1pct":-11873747.756482514,"net_gex_1pct":157940887.6671817,"gross_gex_1pct":181688383.18014672,"call_oi":567,"put_oi":33},{"strike":38650.0,"call_gex_1pct":35989327.85661284,"put_gex_1pct":-6107634.098493347,"net_gex_1pct":29881693.758119494,"gross_gex_1pct":42096961.955106184,"call_oi":123,"put_oi":18},{"strike":38700.0,"call_gex_1pct":176620353.58598366,"put_gex_1pct":-34379227.47160966,"net_gex_1pct":142241126.114374,"gross_gex_1pct":210999581.05759332,"call_oi":621,"put_oi":102},{"strike":38750.0,"call_gex_1pct":42973494.92687927,"put_gex_1pct":-9198641.21827697,"net_gex_1pct":33774853.7086023,"gross_gex_1pct":52172136.14515624,"call_oi":152,"put_oi":27},{"strike":38800.0,"call_gex_1pct":233858461.04934612,"put_gex_1pct":-9088940.552421687,"net_gex_1pct":224769520.49692443,"gross_gex_1pct":242947401.6017678,"call_oi":849,"put_oi":28},{"strike":38850.0,"call_gex_1pct":37062062.57104322,"put_gex_1pct":-2421861.3786403085,"net_gex_1pct":34640201.192402914,"gross_gex_1pct":39483923.94968353,"call_oi":140,"put_oi":8},{"strike":38900.0,"call_gex_1pct":82995295.28604247,"put_gex_1pct":-1697930.8426459918,"net_gex_1pct":81297364.44339648,"gross_gex_1pct":84693226.12868845,"call_oi":321,"put_oi":6},{"strike":38950.0,"call_gex_1pct":25447129.382512446,"put_gex_1pct":-1811161.7925100718,"net_gex_1pct":23635967.590002373,"gross_gex_1pct":27258291.17502252,"call_oi":103,"put_oi":7},{"strike":39000.0,"call_gex_1pct":499268657.39688534,"put_gex_1pct":-56858303.36435317,"net_gex_1pct":442410354.03253216,"gross_gex_1pct":556126960.7612385,"call_oi":2088,"put_oi":248},{"strike":39050.0,"call_gex_1pct":44471189.90667485,"put_gex_1pct":-1019061.6752139563,"net_gex_1pct":43452128.23146089,"gross_gex_1pct":45490251.5818888,"call_oi":195,"put_oi":5},{"strike":39100.0,"call_gex_1pct":401645907.40989673,"put_gex_1pct":-19200535.01424382,"net_gex_1pct":382445372.3956529,"gross_gex_1pct":420846442.4241406,"call_oi":1854,"put_oi":120},{"strike":39150.0,"call_gex_1pct":75546902.47458111,"put_gex_1pct":-244327.29533381984,"net_gex_1pct":75302575.17924729,"gross_gex_1pct":75791229.76991493,"call_oi":368,"put_oi":2},{"strike":39200.0,"call_gex_1pct":174364694.06502616,"put_gex_1pct":0.0,"net_gex_1pct":174364694.06502616,"gross_gex_1pct":174364694.06502616,"call_oi":899,"put_oi":0},{"strike":39250.0,"call_gex_1pct":19609874.516439635,"put_gex_1pct":0.0,"net_gex_1pct":19609874.516439635,"gross_gex_1pct":19609874.516439635,"call_oi":108,"put_oi":0},{"strike":39300.0,"call_gex_1pct":239570886.2123503,"put_gex_1pct":0.0,"net_gex_1pct":239570886.2123503,"gross_gex_1pct":239570886.2123503,"call_oi":1406,"put_oi":0},{"strike":39350.0,"call_gex_1pct":20117863.096381564,"put_gex_1pct":0.0,"net_gex_1pct":20117863.096381564,"gross_gex_1pct":20117863.096381564,"call_oi":126,"put_oi":0},{"strike":39400.0,"call_gex_1pct":58663837.41992035,"put_gex_1pct":0.0,"net_gex_1pct":58663837.41992035,"gross_gex_1pct":58663837.41992035,"call_oi":396,"put_oi":0},{"strike":39450.0,"call_gex_1pct":17703942.565402832,"put_gex_1pct":0.0,"net_gex_1pct":17703942.565402832,"gross_gex_1pct":17703942.565402832,"call_oi":128,"put_oi":0},{"strike":39500.0,"call_gex_1pct":129687262.63552417,"put_gex_1pct":0.0,"net_gex_1pct":129687262.63552417,"gross_gex_1pct":129687262.63552417,"call_oi":1019,"put_oi":0},{"strike":39550.0,"call_gex_1pct":43595048.09476369,"put_gex_1pct":0.0,"net_gex_1pct":43595048.09476369,"gross_gex_1pct":43595048.09476369,"call_oi":369,"put_oi":0},{"strike":39600.0,"call_gex_1pct":26155807.823411286,"put_gex_1pct":0.0,"net_gex_1pct":26155807.823411286,"gross_gex_1pct":26155807.823411286,"call_oi":241,"put_oi":0},{"strike":39650.0,"call_gex_1pct":6816053.061272755,"put_gex_1pct":0.0,"net_gex_1pct":6816053.061272755,"gross_gex_1pct":6816053.061272755,"call_oi":69,"put_oi":0},{"strike":39700.0,"call_gex_1pct":22751821.718005057,"put_gex_1pct":0.0,"net_gex_1pct":22751821.718005057,"gross_gex_1pct":22751821.718005057,"call_oi":245,"put_oi":0},{"strike":39750.0,"call_gex_1pct":20093775.649160527,"put_gex_1pct":0.0,"net_gex_1pct":20093775.649160527,"gross_gex_1pct":20093775.649160527,"call_oi":242,"put_oi":0},{"strike":39800.0,"call_gex_1pct":18709487.828141514,"put_gex_1pct":0.0,"net_gex_1pct":18709487.828141514,"gross_gex_1pct":18709487.828141514,"call_oi":241,"put_oi":0},{"strike":39850.0,"call_gex_1pct":4862359.818241136,"put_gex_1pct":0.0,"net_gex_1pct":4862359.818241136,"gross_gex_1pct":4862359.818241136,"call_oi":68,"put_oi":0},{"strike":39900.0,"call_gex_1pct":7729123.107433737,"put_gex_1pct":0.0,"net_gex_1pct":7729123.107433737,"gross_gex_1pct":7729123.107433737,"call_oi":118,"put_oi":0},{"strike":39950.0,"call_gex_1pct":11897454.857480498,"put_gex_1pct":0.0,"net_gex_1pct":11897454.857480498,"gross_gex_1pct":11897454.857480498,"call_oi":196,"put_oi":0},{"strike":40000.0,"call_gex_1pct":177199050.84656486,"put_gex_1pct":0.0,"net_gex_1pct":177199050.84656486,"gross_gex_1pct":177199050.84656486,"call_oi":3098,"put_oi":0},{"strike":40050.0,"call_gex_1pct":1991365.338292126,"put_gex_1pct":0.0,"net_gex_1pct":1991365.338292126,"gross_gex_1pct":1991365.338292126,"call_oi":40,"put_oi":0},{"strike":40100.0,"call_gex_1pct":4208416.081228672,"put_gex_1pct":0.0,"net_gex_1pct":4208416.081228672,"gross_gex_1pct":4208416.081228672,"call_oi":100,"put_oi":0},{"strike":40150.0,"call_gex_1pct":4259803.055554045,"put_gex_1pct":0.0,"net_gex_1pct":4259803.055554045,"gross_gex_1pct":4259803.055554045,"call_oi":106,"put_oi":0},{"strike":40200.0,"call_gex_1pct":7203024.406369921,"put_gex_1pct":0.0,"net_gex_1pct":7203024.406369921,"gross_gex_1pct":7203024.406369921,"call_oi":192,"put_oi":0},{"strike":40250.0,"call_gex_1pct":2138360.7007159432,"put_gex_1pct":0.0,"net_gex_1pct":2138360.7007159432,"gross_gex_1pct":2138360.7007159432,"call_oi":66,"put_oi":0},{"strike":40300.0,"call_gex_1pct":4526685.633232953,"put_gex_1pct":0.0,"net_gex_1pct":4526685.633232953,"gross_gex_1pct":4526685.633232953,"call_oi":155,"put_oi":0},{"strike":40350.0,"call_gex_1pct":2190073.7042477676,"put_gex_1pct":0.0,"net_gex_1pct":2190073.7042477676,"gross_gex_1pct":2190073.7042477676,"call_oi":88,"put_oi":0},{"strike":40400.0,"call_gex_1pct":1559955.5267686974,"put_gex_1pct":0.0,"net_gex_1pct":1559955.5267686974,"gross_gex_1pct":1559955.5267686974,"call_oi":66,"put_oi":0},{"strike":40450.0,"call_gex_1pct":766108.5188029077,"put_gex_1pct":0.0,"net_gex_1pct":766108.5188029077,"gross_gex_1pct":766108.5188029077,"call_oi":36,"put_oi":0},{"strike":40500.0,"call_gex_1pct":109341769.22867619,"put_gex_1pct":0.0,"net_gex_1pct":109341769.22867619,"gross_gex_1pct":109341769.22867619,"call_oi":5770,"put_oi":0},{"strike":40550.0,"call_gex_1pct":2183782.55936688,"put_gex_1pct":0.0,"net_gex_1pct":2183782.55936688,"gross_gex_1pct":2183782.55936688,"call_oi":128,"put_oi":0},{"strike":40600.0,"call_gex_1pct":1838574.2568336031,"put_gex_1pct":0.0,"net_gex_1pct":1838574.2568336031,"gross_gex_1pct":1838574.2568336031,"call_oi":121,"put_oi":0},{"strike":40650.0,"call_gex_1pct":613447.3684039443,"put_gex_1pct":0.0,"net_gex_1pct":613447.3684039443,"gross_gex_1pct":613447.3684039443,"call_oi":46,"put_oi":0},{"strike":40700.0,"call_gex_1pct":622007.8533646698,"put_gex_1pct":0.0,"net_gex_1pct":622007.8533646698,"gross_gex_1pct":622007.8533646698,"call_oi":52,"put_oi":0},{"strike":40750.0,"call_gex_1pct":257750.6783649329,"put_gex_1pct":0.0,"net_gex_1pct":257750.6783649329,"gross_gex_1pct":257750.6783649329,"call_oi":27,"put_oi":0},{"strike":40800.0,"call_gex_1pct":191548.7258198928,"put_gex_1pct":0.0,"net_gex_1pct":191548.7258198928,"gross_gex_1pct":191548.7258198928,"call_oi":22,"put_oi":0},{"strike":40850.0,"call_gex_1pct":55226.05503122462,"put_gex_1pct":0.0,"net_gex_1pct":55226.05503122462,"gross_gex_1pct":55226.05503122462,"call_oi":7,"put_oi":0},{"strike":40900.0,"call_gex_1pct":99261.7013095594,"put_gex_1pct":0.0,"net_gex_1pct":99261.7013095594,"gross_gex_1pct":99261.7013095594,"call_oi":14,"put_oi":0},{"strike":40950.0,"call_gex_1pct":12608.304410601439,"put_gex_1pct":0.0,"net_gex_1pct":12608.304410601439,"gross_gex_1pct":12608.304410601439,"call_oi":2,"put_oi":0},{"strike":41000.0,"call_gex_1pct":4901658.4427584205,"put_gex_1pct":0.0,"net_gex_1pct":4901658.4427584205,"gross_gex_1pct":4901658.4427584205,"call_oi":887,"put_oi":0},{"strike":41050.0,"call_gex_1pct":5368.130786057132,"put_gex_1pct":0.0,"net_gex_1pct":5368.130786057132,"gross_gex_1pct":5368.130786057132,"call_oi":1,"put_oi":0},{"strike":41100.0,"call_gex_1pct":41739.18178596765,"put_gex_1pct":0.0,"net_gex_1pct":41739.18178596765,"gross_gex_1pct":41739.18178596765,"call_oi":8,"put_oi":0},{"strike":41150.0,"call_gex_1pct":5073.45899955979,"put_gex_1pct":0.0,"net_gex_1pct":5073.45899955979,"gross_gex_1pct":5073.45899955979,"call_oi":1,"put_oi":0},{"strike":41200.0,"call_gex_1pct":26190.542436258434,"put_gex_1pct":0.0,"net_gex_1pct":26190.542436258434,"gross_gex_1pct":26190.542436258434,"call_oi":6,"put_oi":0},{"strike":41300.0,"call_gex_1pct":20681.571570016145,"put_gex_1pct":0.0,"net_gex_1pct":20681.571570016145,"gross_gex_1pct":20681.571570016145,"call_oi":5,"put_oi":0},{"strike":41350.0,"call_gex_1pct":4029.1753727656255,"put_gex_1pct":0.0,"net_gex_1pct":4029.1753727656255,"gross_gex_1pct":4029.1753727656255,"call_oi":1,"put_oi":0},{"strike":41400.0,"call_gex_1pct":11779.49807101877,"put_gex_1pct":0.0,"net_gex_1pct":11779.49807101877,"gross_gex_1pct":11779.49807101877,"call_oi":3,"put_oi":0},{"strike":41450.0,"call_gex_1pct":22968.203250701943,"put_gex_1pct":0.0,"net_gex_1pct":22968.203250701943,"gross_gex_1pct":22968.203250701943,"call_oi":6,"put_oi":0},{"strike":41500.0,"call_gex_1pct":105711.9106455835,"put_gex_1pct":0.0,"net_gex_1pct":105711.9106455835,"gross_gex_1pct":105711.9106455835,"call_oi":33,"put_oi":0},{"strike":41550.0,"call_gex_1pct":21875.852568156057,"put_gex_1pct":0.0,"net_gex_1pct":21875.852568156057,"gross_gex_1pct":21875.852568156057,"call_oi":7,"put_oi":0},{"strike":41600.0,"call_gex_1pct":30499.303064293425,"put_gex_1pct":0.0,"net_gex_1pct":30499.303064293425,"gross_gex_1pct":30499.303064293425,"call_oi":10,"put_oi":0},{"strike":41650.0,"call_gex_1pct":8932.957141500936,"put_gex_1pct":0.0,"net_gex_1pct":8932.957141500936,"gross_gex_1pct":8932.957141500936,"call_oi":3,"put_oi":0},{"strike":41700.0,"call_gex_1pct":5816.269305951811,"put_gex_1pct":0.0,"net_gex_1pct":5816.269305951811,"gross_gex_1pct":5816.269305951811,"call_oi":2,"put_oi":0},{"strike":41750.0,"call_gex_1pct":8523.701682342193,"put_gex_1pct":0.0,"net_gex_1pct":8523.701682342193,"gross_gex_1pct":8523.701682342193,"call_oi":3,"put_oi":0},{"strike":41800.0,"call_gex_1pct":27768.162069323458,"put_gex_1pct":0.0,"net_gex_1pct":27768.162069323458,"gross_gex_1pct":27768.162069323458,"call_oi":10,"put_oi":0},{"strike":42000.0,"call_gex_1pct":1202687.949789279,"put_gex_1pct":0.0,"net_gex_1pct":1202687.949789279,"gross_gex_1pct":1202687.949789279,"call_oi":579,"put_oi":0},{"strike":42050.0,"call_gex_1pct":4065.974277578462,"put_gex_1pct":0.0,"net_gex_1pct":4065.974277578462,"gross_gex_1pct":4065.974277578462,"call_oi":2,"put_oi":0},{"strike":42100.0,"call_gex_1pct":5970.93673124365,"put_gex_1pct":0.0,"net_gex_1pct":5970.93673124365,"gross_gex_1pct":5970.93673124365,"call_oi":3,"put_oi":0},{"strike":42150.0,"call_gex_1pct":1949.0855396472468,"put_gex_1pct":0.0,"net_gex_1pct":1949.0855396472468,"gross_gex_1pct":1949.0855396472468,"call_oi":1,"put_oi":0},{"strike":42200.0,"call_gex_1pct":9546.200828022982,"put_gex_1pct":0.0,"net_gex_1pct":9546.200828022982,"gross_gex_1pct":9546.200828022982,"call_oi":5,"put_oi":0},{"strike":42300.0,"call_gex_1pct":1833.4450968293118,"put_gex_1pct":0.0,"net_gex_1pct":1833.4450968293118,"gross_gex_1pct":1833.4450968293118,"call_oi":1,"put_oi":0},{"strike":42350.0,"call_gex_1pct":1797.3800245064047,"put_gex_1pct":0.0,"net_gex_1pct":1797.3800245064047,"gross_gex_1pct":1797.3800245064047,"call_oi":1,"put_oi":0},{"strike":42400.0,"call_gex_1pct":10574.790302346535,"put_gex_1pct":0.0,"net_gex_1pct":10574.790302346535,"gross_gex_1pct":10574.790302346535,"call_oi":6,"put_oi":0},{"strike":42450.0,"call_gex_1pct":3457.3004478319713,"put_gex_1pct":0.0,"net_gex_1pct":3457.3004478319713,"gross_gex_1pct":3457.3004478319713,"call_oi":2,"put_oi":0},{"strike":42500.0,"call_gex_1pct":42397.20810127391,"put_gex_1pct":0.0,"net_gex_1pct":42397.20810127391,"gross_gex_1pct":42397.20810127391,"call_oi":25,"put_oi":0},{"strike":42550.0,"call_gex_1pct":86535.00336364654,"put_gex_1pct":0.0,"net_gex_1pct":86535.00336364654,"gross_gex_1pct":86535.00336364654,"call_oi":52,"put_oi":0},{"strike":42600.0,"call_gex_1pct":37566.98114811753,"put_gex_1pct":0.0,"net_gex_1pct":37566.98114811753,"gross_gex_1pct":37566.98114811753,"call_oi":23,"put_oi":0},{"strike":42650.0,"call_gex_1pct":3206.9704996041987,"put_gex_1pct":0.0,"net_gex_1pct":3206.9704996041987,"gross_gex_1pct":3206.9704996041987,"call_oi":2,"put_oi":0},{"strike":42900.0,"call_gex_1pct":5867.210515095419,"put_gex_1pct":0.0,"net_gex_1pct":5867.210515095419,"gross_gex_1pct":5867.210515095419,"call_oi":4,"put_oi":0},{"strike":42950.0,"call_gex_1pct":2883.5273508177193,"put_gex_1pct":0.0,"net_gex_1pct":2883.5273508177193,"gross_gex_1pct":2883.5273508177193,"call_oi":2,"put_oi":0},{"strike":43000.0,"call_gex_1pct":92132.43612592053,"put_gex_1pct":0.0,"net_gex_1pct":92132.43612592053,"gross_gex_1pct":92132.43612592053,"call_oi":65,"put_oi":0},{"strike":43100.0,"call_gex_1pct":3068.749209485348,"put_gex_1pct":0.0,"net_gex_1pct":3068.749209485348,"gross_gex_1pct":3068.749209485348,"call_oi":3,"put_oi":0},{"strike":43150.0,"call_gex_1pct":1006.0645953437034,"put_gex_1pct":0.0,"net_gex_1pct":1006.0645953437034,"gross_gex_1pct":1006.0645953437034,"call_oi":1,"put_oi":0},{"strike":43200.0,"call_gex_1pct":989.6654688066529,"put_gex_1pct":0.0,"net_gex_1pct":989.6654688066529,"gross_gex_1pct":989.6654688066529,"call_oi":1,"put_oi":0},{"strike":43250.0,"call_gex_1pct":973.7024315743031,"put_gex_1pct":0.0,"net_gex_1pct":973.7024315743031,"gross_gex_1pct":973.7024315743031,"call_oi":1,"put_oi":0},{"strike":43300.0,"call_gex_1pct":1916.3193158792988,"put_gex_1pct":0.0,"net_gex_1pct":1916.3193158792988,"gross_gex_1pct":1916.3193158792988,"call_oi":2,"put_oi":0},{"strike":43400.0,"call_gex_1pct":6497.926241482354,"put_gex_1pct":0.0,"net_gex_1pct":6497.926241482354,"gross_gex_1pct":6497.926241482354,"call_oi":7,"put_oi":0},{"strike":43500.0,"call_gex_1pct":6299.294380535733,"put_gex_1pct":0.0,"net_gex_1pct":6299.294380535733,"gross_gex_1pct":6299.294380535733,"call_oi":7,"put_oi":0},{"strike":43600.0,"call_gex_1pct":872.9286944378911,"put_gex_1pct":0.0,"net_gex_1pct":872.9286944378911,"gross_gex_1pct":872.9286944378911,"call_oi":1,"put_oi":0},{"strike":43800.0,"call_gex_1pct":4114.175449137956,"put_gex_1pct":0.0,"net_gex_1pct":4114.175449137956,"gross_gex_1pct":4114.175449137956,"call_oi":5,"put_oi":0},{"strike":43900.0,"call_gex_1pct":3997.732127424386,"put_gex_1pct":0.0,"net_gex_1pct":3997.732127424386,"gross_gex_1pct":3997.732127424386,"call_oi":5,"put_oi":0},{"strike":44000.0,"call_gex_1pct":132146.20647894227,"put_gex_1pct":0.0,"net_gex_1pct":132146.20647894227,"gross_gex_1pct":132146.20647894227,"call_oi":170,"put_oi":0},{"strike":44100.0,"call_gex_1pct":756.1206657708047,"put_gex_1pct":0.0,"net_gex_1pct":756.1206657708047,"gross_gex_1pct":756.1206657708047,"call_oi":1,"put_oi":0},{"strike":44200.0,"call_gex_1pct":47094.704539702,"put_gex_1pct":0.0,"net_gex_1pct":47094.704539702,"gross_gex_1pct":47094.704539702,"call_oi":64,"put_oi":0},{"strike":44300.0,"call_gex_1pct":2149.4276128588335,"put_gex_1pct":0.0,"net_gex_1pct":2149.4276128588335,"gross_gex_1pct":2149.4276128588335,"call_oi":3,"put_oi":0},{"strike":44400.0,"call_gex_1pct":2791.7251418767028,"put_gex_1pct":0.0,"net_gex_1pct":2791.7251418767028,"gross_gex_1pct":2791.7251418767028,"call_oi":4,"put_oi":0},{"strike":44500.0,"call_gex_1pct":279550.7781078481,"put_gex_1pct":0.0,"net_gex_1pct":279550.7781078481,"gross_gex_1pct":279550.7781078481,"call_oi":411,"put_oi":0},{"strike":44600.0,"call_gex_1pct":1989.460280313331,"put_gex_1pct":0.0,"net_gex_1pct":1989.460280313331,"gross_gex_1pct":1989.460280313331,"call_oi":3,"put_oi":0},{"strike":44800.0,"call_gex_1pct":2524.6876345050496,"put_gex_1pct":0.0,"net_gex_1pct":2524.6876345050496,"gross_gex_1pct":2524.6876345050496,"call_oi":4,"put_oi":0},{"strike":44900.0,"call_gex_1pct":1232.267914233873,"put_gex_1pct":0.0,"net_gex_1pct":1232.267914233873,"gross_gex_1pct":1232.267914233873,"call_oi":2,"put_oi":0},{"strike":45000.0,"call_gex_1pct":370036.51169811276,"put_gex_1pct":0.0,"net_gex_1pct":370036.51169811276,"gross_gex_1pct":370036.51169811276,"call_oi":615,"put_oi":0},{"strike":45100.0,"call_gex_1pct":4702.357926615574,"put_gex_1pct":0.0,"net_gex_1pct":4702.357926615574,"gross_gex_1pct":4702.357926615574,"call_oi":8,"put_oi":0},{"strike":45300.0,"call_gex_1pct":2005.5291248705937,"put_gex_1pct":0.0,"net_gex_1pct":2005.5291248705937,"gross_gex_1pct":2005.5291248705937,"call_oi":6,"put_oi":0},{"strike":45500.0,"call_gex_1pct":319.61680107184225,"put_gex_1pct":0.0,"net_gex_1pct":319.61680107184225,"gross_gex_1pct":319.61680107184225,"call_oi":1,"put_oi":0},{"strike":45700.0,"call_gex_1pct":306.02014715911656,"put_gex_1pct":0.0,"net_gex_1pct":306.02014715911656,"gross_gex_1pct":306.02014715911656,"call_oi":1,"put_oi":0},{"strike":46000.0,"call_gex_1pct":3735.7209579918285,"put_gex_1pct":0.0,"net_gex_1pct":3735.7209579918285,"gross_gex_1pct":3735.7209579918285,"call_oi":13,"put_oi":0},{"strike":46300.0,"call_gex_1pct":7845.654978485295,"put_gex_1pct":0.0,"net_gex_1pct":7845.654978485295,"gross_gex_1pct":7845.654978485295,"call_oi":29,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 36,500 | TAIFEX Proxy |
| 對應到期月份 | 202612F3 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-16→2026-12-17) | +600 | TAIFEX Proxy snapshots (2026-12-16) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 92,310 | 90,311 | +1,999 | 85,762 | 83,876 | +1,886 | +113 | TAIFEX Proxy |
| 投信 | 536 | 3,171 | -2,635 | 0 | 0 | +0 | -2,635 | TAIFEX Proxy |
| 自營商 | 75,549 | 68,687 | +6,862 | 47,830 | 39,274 | +8,556 | -1,694 | TAIFEX Proxy |
| 三大法人合計 | 168,395 | 162,169 | +6,226 | 133,592 | 123,150 | +10,442 | -4,216 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 11.53 | 11.24 | +0.28 | 7.88 | 7.77 | +0.11 | +0.17 | TAIFEX Proxy |
| 投信 | 0.13 | 0.76 | -0.63 | 0.00 | 0.00 | +0 | -0.63 | TAIFEX Proxy |
| 自營商 | 10.70 | 9.17 | +1.53 | 5.69 | 3.39 | +2.30 | -0.77 | TAIFEX Proxy |
| 三大法人合計 | 22.36 | 21.17 | +1.19 | 13.57 | 11.15 | +2.41 | -1.23 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 7,830 | TAIFEX Proxy |
| 買權空方 OI | 9,813 | TAIFEX Proxy |
| 買權多空淨 OI | -1,983 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-16→2026-12-17) | +584 | TAIFEX Proxy snapshots (2026-12-16) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 5,368 | TAIFEX Proxy |
| 賣權空方 OI | 5,299 | TAIFEX Proxy |
| 賣權多空淨 OI | +69 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-16→2026-12-17) | +15 | TAIFEX Proxy snapshots (2026-12-16) |
- 資料日期：買權 2026-12-17／賣權 2026-12-17 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-17；多方 OI 54,962；空方 OI 71,881；淨 OI -16,919
- 賣權所有契約前十大基準：資料日期 2026-12-17；多方 OI 28,924；空方 OI 22,942；淨 OI +5,982

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +2,572 | 2026-12-16→2026-12-17 | TAIFEX Proxy snapshots (2026-12-16) |
| 買權前十大 | +584 | 2026-12-16→2026-12-17 | TAIFEX Proxy snapshots (2026-12-16) |
| 賣權前十大 | +15 | 2026-12-16→2026-12-17 | TAIFEX Proxy snapshots (2026-12-16) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-17；本次報告產製時間：2026-12-18 10:34:00；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-17`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-16`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-16）：日期 `2026-12-16`；collection_status `partial`；coverage.complete `false`
- Worker KV 前日快照：available `top10opt, fut_trade_night`；missing `top10fut, chain, fut_trade_day, opt_pos_day, walls`
- 選擇權 OI 前日 Chain 來源：Worker 端點備援（快照 chain 缺失），資料日期 `2026-12-16`
- 部分取得欄位 (0)：無
- 註記：--force-rewrite 明示覆蓋（人工指定）
- 註記：同 T0 覆蓋：52 格以本次新抓取覆蓋（該 T0 尚無報告，無凍結對象）
- 真實缺失：0 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (1)：options.pos_change（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-17；到期月份 202612F3；到期日 2026-12-18；合約 32400:C:1;32400:P:1115;32500:P:154;32600:P:55;32700:P:64;32800:P:155;32900:P:85;33000:P:381;33100:P:419;33200:P:339;33300:P:173;33400:P:167;33500:C:15;33500:P:451;33600:P:134;33700:P:145;33800:C:15;33800:P:148;33900:P:177;34000:C:40;34000:P:1937;34100:C:1;34100:P:203;34200:C:17;34200:P:405;34300:P:153;34400:P:166;34500:C:12;34500:P:810;34600:C:9;34600:P:229;34700:C:1;34700:P:339;34800:C:50;34800:P:435;34900:C:3;34900:P:421;35000:C:50;35000:P:2659;35050:C:5;35050:P:197;35100:C:5;35100:P:188;35150:C:2;35150:P:34;35200:C:13;35200:P:396;35250:C:19;35250:P:109;35300:C:36;35300:P:431;35350:C:11;35350:P:74;35400:C:5;35400:P:246;35450:C:1;35450:P:82;35500:C:59;35500:P:1468;35550:C:18;35550:P:212;35600:C:15;35600:P:311;35650:C:14;35650:P:68;35700:C:28;35700:P:180;35750:C:16;35750:P:56;35800:C:93;35800:P:548;35850:C:11;35850:P:163;35900:C:3609;35900:P:1069;35950:C:4;35950:P:64;36000:C:3654;36000:P:2508;36050:C:25;36050:P:85;36100:C:50;36100:P:368;36150:C:31;36150:P:188;36200:C:70;36200:P:448;36250:C:11;36250:P:95;36300:C:103;36300:P:334;36350:C:35;36350:P:102;36400:C:3669;36400:P:627;36450:C:26;36450:P:181;36500:C:3785;36500:P:1508;36550:C:41;36550:P:203;36600:C:2699;36600:P:717;36650:C:35;36650:P:279;36700:C:139;36700:P:477;36750:C:91;36750:P:206;36800:C:286;36800:P:547;36850:C:114;36850:P:296;36900:C:139;36900:P:340;36950:C:85;36950:P:215;37000:C:1547;37000:P:1974;37050:C:121;37050:P:316;37100:C:203;37100:P:299;37150:C:81;37150:P:110;37200:C:289;37200:P:476;37250:C:147;37250:P:107;37300:C:342;37300:P:342;37350:C:151;37350:P:139;37400:C:198;37400:P:429;37450:C:90;37450:P:230;37500:C:798;37500:P:1047;37550:C:110;37550:P:135;37600:C:299;37600:P:329;37650:C:131;37650:P:72;37700:C:814;37700:P:354;37750:C:218;37750:P:277;37800:C:367;37800:P:414;37850:C:160;37850:P:220;37900:C:288;37900:P:328;37950:C:174;37950:P:115;38000:C:1363;38000:P:1177;38050:C:223;38050:P:139;38100:C:242;38100:P:242;38150:C:267;38150:P:122;38200:C:453;38200:P:304;38250:C:186;38250:P:127;38300:C:369;38300:P:213;38350:C:236;38350:P:81;38400:C:385;38400:P:128;38450:C:140;38450:P:71;38500:C:1082;38500:P:155;38550:C:133;38550:P:29;38600:C:567;38600:P:33;38650:C:123;38650:P:18;38700:C:621;38700:P:102;38750:C:152;38750:P:27;38800:C:849;38800:P:28;38850:C:140;38850:P:8;38900:C:321;38900:P:6;38950:C:103;38950:P:7;39000:C:2088;39000:P:248;39050:C:195;39050:P:5;39100:C:1854;39100:P:120;39150:C:368;39150:P:2;39200:C:899;39200:P:9;39250:C:108;39300:C:1406;39300:P:3;39350:C:126;39350:P:1;39400:C:396;39400:P:4;39450:C:128;39450:P:4;39500:C:1019;39500:P:20;39550:C:369;39550:P:3;39600:C:241;39600:P:3;39650:C:69;39700:C:245;39700:P:5;39750:C:242;39750:P:2;39800:C:241;39800:P:1;39850:C:68;39850:P:2;39900:C:118;39900:P:3;39950:C:196;39950:P:5;40000:C:3098;40000:P:2;40050:C:40;40050:P:1;40100:C:100;40150:C:106;40200:C:192;40250:C:66;40300:C:155;40350:C:88;40400:C:66;40450:C:36;40500:C:5770;40500:P:1;40550:C:128;40600:C:121;40600:P:1;40650:C:46;40700:C:52;40750:C:27;40800:C:22;40850:C:7;40900:C:14;40950:C:2;41000:C:887;41000:P:1;41050:C:1;41100:C:8;41150:C:1;41200:C:6;41300:C:5;41350:C:1;41400:C:3;41450:C:6;41500:C:33;41550:C:7;41600:C:10;41650:C:3;41700:C:2;41750:C:3;41800:C:10;42000:C:579;42050:C:2;42100:C:3;42150:C:1;42200:C:5;42300:C:1;42350:C:1;42400:C:6;42400:P:1;42450:C:2;42500:C:25;42550:C:52;42600:C:23;42650:C:2;42900:C:4;42950:C:2;43000:C:65;43100:C:3;43150:C:1;43200:C:1;43250:C:1;43300:C:2;43400:C:7;43500:C:7;43600:C:1;43800:C:5;43900:C:5;44000:C:170;44100:C:1;44200:C:64;44300:C:3;44400:C:4;44500:C:411;44600:C:3;44800:C:4;44900:C:2;45000:C:615;45100:C:8;45300:C:6;45500:C:1;45700:C:1;46000:C:13;46300:C:29;46300:P:1
- 法人部位基準：資料日期 2026-12-17；外資期貨日淨 -2,409；外資選擇權日淨 +1,999；自營商期貨日淨 -1,243；自營商選擇權日淨 +6,862
- 牆位基準：資料日期 2026-12-17；到期月份 202612F3；Call Wall 40,500；Put Wall 35,000；Max Pain 36,500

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-17；估值 1252 檔；6 檔採最近有效收盤價（價格日期 20261209 至 20261217）；Blave 同 T0 交叉驗證 160.5910%；差異 0.029 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；6 檔採最近有效收盤價（價格日期 20261209 至 20261217）。Blave 同 T0 交叉驗證 160.5910%；差異 0.029 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-17）為真相來源，已種入 futures-institutional、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-17 與預期夜盤交易日 2026-12-18 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-17，快照優先）
- TAIFEX 註記：選擇權 OI 前日比較採 Worker 端點備援：T-1 快照 chain 缺失，改以 futures-options-chain?date=2026-12-16 取得前日 chain（資料日期 2026-12-16）
- TAIFEX 註記：前日快照主力月份無法確認（快照值：缺失）；選擇權比較仍僅按當日主力月份及共同合約判定
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | -96.2 | -101,935 | -2,409 | -862 | +1,999 | +1,886 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 投信 | +195.1 | +99,776 | +4,950 | +0 | -2,635 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | +56.9 | -1,155 | -1,243 | -51 | +6,862 | +8,556 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
