# DATA_REPORT_20261217

- 報告日期：`2026-12-18`
- T0 交易日期：`2026-12-17`
- 首次資料產出時間：`2026-12-18 08:29:16`
- 本次更新開始時間：`2026-12-18 09:31:52`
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
- TWSE TWT93U（上市）：資料日期：`20261217`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-18T09:32:12+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261217`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-18T09:32:16+08:00`；狀態：`available_after_schedule`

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
| S&P 500 | ^GSPC | 7,196.60 | 222.52 | +3.19 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 24,420.18 | 971.68 | +4.14 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,406.29 | 1,153.62 | +4.39 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 48,973.79 | 1,057.37 | +2.21 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 10,180.03 | 810.10 | +8.65 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 20.38 | -3.39 | -14.26 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 59,765.96 | 1,732.85 | +2.99 | 2026-12-17 | 2026-12-18T01:32:21+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,153.66 | 113.97 | +2.26 | 2026-12-17 | 2026-12-18T01:32:21+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 21,872.67 | -84.14 | -0.38 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,616.04 | -6.10 | -0.17 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,813.23 | 7.04 | +0.07 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,226.75 | 254.50 | +3.65 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 27,430.00 | 1,181.00 | +4.50 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 49,272.00 | 1,336.00 | +2.79 | 2026-12-17 | 2026-12-18T01:32:19+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,681.40 | 74.40 | +2.85 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.81 | 0.10 | 17-DEC-26 | 2026-12-18T01:32:23+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.97 | 0.08 | 2026-12-17 | 2026-12-18T01:32:24+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.41 | 0.08 | 17-DEC-26 | 2026-12-18T01:32:23+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.36 | 0.07 | 2026-12-17 | 2026-12-18T01:32:24+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.06 | -0.01 | -0.03 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 105.96 | -0.66 | -0.62 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.30 | -0.84 | -0.52 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,341.78 | -11.42 | -0.84 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 357.07 | 23.67 | +7.10 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 13.68 | 0.93 | +7.29 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 33.84 | 2.72 | +8.74 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 80.35 | 2.01 | +2.57 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,722.90 | 84.10 | +2.31 | 2026-12-17 | 2026-12-18T01:32:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 45,404.82 | 1,416.28 | +3.22 | 2026-12-18 | 2026-12-18T01:32:20+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：房市管制再鬆綁激勵 營建股九檔亮燈漲停
  - 來源：Yahoo 台股；發布時間：2026-12-18T01:16:02Z；台北時間：2026-12-18 09:16
  - 摘要：營建股全面大漲！央行昨（17）日宣布升息半碼，同步鬆綁房市信用管制，激勵營建股今（18）日早盤全面走揚，包括興富發（2542）、華固（2548）等9檔個股攻上漲停。資深台股分析師李永年表示，除了房市信用管制放寬，年底也是建商入帳旺季，預期營
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%A4%AE%E8%A1%8C%E9%AC%86%E7%B6%81%E4%BF%A1%E7%94%A8%E7%AE%A1%E5%88%B6%EF%BC%81%E8%88%88%E5%AF%8C%E7%99%BC%E3%80%81%E8%8F%AF%E5%9B%BA%E7%AD%899%E6%AA%94%E7%87%9F%E5%BB%BA%E8%82%A1%E9%A3%86%E6%BC%B2%E5%81%9C-%E5%88%86%E6%9E%90%E5%B8%AB%EF%BC%9A%E5%B9%B4%E5%BA%95%E5%89%8D%E6%9C%89%E6%9C%9B%E7%B6%AD%E6%8C%81%E9%AB%98%E6%AA%94%E9%9C%87%E7%9B%AA-012838674.html
- 事件2：聯發科、日月光漲4% 台股早盤一度漲返3萬9
  - 來源：Yahoo 台股；發布時間：2026-12-18T01:07:00Z；台北時間：2026-12-18 09:07
  - 摘要：[FTNN新聞網]記者陳宣穎／綜合報導受惠AI與半導體族群強勢反彈、晶片出口管制疑慮降溫，以及美國就業數據亮眼帶動，美股週四（17日）四大指數強勢反彈，道瓊...
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E9%87%8D%E8%BF%943%E8%90%AC9-%E5%8F%B0%E7%A9%8D%E9%9B%BB%E8%A1%9D%E4%B8%8A2160%E5%85%83-%E8%81%AF%E7%99%BC%E7%A7%91-%E6%97%A5%E6%9C%88%E5%85%89%E9%A3%86%E6%BC%B24-010700616.html
- 事件3：美光庫藏股額度增 財報公布股價仍跌逾7%
  - 來源：Yahoo 台股；發布時間：2026-12-18T00:53:29Z；台北時間：2026-12-18 08:53
  - 摘要：據美國財經媒體《CNBC》的報導，美光上年同期營收為136.4億美元。倫敦證券交易所集團（LSEG）彙整的分析師原先預估，本季營收為621.2億美元、調整後每股盈餘為38.34美元，美光實際公布的調整後每股盈餘為39.93美元。反映營收扣除
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E5%85%89q1%E7%87%9F%E6%94%B6%E5%B9%B4%E5%A2%9E%E9%80%BE4%E5%80%8D-%E8%B2%A1%E5%A0%B1%E5%85%AC%E5%B8%83%E5%BE%8C%E8%82%A1%E5%83%B9%E5%8D%BB%E8%B7%8C%E9%80%BE7-005329656.html
- 事件4：鴻海子公司出事！輝達晶片遭竊至少10人涉案
  - 來源：Yahoo 台股；發布時間：2026-12-17T16:05:39Z；台北時間：2026-12-18 00:05
  - 摘要：輝達（NVIDIA）近期深陷晶片走私、轉運風暴，台灣也傳出相關爭議。據《TVBS新聞網》報導，鴻海集團旗下鴻佰科技新竹湖口廠有近百片輝達晶片失竊，初步了解涉案嫌犯至少10人，包含主管與員工，失竊晶片疑似被銷往香港及中國大陸。鴻海17日回應，
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%B4%BB%E4%BD%B0%E7%88%86%E5%85%A7%E9%AC%BC-%E8%BF%91%E7%99%BE%E7%89%87%E8%BC%9D%E9%81%94%E6%99%B6%E7%89%87%E9%81%AD%E5%81%B7%E9%81%8B-%E7%96%91%E9%8A%B7%E5%BE%80%E4%B8%AD%E6%B8%AF-%E9%80%BE10%E5%90%8D%E4%B8%BB%E7%AE%A1%E5%93%A1%E5%B7%A5%E6%B6%89%E6%A1%88-%E9%B4%BB%E6%B5%B7-160539214.html
- 事件5：杜金龍曝「W底成形」點名補漲與作帳行情等指標股
  - 來源：Yahoo 台股；發布時間：2026-12-17T19:05:00Z；台北時間：2026-12-18 03:05
  - 摘要：台股歷經萬點修正後強勢反彈，資深分析師杜金龍認為W底打底訊號浮現，點名台積電、創意、世芯-KY及記憶體、面板股，並分享年底作帳行情與零股五等份操作策略。（記者唐家興）
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E6%9A%B4%E8%B7%8C%E5%BE%8C%E5%BC%B7%E5%BD%88-%E6%9D%9C%E9%87%91%E9%BE%8D%E6%9B%9D-w%E5%BA%95%E6%88%90%E5%BD%A2-%E9%BB%9E%E5%90%8D%E9%80%99%E5%B9%BE%E6%AA%94%E5%B9%B4%E5%BA%95%E4%BD%9C%E5%B8%B3%E9%A3%86%E8%82%A1-190500685.html
- 事件6：道瓊漲逾千點、費半暴漲8.6% 輝達反彈超過11%
  - 來源：Yahoo 台股；發布時間：2026-12-17T21:35:33Z；台北時間：2026-12-18 05:35
  - 摘要：美股週四大反彈，道瓊漲2.21%、那指漲4.14%，費半暴漲8.65%，科技與半導體股領漲。 輝達大漲11.9%，帶動晶片股走揚；市場亦關注其國安與美國晶片出口管制審查。 美國初領失業金降至18.1萬，VIX跌至一週低點，但對AI交易與Fe
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-%E8%BC%9D%E9%81%94%E9%A3%86%E8%BF%9112-%E8%B2%BB%E5%8D%8A%E5%A4%A7%E6%BC%B28-%E9%82%A3%E6%8C%87%E5%BC%B7%E5%BD%884-%E7%A7%91%E6%8A%80%E8%82%A1%E9%A0%98%E8%BB%8D%E5%8F%8D%E5%BD%88-213533428.html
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
  - 來源：CNBC；發布時間：Fri, 18 Dec 2026 00:00:10 GMT；台北時間：2026-12-18 08:00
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
| 前十大交易人多方 OI | 104,488 | 沿用前版（原來源：TAIFEX Proxy） |
| 前十大交易人空方 OI | 89,358 | 沿用前版（原來源：TAIFEX Proxy） |
| 前十大交易人多空淨 OI | +15,130 | 沿用前版（原來源：TAIFEX Proxy） |
| 多空淨 OI 變化 | +2,572 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-16)） |
- 資料日期：2026-12-17 (TypeOfTraders=0 全部交易人；契約月份 202701)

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
| 前十大交易人多方 OI | 104,488 | 沿用前版（原來源：TAIFEX Proxy） |
| 前十大交易人空方 OI | 89,358 | 沿用前版（原來源：TAIFEX Proxy） |
| 前十大交易人多空淨 OI | +15,130 | 沿用前版（原來源：TAIFEX Proxy） |
| 前十大交易人多空淨 OI 變化 | +2,572 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-16)） |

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
| 本次報告產製時間 | 2026-12-18 09:31:52 | 本機 |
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
| Call／Put 成交量比例變化 | 7.03 | 百分點（pp） | 沿用前版（原來源：TAIFEX Proxy） |
| Call／Put OI 比例變化 | 23.21 | 百分點（pp） | 沿用前版（原來源：TAIFEX Proxy） |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX OpenAPI PutCallRatio`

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
| Gamma Wall 價位 | 39,000.00 | options-market-structure-compact (proxy) |
| Gamma Wall 來源到期月份 | 202612F3 | options-market-structure-compact (proxy) |
| Gamma Wall 來源到期日 | 2026-12-18 | options-market-structure-compact (proxy) |
| GEX 實際使用到期月份 | unavailable | unavailable |
| GEX 實際到期日 | unavailable | unavailable |
| Options Key Levels 主到期月份 | 202612F3 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-17 | TAIFEX Proxy (options-market-structure-compact (proxy)) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 Proxy（非正式 GEX 模型結果） | options-market-structure-compact (proxy) |
| Gamma Flip 價位 | 37,039.39 | options-market-structure-compact (proxy) |
| Gamma Flip 來源到期月份 | 202612F3 | options-market-structure-compact (proxy) |
| Gamma Flip 來源到期日 | 2026-12-18 | options-market-structure-compact (proxy) |
| Gamma Flip 資料日期 | 2026-12-17 | TAIFEX Proxy (options-market-structure-compact (proxy)) |
| GEX 實際使用到期月份 | unavailable | unavailable |
| GEX 實際到期日 | unavailable | unavailable |
| GEX 資料日期 | unavailable | unavailable |
| 主到期月份（Key Levels） | 202612F3 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 57,388 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 0 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 38,717 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 0 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**Gamma Flip Proxy 零交叉搜尋診斷**
- 搜尋標的區間：34,440.51～42,093.95
- 搜尋步長／計算次數：10.00／261
- 起點／終點 Net GEX：-1,543,641,507.32／2,135,850.49
- 搜尋區間最低／最高 Net GEX：-1,577,598,491.27／2,135,850.49
- 正負號交叉次數：1
- 注意：本段診斷與上方 Proxy Flip 使用同一來源欄位；它不是正式 GEX 模型的零交叉結果，也不代表 Dealer 實際淨部位。

**Gamma Proxy 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-17","chain_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":446},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":226,"delta_rows":226},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":424,"delta_rows":424},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":152,"delta_rows":152}],"selected":{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**TAIFEX Delta 原始資料與 Parser 階段診斷**
```json
{"requested_date":"2026-12-17","source":"taifex_csv","fallback_used":false,"csv_duration_ms":1770,"attempts":[{"source":"taifex_csv","duration_ms":1770,"http_status":200,"bytes":410908,"parser":{"requested_date":"2026-12-17","source_date":"2026-12-17","published_at":"2026/12/17 04:36:35 PM","input_lines":8302,"txo_rows":3014,"parsed_rows":3014,"invalid_rows":0,"call_rows":1507,"put_rows":1507},"accepted_txo_rows":3014}],"parser":{"requested_date":"2026-12-17","source_date":"2026-12-17","published_at":"2026/12/17 04:36:35 PM","input_lines":8302,"txo_rows":3014,"parsed_rows":3014,"invalid_rows":0,"call_rows":1507,"put_rows":1507},"final_rows":3014}
```

**Gamma Flip Proxy 擴大區間診斷（±15%）**
- 搜尋標的區間：32,527.15～44,007.31
- 搜尋步長／計算次數：10.00／1149
- 起點／終點 Net GEX：-751,262,270.89／339,729,691.86
- 搜尋區間最低／最高 Net GEX：-1,577,593,399.62／7,263,541,508.06
- 正負號交叉次數：1
- 擴大區間診斷 Flip：37,039.39

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | unavailable | 端點未提供 |
| Gross GEX（標的變動 1%） | unavailable | 端點未提供 |
| 模型品質 | unavailable | unavailable |
| 部位正負號假設 | unavailable | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | unavailable | 資料日期：2026-12-17 |
| 正 Net GEX 最大履約價 | unavailable | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | unavailable | 依 Net GEX 排序 |
- GEX 明細 unavailable；不以 Wall／Flip proxy 代替。

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 36,500 | TAIFEX Proxy |
| 對應到期月份 | 202612F3 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-16→2026-12-17) | +600 | TAIFEX Proxy snapshots (2026-12-16) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 92,310 | 90,311 | +1,999 | 85,762 | 83,876 | +1,886 | +113 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信 | 536 | 3,171 | -2,635 | 0 | 0 | +0 | -2,635 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 | 75,549 | 68,687 | +6,862 | 47,830 | 39,274 | +8,556 | -1,694 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計 | 168,395 | 162,169 | +6,226 | 133,592 | 123,150 | +10,442 | -4,216 | 沿用前版（原來源：TAIFEX Proxy） |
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
| 買權多方 OI | 7,830 | 沿用前版（原來源：TAIFEX Proxy） |
| 買權空方 OI | 9,813 | 沿用前版（原來源：TAIFEX Proxy） |
| 買權多空淨 OI | -1,983 | 沿用前版（原來源：TAIFEX Proxy） |
| 買權多空淨 OI 變化 | +584 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-16)） |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 5,368 | 沿用前版（原來源：TAIFEX Proxy） |
| 賣權空方 OI | 5,299 | 沿用前版（原來源：TAIFEX Proxy） |
| 賣權多空淨 OI | +69 | 沿用前版（原來源：TAIFEX Proxy） |
| 賣權多空淨 OI 變化 | +15 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-16)） |
- 資料日期：買權 2026-12-17／賣權 2026-12-17 (TypeOfTraders=0 全部交易人；契約月份 202701)

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +2,572 | — | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-16)） |
| 買權前十大 | +584 | — | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-16)） |
| 賣權前十大 | +15 | — | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-16)） |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-17；本次報告產製時間：2026-12-18 09:31:52；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：`unavailable`（未取得與 T0 完全相符的快照）
- Worker KV 前日快照（T-1 2026-12-16）：日期 `2026-12-16`；collection_status `partial`；coverage.complete `false`
- Worker KV 前日快照：available `top10opt, fut_trade_night`；missing `top10fut, chain, fut_trade_day, opt_pos_day, walls`
- 選擇權 OI 前日 Chain 來源：Worker 端點備援（快照 chain 缺失），資料日期 `2026-12-16`
- 部分取得欄位 (0)：無
- 註記：--force-rewrite 明示覆蓋（人工指定）
- 註記：同 T0 保護：56 格沿用前版有值（本次抓取缺失不覆寫）
- 註記：同 T0 覆蓋：76 格以本次新抓取覆蓋（該 T0 尚無報告，無凍結對象）
- 真實缺失：22 格（unavailable 格，扣除說明文字；未取得欄位清單為欄位盤點，非格數）
- 未取得欄位 (10)：options.pos_change, futures.top10_change, options.top10_change, options.top10_call.buy_oi, options.top10_call.sell_oi, options.top10_call.net_oi, options.top10_put.buy_oi, options.top10_put.sell_oi, options.top10_put.net_oi, worker.snapshot_bundle
- 主力選擇權 chain 基準：資料日期 2026-12-17；到期月份 202612F3；到期日 2026-12-18；合約 32400:C:1;32400:P:1115;32500:P:154;32600:P:55;32700:P:64;32800:P:155;32900:P:85;33000:P:381;33100:P:419;33200:P:339;33300:P:173;33400:P:167;33500:C:15;33500:P:451;33600:P:134;33700:P:145;33800:C:15;33800:P:148;33900:P:177;34000:C:40;34000:P:1937;34100:C:1;34100:P:203;34200:C:17;34200:P:405;34300:P:153;34400:P:166;34500:C:12;34500:P:810;34600:C:9;34600:P:229;34700:C:1;34700:P:339;34800:C:50;34800:P:435;34900:C:3;34900:P:421;35000:C:50;35000:P:2659;35050:C:5;35050:P:197;35100:C:5;35100:P:188;35150:C:2;35150:P:34;35200:C:13;35200:P:396;35250:C:19;35250:P:109;35300:C:36;35300:P:431;35350:C:11;35350:P:74;35400:C:5;35400:P:246;35450:C:1;35450:P:82;35500:C:59;35500:P:1468;35550:C:18;35550:P:212;35600:C:15;35600:P:311;35650:C:14;35650:P:68;35700:C:28;35700:P:180;35750:C:16;35750:P:56;35800:C:93;35800:P:548;35850:C:11;35850:P:163;35900:C:3609;35900:P:1069;35950:C:4;35950:P:64;36000:C:3654;36000:P:2508;36050:C:25;36050:P:85;36100:C:50;36100:P:368;36150:C:31;36150:P:188;36200:C:70;36200:P:448;36250:C:11;36250:P:95;36300:C:103;36300:P:334;36350:C:35;36350:P:102;36400:C:3669;36400:P:627;36450:C:26;36450:P:181;36500:C:3785;36500:P:1508;36550:C:41;36550:P:203;36600:C:2699;36600:P:717;36650:C:35;36650:P:279;36700:C:139;36700:P:477;36750:C:91;36750:P:206;36800:C:286;36800:P:547;36850:C:114;36850:P:296;36900:C:139;36900:P:340;36950:C:85;36950:P:215;37000:C:1547;37000:P:1974;37050:C:121;37050:P:316;37100:C:203;37100:P:299;37150:C:81;37150:P:110;37200:C:289;37200:P:476;37250:C:147;37250:P:107;37300:C:342;37300:P:342;37350:C:151;37350:P:139;37400:C:198;37400:P:429;37450:C:90;37450:P:230;37500:C:798;37500:P:1047;37550:C:110;37550:P:135;37600:C:299;37600:P:329;37650:C:131;37650:P:72;37700:C:814;37700:P:354;37750:C:218;37750:P:277;37800:C:367;37800:P:414;37850:C:160;37850:P:220;37900:C:288;37900:P:328;37950:C:174;37950:P:115;38000:C:1363;38000:P:1177;38050:C:223;38050:P:139;38100:C:242;38100:P:242;38150:C:267;38150:P:122;38200:C:453;38200:P:304;38250:C:186;38250:P:127;38300:C:369;38300:P:213;38350:C:236;38350:P:81;38400:C:385;38400:P:128;38450:C:140;38450:P:71;38500:C:1082;38500:P:155;38550:C:133;38550:P:29;38600:C:567;38600:P:33;38650:C:123;38650:P:18;38700:C:621;38700:P:102;38750:C:152;38750:P:27;38800:C:849;38800:P:28;38850:C:140;38850:P:8;38900:C:321;38900:P:6;38950:C:103;38950:P:7;39000:C:2088;39000:P:248;39050:C:195;39050:P:5;39100:C:1854;39100:P:120;39150:C:368;39150:P:2;39200:C:899;39200:P:9;39250:C:108;39300:C:1406;39300:P:3;39350:C:126;39350:P:1;39400:C:396;39400:P:4;39450:C:128;39450:P:4;39500:C:1019;39500:P:20;39550:C:369;39550:P:3;39600:C:241;39600:P:3;39650:C:69;39700:C:245;39700:P:5;39750:C:242;39750:P:2;39800:C:241;39800:P:1;39850:C:68;39850:P:2;39900:C:118;39900:P:3;39950:C:196;39950:P:5;40000:C:3098;40000:P:2;40050:C:40;40050:P:1;40100:C:100;40150:C:106;40200:C:192;40250:C:66;40300:C:155;40350:C:88;40400:C:66;40450:C:36;40500:C:5770;40500:P:1;40550:C:128;40600:C:121;40600:P:1;40650:C:46;40700:C:52;40750:C:27;40800:C:22;40850:C:7;40900:C:14;40950:C:2;41000:C:887;41000:P:1;41050:C:1;41100:C:8;41150:C:1;41200:C:6;41300:C:5;41350:C:1;41400:C:3;41450:C:6;41500:C:33;41550:C:7;41600:C:10;41650:C:3;41700:C:2;41750:C:3;41800:C:10;42000:C:579;42050:C:2;42100:C:3;42150:C:1;42200:C:5;42300:C:1;42350:C:1;42400:C:6;42400:P:1;42450:C:2;42500:C:25;42550:C:52;42600:C:23;42650:C:2;42900:C:4;42950:C:2;43000:C:65;43100:C:3;43150:C:1;43200:C:1;43250:C:1;43300:C:2;43400:C:7;43500:C:7;43600:C:1;43800:C:5;43900:C:5;44000:C:170;44100:C:1;44200:C:64;44300:C:3;44400:C:4;44500:C:411;44600:C:3;44800:C:4;44900:C:2;45000:C:615;45100:C:8;45300:C:6;45500:C:1;45700:C:1;46000:C:13;46300:C:29;46300:P:1
- 法人部位基準：資料日期 2026-12-17；外資期貨日淨 -2,409；外資選擇權日淨 +1,999；自營商期貨日淨 -1,243；自營商選擇權日淨 +6,862
- 牆位基準：資料日期 2026-12-17；到期月份 202612F3；Call Wall 40,500；Put Wall 35,000；Max Pain 36,500
- 全域時間預算降級（reason=budget，誠實 unavailable）：taifex_official、taifex_official_get、snapshot:2026-12-17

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
- TAIFEX 註記：GEX Worker 診斷：code=TXO_DELTA_FETCH_FAILED；stage=delta_fetch；HTTP=502；TAIFEX Daily Delta not found；OpenAPI Delta date unknown does not contain requested 2026-12-17
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-17，快照優先）
- TAIFEX 註記：Gamma 原始端點不可用（上游 502）；已由 options-market-structure-compact (proxy) 備援取得（Wall 有值；Flip 有值）
- TAIFEX 註記：逐履約價 GEX／Net GEX／Gross GEX 未取得或資料不完整，標 unavailable（不以 Wall/Flip proxy 代替）
- TAIFEX 註記：選擇權 OI 前日比較採 Worker 端點備援：T-1 快照 chain 缺失，改以 futures-options-chain?date=2026-12-16 取得前日 chain（資料日期 2026-12-16）
- TAIFEX 註記：前日快照主力月份無法確認（快照值：缺失）；選擇權比較仍僅按當日主力月份及共同合約判定
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | -96.2 | -101,935 | -2,409 | -862 | +1,999 | +1,886 | 避險／對沖 | 分歧 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 投信 | +195.1 | +99,776 | +4,950 | +0 | -2,635 | +0 | 避險／對沖 | 分歧 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 自營商 | +56.9 | -1,155 | -1,243 | -51 | +6,862 | +8,556 | 避險／對沖 | 強避險 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
