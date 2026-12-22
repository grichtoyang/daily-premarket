# DATA_REPORT_20261221

- 報告日期：`2026-12-22`
- T0 交易日期：`2026-12-21`
- 首次資料產出時間：`2026-12-22 08:28:50`
- 本次更新開始時間：`2026-12-22 08:28:50`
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
| 加權指數 | 39,520.69 | 點 | twse-proxy |
| 開盤 | 38,879.71 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 39,621.20 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 38,759.42 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 39,520.69 | 點 | twse-proxy |
| 漲跌點數 | 1,083.31 | 點 | twse-proxy |
| 漲跌幅 | +2.82 | % | twse-proxy |
| 成交金額 | 7,536.5 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 868 | twse-proxy |
| 下跌家數 | 157 | twse-proxy |
| 平盤家數 | 57 | twse-proxy |
| 漲停家數 | 28 | twse-proxy |
| 跌停家數 | 0 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 591 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 223 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 61 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 35 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 4 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +505.6 | 億元 | twse-proxy /institutional |
| 投信 | +41.8 | 億元 | twse-proxy /institutional |
| 自營商 | +97.8 | 億元 | twse-proxy /institutional |
| 三大法人合計 | +645.2 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-21；估值 1254 檔；4 檔採最近有效收盤價（價格日期 20261217 至 20261221）；Blave 同 T0 交叉驗證 162.5480%；差異 0.004 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,555.1 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +42.8 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 220,010 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 5,477 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 162.55 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-21；估值 1254 檔；4 檔採最近有效收盤價（價格日期 20261217 至 20261221）；Blave 同 T0 交叉驗證 162.5480%；差異 0.004 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,089,386 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,293,331.087 | 1,971,511.458 | 19,264,842.545 | 張 |
| 借券賣出增減 | -76,973.798 | -2,671.301 | -79,645.099 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261221`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-22T08:29:27+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261221`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-22T08:29:38+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 7,536.5 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,413.9 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 8,950.4 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,349.16 | 47.83 | +0.66 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 25,017.28 | 129.10 | +0.52 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,897.92 | 71.16 | +0.26 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 49,799.83 | 225.20 | +0.45 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 10,125.62 | -68.79 | -0.67 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 17.00 | -0.39 | -2.24 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 61,438.76 | 956.41 | +1.58 | 2026-12-21 | 2026-12-22T00:28:56+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,290.34 | 139.86 | +2.72 | 2026-12-21 | 2026-12-22T00:28:56+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 22,214.80 | 208.16 | +0.95 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,624.26 | 4.52 | +0.12 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,833.03 | 110.48 | +1.03 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,412.00 | 196.94 | +2.73 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 28,143.50 | 772.82 | +2.82 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,221.00 | 697.00 | +1.41 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,716.90 | 65.77 | +2.48 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.86 | 0.05 | 21-DEC-26 | 2026-12-22T00:28:58+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 5.01 | 0.03 | 2026-12-21 | 2026-12-22T00:28:58+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.44 | 0.03 | 21-DEC-26 | 2026-12-22T00:28:58+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.40 | 0.03 | 2026-12-21 | 2026-12-22T00:28:58+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.02 | -0.09 | -0.26 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.14 | -0.15 | -0.14 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.76 | 0.07 | +0.04 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,334.28 | -8.12 | -0.60 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 358.04 | 2.98 | +0.84 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 13.26 | -0.12 | -0.90 | 2026-12-21 | 2026-12-22T00:28:56+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 32.99 | -0.47 | -1.40 | 2026-12-21 | 2026-12-22T00:28:55+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 81.74 | 0.49 | +0.60 | 2026-12-21 | 2026-12-22T00:28:56+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,638.70 | -39.20 | -1.07 | 2026-12-21 | 2026-12-22T00:28:56+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 44,983.00 | -1,423.33 | -3.07 | 2026-12-22 | 2026-12-22T00:28:56+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：00940最新配息 連三月維持掛牌最高水準
  - 來源：Yahoo 台股；發布時間：2026-12-21T08:41:59Z；台北時間：2026-12-21 16:41
  - 摘要：擁有逾30萬名受益人的元大台灣價值高息（00940），今（21）日公布最新一期的月配息金額，每單位擬配發0.06元，不僅連續第三個月維持在掛牌以來最高水準，以今日收盤價11.4元計算，單次配息率約0.52%，年化配息率達約6.3%。
  - 原文連結：https://tw.stock.yahoo.com/news/30%E5%A4%9A%E8%90%AC%E4%BA%BA%E6%B3%A8%E6%84%8F%EF%BC%8100940%E7%B6%AD%E6%8C%81%E9%85%8D006%E5%85%83-%E5%B9%B4%E6%81%AF63-084536461.html
- 事件2：聯亞遭列注意股 自結11月獲利驚人年增320%
  - 來源：Yahoo 台股；發布時間：2026-12-21T08:22:53Z；台北時間：2026-12-21 16:22
  - 摘要：光通訊千金股聯亞（3081）今日因本益比、周轉率以及單一投資人賣出金額達標等因素，被櫃買中心列為注意股，因應注意股規定公告自結11月獲利，單月聯亞賺入2.35億元，年增率達到320%，每股盈餘為2.31元。
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%85%89%E9%80%9A%E8%A8%8A%E5%8D%83%E9%87%91%E8%82%A1%E8%81%AF%E4%BA%9E%E9%81%AD%E5%88%97%E6%B3%A8%E6%84%8F%E8%82%A1-%E8%87%AA%E7%B5%9011%E6%9C%88%E7%8D%B2%E5%88%A9%E5%B9%B4%E5%A2%9E320%E3%80%81%E6%AF%8F%E8%82%A1%E8%B3%BA231%E5%85%83-082253118.html
- 事件3：只領1美元年薪的CEO們 賈伯斯領到過世前
  - 來源：Yahoo 台股；發布時間：2026-12-21T07:37:41Z；台北時間：2026-12-21 15:37
  - 摘要：[Newtalk新聞] 當地時間 9 日，輝達 ( NVIDIA ) 向美國證券交易委員會 ( SEC ) 補交 2027 會計年度的第三季 Form 10-Q 季報，並在同日發布的 8-K 季報中宣布將執行長黃仁勳的基本年薪降至 1 美元
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%99%A4%E4%BA%86%E9%BB%83%E4%BB%81%E5%8B%B3-%E9%80%99%E4%BA%9Bceo-%E4%B9%9F%E5%8F%AA%E9%A0%981%E7%BE%8E%E5%85%83%E5%B9%B4%E8%96%AA-%E9%96%8B%E5%B1%B1%E5%A7%8B%E7%A5%96-%E5%B0%B1%E6%98%AF%E4%BB%96-073741142.html
- 事件4：鄭家純揭育兒開銷 月嫂與外傭價差7倍
  - 來源：Yahoo 台股；發布時間：2026-12-21T07:14:36Z；台北時間：2026-12-21 15:14
  - 摘要：鄭家純昨（20）日在臉書發文，分享自己尋找育兒人力的經驗。她表示，面試願意照顧雙胞胎的24小時月嫂時，發現每日薪資從6300元至9600元不等，換算每月約18萬9000元至28萬8000元，還不包含伙食費等額外支出，還有一天7000元的月嫂
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%84%AD%E5%AE%B6%E7%B4%94%E6%8F%AD%E9%9B%99%E8%83%9E%E8%83%8E%E8%82%B2%E5%85%92%E9%96%8B%E9%8A%B7-%E8%AB%8B%E6%9C%88%E5%AB%82-%E8%87%B3%E5%B0%91%E6%9C%88%E8%8A%B119%E8%90%AC-%E8%88%87%E5%A4%96%E7%B1%8D%E5%B9%AB%E5%82%AD%E5%83%B9%E5%B7%AE7%E5%80%8D-071436731.html
- 事件5：外資2天敲679億 分析師看好迎「快樂時光」
  - 來源：Yahoo 台股；發布時間：2026-12-21T08:35:23Z；台北時間：2026-12-21 16:35
  - 摘要：三大法人今（21）日同步站在買方，其中外資大舉回補472.15億元，連續兩個交易日買超台股。觀察外資今日買賣超前十大個股，買盤明顯集中於金融股，華南金（2880）獲敲進逾12.1萬張，登上買超冠軍，與中信金（2891）、兆豐金（2886）包
  - 原文連結：https://tw.stock.yahoo.com/news/%E3%80%90follow%E6%B3%95%E4%BA%BA%E3%80%91%E4%BD%A0%E4%B8%9F%E6%88%91%E6%92%BF%EF%BC%9F%E5%A4%96%E8%B3%87%E8%B2%B7%E8%B6%85%E8%8F%AF%E5%8D%97%E9%87%91%E9%80%BE12%E8%90%AC%E5%BC%B5%E5%B1%85%E5%86%A0-%E5%8F%8D%E6%89%8B%E6%8F%90%E6%AC%BE%E5%BB%A3%E9%81%94%E8%BF%9138%E5%84%84%E5%85%83-083523431.html
- 事件6：年末大採購　鴻海11天內入股5家海內外公司　入股波蘭電動車公司、中國阿爾特汽車公司
  - 來源：Yahoo 台股；發布時間：2026-12-22T00:06:18Z；台北時間：2026-12-22 08:06
  - 摘要：鴻海在12月頻頻海外投資，尤其過去11天內就公告包括入股阿爾特、投資波蘭汽車廠....
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%B9%B4%E6%9C%AB%E5%A4%A7%E6%8E%A1%E8%B3%BC-%E9%B4%BB%E6%B5%B711%E5%A4%A9%E5%85%A7%E5%85%A5%E8%82%A15%E5%AE%B6%E6%B5%B7%E5%85%A7%E5%A4%96%E5%85%AC%E5%8F%B8-%E5%85%A5%E8%82%A1%E6%B3%A2%E8%98%AD%E9%9B%BB%E5%8B%95%E8%BB%8A%E5%85%AC%E5%8F%B8-%E4%B8%AD%E5%9C%8B%E9%98%BF%E7%88%BE%E7%89%B9%E6%B1%BD%E8%BB%8A%E5%85%AC%E5%8F%B8-000618429.html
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
- 事件11：10-year Treasury yield retakes 5%. Here’s why it’s rising before the holidays
  - 來源：CNBC；發布時間：Mon, 21 Dec 2026 21:07:17 GMT；台北時間：2026-12-22 05:07
  - 摘要：U.S. Treasury yields were higher again on Monday as investors looked ahead to a key inflation reading and a holiday-shortened trading week.
  - 原文連結：https://www.cnbc.com/2026/12/21/treasury-yields-holiday-shortened-week.html
- 事件12：Higher yields are only half the story. Why bond pros see more upside in 2027
  - 來源：CNBC；發布時間：Mon, 21 Dec 2026 10:29:41 GMT；台北時間：2026-12-21 18:29
  - 摘要：Bond managers say higher yields could boost income in 2027. Two favor five- to seven-year bonds, and easing inflation could lift prices.
  - 原文連結：https://www.cnbc.com/2026/12/21/2027-bond-market-outlook.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-21

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 39,575 | 點 | TAIFEX Proxy |
| 最高價 | 39,965 | 點 | TAIFEX Proxy |
| 最低價 | 39,056 | 點 | TAIFEX Proxy |
| 收盤價 | 39,873 | 點 | TAIFEX Proxy |
| 漲跌點數 | +1,144 | 點 | TAIFEX Proxy |
| 漲跌幅 | +2.95 | % | TAIFEX Proxy |
| 成交量 | 53,505 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 39,965 / 39,056 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 39,921 | 點 | TAIFEX Proxy |
| 最高價 | 40,074 | 點 | TAIFEX Proxy |
| 最低價 | 39,514 | 點 | TAIFEX Proxy |
| 收盤價 | 39,880 | 點 | TAIFEX Proxy |
| 漲跌點數 | -12 | 點 | TAIFEX Proxy |
| 漲跌幅 | -0.03 | % | TAIFEX Proxy |
| 成交量 | 24,099 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 40,074 / 39,514 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 3,546 | TAIFEX Proxy |
| 外資空方 OI | 111,034 | TAIFEX Proxy |
| 外資多空淨 OI | -107,488 | TAIFEX Proxy |
| 投信多方 OI | 105,674 | TAIFEX Proxy |
| 投信空方 OI | 3,288 | TAIFEX Proxy |
| 投信多空淨 OI | +102,386 | TAIFEX Proxy |
| 自營商多方 OI | 1,334 | TAIFEX Proxy |
| 自營商空方 OI | 4,614 | TAIFEX Proxy |
| 自營商多空淨 OI | -3,280 | TAIFEX Proxy |
| 三大法人合計多方 OI | 110,554 | TAIFEX Proxy |
| 三大法人合計空方 OI | 118,936 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -8,382 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -2,857 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | +1,837 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -1,109 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 107,591 | TAIFEX Proxy |
| 前十大交易人空方 OI | 90,150 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +17,441 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-18→2026-12-21) | +1,566 | TAIFEX Proxy snapshots (2026-12-18) |
- 資料日期：2026-12-21 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-21；多方 OI 107,650；空方 OI 90,511；淨 OI +17,139

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 51,813 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 54,432 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -2,619 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 13,884 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 13,768 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +116 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -2,735 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | +1,837 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | +1,837 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | -1,098 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | +63 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -1,161 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | -1,880 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | +179 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -149.2 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | +13.9 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 39,873 | TAIFEX Proxy |
| 加權指數價格 | 39,520.69 | twse-proxy |
| 台指期與加權指數價差 | +352.31 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.89 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +352.31 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | +7 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 39,873 | 39,880 | -7 | TAIFEX Proxy |
| 成交量 | 53,505 | 24,099 | +29,406 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-2,129（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 51,813 | 54,432 | -2,619 | 13,884 | 13,768 | +116 | -2,735 | 3,546 | 111,034 | -107,488 | -2,857 | TAIFEX Proxy |
| 投信 | 1,936 | 99 | +1,837 | 0 | 0 | +0 | +1,837 | 105,674 | 3,288 | +102,386 | +1,837 | TAIFEX Proxy |
| 自營商 | 2,896 | 3,994 | -1,098 | 223 | 160 | +63 | -1,161 | 1,334 | 4,614 | -3,280 | -1,109 | TAIFEX Proxy |
| 三大法人合計 | 56,645 | 58,525 | -1,880 | 14,107 | 13,928 | +179 | -2,059 | 110,554 | 118,936 | -8,382 | -2,129 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 107,591 | TAIFEX Proxy |
| 前十大交易人空方 OI | 90,150 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +17,441 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-18→2026-12-21) | +1,566 | TAIFEX Proxy snapshots (2026-12-18) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 31.05% | TAIFEX Proxy |
| 夜盤漲跌點數 | -12 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +116 | TAIFEX Proxy |
| 流量分類 | 劇本四 | 規則對應 |
| 分類條件 | 夜盤下跌＋外資偏多 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-21 | TAIFEX Proxy |
| 到期月份／到期日 | 202612W4 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-22 08:28:50 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 117,748 | TAIFEX Proxy |
| Call 總未平倉量 OI | 59,311 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-18→2026-12-21) | +18,758 | TAIFEX Proxy snapshot bundle (2026-12-18→2026-12-21) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 102,480 | TAIFEX Proxy |
| Put 總未平倉量 OI | 31,881 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-18→2026-12-21) | +21,481 | TAIFEX Proxy snapshot bundle (2026-12-18→2026-12-21) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.15 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.86 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.54 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-18→2026-12-21) | 0.87 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-18→2026-12-21) | 18.03 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 38,231 | TAIFEX Proxy |
| 外資 Call日賣 | 39,196 | TAIFEX Proxy |
| 外資 Call日淨 | -965 | TAIFEX Proxy |
| 外資 Put日買 | 36,951 | TAIFEX Proxy |
| 外資 Put日賣 | 37,701 | TAIFEX Proxy |
| 外資 Put日淨 | -750 | TAIFEX Proxy |
| 外資 Call夜買 | 19,104 | TAIFEX Proxy |
| 外資 Call夜賣 | 19,593 | TAIFEX Proxy |
| 外資 Call夜淨 | -489 | TAIFEX Proxy |
| 外資 Put夜買 | 16,585 | TAIFEX Proxy |
| 外資 Put夜賣 | 16,736 | TAIFEX Proxy |
| 外資 Put夜淨 | -151 | TAIFEX Proxy |
| 外資 日盤淨總量 | -215 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | -476 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | -599 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 23,888 | TAIFEX Proxy |
| 自營商 Call日賣 | 23,779 | TAIFEX Proxy |
| 自營商 Call日淨 | +109 | TAIFEX Proxy |
| 自營商 Put日買 | 23,548 | TAIFEX Proxy |
| 自營商 Put日賣 | 27,151 | TAIFEX Proxy |
| 自營商 Put日淨 | -3,603 | TAIFEX Proxy |
| 自營商 Call夜買 | 3,533 | TAIFEX Proxy |
| 自營商 Call夜賣 | 4,678 | TAIFEX Proxy |
| 自營商 Call夜淨 | -1,145 | TAIFEX Proxy |
| 自營商 Put夜買 | 2,849 | TAIFEX Proxy |
| 自營商 Put夜賣 | 3,168 | TAIFEX Proxy |
| 自營商 Put夜淨 | -319 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +3,712 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | +1,254 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -3,284 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 42,900 | 12,387 | TAIFEX Proxy |
| Call OI 第2大履約價 | 37,800 | 3,821 | TAIFEX Proxy |
| Call OI 第3大履約價 | 37,700 | 3,807 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,900 | 12,387 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612W4)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,900 | 12,387 | 20.88% | TAIFEX Proxy |
| C2 | 37,800 | 3,821 | 6.44% | TAIFEX Proxy |
| C3 | 37,700 | 3,807 | 6.42% | TAIFEX Proxy |
| C4 | 37,900 | 3,709 | 6.25% | TAIFEX Proxy |
| C5 | 35,900 | 3,600 | 6.07% | TAIFEX Proxy |
| C6 | 41,000 | 2,769 | 4.67% | TAIFEX Proxy |
| C7 | 42,000 | 2,432 | 4.1% | TAIFEX Proxy |
| C8 | 40,000 | 2,276 | 3.84% | TAIFEX Proxy |
| C9 | 36,100 | 1,900 | 3.2% | TAIFEX Proxy |
| C10 | 40,800 | 1,665 | 2.81% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 38,000 | 1,603 | TAIFEX Proxy |
| Put OI 第2大履約價 | 37,000 | 1,493 | TAIFEX Proxy |
| Put OI 第3大履約價 | 36,000 | 1,333 | TAIFEX Proxy |
| Put OI 最大履約價 | 38,000 | 1,603 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612W4)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 38,000 | 1,603 | 5.03% | TAIFEX Proxy |
| P2 | 37,000 | 1,493 | 4.68% | TAIFEX Proxy |
| P3 | 36,000 | 1,333 | 4.18% | TAIFEX Proxy |
| P4 | 35,000 | 1,255 | 3.94% | TAIFEX Proxy |
| P5 | 38,500 | 1,211 | 3.8% | TAIFEX Proxy |
| P6 | 37,600 | 1,196 | 3.75% | TAIFEX Proxy |
| P7 | 39,000 | 1,116 | 3.5% | TAIFEX Proxy |
| P8 | 37,500 | 926 | 2.9% | TAIFEX Proxy |
| P9 | 38,600 | 720 | 2.26% | TAIFEX Proxy |
| P10 | 32,400 | 712 | 2.23% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 42,900 (+2,872) | TAIFEX Proxy snapshot bundle (2026-12-18→2026-12-21) |
| Call OI 減少最多的履約價（共同合約） | 38,000 (-20) | TAIFEX Proxy snapshot bundle (2026-12-18→2026-12-21) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 37,600 (+1,130) | TAIFEX Proxy snapshot bundle (2026-12-18→2026-12-21) |
| Put OI 減少最多的履約價（共同合約） | 35,350 (-35) | TAIFEX Proxy snapshot bundle (2026-12-18→2026-12-21) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,900 | TAIFEX Proxy |
| 對應到期月份 | 202612W4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-18→2026-12-21) | +0 | TAIFEX Proxy snapshots (2026-12-18) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 38,000 | TAIFEX Proxy |
| 對應到期月份 | 202612W4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-18→2026-12-21) | +2,000 | TAIFEX Proxy snapshots (2026-12-18) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 40,000.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612W4 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-23 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612W4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-23 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612W4 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-21 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 38,428.92 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612W4 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-23 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-21 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612W4 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-23 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-21 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612W4 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 59,311 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 59,311 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 31,881 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 31,828 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：35,568.62～43,472.76
- 搜尋步長／計算次數：10.00／288
- 起點／終點 Net GEX：-584,969,892.02／14,712,271.45
- 搜尋區間最低／最高 Net GEX：-775,017,195.10／14,712,271.45
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-21","chain_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":292,"delta_rows":292},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":210,"delta_rows":210},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":444,"delta_rows":444},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":170,"delta_rows":170}],"selected":{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：33,592.59～45,448.79
- 搜尋步長／計算次數：10.00／1187
- 起點／終點 Net GEX：-406,406,536.47／857,201,036.64
- 搜尋區間最低／最高 Net GEX：-775,016,729.70／6,965,862,807.94
- 正負號交叉次數：1
- 擴大區間診斷 Flip：38,428.91

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 2,579,216,621.31 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 9,123,453,262.73 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 157 | 資料日期：2026-12-21 |
| 正 Net GEX 最大履約價 | 40,000 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 38,500 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：40,000（485,625,812.60 NT$）、37,900（354,855,171.69 NT$）、41,000（353,900,853.76 NT$）、37,800（347,474,862.53 NT$）、37,700（327,218,264.48 NT$）
- 負 Net GEX Top 5：38,500（-173,748,229.28 NT$）、38,000（-160,395,946.64 NT$）、38,600（-112,399,200.33 NT$）、38,800（-105,989,473.86 NT$）、37,600（-91,038,029.05 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-21","gex_date":"2026-12-21","flip_source":"options-gamma-levels","flip_date":"2026-12-21","underlying":39520.69,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":2579216621.310626,"gross_gex_1pct":9123453262.733942,"gamma_diagnostics":{"chain_rows":314,"delta_rows":314,"matched_strike_keys":314,"positive_oi_settlement_eligible":298,"invalid_oi":16,"invalid_settlement":0,"below_intrinsic":11,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":287},"formal_flip_diagnostics":{"search_lower_underlying":35568.62100000001,"search_upper_underlying":43472.759000000005,"step":10,"evaluations":288,"start_net_gex_1pct":-584969892.0228084,"end_net_gex_1pct":14712271.450445402,"min_net_gex_1pct":-775017195.0984529,"max_net_gex_1pct":14712271.450445402,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":38422.5865,"upper_underlying":38432.5865,"estimated_underlying":38428.90600805584,"lower_net_gex_1pct":-9515901.89645301,"upper_net_gex_1pct":5542077.003741739},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":33592.5865,"search_upper_underlying":45448.7935,"reference_underlying":39520.69,"step":10,"evaluations":1187,"start_net_gex_1pct":-406406536.4668126,"end_net_gex_1pct":857201036.6440938,"min_net_gex_1pct":-775016729.7014444,"max_net_gex_1pct":6965862807.939263,"zero_crossings":1,"found":true,"selected_crossing_distance":1091.7839919441612},"flip_diagnostics":{"search_lower_underlying":35568.62100000001,"search_upper_underlying":43472.759000000005,"step":10,"evaluations":288,"start_net_gex_1pct":-584969892.0228084,"end_net_gex_1pct":14712271.450445402,"min_net_gex_1pct":-775017195.0984529,"max_net_gex_1pct":14712271.450445402,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":38422.5865,"upper_underlying":38432.5865,"estimated_underlying":38428.90600805584,"lower_net_gex_1pct":-9515901.89645301,"upper_net_gex_1pct":5542077.003741739},"wide_range_flip_diagnostics":{"search_lower_underlying":33592.5865,"search_upper_underlying":45448.7935,"reference_underlying":39520.69,"step":10,"evaluations":1187,"start_net_gex_1pct":-406406536.4668126,"end_net_gex_1pct":857201036.6440938,"min_net_gex_1pct":-775016729.7014444,"max_net_gex_1pct":6965862807.939263,"zero_crossings":1,"found":true,"selected_crossing_distance":1091.7839919441612},"expiry_selection_diagnostics":{"requested_date":"2026-12-21","chain_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","chain_expiry":"2026-12-28","delta_expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":314,"delta_rows":314},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":310,"delta_rows":310},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":292,"delta_rows":292},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":210,"delta_rows":210},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":444,"delta_rows":444},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":170,"delta_rows":170}],"selected":{"contract_month":"202612W4","expiry":"2026-12-23","chain_expiry":"2026-12-23","delta_expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":33407.96314163703,"put_gex_1pct":-562440.7332028872,"net_gex_1pct":-529032.7700612502,"gross_gex_1pct":595848.6963445243,"call_oi":2,"put_oi":712},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-43403.56588397036,"net_gex_1pct":-43403.56588397036,"gross_gex_1pct":43403.56588397036,"call_oi":0,"put_oi":47},{"strike":32600.0,"call_gex_1pct":17442.103522171437,"put_gex_1pct":-53153.57243014263,"net_gex_1pct":-35711.4689079712,"gross_gex_1pct":70595.67595231406,"call_oi":1,"put_oi":56},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-29277.260456814256,"net_gex_1pct":-29277.260456814256,"gross_gex_1pct":29277.260456814256,"call_oi":0,"put_oi":30},{"strike":32800.0,"call_gex_1pct":18229.766322245083,"put_gex_1pct":-65968.54299524517,"net_gex_1pct":-47738.77667300009,"gross_gex_1pct":84198.30931749025,"call_oi":1,"put_oi":59},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-81673.42597138924,"net_gex_1pct":-81673.42597138924,"gross_gex_1pct":81673.42597138924,"call_oi":0,"put_oi":71},{"strike":33000.0,"call_gex_1pct":19071.722952350417,"put_gex_1pct":-597440.9667229387,"net_gex_1pct":-578369.2437705883,"gross_gex_1pct":616512.6896752891,"call_oi":1,"put_oi":460},{"strike":33100.0,"call_gex_1pct":19514.70991979834,"put_gex_1pct":-354334.90908836375,"net_gex_1pct":-334820.1991685654,"gross_gex_1pct":373849.6190081621,"call_oi":1,"put_oi":265},{"strike":33200.0,"call_gex_1pct":19973.332431084586,"put_gex_1pct":-59372.89075690374,"net_gex_1pct":-39399.558325819155,"gross_gex_1pct":79346.22318798833,"call_oi":1,"put_oi":37},{"strike":33300.0,"call_gex_1pct":20448.371102992623,"put_gex_1pct":-87615.10461012347,"net_gex_1pct":-67166.73350713085,"gross_gex_1pct":108063.47571311609,"call_oi":1,"put_oi":53},{"strike":33400.0,"call_gex_1pct":20940.657689266984,"put_gex_1pct":-96321.65215062,"net_gex_1pct":-75380.99446135301,"gross_gex_1pct":117262.30983988698,"call_oi":1,"put_oi":53},{"strike":33500.0,"call_gex_1pct":64353.23779312107,"put_gex_1pct":-355624.4750944527,"net_gex_1pct":-291271.2373013316,"gross_gex_1pct":419977.71288757375,"call_oi":3,"put_oi":179},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-145485.05960328752,"net_gex_1pct":-145485.05960328752,"gross_gex_1pct":145485.05960328752,"call_oi":0,"put_oi":71},{"strike":33700.0,"call_gex_1pct":22530.18032631878,"put_gex_1pct":-670253.6049689343,"net_gex_1pct":-647723.4246426155,"gross_gex_1pct":692783.7852952532,"call_oi":1,"put_oi":317},{"strike":33800.0,"call_gex_1pct":46201.908601799376,"put_gex_1pct":-112822.79936162027,"net_gex_1pct":-66620.8907598209,"gross_gex_1pct":159024.70796341964,"call_oi":2,"put_oi":49},{"strike":33900.0,"call_gex_1pct":23694.06396685773,"put_gex_1pct":-57510.30298530535,"net_gex_1pct":-33816.239018447624,"gross_gex_1pct":81204.36695216308,"call_oi":1,"put_oi":22},{"strike":34000.0,"call_gex_1pct":48621.50410288874,"put_gex_1pct":-1272242.6639914417,"net_gex_1pct":-1223621.159888553,"gross_gex_1pct":1320864.1680943305,"call_oi":2,"put_oi":434},{"strike":34100.0,"call_gex_1pct":24952.35231752654,"put_gex_1pct":-396213.06767558533,"net_gex_1pct":-371260.7153580588,"gross_gex_1pct":421165.41999311186,"call_oi":1,"put_oi":126},{"strike":34200.0,"call_gex_1pct":76860.8937493176,"put_gex_1pct":-292345.58665525157,"net_gex_1pct":-215484.69290593395,"gross_gex_1pct":369206.4804045692,"call_oi":3,"put_oi":84},{"strike":34300.0,"call_gex_1pct":52632.26133741336,"put_gex_1pct":-141164.36531868676,"net_gex_1pct":-88532.1039812734,"gross_gex_1pct":193796.62665610012,"call_oi":2,"put_oi":38},{"strike":34400.0,"call_gex_1pct":27041.511394419238,"put_gex_1pct":-205967.7099994225,"net_gex_1pct":-178926.19860500327,"gross_gex_1pct":233009.22139384176,"call_oi":1,"put_oi":52},{"strike":34500.0,"call_gex_1pct":83394.6943007335,"put_gex_1pct":-1317592.5037088846,"net_gex_1pct":-1234197.809408151,"gross_gex_1pct":1400987.198009618,"call_oi":3,"put_oi":304},{"strike":34600.0,"call_gex_1pct":57176.451037011146,"put_gex_1pct":-321110.27688037546,"net_gex_1pct":-263933.8258433643,"gross_gex_1pct":378286.7279173866,"call_oi":2,"put_oi":68},{"strike":34700.0,"call_gex_1pct":147067.9309302475,"put_gex_1pct":-618210.796700634,"net_gex_1pct":-471142.8657703864,"gross_gex_1pct":765278.7276308815,"call_oi":5,"put_oi":118},{"strike":34800.0,"call_gex_1pct":60553.159895158824,"put_gex_1pct":-1454794.7534805501,"net_gex_1pct":-1394241.5935853913,"gross_gex_1pct":1515347.913375709,"call_oi":2,"put_oi":252},{"strike":34900.0,"call_gex_1pct":93538.99641196897,"put_gex_1pct":-854119.8999599294,"net_gex_1pct":-760580.9035479604,"gross_gex_1pct":947658.8963718984,"call_oi":3,"put_oi":135},{"strike":35000.0,"call_gex_1pct":1799028.7878573816,"put_gex_1pct":-8246780.016401495,"net_gex_1pct":-6447751.228544113,"gross_gex_1pct":10045808.804258876,"call_oi":56,"put_oi":1255},{"strike":35050.0,"call_gex_1pct":32615.37308718264,"put_gex_1pct":-484596.48481719056,"net_gex_1pct":-451981.1117300079,"gross_gex_1pct":517211.8579043732,"call_oi":1,"put_oi":64},{"strike":35100.0,"call_gex_1pct":99351.09854181902,"put_gex_1pct":-1079723.6669206764,"net_gex_1pct":-980372.5683788573,"gross_gex_1pct":1179074.7654624954,"call_oi":3,"put_oi":138},{"strike":35150.0,"call_gex_1pct":33630.8978781232,"put_gex_1pct":-678999.637912684,"net_gex_1pct":-645368.7400345608,"gross_gex_1pct":712630.5357908072,"call_oi":1,"put_oi":84},{"strike":35200.0,"call_gex_1pct":104289.33015501313,"put_gex_1pct":-848834.0063361031,"net_gex_1pct":-744544.67618109,"gross_gex_1pct":953123.3364911162,"call_oi":3,"put_oi":98},{"strike":35250.0,"call_gex_1pct":70612.91005352743,"put_gex_1pct":-868743.1214292346,"net_gex_1pct":-798130.2113757072,"gross_gex_1pct":939356.0314827621,"call_oi":2,"put_oi":94},{"strike":35300.0,"call_gex_1pct":537949.4621954622,"put_gex_1pct":-972796.2135993999,"net_gex_1pct":-434846.7514039377,"gross_gex_1pct":1510745.6757948622,"call_oi":15,"put_oi":100},{"strike":35350.0,"call_gex_1pct":218604.69533951837,"put_gex_1pct":-779551.9285258718,"net_gex_1pct":-560947.2331863535,"gross_gex_1pct":998156.6238653902,"call_oi":6,"put_oi":77},{"strike":35400.0,"call_gex_1pct":111058.23312983094,"put_gex_1pct":-986696.7176490453,"net_gex_1pct":-875638.4845192144,"gross_gex_1pct":1097754.9507788762,"call_oi":3,"put_oi":92},{"strike":35450.0,"call_gex_1pct":112859.12199147242,"put_gex_1pct":-895298.4294715474,"net_gex_1pct":-782439.3074800749,"gross_gex_1pct":1008157.5514630198,"call_oi":3,"put_oi":79},{"strike":35500.0,"call_gex_1pct":2676488.789572569,"put_gex_1pct":-3489119.9086579396,"net_gex_1pct":-812631.1190853706,"gross_gex_1pct":6165608.698230509,"call_oi":70,"put_oi":292},{"strike":35550.0,"call_gex_1pct":116602.58198986755,"put_gex_1pct":-1073567.2472047175,"net_gex_1pct":-956964.6652148499,"gross_gex_1pct":1190169.829194585,"call_oi":3,"put_oi":88},{"strike":35600.0,"call_gex_1pct":0.0,"put_gex_1pct":-1468946.694277141,"net_gex_1pct":-1468946.694277141,"gross_gex_1pct":1468946.694277141,"call_oi":0,"put_oi":117},{"strike":35650.0,"call_gex_1pct":80364.59689788289,"put_gex_1pct":-983645.8723653838,"net_gex_1pct":-903281.2754675009,"gross_gex_1pct":1064010.4692632668,"call_oi":2,"put_oi":75},{"strike":35700.0,"call_gex_1pct":163465.58187817803,"put_gex_1pct":-2317634.0136368745,"net_gex_1pct":-2154168.4317586967,"gross_gex_1pct":2481099.5955150523,"call_oi":4,"put_oi":167},{"strike":35750.0,"call_gex_1pct":83138.441754197,"put_gex_1pct":-1013623.4364094865,"net_gex_1pct":-930484.9946552895,"gross_gex_1pct":1096761.8781636835,"call_oi":2,"put_oi":71},{"strike":35800.0,"call_gex_1pct":1564785.8460414528,"put_gex_1pct":-2844951.2313563447,"net_gex_1pct":-1280165.3853148918,"gross_gex_1pct":4409737.077397797,"call_oi":37,"put_oi":190},{"strike":35850.0,"call_gex_1pct":645510.5037298237,"put_gex_1pct":-717222.0722276004,"net_gex_1pct":-71711.56849777664,"gross_gex_1pct":1362732.575957424,"call_oi":15,"put_oi":46},{"strike":35900.0,"call_gex_1pct":157671384.1843031,"put_gex_1pct":-2166534.8429332953,"net_gex_1pct":155504849.3413698,"gross_gex_1pct":159837919.0272364,"call_oi":3600,"put_oi":132},{"strike":35950.0,"call_gex_1pct":1069994.0407452905,"put_gex_1pct":-2382740.277704794,"net_gex_1pct":-1312746.2369595035,"gross_gex_1pct":3452734.3184500844,"call_oi":24,"put_oi":136},{"strike":36000.0,"call_gex_1pct":817044.6739370537,"put_gex_1pct":-23889561.23161661,"net_gex_1pct":-23072516.557679556,"gross_gex_1pct":24706605.90555366,"call_oi":18,"put_oi":1333},{"strike":36050.0,"call_gex_1pct":1340479.0429689148,"put_gex_1pct":-2123845.029237098,"net_gex_1pct":-783365.9862681832,"gross_gex_1pct":3464324.072206013,"call_oi":29,"put_oi":113},{"strike":36100.0,"call_gex_1pct":89452422.32939605,"put_gex_1pct":-1885103.0525078843,"net_gex_1pct":87567319.27688818,"gross_gex_1pct":91337525.38190393,"call_oi":1900,"put_oi":98},{"strike":36150.0,"call_gex_1pct":239814.25785258636,"put_gex_1pct":-883534.9399578748,"net_gex_1pct":-643720.6821052885,"gross_gex_1pct":1123349.1978104613,"call_oi":5,"put_oi":42},{"strike":36200.0,"call_gex_1pct":1857152.0700516824,"put_gex_1pct":-3317005.52356153,"net_gex_1pct":-1459853.4535098474,"gross_gex_1pct":5174157.593613212,"call_oi":38,"put_oi":154},{"strike":36250.0,"call_gex_1pct":398480.96173089417,"put_gex_1pct":-945010.3746845525,"net_gex_1pct":-546529.4129536584,"gross_gex_1pct":1343491.3364154468,"call_oi":8,"put_oi":42},{"strike":36300.0,"call_gex_1pct":609326.3559292153,"put_gex_1pct":-2893379.110944246,"net_gex_1pct":-2284052.7550150305,"gross_gex_1pct":3502705.4668734614,"call_oi":12,"put_oi":121},{"strike":36350.0,"call_gex_1pct":155324.9336482004,"put_gex_1pct":-710583.4225340888,"net_gex_1pct":-555258.4888858885,"gross_gex_1pct":865908.3561822892,"call_oi":3,"put_oi":29},{"strike":36400.0,"call_gex_1pct":369634.09601218667,"put_gex_1pct":-8251963.837160079,"net_gex_1pct":-7882329.741147893,"gross_gex_1pct":8621597.933172265,"call_oi":7,"put_oi":323},{"strike":36450.0,"call_gex_1pct":163301.84953972048,"put_gex_1pct":-7246804.733511699,"net_gex_1pct":-7083502.883971979,"gross_gex_1pct":7410106.58305142,"call_oi":3,"put_oi":264},{"strike":36500.0,"call_gex_1pct":1055082.460131405,"put_gex_1pct":-15392431.029384885,"net_gex_1pct":-14337348.56925348,"gross_gex_1pct":16447513.48951629,"call_oi":19,"put_oi":539},{"strike":36550.0,"call_gex_1pct":169991.28781462682,"put_gex_1pct":-1722663.3808309583,"net_gex_1pct":-1552672.0930163315,"gross_gex_1pct":1892654.668645585,"call_oi":3,"put_oi":58},{"strike":36600.0,"call_gex_1pct":751855.247936518,"put_gex_1pct":-10916019.03551745,"net_gex_1pct":-10164163.787580932,"gross_gex_1pct":11667874.28345397,"call_oi":13,"put_oi":349},{"strike":36650.0,"call_gex_1pct":590462.8557839217,"put_gex_1pct":-1479863.8373563983,"net_gex_1pct":-889400.9815724767,"gross_gex_1pct":2070326.69314032,"call_oi":10,"put_oi":45},{"strike":36700.0,"call_gex_1pct":1386889.4900769047,"put_gex_1pct":-5110222.16215131,"net_gex_1pct":-3723332.672074405,"gross_gex_1pct":6497111.652228214,"call_oi":23,"put_oi":148},{"strike":36750.0,"call_gex_1pct":307984.513892991,"put_gex_1pct":-1648692.808055755,"net_gex_1pct":-1340708.294162764,"gross_gex_1pct":1956677.321948746,"call_oi":5,"put_oi":46},{"strike":36800.0,"call_gex_1pct":692346.7899086971,"put_gex_1pct":-13413269.27981086,"net_gex_1pct":-12720922.489902163,"gross_gex_1pct":14105616.069719559,"call_oi":11,"put_oi":357},{"strike":36850.0,"call_gex_1pct":514664.7366801011,"put_gex_1pct":-3620111.7517059543,"net_gex_1pct":-3105447.015025853,"gross_gex_1pct":4134776.4883860555,"call_oi":8,"put_oi":92},{"strike":36900.0,"call_gex_1pct":1183984.182561519,"put_gex_1pct":-6752832.9023290025,"net_gex_1pct":-5568848.719767483,"gross_gex_1pct":7936817.084890522,"call_oi":18,"put_oi":164},{"strike":36950.0,"call_gex_1pct":1009121.8588766091,"put_gex_1pct":-2454232.9741683686,"net_gex_1pct":-1445111.1152917594,"gross_gex_1pct":3463354.833044978,"call_oi":15,"put_oi":57},{"strike":37000.0,"call_gex_1pct":4500240.229130488,"put_gex_1pct":-68175434.65632051,"net_gex_1pct":-63675194.42719002,"gross_gex_1pct":72675674.885451,"call_oi":65,"put_oi":1493},{"strike":37050.0,"call_gex_1pct":354189.6231448298,"put_gex_1pct":-2208942.396653772,"net_gex_1pct":-1854752.773508942,"gross_gex_1pct":2563132.0197986015,"call_oi":5,"put_oi":47},{"strike":37100.0,"call_gex_1pct":1450075.673144961,"put_gex_1pct":-12578321.387856107,"net_gex_1pct":-11128245.714711146,"gross_gex_1pct":14028397.061001068,"call_oi":20,"put_oi":253},{"strike":37150.0,"call_gex_1pct":445413.5386740333,"put_gex_1pct":-6429557.203590021,"net_gex_1pct":-5984143.664915987,"gross_gex_1pct":6874970.742264054,"call_oi":6,"put_oi":124},{"strike":37200.0,"call_gex_1pct":1216594.5650374284,"put_gex_1pct":-10334056.043537842,"net_gex_1pct":-9117461.478500415,"gross_gex_1pct":11550650.60857527,"call_oi":16,"put_oi":188},{"strike":37250.0,"call_gex_1pct":1168689.1234887335,"put_gex_1pct":-6469835.142228389,"net_gex_1pct":-5301146.018739656,"gross_gex_1pct":7638524.265717123,"call_oi":15,"put_oi":113},{"strike":37300.0,"call_gex_1pct":2236258.3923272835,"put_gex_1pct":-11389983.156056648,"net_gex_1pct":-9153724.763729364,"gross_gex_1pct":13626241.548383933,"call_oi":28,"put_oi":191},{"strike":37350.0,"call_gex_1pct":2216653.581724944,"put_gex_1pct":-9837189.201547975,"net_gex_1pct":-7620535.619823031,"gross_gex_1pct":12053842.783272918,"call_oi":27,"put_oi":155},{"strike":37400.0,"call_gex_1pct":3283780.2401705678,"put_gex_1pct":-20813785.166486785,"net_gex_1pct":-17530004.926316217,"gross_gex_1pct":24097565.406657353,"call_oi":39,"put_oi":314},{"strike":37450.0,"call_gex_1pct":950316.7280746987,"put_gex_1pct":-8206355.392485186,"net_gex_1pct":-7256038.664410488,"gross_gex_1pct":9156672.120559886,"call_oi":11,"put_oi":119},{"strike":37500.0,"call_gex_1pct":16051620.275887003,"put_gex_1pct":-66674231.324983455,"net_gex_1pct":-50622611.04909645,"gross_gex_1pct":82725851.60087046,"call_oi":181,"put_oi":926},{"strike":37550.0,"call_gex_1pct":2003706.382866221,"put_gex_1pct":-11985349.012232099,"net_gex_1pct":-9981642.629365878,"gross_gex_1pct":13989055.39509832,"call_oi":22,"put_oi":158},{"strike":37600.0,"call_gex_1pct":4116033.591096594,"put_gex_1pct":-95154062.64307955,"net_gex_1pct":-91038029.05198295,"gross_gex_1pct":99270096.23417614,"call_oi":44,"put_oi":1196},{"strike":37650.0,"call_gex_1pct":3460767.4797071167,"put_gex_1pct":-10938547.124124954,"net_gex_1pct":-7477779.644417837,"gross_gex_1pct":14399314.60383207,"call_oi":36,"put_oi":130},{"strike":37700.0,"call_gex_1pct":376291896.8730784,"put_gex_1pct":-49073632.389906704,"net_gex_1pct":327218264.4831717,"gross_gex_1pct":425365529.2629851,"call_oi":3807,"put_oi":561},{"strike":37750.0,"call_gex_1pct":2130400.2921917243,"put_gex_1pct":-15527696.115544703,"net_gex_1pct":-13397295.823352978,"gross_gex_1pct":17658096.407736428,"call_oi":21,"put_oi":170},{"strike":37800.0,"call_gex_1pct":398843366.2780431,"put_gex_1pct":-51368503.74957911,"net_gex_1pct":347474862.52846396,"gross_gex_1pct":450211870.0276222,"call_oi":3821,"put_oi":535},{"strike":37850.0,"call_gex_1pct":1289568.640776159,"put_gex_1pct":-14669832.312580602,"net_gex_1pct":-13380263.671804443,"gross_gex_1pct":15959400.953356761,"call_oi":12,"put_oi":146},{"strike":37900.0,"call_gex_1pct":408899258.8974183,"put_gex_1pct":-54044087.20487452,"net_gex_1pct":354855171.6925438,"gross_gex_1pct":462943346.10229284,"call_oi":3709,"put_oi":513},{"strike":37950.0,"call_gex_1pct":1590313.9775178763,"put_gex_1pct":-11740581.893021567,"net_gex_1pct":-10150267.91550369,"gross_gex_1pct":13330895.870539444,"call_oi":14,"put_oi":106},{"strike":38000.0,"call_gex_1pct":24009877.34219059,"put_gex_1pct":-184405823.9848069,"net_gex_1pct":-160395946.6426163,"gross_gex_1pct":208415701.3269975,"call_oi":205,"put_oi":1603},{"strike":38050.0,"call_gex_1pct":4084279.9622886446,"put_gex_1pct":-11722679.679310579,"net_gex_1pct":-7638399.717021935,"gross_gex_1pct":15806959.641599223,"call_oi":34,"put_oi":97},{"strike":38100.0,"call_gex_1pct":20194995.450425595,"put_gex_1pct":-35728547.802441835,"net_gex_1pct":-15533552.35201624,"gross_gex_1pct":55923543.25286743,"call_oi":164,"put_oi":283},{"strike":38150.0,"call_gex_1pct":5211938.632799321,"put_gex_1pct":-46869307.49457985,"net_gex_1pct":-41657368.86178053,"gross_gex_1pct":52081246.12737917,"call_oi":41,"put_oi":355},{"strike":38200.0,"call_gex_1pct":19305515.800290816,"put_gex_1pct":-51037120.188059166,"net_gex_1pct":-31731604.38776835,"gross_gex_1pct":70342635.98834997,"call_oi":147,"put_oi":371},{"strike":38250.0,"call_gex_1pct":8752108.078453975,"put_gex_1pct":-15669424.462175528,"net_gex_1pct":-6917316.383721553,"gross_gex_1pct":24421532.540629502,"call_oi":65,"put_oi":109},{"strike":38300.0,"call_gex_1pct":18078507.355423696,"put_gex_1pct":-57451326.00122175,"net_gex_1pct":-39372818.64579806,"gross_gex_1pct":75529833.35664545,"call_oi":131,"put_oi":383},{"strike":38350.0,"call_gex_1pct":10852099.433782063,"put_gex_1pct":-22201318.198109522,"net_gex_1pct":-11349218.764327459,"gross_gex_1pct":33053417.631891586,"call_oi":76,"put_oi":142},{"strike":38400.0,"call_gex_1pct":15515152.1139964,"put_gex_1pct":-62903947.45357799,"net_gex_1pct":-47388795.33958159,"gross_gex_1pct":78419099.56757438,"call_oi":106,"put_oi":386},{"strike":38450.0,"call_gex_1pct":11250947.89782995,"put_gex_1pct":-20644100.916667778,"net_gex_1pct":-9393153.018837828,"gross_gex_1pct":31895048.814497728,"call_oi":75,"put_oi":122},{"strike":38500.0,"call_gex_1pct":39339576.0349147,"put_gex_1pct":-213087805.31618658,"net_gex_1pct":-173748229.28127187,"gross_gex_1pct":252427381.35110128,"call_oi":253,"put_oi":1211},{"strike":38550.0,"call_gex_1pct":13072572.786110517,"put_gex_1pct":-33239636.10322784,"net_gex_1pct":-20167063.317117322,"gross_gex_1pct":46312208.88933836,"call_oi":82,"put_oi":183},{"strike":38600.0,"call_gex_1pct":24353565.75616017,"put_gex_1pct":-136752766.0852177,"net_gex_1pct":-112399200.32905754,"gross_gex_1pct":161106331.84137788,"call_oi":149,"put_oi":720},{"strike":38650.0,"call_gex_1pct":5194950.31608623,"put_gex_1pct":-17964448.055394847,"net_gex_1pct":-12769497.739308618,"gross_gex_1pct":23159398.371481076,"call_oi":31,"put_oi":91},{"strike":38700.0,"call_gex_1pct":27169914.89070257,"put_gex_1pct":-49994003.6612871,"net_gex_1pct":-22824088.770584527,"gross_gex_1pct":77163918.55198967,"call_oi":156,"put_oi":246},{"strike":38750.0,"call_gex_1pct":13392168.77430016,"put_gex_1pct":-20543547.08211113,"net_gex_1pct":-7151378.3078109715,"gross_gex_1pct":33935715.85641129,"call_oi":76,"put_oi":97},{"strike":38800.0,"call_gex_1pct":31358825.38085677,"put_gex_1pct":-137348299.2386545,"net_gex_1pct":-105989473.85779773,"gross_gex_1pct":168707124.61951128,"call_oi":176,"put_oi":638},{"strike":38850.0,"call_gex_1pct":15390289.761682592,"put_gex_1pct":-36647096.93367426,"net_gex_1pct":-21256807.17199167,"gross_gex_1pct":52037386.69535685,"call_oi":83,"put_oi":165},{"strike":38900.0,"call_gex_1pct":40386523.25664051,"put_gex_1pct":-62411856.33665319,"net_gex_1pct":-22025333.08001268,"gross_gex_1pct":102798379.5932937,"call_oi":209,"put_oi":269},{"strike":38950.0,"call_gex_1pct":25776357.234185852,"put_gex_1pct":-33540043.324978437,"net_gex_1pct":-7763686.090792585,"gross_gex_1pct":59316400.559164286,"call_oi":133,"put_oi":144},{"strike":39000.0,"call_gex_1pct":265345228.53570905,"put_gex_1pct":-269606146.08293664,"net_gex_1pct":-4260917.547227591,"gross_gex_1pct":534951374.61864567,"call_oi":1355,"put_oi":1116},{"strike":39050.0,"call_gex_1pct":14158843.473203119,"put_gex_1pct":-30368903.00927625,"net_gex_1pct":-16210059.53607313,"gross_gex_1pct":44527746.48247936,"call_oi":71,"put_oi":125},{"strike":39100.0,"call_gex_1pct":80120010.38084753,"put_gex_1pct":-94023525.96553516,"net_gex_1pct":-13903515.584687635,"gross_gex_1pct":174143536.34638268,"call_oi":388,"put_oi":373},{"strike":39150.0,"call_gex_1pct":15645834.801289696,"put_gex_1pct":-68707447.32619499,"net_gex_1pct":-53061612.524905294,"gross_gex_1pct":84353282.12748468,"call_oi":75,"put_oi":268},{"strike":39200.0,"call_gex_1pct":52236477.70052336,"put_gex_1pct":-78683562.7711561,"net_gex_1pct":-26447085.07063274,"gross_gex_1pct":130920040.47167946,"call_oi":250,"put_oi":291},{"strike":39250.0,"call_gex_1pct":13862207.71349165,"put_gex_1pct":-25456390.899217807,"net_gex_1pct":-11594183.185726156,"gross_gex_1pct":39318598.612709455,"call_oi":64,"put_oi":95},{"strike":39300.0,"call_gex_1pct":72867332.42862566,"put_gex_1pct":-76012996.64248964,"net_gex_1pct":-3145664.2138639838,"gross_gex_1pct":148880329.07111531,"call_oi":333,"put_oi":274},{"strike":39350.0,"call_gex_1pct":13606945.93433657,"put_gex_1pct":-26130675.47232876,"net_gex_1pct":-12523729.53799219,"gross_gex_1pct":39737621.406665325,"call_oi":61,"put_oi":93},{"strike":39400.0,"call_gex_1pct":111115745.50543837,"put_gex_1pct":-89470321.9849046,"net_gex_1pct":21645423.52053377,"gross_gex_1pct":200586067.49034297,"call_oi":493,"put_oi":305},{"strike":39450.0,"call_gex_1pct":20917128.801149886,"put_gex_1pct":-66265230.97172112,"net_gex_1pct":-45348102.17057124,"gross_gex_1pct":87182359.772871,"call_oi":91,"put_oi":224},{"strike":39500.0,"call_gex_1pct":252665280.85201475,"put_gex_1pct":-158428556.3692658,"net_gex_1pct":94236724.48274896,"gross_gex_1pct":411093837.2212806,"call_oi":1108,"put_oi":554},{"strike":39550.0,"call_gex_1pct":31109684.286043283,"put_gex_1pct":-30274214.529127374,"net_gex_1pct":835469.7569159083,"gross_gex_1pct":61383898.81517066,"call_oi":135,"put_oi":105},{"strike":39600.0,"call_gex_1pct":86293952.19245192,"put_gex_1pct":-51546562.64561572,"net_gex_1pct":34747389.546836205,"gross_gex_1pct":137840514.83806765,"call_oi":374,"put_oi":174},{"strike":39650.0,"call_gex_1pct":30494778.610897187,"put_gex_1pct":-19325556.735684182,"net_gex_1pct":11169221.875213005,"gross_gex_1pct":49820335.34658137,"call_oi":132,"put_oi":65},{"strike":39700.0,"call_gex_1pct":62452791.46340459,"put_gex_1pct":-22865276.781441674,"net_gex_1pct":39587514.681962915,"gross_gex_1pct":85318068.24484625,"call_oi":266,"put_oi":77},{"strike":39750.0,"call_gex_1pct":21889696.33593939,"put_gex_1pct":-16051510.792908039,"net_gex_1pct":5838185.54303135,"gross_gex_1pct":37941207.12884743,"call_oi":94,"put_oi":54},{"strike":39800.0,"call_gex_1pct":117161317.65234563,"put_gex_1pct":-85193670.2551138,"net_gex_1pct":31967647.397231832,"gross_gex_1pct":202354987.90745944,"call_oi":511,"put_oi":283},{"strike":39850.0,"call_gex_1pct":29878356.16658355,"put_gex_1pct":-10117106.742667884,"net_gex_1pct":19761249.423915666,"gross_gex_1pct":39995462.90925144,"call_oi":129,"put_oi":34},{"strike":39900.0,"call_gex_1pct":62021104.72651706,"put_gex_1pct":-16447249.161421606,"net_gex_1pct":45573855.565095454,"gross_gex_1pct":78468353.88793866,"call_oi":273,"put_oi":54},{"strike":39950.0,"call_gex_1pct":41972240.8583235,"put_gex_1pct":-7634455.984648718,"net_gex_1pct":34337784.87367478,"gross_gex_1pct":49606696.84297222,"call_oi":182,"put_oi":26},{"strike":40000.0,"call_gex_1pct":520184952.6773975,"put_gex_1pct":-34559140.07645338,"net_gex_1pct":485625812.6009441,"gross_gex_1pct":554744092.7538508,"call_oi":2276,"put_oi":122},{"strike":40050.0,"call_gex_1pct":48143669.3580221,"put_gex_1pct":-14953148.60872266,"net_gex_1pct":33190520.74929944,"gross_gex_1pct":63096817.966744766,"call_oi":213,"put_oi":53},{"strike":40100.0,"call_gex_1pct":71153319.57687151,"put_gex_1pct":-11372952.771997252,"net_gex_1pct":59780366.80487426,"gross_gex_1pct":82526272.34886877,"call_oi":319,"put_oi":41},{"strike":40200.0,"call_gex_1pct":99970407.10516003,"put_gex_1pct":-7898673.299704539,"net_gex_1pct":92071733.80545549,"gross_gex_1pct":107869080.40486456,"call_oi":470,"put_oi":30},{"strike":40300.0,"call_gex_1pct":86673193.18188293,"put_gex_1pct":-4587993.358558773,"net_gex_1pct":82085199.82332416,"gross_gex_1pct":91261186.5404417,"call_oi":418,"put_oi":19},{"strike":40400.0,"call_gex_1pct":67218852.75097133,"put_gex_1pct":-1316212.3036958307,"net_gex_1pct":65902640.447275504,"gross_gex_1pct":68535065.05466716,"call_oi":339,"put_oi":6},{"strike":40500.0,"call_gex_1pct":204740202.170311,"put_gex_1pct":-6369162.074496219,"net_gex_1pct":198371040.0958148,"gross_gex_1pct":211109364.2448072,"call_oi":1090,"put_oi":34},{"strike":40600.0,"call_gex_1pct":61110872.9192465,"put_gex_1pct":-1267651.9723053635,"net_gex_1pct":59843220.94694114,"gross_gex_1pct":62378524.89155187,"call_oi":347,"put_oi":11},{"strike":40700.0,"call_gex_1pct":71978971.2089962,"put_gex_1pct":-197346.55952447798,"net_gex_1pct":71781624.64947173,"gross_gex_1pct":72176317.76852068,"call_oi":438,"put_oi":8},{"strike":40800.0,"call_gex_1pct":253713665.47467008,"put_gex_1pct":0.0,"net_gex_1pct":253713665.47467008,"gross_gex_1pct":253713665.47467008,"call_oi":1665,"put_oi":0},{"strike":40900.0,"call_gex_1pct":69162835.02890262,"put_gex_1pct":0.0,"net_gex_1pct":69162835.02890262,"gross_gex_1pct":69162835.02890262,"call_oi":493,"put_oi":0},{"strike":41000.0,"call_gex_1pct":353900853.7556214,"put_gex_1pct":0.0,"net_gex_1pct":353900853.7556214,"gross_gex_1pct":353900853.7556214,"call_oi":2769,"put_oi":0},{"strike":41100.0,"call_gex_1pct":58185620.61221045,"put_gex_1pct":0.0,"net_gex_1pct":58185620.61221045,"gross_gex_1pct":58185620.61221045,"call_oi":498,"put_oi":0},{"strike":41200.0,"call_gex_1pct":49540042.55923224,"put_gex_1pct":0.0,"net_gex_1pct":49540042.55923224,"gross_gex_1pct":49540042.55923224,"call_oi":468,"put_oi":0},{"strike":41300.0,"call_gex_1pct":31767109.320807133,"put_gex_1pct":0.0,"net_gex_1pct":31767109.320807133,"gross_gex_1pct":31767109.320807133,"call_oi":335,"put_oi":0},{"strike":41400.0,"call_gex_1pct":37400205.957249925,"put_gex_1pct":0.0,"net_gex_1pct":37400205.957249925,"gross_gex_1pct":37400205.957249925,"call_oi":438,"put_oi":0},{"strike":41500.0,"call_gex_1pct":86087721.90129976,"put_gex_1pct":0.0,"net_gex_1pct":86087721.90129976,"gross_gex_1pct":86087721.90129976,"call_oi":1126,"put_oi":0},{"strike":41600.0,"call_gex_1pct":31661438.044298828,"put_gex_1pct":0.0,"net_gex_1pct":31661438.044298828,"gross_gex_1pct":31661438.044298828,"call_oi":460,"put_oi":0},{"strike":41700.0,"call_gex_1pct":19847185.635384172,"put_gex_1pct":0.0,"net_gex_1pct":19847185.635384172,"gross_gex_1pct":19847185.635384172,"call_oi":328,"put_oi":0},{"strike":41800.0,"call_gex_1pct":19979025.619870394,"put_gex_1pct":0.0,"net_gex_1pct":19979025.619870394,"gross_gex_1pct":19979025.619870394,"call_oi":369,"put_oi":0},{"strike":41900.0,"call_gex_1pct":12224109.935164122,"put_gex_1pct":0.0,"net_gex_1pct":12224109.935164122,"gross_gex_1pct":12224109.935164122,"call_oi":258,"put_oi":0},{"strike":42000.0,"call_gex_1pct":103258268.6246931,"put_gex_1pct":0.0,"net_gex_1pct":103258268.6246931,"gross_gex_1pct":103258268.6246931,"call_oi":2432,"put_oi":0},{"strike":42100.0,"call_gex_1pct":16300194.802427433,"put_gex_1pct":0.0,"net_gex_1pct":16300194.802427433,"gross_gex_1pct":16300194.802427433,"call_oi":440,"put_oi":0},{"strike":42200.0,"call_gex_1pct":31452242.727976356,"put_gex_1pct":0.0,"net_gex_1pct":31452242.727976356,"gross_gex_1pct":31452242.727976356,"call_oi":972,"put_oi":0},{"strike":42300.0,"call_gex_1pct":5675510.183739205,"put_gex_1pct":0.0,"net_gex_1pct":5675510.183739205,"gross_gex_1pct":5675510.183739205,"call_oi":192,"put_oi":0},{"strike":42400.0,"call_gex_1pct":2227002.5196604575,"put_gex_1pct":0.0,"net_gex_1pct":2227002.5196604575,"gross_gex_1pct":2227002.5196604575,"call_oi":89,"put_oi":0},{"strike":42500.0,"call_gex_1pct":15298719.70194486,"put_gex_1pct":0.0,"net_gex_1pct":15298719.70194486,"gross_gex_1pct":15298719.70194486,"call_oi":670,"put_oi":0},{"strike":42600.0,"call_gex_1pct":1901029.6239327667,"put_gex_1pct":0.0,"net_gex_1pct":1901029.6239327667,"gross_gex_1pct":1901029.6239327667,"call_oi":88,"put_oi":0},{"strike":42700.0,"call_gex_1pct":1057640.959451228,"put_gex_1pct":0.0,"net_gex_1pct":1057640.959451228,"gross_gex_1pct":1057640.959451228,"call_oi":59,"put_oi":0},{"strike":42800.0,"call_gex_1pct":2477920.3733176687,"put_gex_1pct":0.0,"net_gex_1pct":2477920.3733176687,"gross_gex_1pct":2477920.3733176687,"call_oi":151,"put_oi":0},{"strike":42900.0,"call_gex_1pct":144783142.40469697,"put_gex_1pct":0.0,"net_gex_1pct":144783142.40469697,"gross_gex_1pct":144783142.40469697,"call_oi":12387,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 37,800 | TAIFEX Proxy |
| 對應到期月份 | 202612W4 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-18→2026-12-21) | +1,700 | TAIFEX Proxy snapshots (2026-12-18) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 75,932 | 76,147 | -215 | 35,840 | 36,178 | -338 | +123 | TAIFEX Proxy |
| 投信 | 0 | 1,200 | -1,200 | 0 | 0 | +0 | -1,200 | TAIFEX Proxy |
| 自營商 | 51,039 | 47,327 | +3,712 | 6,701 | 7,527 | -826 | +4,538 | TAIFEX Proxy |
| 三大法人合計 | 126,971 | 124,674 | +2,297 | 42,541 | 43,705 | -1,164 | +3,461 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 9.90 | 10.54 | -0.63 | 3.87 | 4.03 | -0.16 | -0.47 | TAIFEX Proxy |
| 投信 | 0.00 | 0.06 | -0.06 | 0.00 | 0.00 | +0 | -0.06 | TAIFEX Proxy |
| 自營商 | 7.77 | 5.84 | +1.94 | 0.84 | 0.87 | -0.03 | +1.97 | TAIFEX Proxy |
| 三大法人合計 | 17.68 | 16.43 | +1.24 | 4.71 | 4.90 | -0.19 | +1.43 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 8,645 | TAIFEX Proxy |
| 買權空方 OI | 9,612 | TAIFEX Proxy |
| 買權多空淨 OI | -967 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-18→2026-12-21) | +639 | TAIFEX Proxy snapshots (2026-12-18) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 6,221 | TAIFEX Proxy |
| 賣權空方 OI | 5,783 | TAIFEX Proxy |
| 賣權多空淨 OI | +438 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-18→2026-12-21) | +232 | TAIFEX Proxy snapshots (2026-12-18) |
- 資料日期：買權 2026-12-21／賣權 2026-12-21 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-21；多方 OI 55,305；空方 OI 73,317；淨 OI -18,012
- 賣權所有契約前十大基準：資料日期 2026-12-21；多方 OI 31,983；空方 OI 26,872；淨 OI +5,111

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +1,566 | 2026-12-18→2026-12-21 | TAIFEX Proxy snapshots (2026-12-18) |
| 買權前十大 | +639 | 2026-12-18→2026-12-21 | TAIFEX Proxy snapshots (2026-12-18) |
| 賣權前十大 | +232 | 2026-12-18→2026-12-21 | TAIFEX Proxy snapshots (2026-12-18) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-21；本次報告產製時間：2026-12-22 08:28:50；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-21`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-18`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-18）：日期 `2026-12-18`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- 部分取得欄位 (0)：無
- 真實缺失：0 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (0)：無（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-21；到期月份 202612W4；到期日 20261223；合約 32400:C:2;32400:P:712;32500:P:47;32600:C:1;32600:P:56;32700:P:30;32800:C:1;32800:P:59;32900:P:71;33000:C:1;33000:P:460;33100:C:1;33100:P:265;33200:C:1;33200:P:37;33300:C:1;33300:P:53;33400:C:1;33400:P:53;33500:C:3;33500:P:179;33600:P:71;33700:C:1;33700:P:317;33800:C:2;33800:P:49;33900:C:1;33900:P:22;34000:C:2;34000:P:434;34100:C:1;34100:P:126;34200:C:3;34200:P:84;34300:C:2;34300:P:38;34400:C:1;34400:P:52;34500:C:3;34500:P:304;34600:C:2;34600:P:68;34700:C:5;34700:P:118;34800:C:2;34800:P:252;34900:C:3;34900:P:135;35000:C:56;35000:P:1255;35050:C:1;35050:P:64;35100:C:3;35100:P:138;35150:C:1;35150:P:84;35200:C:3;35200:P:98;35250:C:2;35250:P:94;35300:C:15;35300:P:100;35350:C:6;35350:P:77;35400:C:3;35400:P:92;35450:C:3;35450:P:79;35500:C:70;35500:P:292;35550:C:3;35550:P:88;35600:P:117;35650:C:2;35650:P:75;35700:C:4;35700:P:167;35750:C:2;35750:P:71;35800:C:37;35800:P:190;35850:C:15;35850:P:46;35900:C:3600;35900:P:132;35950:C:24;35950:P:136;36000:C:18;36000:P:1333;36050:C:29;36050:P:113;36100:C:1900;36100:P:98;36150:C:5;36150:P:42;36200:C:38;36200:P:154;36250:C:8;36250:P:42;36300:C:12;36300:P:121;36350:C:3;36350:P:29;36400:C:7;36400:P:323;36450:C:3;36450:P:264;36500:C:19;36500:P:539;36550:C:3;36550:P:58;36600:C:13;36600:P:349;36650:C:10;36650:P:45;36700:C:23;36700:P:148;36750:C:5;36750:P:46;36800:C:11;36800:P:357;36850:C:8;36850:P:92;36900:C:18;36900:P:164;36950:C:15;36950:P:57;37000:C:65;37000:P:1493;37050:C:5;37050:P:47;37100:C:20;37100:P:253;37150:C:6;37150:P:124;37200:C:16;37200:P:188;37250:C:15;37250:P:113;37300:C:28;37300:P:191;37350:C:27;37350:P:155;37400:C:39;37400:P:314;37450:C:11;37450:P:119;37500:C:181;37500:P:926;37550:C:22;37550:P:158;37600:C:44;37600:P:1196;37650:C:36;37650:P:130;37700:C:3807;37700:P:561;37750:C:21;37750:P:170;37800:C:3821;37800:P:535;37850:C:12;37850:P:146;37900:C:3709;37900:P:513;37950:C:14;37950:P:106;38000:C:205;38000:P:1603;38050:C:34;38050:P:97;38100:C:164;38100:P:283;38150:C:41;38150:P:355;38200:C:147;38200:P:371;38250:C:65;38250:P:109;38300:C:131;38300:P:383;38350:C:76;38350:P:142;38400:C:106;38400:P:386;38450:C:75;38450:P:122;38500:C:253;38500:P:1211;38550:C:82;38550:P:183;38600:C:149;38600:P:720;38650:C:31;38650:P:91;38700:C:156;38700:P:246;38750:C:76;38750:P:97;38800:C:176;38800:P:638;38850:C:83;38850:P:165;38900:C:209;38900:P:269;38950:C:133;38950:P:144;39000:C:1355;39000:P:1116;39050:C:71;39050:P:125;39100:C:388;39100:P:373;39150:C:75;39150:P:268;39200:C:250;39200:P:291;39250:C:64;39250:P:95;39300:C:333;39300:P:274;39350:C:61;39350:P:93;39400:C:493;39400:P:305;39450:C:91;39450:P:224;39500:C:1108;39500:P:554;39550:C:135;39550:P:105;39600:C:374;39600:P:174;39650:C:132;39650:P:65;39700:C:266;39700:P:77;39750:C:94;39750:P:54;39800:C:511;39800:P:283;39850:C:129;39850:P:34;39900:C:273;39900:P:54;39950:C:182;39950:P:26;40000:C:2276;40000:P:122;40050:C:213;40050:P:53;40100:C:319;40100:P:41;40200:C:470;40200:P:30;40300:C:418;40300:P:19;40400:C:339;40400:P:6;40500:C:1090;40500:P:34;40600:C:347;40600:P:11;40700:C:438;40700:P:8;40800:C:1665;40800:P:14;40900:C:493;40900:P:4;41000:C:2769;41000:P:11;41100:C:498;41100:P:3;41200:C:468;41200:P:2;41300:C:335;41300:P:3;41400:C:438;41500:C:1126;41500:P:2;41600:C:460;41600:P:1;41700:C:328;41700:P:1;41800:C:369;41900:C:258;41900:P:10;42000:C:2432;42000:P:2;42100:C:440;42200:C:972;42300:C:192;42400:C:89;42500:C:670;42600:C:88;42700:C:59;42800:C:151;42900:C:12387
- 法人部位基準：資料日期 2026-12-21；外資期貨日淨 -2,619；外資選擇權日淨 -215；自營商期貨日淨 -1,098；自營商選擇權日淨 +3,712
- 牆位基準：資料日期 2026-12-21；到期月份 202612W4；Call Wall 42,900；Put Wall 38,000；Max Pain 37,800
- 比例基準：資料日期 2026-12-21；成交量比例 90.04；OI 比例 56.04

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-21；估值 1254 檔；4 檔採最近有效收盤價（價格日期 20261217 至 20261221）；Blave 同 T0 交叉驗證 162.5480%；差異 0.004 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；4 檔採最近有效收盤價（價格日期 20261217 至 20261221）。Blave 同 T0 交叉驗證 162.5480%；差異 0.004 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-21）為真相來源，已種入 futures-institutional、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-21 與預期夜盤交易日 2026-12-22 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：GEX 來源：Worker 快照 bundle（傍晚收集，資料日期 2026-12-21，快照優先）
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-21，快照優先）
- TAIFEX 註記：主力到期月份已由 202612F3 換至 202612W4；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +505.6 | -107,488 | -2,619 | +116 | -215 | -338 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
| 投信 | +41.8 | +102,386 | +1,837 | +0 | -1,200 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | +97.8 | -3,280 | -1,098 | +63 | +3,712 | -826 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
