# DATA_REPORT_20261216

- 報告日期：`2026-12-17`
- T0 交易日期：`2026-12-16`
- 首次資料產出時間：`2026-12-17 08:29:47`
- 本次更新開始時間：`2026-12-17 09:43:28`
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

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,572,345 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,413,165.71 | 1,996,411.845 | 19,409,577.555 | 張 |
| 借券賣出增減 | -265,712.657 | +3,005.185 | -262,707.472 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261216`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-17T09:44:04+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261216`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-17T09:44:17+08:00`；狀態：`available_after_schedule`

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
| S&P 500 | ^GSPC | 6,974.08 | 80.62 | +1.17 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 23,448.50 | 342.07 | +1.48 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 26,252.68 | 524.20 | +2.04 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 47,916.42 | 202.91 | +0.43 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,369.93 | 529.74 | +5.99 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 23.77 | -1.63 | -6.42 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 58,033.11 | -165.10 | -0.28 | 2026-12-16 | 2026-12-17T01:44:21+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,039.69 | 29.65 | +0.59 | 2026-12-16 | 2026-12-17T01:44:21+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 21,956.81 | -169.55 | -0.77 | 2026-12-16 | 2026-12-17T01:44:21+00:00 | Asia/Hong_Kong | StockQ 備援（指數明細頁） |
| 上海綜合 | 000001.SS | 3,622.14 | -5.42 | -0.15 | 2026-12-16 | 2026-12-17T01:44:21+00:00 | Asia/Shanghai | StockQ 備援（指數明細頁） |
| 深圳成分 | 399001.SZ | 10,806.19 | 34.32 | +0.32 | 2026-12-16 | 2026-12-17T01:44:21+00:00 | Asia/Shanghai | StockQ 備援（指數明細頁） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,047.00 | 148.00 | +2.15 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 26,611.50 | 863.00 | +3.35 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 48,376.00 | 619.00 | +1.30 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,629.40 | 40.80 | +1.58 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.71 | 0.04 | 16-DEC-26 | 2026-12-17T01:44:23+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.89 | 0.06 | 2026-12-16 | 2026-12-17T01:44:23+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.33 | 0.06 | 16-DEC-26 | 2026-12-17T01:44:23+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.30 | 0.05 | 2026-12-16 | 2026-12-17T01:44:23+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.06 | -0.04 | -0.13 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.49 | 0.77 | +0.72 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 162.08 | 0.29 | +0.18 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,352.85 | 11.96 | +0.89 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 333.40 | 15.99 | +5.04 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.75 | 0.72 | +5.99 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 31.12 | 2.31 | +8.02 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 79.04 | 2.96 | +3.89 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,688.20 | -49.90 | -1.33 | 2026-12-16 | 2026-12-17T01:44:20+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 45,222.86 | 988.47 | +2.23 | 2026-12-17 | 2026-12-17T01:44:20+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：台股早盤漲逾千點站上3萬8 半導體類股齊漲
  - 來源：Yahoo 台股；發布時間：2026-12-17T01:16:10Z；台北時間：2026-12-17 09:16
  - 摘要：美股16日反彈收紅，費城半導體指數勁揚近6%。台北股市今天（17日）開高漲逾1200點，最高觸及38141.08點，站上38000點關卡。台積電最多漲70元至2090元。
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E6%97%A9%E7%9B%A4%E6%BC%B2%E9%80%BE%E5%8D%83%E9%BB%9E%E7%AB%99%E4%B8%8A38000%E9%BB%9E-%E5%8F%B0%E7%A9%8D%E9%9B%BB%E6%BC%B270%E5%85%83-011649619.html
- 事件2：安泰銀待嫁好消息 股價漲停32萬張排隊等買
  - 來源：Yahoo 台股；發布時間：2026-12-17T01:16:49Z；台北時間：2026-12-17 09:16
  - 摘要：安泰銀（2849）待嫁中信金（2891），昨晚發布重訊宣布併購案，今（17）日股價亮燈漲停，站上19元，距離每股併購價20.6元仍有價差，今早高掛32萬張買單排隊等買。而「新郎」中信金股價卻跌近3%，最低跌至51.7元，未跌破昨日盤中最低點
  - 原文連結：https://tw.stock.yahoo.com/news/32%E8%90%AC%E5%BC%B5%E6%8E%92%E9%9A%8A%E7%AD%89%E8%B2%B7%EF%BC%81%E5%AE%89%E6%B3%B0%E9%8A%80%E5%BE%85%E5%AB%81%E4%BA%AE%E7%87%88-%E6%96%B0%E9%83%8E%E4%B8%AD%E4%BF%A1%E9%87%91%E5%8D%BB%E8%B7%8C3-011649340.html
- 事件3：台積電發布重訊 建美國第三座廠生產二奈米晶圓
  - 來源：Yahoo 台股；發布時間：2026-12-17T00:39:48Z；台北時間：2026-12-17 08:39
  - 摘要：台積公司今（17）日宣布在美國聯邦政府、德州州政府和當地利益關係人的共同理解及其承諾支持下，計畫於美國德州布拉索斯郡（Brazos County, Texas）興建和營運一座先進半導體晶圓廠。
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E7%A9%8D%E9%9B%BB%E7%99%BC%E5%B8%83%E9%87%8D%E8%A8%8A-%E7%A0%B8226%E5%84%84%E7%BE%8E%E5%85%83%E5%9C%A8%E5%BE%B7%E5%B7%9E%E8%A8%AD%E5%BB%A0-003948345.html
- 事件4：美國撤除暫扣令 巨大自行車商品全面恢復輸美
  - 來源：Yahoo 台股；發布時間：2026-12-16T14:46:23Z；台北時間：2026-12-16 22:46
  - 摘要：巨大集團（9921）宣布，美國海關暨邊境保護局已於16日（美東時間）正式發布公告，撤除先前於2025年9月24日針對巨大集團台灣製造廠所發布之暫扣令。即日起，巨大台灣廠區生產之所有自行車、自行車零配件及相關產品，皆可全面恢復正常出口至美國市
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%B7%A8%E5%A4%A7%E6%8D%B7%E5%AE%89%E7%89%B9%E6%9A%AB%E6%89%A3%E4%BB%A4%E6%92%A4%E9%99%A4%EF%BC%81%E5%8D%B3%E6%97%A5%E8%B5%B7%E8%87%AA%E8%A1%8C%E8%BB%8A%E5%95%86%E5%93%81%E5%85%A8%E9%9D%A2%E6%81%A2%E5%BE%A9%E8%BC%B8%E7%BE%8E-144623215.html
- 事件5：聯電大手筆追加近1400億資本預算 並向智原買技術
  - 來源：Yahoo 台股；發布時間：2026-12-16T11:14:51Z；台北時間：2026-12-16 19:14
  - 摘要：晶圓代工大廠聯電（2303）於今（16）日召開重訊記者會，資深處長林俊宏表示，董事會決議聯電將用新台幣1,389.26億元的資本預算執行案以支應產能建置需求，同時也核准向旗下矽智財（IP）大廠智原科技（3035）取得無形資產、IP授權及相關
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%81%AF%E9%9B%BB%E5%A4%A7%E6%89%8B%E7%AD%86%E6%93%B4%E7%94%A2%EF%BC%81%E8%BF%BD%E5%8A%A0%E8%BF%911400%E5%84%84%E5%85%83%E8%B3%87%E6%9C%AC%E6%94%AF%E5%87%BA%E9%A0%90%E7%AE%97-111451986.html
- 事件6：00406A昨爆146萬張量 國家隊買成冠軍、外資也加碼
  - 來源：Yahoo 台股；發布時間：2026-12-16T10:47:00Z；台北時間：2026-12-16 18:47
  - 摘要：台股今（16）日大漲764點收36866點，上演驚天逆轉秀。其中，主動中信台灣收益（00406A）獲外資由賣轉買加碼逾6萬張，且「國家隊」八大行庫砸逾3億元敲進5萬張，勇奪買超冠軍。00406A盤中震盪翻紅，終場大漲4.05%收6.16元，
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%9C%8B%E5%AE%B6%E9%9A%8A%E7%A0%B83%E5%84%84%E5%8A%A0%E7%A2%BC00406a-%E6%88%90%E4%BA%A4%E7%88%86146%E8%90%AC%E5%A4%A9%E9%87%8F-104700193.html
- 事件7：Federal Reserve Board issues enforcement actions with former employee of BancFirst, former employee of Bank of Hawaii, and former employee of Frost Bank
  - 來源：Federal Reserve；發布時間：Fri, 11 Dec 2026 16:00:00 GMT；台北時間：2026-12-12 00:00
  - 摘要：Federal Reserve Board issues enforcement actions with former employee of BancFirst, former employee of Bank of Hawaii, and former employee of Frost Ba
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/enforcement20261211a.htm
- 事件8：Dr. Oz missed ethics deadline, sold hospital bonds on day of federal funding announcement
  - 來源：CNBC；發布時間：Thu, 17 Dec 2026 01:39:29 GMT；台北時間：2026-12-17 09:39
  - 摘要：Oz has been a leading figure in the Trump administration's crackdown on fraud, waste and abuse in federal healthcare programs.
  - 原文連結：https://www.cnbc.com/2026/12/16/dr-mehmet-oz-trump-medicare-jpmorgan-stock-ethics-disclosure.html
- 事件9：Gov. Abbott looks to cement his legacy with TSMC’s $22 billion Texas buildout plan
  - 來源：CNBC；發布時間：Wed, 16 Dec 2026 23:18:14 GMT；台北時間：2026-12-17 07:18
  - 摘要：TSMC confirmed on Wednesday that it plans to spend $22.6 billion to expand in Texas.
  - 原文連結：https://www.cnbc.com/2026/12/16/abbott-cements-legacy-with-tsmcs-22-billion-texas-expansion-plan.html
- 事件10：Kalshi traders give nearly 50% odds that bitcoin hits $25,000 before $100,000
  - 來源：CNBC；發布時間：Thu, 17 Dec 2026 01:16:01 GMT；台北時間：2026-12-17 09:16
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
| 外資多空淨 OI 變化 | -6,142 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | +2,561 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -255 | TAIFEX Proxy |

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
- 台指期總 OI 前日變化：-3,836（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 79,785 | 88,257 | -8,472 | 22,776 | 23,611 | -835 | -7,637 | 6,211 | 105,782 | -99,571 | -6,142 | TAIFEX Proxy |
| 投信 | 4,389 | 1,828 | +2,561 | 0 | 0 | +0 | +2,561 | 98,642 | 3,816 | +94,826 | +2,561 | TAIFEX Proxy |
| 自營商 | 10,923 | 11,174 | -251 | 790 | 398 | +392 | -643 | 3,123 | 3,003 | +120 | -255 | TAIFEX Proxy |
| 三大法人合計 | 95,097 | 101,259 | -6,162 | 23,566 | 24,009 | -443 | -5,719 | 107,976 | 112,601 | -4,625 | -3,836 | TAIFEX Proxy |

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
| 到期月份／到期日 | 202701 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-17 09:43:28 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 6,735 | TAIFEX Proxy |
| Call 總未平倉量 OI | 13,521 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-15→2026-12-16) | +3,410 | TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失） |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 2,210 | TAIFEX Proxy |
| Put 總未平倉量 OI | 6,412 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-15→2026-12-16) | +454 | TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失） |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 3.05 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 2.11 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.47 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-15→2026-12-16) | -7.16 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-15→2026-12-16) | -24.86 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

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
| Call OI 第1大履約價 | 42,000 | 1,012 | TAIFEX Proxy |
| Call OI 第2大履約價 | 40,000 | 809 | TAIFEX Proxy |
| Call OI 第3大履約價 | 50,000 | 789 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,000 | 1,012 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,000 | 1,012 | 7.48% | TAIFEX Proxy |
| C2 | 40,000 | 809 | 5.98% | TAIFEX Proxy |
| C3 | 50,000 | 789 | 5.84% | TAIFEX Proxy |
| C4 | 44,000 | 742 | 5.49% | TAIFEX Proxy |
| C5 | 43,000 | 695 | 5.14% | TAIFEX Proxy |
| C6 | 46,000 | 694 | 5.13% | TAIFEX Proxy |
| C7 | 38,000 | 473 | 3.5% | TAIFEX Proxy |
| C8 | 45,000 | 439 | 3.25% | TAIFEX Proxy |
| C9 | 41,700 | 437 | 3.23% | TAIFEX Proxy |
| C10 | 38,100 | 427 | 3.16% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 40,000 | 623 | TAIFEX Proxy |
| Put OI 第2大履約價 | 30,600 | 357 | TAIFEX Proxy |
| Put OI 第3大履約價 | 36,000 | 338 | TAIFEX Proxy |
| Put OI 最大履約價 | 40,000 | 623 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 40,000 | 623 | 9.72% | TAIFEX Proxy |
| P2 | 30,600 | 357 | 5.57% | TAIFEX Proxy |
| P3 | 36,000 | 338 | 5.27% | TAIFEX Proxy |
| P4 | 36,500 | 327 | 5.1% | TAIFEX Proxy |
| P5 | 35,500 | 323 | 5.04% | TAIFEX Proxy |
| P6 | 39,000 | 311 | 4.85% | TAIFEX Proxy |
| P7 | 37,000 | 267 | 4.16% | TAIFEX Proxy |
| P8 | 31,500 | 231 | 3.6% | TAIFEX Proxy |
| P9 | 34,500 | 210 | 3.28% | TAIFEX Proxy |
| P10 | 43,000 | 208 | 3.24% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 40,000 (+446) | TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失） |
| Call OI 減少最多的履約價（共同合約） | 52,000 (-11) | TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失） |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 35,000 (+62) | TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失） |
| Put OI 減少最多的履約價（共同合約） | 38,000 (-25) | TAIFEX Proxy futures-options-chain 備援（2026-12-15→2026-12-16；快照 chain 缺失） |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 | +0 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-15)） |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 40,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 | +0 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-12-15)） |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 36,400.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612F3 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-18 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612F3 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-18 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202701 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-16 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 34,378.76 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612F3 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-18 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-16 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612F3 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-18 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-16 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202701 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 33,966 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 33,726 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 10,653 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 10,653 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：33,179.87～40,553.17
- 搜尋步長／計算次數：10.00／121
- 起點／終點 Net GEX：-654,350,489.31／1,630,336.15
- 搜尋區間最低／最高 Net GEX：-661,019,424.66／1,630,336.15
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-16","chain_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612","expiry":"2026-12-16","chain_rows":758,"delta_rows":0},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":446},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":194,"delta_rows":194},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：31,336.54～42,396.50
- 搜尋步長／計算次數：10.00／1107
- 起點／終點 Net GEX：-254,767,937.72／831,237,578.18
- 搜尋區間最低／最高 Net GEX：-661,026,812.85／3,990,111,453.85
- 正負號交叉次數：1
- 擴大區間診斷 Flip：34,378.76

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 3,909,070,235.83 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 5,738,727,224.92 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 204 | 資料日期：2026-12-16 |
| 正 Net GEX 最大履約價 | 36,400 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 35,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：36,400（768,919,249.69 NT$）、36,500（735,575,833.19 NT$）、36,600（586,136,094.88 NT$）、35,900（575,520,266.17 NT$）、36,000（481,238,218.10 NT$）
- 負 Net GEX Top 5：35,000（-65,187,083.06 NT$）、34,000（-40,814,217.97 NT$）、34,500（-33,519,929.14 NT$）、34,800（-29,146,043.10 NT$）、37,750（-21,271,031.23 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-16","gex_date":"2026-12-16","flip_source":"options-gamma-levels","flip_date":"2026-12-16","underlying":36866.52,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":3909070235.8309493,"gross_gex_1pct":5738727224.917655,"gamma_diagnostics":{"chain_rows":446,"delta_rows":446,"matched_strike_keys":446,"positive_oi_settlement_eligible":315,"invalid_oi":131,"invalid_settlement":0,"below_intrinsic":16,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":299},"formal_flip_diagnostics":{"search_lower_underlying":33179.867999999995,"search_upper_underlying":40553.172,"step":10,"evaluations":121,"start_net_gex_1pct":-654350489.3063718,"end_net_gex_1pct":1630336.1471108354,"min_net_gex_1pct":-661019424.6607355,"max_net_gex_1pct":1630336.1471108354,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":34376.542,"upper_underlying":34386.542,"estimated_underlying":34378.76001304744,"lower_net_gex_1pct":-3305707.1012316057,"upper_net_gex_1pct":11598204.780861408},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":31336.541999999998,"search_upper_underlying":42396.49799999999,"reference_underlying":36866.52,"step":10,"evaluations":1107,"start_net_gex_1pct":-254767937.72045666,"end_net_gex_1pct":831237578.1755117,"min_net_gex_1pct":-661026812.850472,"max_net_gex_1pct":3990111453.847041,"zero_crossings":1,"found":true,"selected_crossing_distance":2487.7599869525584},"flip_diagnostics":{"search_lower_underlying":33179.867999999995,"search_upper_underlying":40553.172,"step":10,"evaluations":121,"start_net_gex_1pct":-654350489.3063718,"end_net_gex_1pct":1630336.1471108354,"min_net_gex_1pct":-661019424.6607355,"max_net_gex_1pct":1630336.1471108354,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":34376.542,"upper_underlying":34386.542,"estimated_underlying":34378.76001304744,"lower_net_gex_1pct":-3305707.1012316057,"upper_net_gex_1pct":11598204.780861408},"wide_range_flip_diagnostics":{"search_lower_underlying":31336.541999999998,"search_upper_underlying":42396.49799999999,"reference_underlying":36866.52,"step":10,"evaluations":1107,"start_net_gex_1pct":-254767937.72045666,"end_net_gex_1pct":831237578.1755117,"min_net_gex_1pct":-661026812.850472,"max_net_gex_1pct":3990111453.847041,"zero_crossings":1,"found":true,"selected_crossing_distance":2487.7599869525584},"expiry_selection_diagnostics":{"requested_date":"2026-12-16","chain_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612","expiry":"2026-12-16","chain_rows":758,"delta_rows":0},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":446,"delta_rows":446},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":194,"delta_rows":194},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-9208144.457852833,"net_gex_1pct":-9208144.457852833,"gross_gex_1pct":9208144.457852833,"call_oi":0,"put_oi":878},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-632429.6817335169,"net_gex_1pct":-632429.6817335169,"gross_gex_1pct":632429.6817335169,"call_oi":0,"put_oi":54},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-418913.7859117783,"net_gex_1pct":-418913.7859117783,"gross_gex_1pct":418913.7859117783,"call_oi":0,"put_oi":33},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-382668.20273456204,"net_gex_1pct":-382668.20273456204,"gross_gex_1pct":382668.20273456204,"call_oi":0,"put_oi":29},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1306967.6340181613,"net_gex_1pct":-1306967.6340181613,"gross_gex_1pct":1306967.6340181613,"call_oi":0,"put_oi":90},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-687788.9802312157,"net_gex_1pct":-687788.9802312157,"gross_gex_1pct":687788.9802312157,"call_oi":0,"put_oi":44},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-2726130.9249760523,"net_gex_1pct":-2726130.9249760523,"gross_gex_1pct":2726130.9249760523,"call_oi":0,"put_oi":160},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-5457001.962435725,"net_gex_1pct":-5457001.962435725,"gross_gex_1pct":5457001.962435725,"call_oi":0,"put_oi":303},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-5998502.925976425,"net_gex_1pct":-5998502.925976425,"gross_gex_1pct":5998502.925976425,"call_oi":0,"put_oi":315},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-3362025.0274432413,"net_gex_1pct":-3362025.0274432413,"gross_gex_1pct":3362025.0274432413,"call_oi":0,"put_oi":161},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-1940868.5231748782,"net_gex_1pct":-1940868.5231748782,"gross_gex_1pct":1940868.5231748782,"call_oi":0,"put_oi":87},{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-3701758.050799736,"net_gex_1pct":-3701758.050799736,"gross_gex_1pct":3701758.050799736,"call_oi":0,"put_oi":151},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-757543.3945284699,"net_gex_1pct":-757543.3945284699,"gross_gex_1pct":757543.3945284699,"call_oi":0,"put_oi":29},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-1259261.8588921193,"net_gex_1pct":-1259261.8588921193,"gross_gex_1pct":1259261.8588921193,"call_oi":0,"put_oi":46},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1625895.0029962468,"net_gex_1pct":-1625895.0029962468,"gross_gex_1pct":1625895.0029962468,"call_oi":0,"put_oi":54},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-691333.0119411648,"net_gex_1pct":-691333.0119411648,"gross_gex_1pct":691333.0119411648,"call_oi":0,"put_oi":21},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-40814217.96642938,"net_gex_1pct":-40814217.96642938,"gross_gex_1pct":40814217.96642938,"call_oi":0,"put_oi":1139},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-1193368.8288081212,"net_gex_1pct":-1193368.8288081212,"gross_gex_1pct":1193368.8288081212,"call_oi":0,"put_oi":31},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-12827056.590996934,"net_gex_1pct":-12827056.590996934,"gross_gex_1pct":12827056.590996934,"call_oi":0,"put_oi":305},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-1990805.5780406564,"net_gex_1pct":-1990805.5780406564,"gross_gex_1pct":1990805.5780406564,"call_oi":0,"put_oi":44},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-3214244.3033841588,"net_gex_1pct":-3214244.3033841588,"gross_gex_1pct":3214244.3033841588,"call_oi":0,"put_oi":67},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-33519929.143108793,"net_gex_1pct":-33519929.143108793,"gross_gex_1pct":33519929.143108793,"call_oi":0,"put_oi":630},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-3140173.7208027686,"net_gex_1pct":-3140173.7208027686,"gross_gex_1pct":3140173.7208027686,"call_oi":0,"put_oi":55},{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-4167594.812000589,"net_gex_1pct":-4167594.812000589,"gross_gex_1pct":4167594.812000589,"call_oi":0,"put_oi":67},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-29146043.100764442,"net_gex_1pct":-29146043.100764442,"gross_gex_1pct":29146043.100764442,"call_oi":0,"put_oi":429},{"strike":34900.0,"call_gex_1pct":0.0,"put_gex_1pct":-7946203.185884268,"net_gex_1pct":-7946203.185884268,"gross_gex_1pct":7946203.185884268,"call_oi":0,"put_oi":109},{"strike":35000.0,"call_gex_1pct":0.0,"put_gex_1pct":-65187083.064334795,"net_gex_1pct":-65187083.064334795,"gross_gex_1pct":65187083.064334795,"call_oi":0,"put_oi":819},{"strike":35050.0,"call_gex_1pct":0.0,"put_gex_1pct":-578393.8165354849,"net_gex_1pct":-578393.8165354849,"gross_gex_1pct":578393.8165354849,"call_oi":0,"put_oi":7},{"strike":35100.0,"call_gex_1pct":0.0,"put_gex_1pct":-4741646.351052101,"net_gex_1pct":-4741646.351052101,"gross_gex_1pct":4741646.351052101,"call_oi":0,"put_oi":55},{"strike":35150.0,"call_gex_1pct":0.0,"put_gex_1pct":-1875709.5940101189,"net_gex_1pct":-1875709.5940101189,"gross_gex_1pct":1875709.5940101189,"call_oi":0,"put_oi":21},{"strike":35200.0,"call_gex_1pct":0.0,"put_gex_1pct":-18299859.458972745,"net_gex_1pct":-18299859.458972745,"gross_gex_1pct":18299859.458972745,"call_oi":0,"put_oi":197},{"strike":35250.0,"call_gex_1pct":586269.4688431666,"put_gex_1pct":-1543993.9317393985,"net_gex_1pct":-957724.4628962319,"gross_gex_1pct":2130263.400582565,"call_oi":19,"put_oi":16},{"strike":35300.0,"call_gex_1pct":1167182.8407181602,"put_gex_1pct":-10712449.300969882,"net_gex_1pct":-9545266.460251722,"gross_gex_1pct":11879632.141688041,"call_oi":36,"put_oi":107},{"strike":35350.0,"call_gex_1pct":639014.2008683383,"put_gex_1pct":-727288.8803347003,"net_gex_1pct":-88274.679466362,"gross_gex_1pct":1366303.0812030388,"call_oi":10,"put_oi":7},{"strike":35400.0,"call_gex_1pct":407332.0039679129,"put_gex_1pct":-5812803.840814471,"net_gex_1pct":-5405471.836846558,"gross_gex_1pct":6220135.844782384,"call_oi":5,"put_oi":54},{"strike":35450.0,"call_gex_1pct":85374.9807067695,"put_gex_1pct":-1335711.358231409,"net_gex_1pct":-1250336.3775246395,"gross_gex_1pct":1421086.3389381785,"call_oi":1,"put_oi":12},{"strike":35500.0,"call_gex_1pct":5376024.08811585,"put_gex_1pct":-16366659.447358962,"net_gex_1pct":-10990635.359243112,"gross_gex_1pct":21742683.535474814,"call_oi":60,"put_oi":142},{"strike":35550.0,"call_gex_1pct":1973996.919813276,"put_gex_1pct":-2023969.7613335855,"net_gex_1pct":-49972.84152030945,"gross_gex_1pct":3997966.6811468615,"call_oi":18,"put_oi":17},{"strike":35600.0,"call_gex_1pct":2143011.8819831945,"put_gex_1pct":-5799991.462719478,"net_gex_1pct":-3656979.580736283,"gross_gex_1pct":7943003.344702672,"call_oi":18,"put_oi":47},{"strike":35650.0,"call_gex_1pct":1784755.2057657577,"put_gex_1pct":-1903793.2457587537,"net_gex_1pct":-119038.03999299603,"gross_gex_1pct":3688548.4515245114,"call_oi":14,"put_oi":15},{"strike":35700.0,"call_gex_1pct":4193189.9318978568,"put_gex_1pct":-12899072.737441864,"net_gex_1pct":-8705882.805544008,"gross_gex_1pct":17092262.66933972,"call_oi":31,"put_oi":98},{"strike":35750.0,"call_gex_1pct":2281745.717142163,"put_gex_1pct":-3644604.1963920733,"net_gex_1pct":-1362858.4792499105,"gross_gex_1pct":5926349.913534236,"call_oi":16,"put_oi":27},{"strike":35800.0,"call_gex_1pct":13734686.131308332,"put_gex_1pct":-8066618.6229719315,"net_gex_1pct":5668067.508336401,"gross_gex_1pct":21801304.75428026,"call_oi":92,"put_oi":58},{"strike":35850.0,"call_gex_1pct":2504497.8907715757,"put_gex_1pct":-5413667.461608845,"net_gex_1pct":-2909169.570837269,"gross_gex_1pct":7918165.352380421,"call_oi":16,"put_oi":38},{"strike":35900.0,"call_gex_1pct":593329025.0753014,"put_gex_1pct":-17808758.90483027,"net_gex_1pct":575520266.1704712,"gross_gex_1pct":611137783.9801316,"call_oi":3609,"put_oi":122},{"strike":35950.0,"call_gex_1pct":673236.6313818324,"put_gex_1pct":-1030562.0162087115,"net_gex_1pct":-357325.38482687913,"gross_gex_1pct":1703798.647590544,"call_oi":4,"put_oi":7},{"strike":36000.0,"call_gex_1pct":638467280.6519581,"put_gex_1pct":-157229062.5486524,"net_gex_1pct":481238218.1033057,"gross_gex_1pct":795696343.2006105,"call_oi":3655,"put_oi":1040},{"strike":36050.0,"call_gex_1pct":4497618.906572949,"put_gex_1pct":-941893.696712366,"net_gex_1pct":3555725.2098605833,"gross_gex_1pct":5439512.603285315,"call_oi":25,"put_oi":6},{"strike":36100.0,"call_gex_1pct":10171430.004748346,"put_gex_1pct":-4992979.451242676,"net_gex_1pct":5178450.55350567,"gross_gex_1pct":15164409.455991022,"call_oi":55,"put_oi":31},{"strike":36150.0,"call_gex_1pct":5885031.153142668,"put_gex_1pct":-1294828.3165697057,"net_gex_1pct":4590202.836572963,"gross_gex_1pct":7179859.469712374,"call_oi":31,"put_oi":8},{"strike":36200.0,"call_gex_1pct":12248813.430436041,"put_gex_1pct":-6558750.661835284,"net_gex_1pct":5690062.768600757,"gross_gex_1pct":18807564.092271324,"call_oi":64,"put_oi":40},{"strike":36250.0,"call_gex_1pct":1595776.8850759703,"put_gex_1pct":-1840570.3367145443,"net_gex_1pct":-244793.451638574,"gross_gex_1pct":3436347.221790515,"call_oi":8,"put_oi":11},{"strike":36300.0,"call_gex_1pct":21656902.32018525,"put_gex_1pct":-13531832.134303035,"net_gex_1pct":8125070.185882216,"gross_gex_1pct":35188734.454488285,"call_oi":107,"put_oi":79},{"strike":36350.0,"call_gex_1pct":7249902.377529288,"put_gex_1pct":-4770589.121971938,"net_gex_1pct":2479313.25555735,"gross_gex_1pct":12020491.499501225,"call_oi":35,"put_oi":28},{"strike":36400.0,"call_gex_1pct":781265242.1479082,"put_gex_1pct":-12345992.453004451,"net_gex_1pct":768919249.6949037,"gross_gex_1pct":793611234.6009127,"call_oi":3614,"put_oi":70},{"strike":36450.0,"call_gex_1pct":4955169.095095049,"put_gex_1pct":-1241218.3052556242,"net_gex_1pct":3713950.789839424,"gross_gex_1pct":6196387.400350673,"call_oi":24,"put_oi":7},{"strike":36500.0,"call_gex_1pct":793114036.414841,"put_gex_1pct":-57538203.22350522,"net_gex_1pct":735575833.1913358,"gross_gex_1pct":850652239.6383463,"call_oi":3722,"put_oi":318},{"strike":36550.0,"call_gex_1pct":8088369.309441975,"put_gex_1pct":-3409032.68773481,"net_gex_1pct":4679336.621707166,"gross_gex_1pct":11497401.997176785,"call_oi":36,"put_oi":19},{"strike":36600.0,"call_gex_1pct":595362573.7857678,"put_gex_1pct":-9226478.90356766,"net_gex_1pct":586136094.8822001,"gross_gex_1pct":604589052.6893355,"call_oi":2645,"put_oi":51},{"strike":36650.0,"call_gex_1pct":7362807.135937692,"put_gex_1pct":-4900027.223129329,"net_gex_1pct":2462779.9128083624,"gross_gex_1pct":12262834.359067021,"call_oi":33,"put_oi":27},{"strike":36700.0,"call_gex_1pct":31182161.328118034,"put_gex_1pct":-11161484.700987834,"net_gex_1pct":20020676.6271302,"gross_gex_1pct":42343646.02910587,"call_oi":141,"put_oi":61},{"strike":36750.0,"call_gex_1pct":17536687.159057252,"put_gex_1pct":-26426344.053687908,"net_gex_1pct":-8889656.894630656,"gross_gex_1pct":43963031.21274516,"call_oi":80,"put_oi":143},{"strike":36800.0,"call_gex_1pct":19556937.696376625,"put_gex_1pct":-7957249.211740495,"net_gex_1pct":11599688.484636132,"gross_gex_1pct":27514186.90811712,"call_oi":90,"put_oi":43},{"strike":36850.0,"call_gex_1pct":10495531.901734132,"put_gex_1pct":-9265220.79619846,"net_gex_1pct":1230311.105535673,"gross_gex_1pct":19760752.697932594,"call_oi":46,"put_oi":50},{"strike":36900.0,"call_gex_1pct":21792138.285068676,"put_gex_1pct":-25266731.724994626,"net_gex_1pct":-3474593.43992595,"gross_gex_1pct":47058870.010063305,"call_oi":98,"put_oi":135},{"strike":36950.0,"call_gex_1pct":6538017.470135343,"put_gex_1pct":-4566823.669036675,"net_gex_1pct":1971193.801098668,"gross_gex_1pct":11104841.139172018,"call_oi":29,"put_oi":25},{"strike":37000.0,"call_gex_1pct":311425270.61145246,"put_gex_1pct":-13422788.602309106,"net_gex_1pct":298002482.00914335,"gross_gex_1pct":324848059.21376157,"call_oi":1391,"put_oi":74},{"strike":37050.0,"call_gex_1pct":9220987.120664803,"put_gex_1pct":-1981359.31742757,"net_gex_1pct":7239627.803237233,"gross_gex_1pct":11202346.438092373,"call_oi":43,"put_oi":11},{"strike":37100.0,"call_gex_1pct":31694854.61397747,"put_gex_1pct":-14855139.380216127,"net_gex_1pct":16839715.23376134,"gross_gex_1pct":46549993.9941936,"call_oi":145,"put_oi":81},{"strike":37150.0,"call_gex_1pct":4728725.752532307,"put_gex_1pct":-1953985.294387712,"net_gex_1pct":2774740.458144595,"gross_gex_1pct":6682711.046920019,"call_oi":22,"put_oi":11},{"strike":37200.0,"call_gex_1pct":27114545.392478343,"put_gex_1pct":-25402148.951467223,"net_gex_1pct":1712396.4410111196,"gross_gex_1pct":52516694.34394556,"call_oi":130,"put_oi":144},{"strike":37250.0,"call_gex_1pct":7630110.670899563,"put_gex_1pct":-2954321.0130451783,"net_gex_1pct":4675789.657854384,"gross_gex_1pct":10584431.683944741,"call_oi":36,"put_oi":17},{"strike":37300.0,"call_gex_1pct":33552688.505392738,"put_gex_1pct":-4314344.278360881,"net_gex_1pct":29238344.227031857,"gross_gex_1pct":37867032.78375362,"call_oi":161,"put_oi":25},{"strike":37350.0,"call_gex_1pct":6158598.977916547,"put_gex_1pct":-3060546.373274869,"net_gex_1pct":3098052.6046416783,"gross_gex_1pct":9219145.351191416,"call_oi":30,"put_oi":18},{"strike":37400.0,"call_gex_1pct":27950571.847831354,"put_gex_1pct":-16627601.618340664,"net_gex_1pct":11322970.22949069,"gross_gex_1pct":44578173.46617202,"call_oi":138,"put_oi":100},{"strike":37450.0,"call_gex_1pct":8130233.807198786,"put_gex_1pct":-1147072.1849521848,"net_gex_1pct":6983161.622246602,"gross_gex_1pct":9277305.992150972,"call_oi":42,"put_oi":7},{"strike":37500.0,"call_gex_1pct":118769134.84487942,"put_gex_1pct":-4880135.324254238,"net_gex_1pct":113888999.52062517,"gross_gex_1pct":123649270.16913366,"call_oi":623,"put_oi":30},{"strike":37550.0,"call_gex_1pct":6192417.519004248,"put_gex_1pct":-1591477.072000385,"net_gex_1pct":4600940.447003863,"gross_gex_1pct":7783894.591004633,"call_oi":33,"put_oi":10},{"strike":37600.0,"call_gex_1pct":23404328.379770204,"put_gex_1pct":-315828.8737572778,"net_gex_1pct":23088499.506012928,"gross_gex_1pct":23720157.25352748,"call_oi":127,"put_oi":2},{"strike":37650.0,"call_gex_1pct":7392541.4248542115,"put_gex_1pct":-309012.451357109,"net_gex_1pct":7083528.973497102,"gross_gex_1pct":7701553.876211321,"call_oi":41,"put_oi":2},{"strike":37700.0,"call_gex_1pct":56274328.25312134,"put_gex_1pct":-1511992.6296588902,"net_gex_1pct":54762335.623462446,"gross_gex_1pct":57786320.88278023,"call_oi":321,"put_oi":10},{"strike":37750.0,"call_gex_1pct":11433437.147195702,"put_gex_1pct":-32704468.37821349,"net_gex_1pct":-21271031.23101779,"gross_gex_1pct":44137905.52540919,"call_oi":67,"put_oi":221},{"strike":37800.0,"call_gex_1pct":31010763.77622039,"put_gex_1pct":-879804.4823123822,"net_gex_1pct":30130959.293908007,"gross_gex_1pct":31890568.25853277,"call_oi":187,"put_oi":6},{"strike":37850.0,"call_gex_1pct":8907905.771677945,"put_gex_1pct":-573877.1519506999,"net_gex_1pct":8334028.619727245,"gross_gex_1pct":9481782.923628645,"call_oi":55,"put_oi":4},{"strike":37900.0,"call_gex_1pct":15556266.588795979,"put_gex_1pct":-421113.5658912858,"net_gex_1pct":15135153.022904692,"gross_gex_1pct":15977380.154687265,"call_oi":99,"put_oi":3},{"strike":37950.0,"call_gex_1pct":5479084.777867611,"put_gex_1pct":-137331.12069365953,"net_gex_1pct":5341753.657173951,"gross_gex_1pct":5616415.89856127,"call_oi":36,"put_oi":1},{"strike":38000.0,"call_gex_1pct":104367335.42374793,"put_gex_1pct":-42952844.73103639,"net_gex_1pct":61414490.69271154,"gross_gex_1pct":147320180.15478432,"call_oi":709,"put_oi":323},{"strike":38050.0,"call_gex_1pct":13922276.113058055,"put_gex_1pct":-130138.26493818131,"net_gex_1pct":13792137.848119874,"gross_gex_1pct":14052414.377996236,"call_oi":98,"put_oi":1},{"strike":38100.0,"call_gex_1pct":8357728.090159502,"put_gex_1pct":-763979.0919808217,"net_gex_1pct":7593748.99817868,"gross_gex_1pct":9121707.182140324,"call_oi":61,"put_oi":6},{"strike":38150.0,"call_gex_1pct":4769272.779797397,"put_gex_1pct":-124547.68843134727,"net_gex_1pct":4644725.091366049,"gross_gex_1pct":4893820.468228744,"call_oi":36,"put_oi":1},{"strike":38200.0,"call_gex_1pct":18263005.31541187,"put_gex_1pct":-1208416.9157248426,"net_gex_1pct":17054588.399687026,"gross_gex_1pct":19471422.231136713,"call_oi":143,"put_oi":10},{"strike":38250.0,"call_gex_1pct":4302442.047549606,"put_gex_1pct":-118196.95778533172,"net_gex_1pct":4184245.0897642747,"gross_gex_1pct":4420639.005334938,"call_oi":35,"put_oi":1},{"strike":38300.0,"call_gex_1pct":12066483.030899275,"put_gex_1pct":-577786.0695553349,"net_gex_1pct":11488696.96134394,"gross_gex_1pct":12644269.10045461,"call_oi":102,"put_oi":5},{"strike":38350.0,"call_gex_1pct":3179837.787162159,"put_gex_1pct":-449081.17955669883,"net_gex_1pct":2730756.60760546,"gross_gex_1pct":3628918.966718858,"call_oi":28,"put_oi":4},{"strike":38400.0,"call_gex_1pct":13942897.99770229,"put_gex_1pct":-1097299.5893395091,"net_gex_1pct":12845598.40836278,"gross_gex_1pct":15040197.587041799,"call_oi":128,"put_oi":10},{"strike":38450.0,"call_gex_1pct":4093406.385978228,"put_gex_1pct":-533546.7260190736,"net_gex_1pct":3559859.659959154,"gross_gex_1pct":4626953.111997302,"call_oi":39,"put_oi":5},{"strike":38500.0,"call_gex_1pct":41818113.07608973,"put_gex_1pct":-833968.7096513351,"net_gex_1pct":40984144.3664384,"gross_gex_1pct":42652081.78574107,"call_oi":418,"put_oi":8},{"strike":38550.0,"call_gex_1pct":3825725.165826086,"put_gex_1pct":-1521954.8787530689,"net_gex_1pct":2303770.287073017,"gross_gex_1pct":5347680.044579155,"call_oi":40,"put_oi":15},{"strike":38600.0,"call_gex_1pct":11131422.953290505,"put_gex_1pct":-495285.2846411544,"net_gex_1pct":10636137.668649351,"gross_gex_1pct":11626708.23793166,"call_oi":122,"put_oi":5},{"strike":38650.0,"call_gex_1pct":3773086.3372407807,"put_gex_1pct":-385955.82056247565,"net_gex_1pct":3387130.516678305,"gross_gex_1pct":4159042.1578032565,"call_oi":43,"put_oi":4},{"strike":38700.0,"call_gex_1pct":4019434.461537388,"put_gex_1pct":-470599.0273633279,"net_gex_1pct":3548835.4341740604,"gross_gex_1pct":4490033.488900716,"call_oi":48,"put_oi":5},{"strike":38750.0,"call_gex_1pct":3460051.1077630566,"put_gex_1pct":-550474.2519349697,"net_gex_1pct":2909576.855828087,"gross_gex_1pct":4010525.3596980264,"call_oi":43,"put_oi":6},{"strike":38800.0,"call_gex_1pct":35754018.08774338,"put_gex_1pct":-625767.8150097524,"net_gex_1pct":35128250.27273363,"gross_gex_1pct":36379785.90275313,"call_oi":476,"put_oi":7},{"strike":38850.0,"call_gex_1pct":2823536.3178181327,"put_gex_1pct":0.0,"net_gex_1pct":2823536.3178181327,"gross_gex_1pct":2823536.3178181327,"call_oi":39,"put_oi":0},{"strike":38900.0,"call_gex_1pct":3455757.5265564616,"put_gex_1pct":-85097.52764304494,"net_gex_1pct":3370659.9989134166,"gross_gex_1pct":3540855.0541995065,"call_oi":50,"put_oi":1},{"strike":38950.0,"call_gex_1pct":1743904.7400314212,"put_gex_1pct":-414060.8573799298,"net_gex_1pct":1329843.8826514913,"gross_gex_1pct":2157965.597411351,"call_oi":27,"put_oi":5},{"strike":39000.0,"call_gex_1pct":42291982.13852684,"put_gex_1pct":-566047.8294400425,"net_gex_1pct":41725934.3090868,"gross_gex_1pct":42858029.967966884,"call_oi":693,"put_oi":7},{"strike":39050.0,"call_gex_1pct":2264808.333598263,"put_gex_1pct":-236993.6838021816,"net_gex_1pct":2027814.6497960815,"gross_gex_1pct":2501802.0174004445,"call_oi":39,"put_oi":3},{"strike":39100.0,"call_gex_1pct":2829756.5669606044,"put_gex_1pct":0.0,"net_gex_1pct":2829756.5669606044,"gross_gex_1pct":2829756.5669606044,"call_oi":51,"put_oi":0},{"strike":39150.0,"call_gex_1pct":732044.526294517,"put_gex_1pct":-150985.41733309077,"net_gex_1pct":581059.1089614262,"gross_gex_1pct":883029.9436276078,"call_oi":14,"put_oi":2},{"strike":39200.0,"call_gex_1pct":4191482.1935468144,"put_gex_1pct":-293408.5506479055,"net_gex_1pct":3898073.642898909,"gross_gex_1pct":4484890.74419472,"call_oi":83,"put_oi":4},{"strike":39250.0,"call_gex_1pct":1025248.1749086262,"put_gex_1pct":0.0,"net_gex_1pct":1025248.1749086262,"gross_gex_1pct":1025248.1749086262,"call_oi":22,"put_oi":0},{"strike":39300.0,"call_gex_1pct":4945276.606683272,"put_gex_1pct":0.0,"net_gex_1pct":4945276.606683272,"gross_gex_1pct":4945276.606683272,"call_oi":113,"put_oi":0},{"strike":39350.0,"call_gex_1pct":3477157.343541918,"put_gex_1pct":-68743.00606695126,"net_gex_1pct":3408414.3374749664,"gross_gex_1pct":3545900.3496088693,"call_oi":85,"put_oi":1},{"strike":39400.0,"call_gex_1pct":3621588.0088815624,"put_gex_1pct":-134644.14767442513,"net_gex_1pct":3486943.8612071373,"gross_gex_1pct":3756232.1565559874,"call_oi":93,"put_oi":2},{"strike":39450.0,"call_gex_1pct":2098744.1474606125,"put_gex_1pct":-261097.7810538114,"net_gex_1pct":1837646.3664068012,"gross_gex_1pct":2359841.928514424,"call_oi":56,"put_oi":4},{"strike":39500.0,"call_gex_1pct":4405864.475452487,"put_gex_1pct":-767388.4346661933,"net_gex_1pct":3638476.0407862943,"gross_gex_1pct":5173252.91011868,"call_oi":129,"put_oi":12},{"strike":39550.0,"call_gex_1pct":677670.8201838309,"put_gex_1pct":-188014.95166502855,"net_gex_1pct":489655.86851880234,"gross_gex_1pct":865685.7718488595,"call_oi":21,"put_oi":3},{"strike":39600.0,"call_gex_1pct":3557910.484870134,"put_gex_1pct":-122879.62531303402,"net_gex_1pct":3435030.8595571,"gross_gex_1pct":3680790.1101831677,"call_oi":117,"put_oi":2},{"strike":39650.0,"call_gex_1pct":145585.43187047058,"put_gex_1pct":0.0,"net_gex_1pct":145585.43187047058,"gross_gex_1pct":145585.43187047058,"call_oi":5,"put_oi":0},{"strike":39700.0,"call_gex_1pct":855423.9654895073,"put_gex_1pct":-236414.7537843188,"net_gex_1pct":619009.2117051885,"gross_gex_1pct":1091838.719273826,"call_oi":32,"put_oi":4},{"strike":39750.0,"call_gex_1pct":76501.69204847969,"put_gex_1pct":-115990.445430112,"net_gex_1pct":-39488.75338163231,"gross_gex_1pct":192492.1374785917,"call_oi":3,"put_oi":2},{"strike":39800.0,"call_gex_1pct":1886062.256774801,"put_gex_1pct":0.0,"net_gex_1pct":1886062.256774801,"gross_gex_1pct":1886062.256774801,"call_oi":78,"put_oi":0},{"strike":39850.0,"call_gex_1pct":211399.3517143459,"put_gex_1pct":-111776.03084315218,"net_gex_1pct":99623.3208711937,"gross_gex_1pct":323175.38255749806,"call_oi":9,"put_oi":2},{"strike":39900.0,"call_gex_1pct":775742.7312798277,"put_gex_1pct":-164657.5094558082,"net_gex_1pct":611085.2218240194,"gross_gex_1pct":940400.2407356359,"call_oi":37,"put_oi":3},{"strike":39950.0,"call_gex_1pct":386660.9464409646,"put_gex_1pct":-269579.1154190256,"net_gex_1pct":117081.831021939,"gross_gex_1pct":656240.0618599902,"call_oi":19,"put_oi":5},{"strike":40000.0,"call_gex_1pct":29182765.07897991,"put_gex_1pct":-158929.517626814,"net_gex_1pct":29023835.561353095,"gross_gex_1pct":29341694.596606724,"call_oi":1477,"put_oi":3},{"strike":40050.0,"call_gex_1pct":165697.28808802713,"put_gex_1pct":-52066.50226076472,"net_gex_1pct":113630.78582726241,"gross_gex_1pct":217763.79034879184,"call_oi":9,"put_oi":1},{"strike":40100.0,"call_gex_1pct":275185.03595831024,"put_gex_1pct":0.0,"net_gex_1pct":275185.03595831024,"gross_gex_1pct":275185.03595831024,"call_oi":16,"put_oi":0},{"strike":40150.0,"call_gex_1pct":47969.9495893586,"put_gex_1pct":0.0,"net_gex_1pct":47969.9495893586,"gross_gex_1pct":47969.9495893586,"call_oi":3,"put_oi":0},{"strike":40200.0,"call_gex_1pct":149257.61379829032,"put_gex_1pct":0.0,"net_gex_1pct":149257.61379829032,"gross_gex_1pct":149257.61379829032,"call_oi":10,"put_oi":0},{"strike":40250.0,"call_gex_1pct":69323.50448767861,"put_gex_1pct":0.0,"net_gex_1pct":69323.50448767861,"gross_gex_1pct":69323.50448767861,"call_oi":5,"put_oi":0},{"strike":40300.0,"call_gex_1pct":103672.99636576742,"put_gex_1pct":0.0,"net_gex_1pct":103672.99636576742,"gross_gex_1pct":103672.99636576742,"call_oi":8,"put_oi":0},{"strike":40350.0,"call_gex_1pct":36654.25307891841,"put_gex_1pct":0.0,"net_gex_1pct":36654.25307891841,"gross_gex_1pct":36654.25307891841,"call_oi":3,"put_oi":0},{"strike":40400.0,"call_gex_1pct":135894.4827395065,"put_gex_1pct":0.0,"net_gex_1pct":135894.4827395065,"gross_gex_1pct":135894.4827395065,"call_oi":12,"put_oi":0},{"strike":40450.0,"call_gex_1pct":10598.261978332153,"put_gex_1pct":0.0,"net_gex_1pct":10598.261978332153,"gross_gex_1pct":10598.261978332153,"call_oi":1,"put_oi":0},{"strike":40500.0,"call_gex_1pct":23370485.416248236,"put_gex_1pct":-44174.37369324642,"net_gex_1pct":23326311.04255499,"gross_gex_1pct":23414659.789941482,"call_oi":2366,"put_oi":1},{"strike":40550.0,"call_gex_1pct":298730.95302513364,"put_gex_1pct":0.0,"net_gex_1pct":298730.95302513364,"gross_gex_1pct":298730.95302513364,"call_oi":32,"put_oi":0},{"strike":40600.0,"call_gex_1pct":448457.6842500762,"put_gex_1pct":-42843.41478279559,"net_gex_1pct":405614.2694672806,"gross_gex_1pct":491301.0990328718,"call_oi":52,"put_oi":1},{"strike":40650.0,"call_gex_1pct":16190.34719238514,"put_gex_1pct":0.0,"net_gex_1pct":16190.34719238514,"gross_gex_1pct":16190.34719238514,"call_oi":2,"put_oi":0},{"strike":40700.0,"call_gex_1pct":98435.76541776094,"put_gex_1pct":0.0,"net_gex_1pct":98435.76541776094,"gross_gex_1pct":98435.76541776094,"call_oi":13,"put_oi":0},{"strike":40750.0,"call_gex_1pct":21159.64783915712,"put_gex_1pct":0.0,"net_gex_1pct":21159.64783915712,"gross_gex_1pct":21159.64783915712,"call_oi":3,"put_oi":0},{"strike":40800.0,"call_gex_1pct":78447.95544040257,"put_gex_1pct":0.0,"net_gex_1pct":78447.95544040257,"gross_gex_1pct":78447.95544040257,"call_oi":12,"put_oi":0},{"strike":40850.0,"call_gex_1pct":12045.13185747314,"put_gex_1pct":0.0,"net_gex_1pct":12045.13185747314,"gross_gex_1pct":12045.13185747314,"call_oi":2,"put_oi":0},{"strike":40900.0,"call_gex_1pct":44054.954320875106,"put_gex_1pct":0.0,"net_gex_1pct":44054.954320875106,"gross_gex_1pct":44054.954320875106,"call_oi":8,"put_oi":0},{"strike":40950.0,"call_gex_1pct":10397.107915364033,"put_gex_1pct":0.0,"net_gex_1pct":10397.107915364033,"gross_gex_1pct":10397.107915364033,"call_oi":2,"put_oi":0},{"strike":41000.0,"call_gex_1pct":4418437.090034623,"put_gex_1pct":-76358.59075293578,"net_gex_1pct":4342078.499281687,"gross_gex_1pct":4494795.680787559,"call_oi":866,"put_oi":2},{"strike":41050.0,"call_gex_1pct":5008.636268434274,"put_gex_1pct":0.0,"net_gex_1pct":5008.636268434274,"gross_gex_1pct":5008.636268434274,"call_oi":1,"put_oi":0},{"strike":41100.0,"call_gex_1pct":39343.801509912715,"put_gex_1pct":0.0,"net_gex_1pct":39343.801509912715,"gross_gex_1pct":39343.801509912715,"call_oi":8,"put_oi":0},{"strike":41150.0,"call_gex_1pct":4830.021129893996,"put_gex_1pct":0.0,"net_gex_1pct":4830.021129893996,"gross_gex_1pct":4830.021129893996,"call_oi":1,"put_oi":0},{"strike":41200.0,"call_gex_1pct":28467.97939241737,"put_gex_1pct":0.0,"net_gex_1pct":28467.97939241737,"gross_gex_1pct":28467.97939241737,"call_oi":6,"put_oi":0},{"strike":41300.0,"call_gex_1pct":27487.9248361931,"put_gex_1pct":0.0,"net_gex_1pct":27487.9248361931,"gross_gex_1pct":27487.9248361931,"call_oi":6,"put_oi":0},{"strike":41350.0,"call_gex_1pct":4503.141837846117,"put_gex_1pct":0.0,"net_gex_1pct":4503.141837846117,"gross_gex_1pct":4503.141837846117,"call_oi":1,"put_oi":0},{"strike":41400.0,"call_gex_1pct":13281.508535248058,"put_gex_1pct":0.0,"net_gex_1pct":13281.508535248058,"gross_gex_1pct":13281.508535248058,"call_oi":3,"put_oi":0},{"strike":41450.0,"call_gex_1pct":26119.90995885011,"put_gex_1pct":0.0,"net_gex_1pct":26119.90995885011,"gross_gex_1pct":26119.90995885011,"call_oi":6,"put_oi":0},{"strike":41500.0,"call_gex_1pct":131399.76960341356,"put_gex_1pct":0.0,"net_gex_1pct":131399.76960341356,"gross_gex_1pct":131399.76960341356,"call_oi":32,"put_oi":0},{"strike":41550.0,"call_gex_1pct":3861.6228720785575,"put_gex_1pct":0.0,"net_gex_1pct":3861.6228720785575,"gross_gex_1pct":3861.6228720785575,"call_oi":1,"put_oi":0},{"strike":41600.0,"call_gex_1pct":37990.529156162236,"put_gex_1pct":0.0,"net_gex_1pct":37990.529156162236,"gross_gex_1pct":37990.529156162236,"call_oi":10,"put_oi":0},{"strike":41650.0,"call_gex_1pct":10682.555133105181,"put_gex_1pct":0.0,"net_gex_1pct":10682.555133105181,"gross_gex_1pct":10682.555133105181,"call_oi":3,"put_oi":0},{"strike":41700.0,"call_gex_1pct":7008.528007816509,"put_gex_1pct":0.0,"net_gex_1pct":7008.528007816509,"gross_gex_1pct":7008.528007816509,"call_oi":2,"put_oi":0},{"strike":41750.0,"call_gex_1pct":9814.867734591588,"put_gex_1pct":0.0,"net_gex_1pct":9814.867734591588,"gross_gex_1pct":9814.867734591588,"call_oi":3,"put_oi":0},{"strike":41800.0,"call_gex_1pct":32206.036426594066,"put_gex_1pct":0.0,"net_gex_1pct":32206.036426594066,"gross_gex_1pct":32206.036426594066,"call_oi":10,"put_oi":0},{"strike":42000.0,"call_gex_1pct":1753938.5220862369,"put_gex_1pct":0.0,"net_gex_1pct":1753938.5220862369,"gross_gex_1pct":1753938.5220862369,"call_oi":579,"put_oi":0},{"strike":42050.0,"call_gex_1pct":5968.761224653113,"put_gex_1pct":0.0,"net_gex_1pct":5968.761224653113,"gross_gex_1pct":5968.761224653113,"call_oi":2,"put_oi":0},{"strike":42100.0,"call_gex_1pct":16648.754241065788,"put_gex_1pct":0.0,"net_gex_1pct":16648.754241065788,"gross_gex_1pct":16648.754241065788,"call_oi":6,"put_oi":0},{"strike":42150.0,"call_gex_1pct":2734.398584472758,"put_gex_1pct":0.0,"net_gex_1pct":2734.398584472758,"gross_gex_1pct":2734.398584472758,"call_oi":1,"put_oi":0},{"strike":42200.0,"call_gex_1pct":13474.909649360632,"put_gex_1pct":0.0,"net_gex_1pct":13474.909649360632,"gross_gex_1pct":13474.909649360632,"call_oi":5,"put_oi":0},{"strike":42300.0,"call_gex_1pct":2456.3252605124894,"put_gex_1pct":0.0,"net_gex_1pct":2456.3252605124894,"gross_gex_1pct":2456.3252605124894,"call_oi":1,"put_oi":0},{"strike":42350.0,"call_gex_1pct":2421.838056940419,"put_gex_1pct":0.0,"net_gex_1pct":2421.838056940419,"gross_gex_1pct":2421.838056940419,"call_oi":1,"put_oi":0},{"strike":42400.0,"call_gex_1pct":11118.014546400651,"put_gex_1pct":-27330.08013523004,"net_gex_1pct":-16212.06558882939,"gross_gex_1pct":38448.09468163069,"call_oi":5,"put_oi":1},{"strike":42450.0,"call_gex_1pct":4385.764169512749,"put_gex_1pct":0.0,"net_gex_1pct":4385.764169512749,"gross_gex_1pct":4385.764169512749,"call_oi":2,"put_oi":0},{"strike":42500.0,"call_gex_1pct":54071.684395133656,"put_gex_1pct":0.0,"net_gex_1pct":54071.684395133656,"gross_gex_1pct":54071.684395133656,"call_oi":25,"put_oi":0},{"strike":42550.0,"call_gex_1pct":110943.89675446843,"put_gex_1pct":0.0,"net_gex_1pct":110943.89675446843,"gross_gex_1pct":110943.89675446843,"call_oi":52,"put_oi":0},{"strike":42600.0,"call_gex_1pct":44666.79610406783,"put_gex_1pct":0.0,"net_gex_1pct":44666.79610406783,"gross_gex_1pct":44666.79610406783,"call_oi":23,"put_oi":0},{"strike":42650.0,"call_gex_1pct":3832.1956180502566,"put_gex_1pct":0.0,"net_gex_1pct":3832.1956180502566,"gross_gex_1pct":3832.1956180502566,"call_oi":2,"put_oi":0},{"strike":42900.0,"call_gex_1pct":4909.905254825122,"put_gex_1pct":0.0,"net_gex_1pct":4909.905254825122,"gross_gex_1pct":4909.905254825122,"call_oi":3,"put_oi":0},{"strike":42950.0,"call_gex_1pct":3231.683079946726,"put_gex_1pct":0.0,"net_gex_1pct":3231.683079946726,"gross_gex_1pct":3231.683079946726,"call_oi":2,"put_oi":0},{"strike":43000.0,"call_gex_1pct":103706.76590278433,"put_gex_1pct":0.0,"net_gex_1pct":103706.76590278433,"gross_gex_1pct":103706.76590278433,"call_oi":65,"put_oi":0},{"strike":43100.0,"call_gex_1pct":4668.162803312513,"put_gex_1pct":0.0,"net_gex_1pct":4668.162803312513,"gross_gex_1pct":4668.162803312513,"call_oi":3,"put_oi":0},{"strike":43150.0,"call_gex_1pct":1380.2700276429582,"put_gex_1pct":0.0,"net_gex_1pct":1380.2700276429582,"gross_gex_1pct":1380.2700276429582,"call_oi":1,"put_oi":0},{"strike":43200.0,"call_gex_1pct":1363.4025861885289,"put_gex_1pct":0.0,"net_gex_1pct":1363.4025861885289,"gross_gex_1pct":1363.4025861885289,"call_oi":1,"put_oi":0},{"strike":43250.0,"call_gex_1pct":1346.8793933150287,"put_gex_1pct":0.0,"net_gex_1pct":1346.8793933150287,"gross_gex_1pct":1346.8793933150287,"call_oi":1,"put_oi":0},{"strike":43300.0,"call_gex_1pct":2661.3815721535625,"put_gex_1pct":0.0,"net_gex_1pct":2661.3815721535625,"gross_gex_1pct":2661.3815721535625,"call_oi":2,"put_oi":0},{"strike":43400.0,"call_gex_1pct":9094.962654081191,"put_gex_1pct":0.0,"net_gex_1pct":9094.962654081191,"gross_gex_1pct":9094.962654081191,"call_oi":7,"put_oi":0},{"strike":43500.0,"call_gex_1pct":7811.42417769506,"put_gex_1pct":0.0,"net_gex_1pct":7811.42417769506,"gross_gex_1pct":7811.42417769506,"call_oi":7,"put_oi":0},{"strike":43600.0,"call_gex_1pct":1090.3007849995624,"put_gex_1pct":0.0,"net_gex_1pct":1090.3007849995624,"gross_gex_1pct":1090.3007849995624,"call_oi":1,"put_oi":0},{"strike":43800.0,"call_gex_1pct":5209.731249852907,"put_gex_1pct":0.0,"net_gex_1pct":5209.731249852907,"gross_gex_1pct":5209.731249852907,"call_oi":5,"put_oi":0},{"strike":43900.0,"call_gex_1pct":5095.5512235524475,"put_gex_1pct":0.0,"net_gex_1pct":5095.5512235524475,"gross_gex_1pct":5095.5512235524475,"call_oi":5,"put_oi":0},{"strike":44000.0,"call_gex_1pct":144513.2041891089,"put_gex_1pct":0.0,"net_gex_1pct":144513.2041891089,"gross_gex_1pct":144513.2041891089,"call_oi":170,"put_oi":0},{"strike":44100.0,"call_gex_1pct":831.9099342023164,"put_gex_1pct":0.0,"net_gex_1pct":831.9099342023164,"gross_gex_1pct":831.9099342023164,"call_oi":1,"put_oi":0},{"strike":44200.0,"call_gex_1pct":52120.91554879925,"put_gex_1pct":0.0,"net_gex_1pct":52120.91554879925,"gross_gex_1pct":52120.91554879925,"call_oi":64,"put_oi":0},{"strike":44300.0,"call_gex_1pct":2392.4527904309725,"put_gex_1pct":0.0,"net_gex_1pct":2392.4527904309725,"gross_gex_1pct":2392.4527904309725,"call_oi":3,"put_oi":0},{"strike":44400.0,"call_gex_1pct":3124.660876798992,"put_gex_1pct":0.0,"net_gex_1pct":3124.660876798992,"gross_gex_1pct":3124.660876798992,"call_oi":4,"put_oi":0},{"strike":44500.0,"call_gex_1pct":314581.1978052429,"put_gex_1pct":0.0,"net_gex_1pct":314581.1978052429,"gross_gex_1pct":314581.1978052429,"call_oi":411,"put_oi":0},{"strike":44600.0,"call_gex_1pct":2250.5267725800727,"put_gex_1pct":0.0,"net_gex_1pct":2250.5267725800727,"gross_gex_1pct":2250.5267725800727,"call_oi":3,"put_oi":0},{"strike":44800.0,"call_gex_1pct":2340.783558591698,"put_gex_1pct":0.0,"net_gex_1pct":2340.783558591698,"gross_gex_1pct":2340.783558591698,"call_oi":4,"put_oi":0},{"strike":44900.0,"call_gex_1pct":1147.9118224778665,"put_gex_1pct":0.0,"net_gex_1pct":1147.9118224778665,"gross_gex_1pct":1147.9118224778665,"call_oi":2,"put_oi":0},{"strike":45000.0,"call_gex_1pct":349108.23509037757,"put_gex_1pct":0.0,"net_gex_1pct":349108.23509037757,"gross_gex_1pct":349108.23509037757,"call_oi":620,"put_oi":0},{"strike":45100.0,"call_gex_1pct":4420.364729155781,"put_gex_1pct":0.0,"net_gex_1pct":4420.364729155781,"gross_gex_1pct":4420.364729155781,"call_oi":8,"put_oi":0},{"strike":45300.0,"call_gex_1pct":532.4594276209199,"put_gex_1pct":0.0,"net_gex_1pct":532.4594276209199,"gross_gex_1pct":532.4594276209199,"call_oi":1,"put_oi":0},{"strike":45500.0,"call_gex_1pct":513.5864474758529,"put_gex_1pct":0.0,"net_gex_1pct":513.5864474758529,"gross_gex_1pct":513.5864474758529,"call_oi":1,"put_oi":0},{"strike":45700.0,"call_gex_1pct":367.33132092925297,"put_gex_1pct":0.0,"net_gex_1pct":367.33132092925297,"gross_gex_1pct":367.33132092925297,"call_oi":1,"put_oi":0},{"strike":46000.0,"call_gex_1pct":4535.296367891543,"put_gex_1pct":0.0,"net_gex_1pct":4535.296367891543,"gross_gex_1pct":4535.296367891543,"call_oi":13,"put_oi":0},{"strike":46300.0,"call_gex_1pct":6638.75187558252,"put_gex_1pct":0.0,"net_gex_1pct":6638.75187558252,"gross_gex_1pct":6638.75187558252,"call_oi":20,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 39,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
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
- 資料日期：2026-12-16；本次報告產製時間：2026-12-17 09:43:28；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-16`；collection_status `partial`；coverage.complete `false`
- Worker KV Bundle：available `top10opt, fut_trade_night`；missing `top10fut, chain, fut_trade_day, opt_pos_day, walls`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-15`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-15）：日期 `2026-12-15`；collection_status `partial`；coverage.complete `false`
- Worker KV 前日快照：available `top10opt, fut_trade_night, opt_pos_day`；missing `top10fut, chain, fut_trade_day, walls`
- 選擇權 OI 前日 Chain 來源：Worker 端點備援（快照 chain 缺失），資料日期 `2026-12-15`
- 換月註記：買權前十大：前一交易日快照只有舊契約月份，無新主力月份可比基準；換月建立新基準，不跨月相減；賣權前十大：前一交易日快照只有舊契約月份，無新主力月份可比基準；換月建立新基準，不跨月相減
- 部分取得欄位 (0)：無
- 註記：--force-rewrite 明示覆蓋（人工指定）
- 註記：同 T0 保護：3 格沿用前版有值（本次抓取缺失不覆寫）
- 註記：同 T0 覆蓋：127 格以本次新抓取覆蓋（該 T0 尚無報告，無凍結對象）
- 未取得欄位 (4)：options.pos_change, options.wall_change, futures.top10_change, options.top10_change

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
- sbl_sale_bal_otc：`TPEx S47（上櫃）`
- sbl_sale_chg_listed：`TWSE TWT93U（上市）`
- sbl_sale_chg_otc：`TPEx S47（上櫃）`
- sbl_sale_bal：`TWSE TWT93U（上市） + TPEX S47（上櫃）`
- sbl_sale_chg：`TWSE TWT93U（上市） + TPEX S47（上櫃）`
- 期貨選擇權：`TAIFEX Proxy`
- 新聞：台股 Yahoo／國際 Fed＋CNBC＋MarketWatch；台股 Yahoo（不足時財訊快報備援）/ 國際 Fed 公告＋CNBC＋MarketWatch RSS；Fed 無摘要；investing 港股為主已退役；cnyes CSR、wantgoo JS 算繪、中央社/台灣央行路徑待查，未採用
- 美股/亞股/期貨/匯率/ADR/商品：`Yahoo Finance Chart API`；美債：`Yahoo Finance (備援)`
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；3 檔採最近有效收盤價（價格日期 20261209 至 20261216）。Blave 同 T0 交叉驗證 152.7620%；差異 0.491 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-16 與預期夜盤交易日 2026-12-17 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權主到期 202612 已於 20261216 結算，換月至 202701（到期 2027-01-20），Call/Put Wall 與 Max Pain 以 chain OI 重算
- TAIFEX 註記：Gamma GEX 實際使用到期月份 202612F3（到期日 2026-12-18）與 Options Key Levels 主到期月份 202701 不同；GEX 數值應以實際使用到期月份為準；當日 Chain/Delta 無共同到期日，依最早未來共同到期日規則選用 202612F3；Key Levels 主到期月份仍獨立呈現
- TAIFEX 註記：選擇權 OI 前日比較採 Worker 端點備援：T-1 快照 chain 缺失，改以 futures-options-chain?date=2026-12-15 取得前日 chain（資料日期 2026-12-15）
- TAIFEX 註記：前日快照主力月份無法確認（快照值：缺失）；選擇權比較仍僅按當日主力月份及共同合約判定
- TAIFEX 註記：選擇權 Call Wall／Put Wall／Max Pain 前日變化 unavailable：reason=current_chain_incomplete; detail=requested_expiry_not_found
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +0.6 | -99,571 | -8,472 | -835 | +9,211 | +259 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
| 投信 | +11.8 | +94,826 | +2,561 | +0 | -12,860 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | +33.7 | +120 | -251 | +392 | +14,109 | -886 | 趨勢偏多 | 分歧 | twse-proxy／TAIFEX Proxy |
