# DATA_REPORT_20261216

- 報告日期：`2026-12-17`
- T0 交易日期：`2026-12-16`
- 首次資料產出時間：`2026-12-17 08:29:47`
- 本次更新開始時間：`2026-12-17 09:05:02`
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
| 加權指數 | 36,866.52 | 點 | twse-proxy |
| 開盤 | 35,875.92 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 36,947.41 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 34,847.88 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 36,866.52 | 點 | twse-proxy |
| 漲跌點數 | 764.46 | 點 | twse-proxy |
| 漲跌幅 | +2.12 | % | twse-proxy |
| 成交金額 | 8,955.4 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 715 | twse-proxy |
| 下跌家數 | 281 | twse-proxy |
| 平盤家數 | 79 | twse-proxy |
| 漲停家數 | 30 | twse-proxy |
| 跌停家數 | 0 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 568 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 241 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 65 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 23 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 2 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +0.6 | 億元 | twse-proxy /institutional |
| 投信 | +11.8 | 億元 | twse-proxy /institutional |
| 自營商 | +33.7 | 億元 | twse-proxy /institutional |
| 三大法人合計 | +46.1 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-16；估值 1252 檔；3 檔採最近有效收盤價（價格日期 20261209 至 20261216）；Blave 同 T0 交叉驗證 152.7620%；差異 0.491 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,475.6 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +9.2 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 192,811 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | -35,941 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 153.25 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-16；估值 1252 檔；3 檔採最近有效收盤價（價格日期 20261209 至 20261216）；Blave 同 T0 交叉驗證 152.7620%；差異 0.491 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx OpenAPI tpex_margin_sbl（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,572,345 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,413,165.71 | 1,996,411.845 | 19,409,577.555 | 張 |
| 借券賣出增減 | -265,712.657 | +3,005.185 | -262,707.472 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx OpenAPI tpex_margin_sbl（上櫃）；增減來源：TPEx OpenAPI tpex_margin_sbl（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261216`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-17T09:05:18+08:00`；狀態：`available_after_schedule`
- TPEx OpenAPI tpex_margin_sbl（上櫃）：資料日期：`20261216`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-17T09:06:00+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 8,955.4 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,659.9 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 10,615.3 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 6,893.46 | -91.12 | -1.30 | 2026-12-15 | 2026-12-17T01:06:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 23,448.50 | 342.07 | +1.48 | 2026-12-16 | 2026-12-17T01:06:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 26,252.68 | 524.20 | +2.04 | 2026-12-16 | 2026-12-17T01:06:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 47,916.42 | 202.91 | +0.43 | 2026-12-16 | 2026-12-17T01:06:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,369.93 | 529.74 | +5.99 | 2026-12-16 | 2026-12-17T01:06:03+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 23.77 | -1.63 | -6.42 | 2026-12-16 | 2026-12-17T01:06:03+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 58,033.11 | -165.10 | -0.28 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,039.69 | 29.65 | +0.59 | 2026-12-16 | 2026-12-17T01:06:05+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 21,956.81 | -169.55 | -0.77 | 2026-12-16 | 2026-12-17T01:06:03+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,622.14 | -5.42 | -0.15 | 2026-12-16 | 2026-12-17T01:06:03+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,806.19 | 34.32 | +0.32 | 2026-12-16 | 2026-12-17T01:06:03+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,044.00 | 145.00 | +2.10 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 26,584.00 | 835.50 | +3.24 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 48,370.00 | 613.00 | +1.28 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,627.60 | 39.00 | +1.51 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.71 | 0.04 | 16-DEC-26 | 2026-12-17T01:06:07+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.89 | 0.06 | 2026-12-16 | 2026-12-17T01:06:07+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.33 | 0.06 | 16-DEC-26 | 2026-12-17T01:06:07+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.30 | 0.05 | 2026-12-16 | 2026-12-17T01:06:07+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.06 | -0.04 | -0.12 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.53 | 0.81 | +0.77 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 162.10 | 0.31 | +0.19 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,352.08 | 11.19 | +0.83 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 333.40 | 15.99 | +5.04 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.75 | 0.72 | +5.99 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 31.12 | 2.31 | +8.02 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 78.79 | 2.71 | +3.56 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,675.90 | -62.20 | -1.66 | 2026-12-16 | 2026-12-17T01:06:04+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 44,693.75 | 459.36 | +1.04 | 2026-12-17 | 2026-12-17T01:06:04+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：美國撤除暫扣令 巨大自行車商品全面恢復輸美
  - 來源：Yahoo 台股；發布時間：2026-12-16T14:46:23Z；台北時間：2026-12-16 22:46
  - 摘要：巨大集團（9921）宣布，美國海關暨邊境保護局已於16日（美東時間）正式發布公告，撤除先前於2025年9月24日針對巨大集團台灣製造廠所發布之暫扣令。即日起，巨大台灣廠區生產之所有自行車、自行車零配件及相關產品，皆可全面恢復正常出口至美國市
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%B7%A8%E5%A4%A7%E6%8D%B7%E5%AE%89%E7%89%B9%E6%9A%AB%E6%89%A3%E4%BB%A4%E6%92%A4%E9%99%A4%EF%BC%81%E5%8D%B3%E6%97%A5%E8%B5%B7%E8%87%AA%E8%A1%8C%E8%BB%8A%E5%95%86%E5%93%81%E5%85%A8%E9%9D%A2%E6%81%A2%E5%BE%A9%E8%BC%B8%E7%BE%8E-144623215.html
- 事件2：聯電大手筆追加近1400億資本預算 並向智原買技術
  - 來源：Yahoo 台股；發布時間：2026-12-16T11:14:51Z；台北時間：2026-12-16 19:14
  - 摘要：晶圓代工大廠聯電（2303）於今（16）日召開重訊記者會，資深處長林俊宏表示，董事會決議聯電將用新台幣1,389.26億元的資本預算執行案以支應產能建置需求，同時也核准向旗下矽智財（IP）大廠智原科技（3035）取得無形資產、IP授權及相關
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%81%AF%E9%9B%BB%E5%A4%A7%E6%89%8B%E7%AD%86%E6%93%B4%E7%94%A2%EF%BC%81%E8%BF%BD%E5%8A%A0%E8%BF%911400%E5%84%84%E5%85%83%E8%B3%87%E6%9C%AC%E6%94%AF%E5%87%BA%E9%A0%90%E7%AE%97-111451986.html
- 事件3：台指期夜盤嗨漲935點 台股今拚續攻
  - 來源：Yahoo 台股；發布時間：2026-12-16T22:25:00Z；台北時間：2026-12-17 06:25
  - 摘要：美股四大指數全面收紅，費半狂飆5.99%，台積電ADR漲逾5%，台指期夜盤大漲935點，台股今（17）日開盤可望延續反彈走勢。
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%9B%A4%E5%89%8D-ai%E8%82%A1%E5%A4%A7%E5%8F%8D%E6%94%BB%E8%B2%BB%E5%8D%8A%E9%A3%86%E8%BF%916-%E5%8F%B0%E6%8C%87%E5%A4%9C%E7%9B%A4%E6%BC%B2935%E9%BB%9E-%E5%8F%B0%E8%82%A1%E4%BB%8A%E6%9C%89%E6%88%B2%E6%8B%9A%E7%BA%8C%E6%94%BB-222500259.html
- 事件4：00406A昨爆146萬張量 國家隊買成冠軍、外資也加碼
  - 來源：Yahoo 台股；發布時間：2026-12-16T10:47:00Z；台北時間：2026-12-16 18:47
  - 摘要：台股今（16）日大漲764點收36866點，上演驚天逆轉秀。其中，主動中信台灣收益（00406A）獲外資由賣轉買加碼逾6萬張，且「國家隊」八大行庫砸逾3億元敲進5萬張，勇奪買超冠軍。00406A盤中震盪翻紅，終場大漲4.05%收6.16元，
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%9C%8B%E5%AE%B6%E9%9A%8A%E7%A0%B83%E5%84%84%E5%8A%A0%E7%A2%BC00406a-%E6%88%90%E4%BA%A4%E7%88%86146%E8%90%AC%E5%A4%A9%E9%87%8F-104700193.html
- 事件5：同股不同價 中信金將以310億全現金收購安泰銀
  - 來源：Yahoo 台股；發布時間：2026-12-16T11:37:48Z；台北時間：2026-12-16 19:37
  - 摘要：年關將近，金融圈又傳花田喜事！中信金（2891）、安泰銀（2849）16日晚間雙雙赴台灣證交所召開重大訊息記者會，中信金董事會通過擬砸約310億元以全現金方式收購安泰銀行，創下台灣金融史上首見的「同股不同價」交易模式，即安泰銀兩大股東隆力以
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%87%91%E8%9E%8D%E4%BD%B5%E8%B3%BC%E5%8F%88%E4%B8%80%E6%A8%81%EF%BC%81%E4%B8%AD%E4%BF%A1%E9%87%91%E8%81%98%E9%87%91310%E5%84%84%E5%85%83%E8%BF%8E%E5%A8%B6%E5%AE%89%E6%B3%B0%E9%8A%80-%E6%8F%9B%E7%AE%97%E6%AF%8F%E8%82%A1206%E5%85%83-114327062.html
- 事件6：半導體、記憶體族群回神 費半飆近6%、台股ADR全收高
  - 來源：Yahoo 台股；發布時間：2026-12-16T22:02:06Z；台北時間：2026-12-17 06:02
  - 摘要：蘋果、美光簽85億美元合作；Anthropic傳籌170億美元買輝達晶片，費半飆近6%，台積電ADR漲。 道瓊漲202點終結連5黑，那指重返今年正報酬；記憶體與半導體股領漲，美光、威騰、SanDisk齊噴。 美國零售銷售具韌性，但工業生產與
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-ai%E8%82%A1%E5%9B%9E%E7%A5%9E-%E8%B2%BB%E5%8D%8A%E9%A3%86%E8%BF%916-%E5%8F%B0%E7%A9%8Dadr%E6%BC%B2%E8%B6%855-%E7%BE%8E%E5%85%89-220206020.html
- 事件7：Federal Reserve Board issues enforcement actions with former employee of BancFirst, former employee of Bank of Hawaii, and former employee of Frost Bank
  - 來源：Federal Reserve；發布時間：Fri, 11 Dec 2026 16:00:00 GMT；台北時間：2026-12-12 00:00
  - 摘要：Federal Reserve Board issues enforcement actions with former employee of BancFirst, former employee of Bank of Hawaii, and former employee of Frost Ba
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/enforcement20261211a.htm
- 事件8：Dr. Oz missed ethics deadline, sold hospital bonds on day of federal funding announcement
  - 來源：CNBC；發布時間：Wed, 16 Dec 2026 23:10:02 GMT；台北時間：2026-12-17 07:10
  - 摘要：Oz has been a leading figure in the Trump administration's crackdown on fraud, waste and abuse in federal healthcare programs.
  - 原文連結：https://www.cnbc.com/2026/12/16/dr-mehmet-oz-trump-medicare-jpmorgan-stock-ethics-disclosure.html
- 事件9：Gov. Abbott looks to cement his legacy with TSMC’s $22 billion Texas buildout plan
  - 來源：CNBC；發布時間：Wed, 16 Dec 2026 23:18:14 GMT；台北時間：2026-12-17 07:18
  - 摘要：TSMC confirmed on Wednesday that it plans to spend $22.6 billion to expand in Texas.
  - 原文連結：https://www.cnbc.com/2026/12/16/abbott-cements-legacy-with-tsmcs-22-billion-texas-expansion-plan.html
- 事件10：Kalshi traders give nearly 50% odds that bitcoin hits $25,000 before $100,000
  - 來源：CNBC；發布時間：Wed, 16 Dec 2026 21:18:51 GMT；台北時間：2026-12-17 05:18
  - 摘要：After a federal agency's early December warning to upgrade security infrastructure, traders gave 60% odds bitcoin will fall to $25,000 before hitting 
  - 原文連結：https://www.cnbc.com/2026/12/16/nearly-50percent-odds-that-bitcoin-hits-25000-before-100000-per-kalshi-.html
- 事件11：Jim Cramer explains why Wall Street needs some bad news — but not too much of it
  - 來源：CNBC；發布時間：Wed, 16 Dec 2026 23:14:02 GMT；台北時間：2026-12-17 07:14
  - 摘要："Going forward, bad news is good news and good news is bad news," the "Mad Money" host said.
  - 原文連結：https://www.cnbc.com/2026/12/16/cramer-why-wall-street-needs-some-bad-news-but-not-too-much-of-it.html
- 事件12：$200 million worth of Nvidia chips found in stolen tractor-trailers in California
  - 來源：CNBC；發布時間：Wed, 16 Dec 2026 23:11:24 GMT；台北時間：2026-12-17 07:11
  - 摘要：Nvidia is already facing questions from Congress about the distribution and sales of its AI chips in the wake of the Jensen Huang scandal.
  - 原文連結：https://www.cnbc.com/2026/12/16/nvidia-chips-stolen-tractor-trailers.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-16

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 35,650 | 點 | TAIFEX Proxy |
| 最高價 | 37,080 | 點 | TAIFEX Proxy |
| 最低價 | 34,982 | 點 | TAIFEX Proxy |
| 收盤價 | 36,915 | 點 | TAIFEX Proxy |
| 漲跌點數 | +774 | 點 | TAIFEX Proxy |
| 漲跌幅 | +2.14 | % | TAIFEX Proxy |
| 成交量 | 73,545 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 37,080 / 34,982 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 36,896 | 點 | TAIFEX Proxy |
| 最高價 | 37,894 | 點 | TAIFEX Proxy |
| 最低價 | 36,779 | 點 | TAIFEX Proxy |
| 收盤價 | 37,849 | 點 | TAIFEX Proxy |
| 漲跌點數 | +935 | 點 | TAIFEX Proxy |
| 漲跌幅 | +2.53 | % | TAIFEX Proxy |
| 成交量 | 41,066 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 37,894 / 36,779 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 6,211 | TAIFEX Proxy |
| 外資空方 OI | 105,782 | TAIFEX Proxy |
| 外資多空淨 OI | -99,571 | TAIFEX Proxy |
| 投信多方 OI | 98,642 | TAIFEX Proxy |
| 投信空方 OI | 3,816 | TAIFEX Proxy |
| 投信多空淨 OI | +94,826 | TAIFEX Proxy |
| 自營商多方 OI | 3,123 | TAIFEX Proxy |
| 自營商空方 OI | 3,003 | TAIFEX Proxy |
| 自營商多空淨 OI | +120 | TAIFEX Proxy |
| 三大法人合計多方 OI | 107,976 | TAIFEX Proxy |
| 三大法人合計空方 OI | 112,601 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -4,625 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -7,639 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | -2,249 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | +2,355 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 101,369 | TAIFEX Proxy |
| 前十大交易人空方 OI | 88,811 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +12,558 | TAIFEX Proxy |
| 多空淨 OI 變化 | unavailable | unavailable |
- 資料日期：2026-12-16 (TypeOfTraders=0 全部交易人；契約月份 202701)

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 79,785 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 88,257 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -8,472 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 22,776 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 23,611 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -835 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -7,637 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | +2,561 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | +2,561 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | -251 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | +392 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -643 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | -6,162 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | -443 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -457.6 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | -33.6 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 36,915 | TAIFEX Proxy |
| 加權指數價格 | 36,866.52 | twse-proxy |
| 台指期與加權指數價差 | +48.48 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.13 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +48.48 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | +934 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 36,915 | 37,849 | -934 | TAIFEX Proxy |
| 成交量 | 73,545 | 41,066 | +32,479 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-7,533（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 79,785 | 88,257 | -8,472 | 22,776 | 23,611 | -835 | -7,637 | 6,211 | 105,782 | -99,571 | -7,639 | TAIFEX Proxy |
| 投信 | 4,389 | 1,828 | +2,561 | 0 | 0 | +0 | +2,561 | 98,642 | 3,816 | +94,826 | -2,249 | TAIFEX Proxy |
| 自營商 | 10,923 | 11,174 | -251 | 790 | 398 | +392 | -643 | 3,123 | 3,003 | +120 | +2,355 | TAIFEX Proxy |
| 三大法人合計 | 95,097 | 101,259 | -6,162 | 23,566 | 24,009 | -443 | -5,719 | 107,976 | 112,601 | -4,625 | -7,533 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 101,369 | TAIFEX Proxy |
| 前十大交易人空方 OI | 88,811 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +12,558 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 | unavailable | unavailable |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 35.83% | TAIFEX Proxy |
| 夜盤漲跌點數 | +935 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -835 | TAIFEX Proxy |
| 流量分類 | 劇本二 | 規則對應 |
| 分類條件 | 夜盤上漲＋外資偏空 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-16 | TAIFEX Proxy |
| 到期月份／到期日 | 202612 | 沿用前版（原來源：TAIFEX Proxy） |
| 本次報告產製時間 | 2026-12-17 09:05:02 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 380,543 | 沿用前版（原來源：TAIFEX Proxy） |
| Call 總未平倉量 OI | 142,707 | 沿用前版（原來源：TAIFEX Proxy） |
| Call OI 增減（共同合約） | +11,335 | 沿用前版（原來源：TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失）） |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 382,064 | 沿用前版（原來源：TAIFEX Proxy） |
| Put 總未平倉量 OI | 116,373 | 沿用前版（原來源：TAIFEX Proxy） |
| Put OI 增減（共同合約） | +31,092 | 沿用前版（原來源：TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失）） |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.00 | 倍 | 沿用前版（原來源：TAIFEX Proxy） |
| Call／Put 未平倉量比例 | 1.23 | 倍 | 沿用前版（原來源：TAIFEX Proxy） |
| Put／Call Ratio | 0.82 | 倍 | 沿用前版（原來源：TAIFEX Proxy） |
| Call／Put 成交量比例變化 (2026-12-15→2026-12-16) | -7.16 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-15→2026-12-16) | -24.86 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `unavailable`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 150,578 | TAIFEX Proxy |
| 外資 Call日賣 | 144,111 | TAIFEX Proxy |
| 外資 Call日淨 | +6,467 | TAIFEX Proxy |
| 外資 Put日買 | 149,614 | TAIFEX Proxy |
| 外資 Put日賣 | 152,358 | TAIFEX Proxy |
| 外資 Put日淨 | -2,744 | TAIFEX Proxy |
| 外資 Call夜買 | 19,217 | TAIFEX Proxy |
| 外資 Call夜賣 | 19,220 | TAIFEX Proxy |
| 外資 Call夜淨 | -3 | TAIFEX Proxy |
| 外資 Put夜買 | 19,320 | TAIFEX Proxy |
| 外資 Put夜賣 | 19,582 | TAIFEX Proxy |
| 外資 Put夜淨 | -262 | TAIFEX Proxy |
| 外資 日盤淨總量 | +9,211 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +6,470 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | -2,482 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 91,647 | TAIFEX Proxy |
| 自營商 Call日賣 | 95,851 | TAIFEX Proxy |
| 自營商 Call日淨 | -4,204 | TAIFEX Proxy |
| 自營商 Put日買 | 76,245 | TAIFEX Proxy |
| 自營商 Put日賣 | 94,558 | TAIFEX Proxy |
| 自營商 Put日淨 | -18,313 | TAIFEX Proxy |
| 自營商 Call夜買 | 10,390 | TAIFEX Proxy |
| 自營商 Call夜賣 | 12,193 | TAIFEX Proxy |
| 自營商 Call夜淨 | -1,803 | TAIFEX Proxy |
| 自營商 Put夜買 | 8,193 | TAIFEX Proxy |
| 自營商 Put夜賣 | 9,110 | TAIFEX Proxy |
| 自營商 Put夜淨 | -917 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +14,109 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | -2,401 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -17,396 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 最大履約價 | 36,600 | 6,744 | 沿用前版（原來源：TAIFEX Proxy） |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 unavailable)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| unavailable | unavailable | unavailable | unavailable | 端點未提供 |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 最大履約價 | 28,000 | 6,019 | 沿用前版（原來源：TAIFEX Proxy） |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 unavailable)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| unavailable | unavailable | unavailable | unavailable | 端點未提供 |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 36,900 (+2,001) | 沿用前版（原來源：TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失）） |
| Call OI 減少最多的履約價（共同合約） | 56,800 (-400) | 沿用前版（原來源：TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失）） |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 36,700 (+2,441) | 沿用前版（原來源：TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失）） |
| Put OI 減少最多的履約價（共同合約） | 37,000 (-518) | 沿用前版（原來源：TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失）） |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 36,600 | 沿用前版（原來源：TAIFEX Proxy） |
| 對應到期月份 | 202612 | 沿用前版（原來源：TAIFEX Proxy） |
| 與前一交易日的變化 | +0 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-15)） |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 28,000 | 沿用前版（原來源：TAIFEX Proxy） |
| 對應到期月份 | 202612 | 沿用前版（原來源：TAIFEX Proxy） |
| 與前一交易日的變化 | +0 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-15)） |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 36,400.00 | options-market-structure-compact (proxy) |
| Gamma Wall 來源到期月份 | 202612F3 | options-market-structure-compact (proxy) |
| Gamma Wall 來源到期日 | 2026-12-18 | options-market-structure-compact (proxy) |
| GEX 實際使用到期月份 | 202612F3 | 沿用前版（原來源：options-gamma-levels（GEX 實際使用）） |
| GEX 實際到期日 | 2026-12-18 | 沿用前版（原來源：options-gamma-levels（GEX 實際使用）） |
| Options Key Levels 主到期月份 | 202612 | 沿用前版（原來源：TAIFEX Proxy） |
| Gamma Wall 資料日期 | 2026-12-16 | TAIFEX Proxy (options-market-structure-compact (proxy)) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 Proxy（非正式 GEX 模型結果） | options-market-structure-compact (proxy) |
| Gamma Flip 價位 | 34,378.76 | options-market-structure-compact (proxy) |
| Gamma Flip 來源到期月份 | 202612F3 | options-market-structure-compact (proxy) |
| Gamma Flip 來源到期日 | 2026-12-18 | options-market-structure-compact (proxy) |
| Gamma Flip 資料日期 | 2026-12-16 | TAIFEX Proxy (options-market-structure-compact (proxy)) |
| GEX 實際使用到期月份 | 202612F3 | 沿用前版（原來源：options-gamma-levels（GEX 實際使用）） |
| GEX 實際到期日 | 2026-12-18 | 沿用前版（原來源：options-gamma-levels（GEX 實際使用）） |
| GEX 資料日期 | unavailable | unavailable |
| 主到期月份（Key Levels） | 202612 | 沿用前版（原來源：TAIFEX Proxy） |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 33,966 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 0 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 10,653 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 0 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**Gamma Flip Proxy 零交叉搜尋診斷**
- 搜尋標的區間：33,179.87～40,553.17
- 搜尋步長／計算次數：10.00／121
- 起點／終點 Net GEX：-654,350,489.31／1,630,336.15
- 搜尋區間最低／最高 Net GEX：-661,019,424.66／1,630,336.15
- 正負號交叉次數：1
- 注意：本段診斷與上方 Proxy Flip 使用同一來源欄位；它不是正式 GEX 模型的零交叉結果，也不代表 Dealer 實際淨部位。

**Gamma Proxy 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-16","chain_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612","expiry":"2026-12-16","chain_rows":758,"delta_rows":0},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":446},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":194,"delta_rows":194},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**TAIFEX Delta 原始資料與 Parser 階段診斷**
```json
{"requested_date":"2026-12-16","source":"taifex_csv","fallback_used":false,"csv_duration_ms":857,"attempts":[{"source":"taifex_csv","duration_ms":857,"http_status":200,"bytes":331057,"parser":{"requested_date":"2026-12-16","source_date":"2026-12-16","published_at":"2026/12/16 04:35:14 PM","input_lines":6688,"txo_rows":2718,"parsed_rows":2718,"invalid_rows":0,"call_rows":1359,"put_rows":1359},"accepted_txo_rows":2718}],"parser":{"requested_date":"2026-12-16","source_date":"2026-12-16","published_at":"2026/12/16 04:35:14 PM","input_lines":6688,"txo_rows":2718,"parsed_rows":2718,"invalid_rows":0,"call_rows":1359,"put_rows":1359},"final_rows":2718}
```

**Gamma Flip Proxy 擴大區間診斷（±15%）**
- 搜尋標的區間：31,336.54～42,396.50
- 搜尋步長／計算次數：10.00／1107
- 起點／終點 Net GEX：-254,767,937.72／831,237,578.18
- 搜尋區間最低／最高 Net GEX：-661,026,812.85／3,990,111,453.85
- 正負號交叉次數：1
- 擴大區間診斷 Flip：34,378.76

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 3,909,070,235.83 NT$ | 沿用前版（原來源：TAIFEX Gamma model；NT$／標的變動 1%） |
| Gross GEX（標的變動 1%） | 5,738,727,224.92 NT$ | 沿用前版（原來源：TAIFEX Gamma model；NT$／標的變動 1%） |
| 模型品質 | usable | 沿用前版（原來源：Black-Scholes Gamma using TAIFEX settlement-implied volatility） |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 沿用前版（原來源：模型限制；非 TAIFEX 公布的 Dealer 部位） |
| 履約價資料筆數 | 204 | 沿用前版（原來源：資料日期：2026-12-16） |
| 正 Net GEX 最大履約價 | 36,400 | 沿用前版（原來源：依 Net GEX 排序） |
| 負 Net GEX 最低履約價 | 35,000 | 沿用前版（原來源：依 Net GEX 排序） |
- GEX 明細 unavailable；不以 Wall／Flip proxy 代替。

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 36,600 | 沿用前版（原來源：TAIFEX Proxy） |
| 對應到期月份 | 202612 | 沿用前版（原來源：TAIFEX Proxy） |
| 與前一交易日的變化 | -100 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-15)） |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 302,936 | 293,725 | +9,211 | 38,799 | 38,540 | +259 | +8,952 | TAIFEX Proxy |
| 投信 | 365 | 13,225 | -12,860 | 0 | 0 | +0 | -12,860 | TAIFEX Proxy |
| 自營商 | 186,205 | 172,096 | +14,109 | 19,500 | 20,386 | -886 | +14,995 | TAIFEX Proxy |
| 三大法人合計 | 489,506 | 479,046 | +10,460 | 58,299 | 58,926 | -627 | +11,087 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 25.54 | 21.17 | +4.37 | 4.90 | 4.77 | +0.14 | +4.23 | TAIFEX Proxy |
| 投信 | 0.09 | 7.35 | -7.26 | 0.00 | 0.00 | +0 | -7.26 | TAIFEX Proxy |
| 自營商 | 17.34 | 15.38 | +1.96 | 3.14 | 3.67 | -0.53 | +2.48 | TAIFEX Proxy |
| 三大法人合計 | 42.97 | 43.91 | -0.94 | 8.04 | 8.43 | -0.39 | -0.55 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 7,124 | TAIFEX Proxy |
| 買權空方 OI | 9,691 | TAIFEX Proxy |
| 買權多空淨 OI | -2,567 | TAIFEX Proxy |
| 買權多空淨 OI 變化 | unavailable | 換月首日，無前日基準 |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 4,909 | TAIFEX Proxy |
| 賣權空方 OI | 4,855 | TAIFEX Proxy |
| 賣權多空淨 OI | +54 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 | unavailable | 換月首日，無前日基準 |
- 資料日期：買權 2026-12-16／賣權 2026-12-16 (TypeOfTraders=0 全部交易人；契約月份 202701)

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | unavailable | — | 歷史快照／比較資料不可用 |
| 買權前十大 | unavailable | — | 換月首日，無前日基準 |
| 賣權前十大 | unavailable | — | 換月首日，無前日基準 |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-16；本次報告產製時間：2026-12-17 09:05:02；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-16`；collection_status `partial`；coverage.complete `false`
- Worker KV Bundle：available `top10opt, fut_trade_night`；missing `top10fut, chain, fut_trade_day, opt_pos_day, walls`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-15`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-15）：日期 `2026-12-15`；collection_status `partial`；coverage.complete `false`
- Worker KV 前日快照：available `top10opt, fut_trade_night, opt_pos_day`；missing `top10fut, chain, fut_trade_day, walls`
- 換月註記：買權前十大：前一交易日快照只有舊契約月份，無新主力月份可比基準；換月建立新基準，不跨月相減；賣權前十大：前一交易日快照只有舊契約月份，無新主力月份可比基準；換月建立新基準，不跨月相減
- 部分取得欄位 (0)：無
- 註記：--force-rewrite 明示覆蓋（人工指定）
- 註記：同 T0 保護：69 格沿用前版有值（本次抓取缺失不覆寫）
- 註記：同 T0 覆蓋：76 格以本次新抓取覆蓋（該 T0 尚無報告，無凍結對象）
- 未取得欄位 (5)：options.chain_oi_change, options.pos_change, options.wall_change, futures.top10_change, options.top10_change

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-16；估值 1252 檔；3 檔採最近有效收盤價（價格日期 20261209 至 20261216）；Blave 同 T0 交叉驗證 152.7620%；差異 0.491 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；3 檔採最近有效收盤價（價格日期 20261209 至 20261216）。Blave 同 T0 交叉驗證 152.7620%；差異 0.491 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- 註記：上櫃借券賣出由 TPEx OpenAPI tpex_margin_sbl 備援補齊 (S47 未取得)
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-16 與預期夜盤交易日 2026-12-17 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：GEX Worker 診斷：code=TXO_CHAIN_BOTH_SOURCES_TIMEOUT；stage=chain_fetch；HTTP=502；TAIFEX option chain request failed；The operation was aborted due to timeout
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權主到期 202612 已於 20261216 結算，chain 無未來到期合約，Call/Put Wall 與 Max Pain unavailable
- TAIFEX 註記：選擇權 chain 總量或 OI 缺值／不完整；對應合計與比例標 unavailable
- TAIFEX 註記：選擇權 chain 未取得，總量/OI/集中區 unavailable
- TAIFEX 註記：Gamma 原始端點不可用（上游 502）；已由 options-market-structure-compact (proxy) 備援取得（Wall 有值；Flip 有值）
- TAIFEX 註記：逐履約價 GEX／Net GEX／Gross GEX 未取得或資料不完整，標 unavailable（不以 Wall/Flip proxy 代替）
- TAIFEX 註記：選擇權 OI 前日變化 unavailable：本日 Chain 實際日期 missing，T0 應為 2026-12-16；不以遞補舊資料冒充當日資料
- TAIFEX 註記：前日快照主力月份無法確認（快照值：缺失）；選擇權比較仍僅按當日主力月份及共同合約判定
- TAIFEX 註記：選擇權 Call Wall／Put Wall／Max Pain 前日變化 unavailable：reason=current_chain_date_mismatch; detail=n/a
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +0.6 | -99,571 | -8,472 | -835 | +9,211 | +259 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
| 投信 | +11.8 | +94,826 | +2,561 | +0 | -12,860 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | +33.7 | +120 | -251 | +392 | +14,109 | -886 | 趨勢偏多 | 分歧 | twse-proxy／TAIFEX Proxy |
