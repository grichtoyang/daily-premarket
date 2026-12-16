# DATA_REPORT_20261215

- 報告日期：`2026-12-16`
- T0 交易日期：`2026-12-15`
- 首次資料產出時間：`2026-12-16 08:31:54`
- 本次更新開始時間：`2026-12-16 08:31:54`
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
| 加權指數 | 36,102.06 | 點 | twse-proxy |
| 開盤 | 36,560.97 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 36,694.53 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 35,980.87 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 36,102.06 | 點 | twse-proxy |
| 漲跌點數 | -926.11 | 點 | twse-proxy |
| 漲跌幅 | -2.50 | % | twse-proxy |
| 成交金額 | 6,280.3 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 199 | twse-proxy |
| 下跌家數 | 797 | twse-proxy |
| 平盤家數 | 76 | twse-proxy |
| 漲停家數 | 12 | twse-proxy |
| 跌停家數 | 3 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 207 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 602 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 60 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 21 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 8 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | -89.8 | 億元 | twse-proxy /institutional |
| 投信 | -198.7 | 億元 | twse-proxy /institutional |
| 自營商 | +5.3 | 億元 | twse-proxy /institutional |
| 三大法人合計 | -283.1 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-15；估值 1252 檔；8 檔採最近有效收盤價（價格日期 20261209 至 20261215）；Blave 同 T0 交叉驗證 146.6230%；差異 0.041 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,466.4 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | -28.7 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 228,752 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | -11,414 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 146.66 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-15；估值 1252 檔；8 檔採最近有效收盤價（價格日期 20261209 至 20261215）；Blave 同 T0 交叉驗證 146.6230%；差異 0.041 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,869,166 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,678,878.367 | 1,993,406.66 | 19,672,285.027 | 張 |
| 借券賣出增減 | +19,264.597 | -2,737.463 | +16,527.134 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261215`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-16T08:32:05+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261215`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-16T08:32:09+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 6,280.3 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,245.7 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 7,526.0 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 6,893.46 | -91.12 | -1.30 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 23,106.43 | -202.32 | -0.87 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 25,728.48 | -223.15 | -0.86 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 47,713.51 | -786.04 | -1.62 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 8,840.19 | -45.89 | -0.52 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 25.40 | 0.79 | +3.21 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 58,198.21 | -485.35 | -0.83 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,010.04 | -121.20 | -2.36 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 22,126.36 | -206.01 | -0.92 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,627.56 | -5.02 | -0.14 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,771.87 | 22.99 | +0.21 | 2026-12-15 | 2026-12-16T00:32:12+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 6,938.25 | -53.50 | -0.77 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 25,891.75 | -95.50 | -0.37 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 47,991.00 | -567.00 | -1.17 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,599.40 | -23.80 | -0.91 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.67 | -0.05 | 15-DEC-26 | 2026-12-16T00:32:15+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.84 | -0.02 | 2026-12-15 | 2026-12-16T00:32:15+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.27 | -0.01 | 15-DEC-26 | 2026-12-16T00:32:15+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.24 | 0.00 | 2026-12-15 | 2026-12-16T00:32:15+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.11 | 0.06 | +0.18 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 105.81 | -0.11 | -0.11 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.79 | 0.03 | +0.02 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,348.78 | 25.54 | +1.93 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 317.41 | -5.79 | -1.79 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.03 | -0.38 | -3.06 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 28.81 | -1.21 | -4.03 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 75.92 | -1.60 | -2.06 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,710.60 | 21.00 | +0.57 | 2026-12-15 | 2026-12-16T00:32:13+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 44,571.65 | -1,124.99 | -2.46 | 2026-12-16 | 2026-12-16T00:32:13+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：｜退休宅挑選攻略｜
  - 來源：Yahoo 台股；發布時間：2026-12-09T07:21:08Z；台北時間：2026-12-09 15:21
  - 摘要：當孩子長大搬出家裡，是不是就是換屋的時機？退休宅又要怎麼換比較好呢？當步入退休階段或家中人口減少，面對老舊爬梯公寓與過大閒置空間，「以大換小」換至電梯大樓成為提升晚年生活品質的重要決策。本文就為你整理評估換退休宅的4大關鍵重點，幫助你可以正
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%80%80%E4%BC%91%E5%AE%85%E6%80%8E%E9%BA%BC%E9%81%B8%EF%BC%9F-4-%E5%A4%A7%E8%A9%95%E4%BC%B0%E6%A2%9D%E4%BB%B6%E3%80%81%E5%9D%AA%E6%95%B8%E6%8C%91%E9%81%B8%E8%88%87%E4%BB%A5%E5%A4%A7%E6%8F%9B%E5%B0%8F%E7%AF%80%E7%A8%85%E5%85%A8%E6%94%BB%E7%95%A5%EF%BC%81-072108625.html
- 事件2：13金控上月獲利月減37% 中信金成唯一獲利成長
  - 來源：Yahoo 台股；發布時間：2026-12-15T10:55:11Z；台北時間：2026-12-15 18:55
  - 摘要：3家金控最新自結11月獲利15日全數出爐，單月合計稅後純益227.23億元，較10月下滑37%之多，累計2026年前11月稅後純益6907億元，仍有23%年增長，全年度有機會再寫歷史新高紀錄。《Yahoo股市》為投資人整理各家金控獲利大洗牌
  - 原文連結：https://tw.stock.yahoo.com/news/%E4%B8%80%E8%A1%A8%E7%9C%8B13%E5%AE%B6%E9%87%91%E6%8E%A711%E6%9C%88%E7%8D%B2%E5%88%A9%E6%8E%92%E5%90%8D%EF%BC%81%E7%B4%AF%E8%A8%88%E7%8D%B2%E5%88%A96907%E5%84%84%E5%85%83%E4%BB%8D%E6%9C%89%E6%9C%9B%E7%A0%B4%E6%AD%B7%E5%8F%B2%E6%96%B0%E9%AB%98-105511142.html
- 事件3：道瓊、那指今年漲幅全吐光 輝達兩個月累跌50%
  - 來源：Yahoo 台股；發布時間：2026-12-15T22:00:11Z；台北時間：2026-12-16 06:00
  - 摘要：美國核心PPI月增0.4%超預期，威廉斯稱通膨趨勢未改善且經濟轉強，Fed明年多次升息預期升溫。 美股連兩日收黑，道瓊跌786點、那指吐光今年漲幅；輝達跌破120美元，科技股與半導體承壓。 甲骨文財報與展望優於預期飆近10%，Cloudfl
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-%E9%81%93%E7%93%8A%E9%87%8D%E6%8C%AB%E8%B6%85780%E9%BB%9E-%E9%82%A3%E6%8C%87%E9%9B%99%E9%9B%99%E5%90%90%E5%85%89%E4%BB%8A%E5%B9%B4%E6%BC%B2%E5%B9%85-%E8%BC%9D%E9%81%94%E8%B7%8C%E7%A0%B4120%E7%BE%8E%E5%85%83-%E5%89%B5%E9%80%BE-220011477.html
- 事件4：不是瑤池金母！8檔主動式ETF 今年來績效僅一檔勝大盤
  - 來源：Yahoo 台股；發布時間：2026-12-15T14:24:00Z；台北時間：2026-12-15 22:24
  - 摘要：[FTNN新聞網]實習記者藍彥欣／台北報導2026年進入封關倒數，台股12月以來已回檔約4千點。統計至昨（14）日，加權指數今年漲幅為27.84%；8檔主動式台股ETF中，...
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E5%9B%9E%E5%90%901%E8%90%AC3%E5%8D%83%E9%BB%9E-8%E6%AA%94%E4%B8%BB%E5%8B%95%E5%BC%8Fetf%E7%B8%BE%E6%95%88%E6%9B%9D-%E7%91%A4%E6%B1%A0%E9%87%91%E6%AF%8D%E5%83%85%E7%AC%AC2-00985a%E6%BC%B231-74-142400250.html
- 事件5：前三季金融爭議申訴 保險理賠最多、盜刷居次
  - 來源：Yahoo 台股；發布時間：2026-12-15T22:40:11Z；台北時間：2026-12-16 06:40
  - 摘要：因ＯＴＰ（一次性密碼）遭攔截導致網銀盜轉事件頻傳，法官出身的金融評議中心董事長葉啟洲表示，雖不能把民眾自己失誤，例如下載不明App造成盜轉都要銀行負責，但銀行仍須致力改善系統安全。他說，「法規只是底限，但金融業並非只要合於法規即可」，也必須
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%87%91%E8%9E%8D%E7%88%AD%E8%AD%B0%E7%94%B3%E8%A8%B4-%E4%BF%9D%E9%9A%AA%E7%90%86%E8%B3%A0-%E7%9B%9C%E5%88%B7%E6%8E%92%E5%89%8D%E4%BA%8C-224011648.html
- 事件6：博通上修明年財測 台鏈ASIC相關八大領域衝自研商機
  - 來源：Yahoo 台股；發布時間：2026-12-15T19:05:00Z；台北時間：2026-12-16 03:05
  - 摘要：全球科技巨頭加速布局客製化AI晶片，推升ASIC市場動能。博通上修2027財年AI半導體營收預估至1250億美元，反映強勁市場需求。國內法人盤點台灣ASIC供應鏈，涵蓋聯發科、世芯-KY、創意、智原、日月光投控、旺矽、金像電、鴻海與廣達等8
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8D%9A%E9%80%9A%E4%B8%8A%E4%BF%AE%E8%B2%A1%E6%B8%AC-%E9%80%B2%E8%A3%9C%E5%8F%B0%E5%BB%A027%E5%BC%B7-190500066.html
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
- 事件10：New York Fed President Williams points to more rate hikes, cites AI's impact
  - 來源：CNBC；發布時間：Tue, 15 Dec 2026 20:34:26 GMT；台北時間：2026-12-16 04:34
  - 摘要：Williams expressed confidence that inflation will continue to drift lower, but sees the central bank needing to continue to hike.
  - 原文連結：https://www.cnbc.com/2026/12/15/rate-hikes-ai-new-york-fed-williams.html
- 事件11：IRS staffing shortages limit in-person help for taxpayers, federal watchdog says
  - 來源：CNBC；發布時間：Tue, 15 Dec 2026 20:28:45 GMT；台北時間：2026-12-16 04:28
  - 摘要：IRS Taxpayer Assistance Centers have been "consistently understaffed" since at least fiscal year 2022, according to the Government Accountability Offi
  - 原文連結：https://www.cnbc.com/2026/12/15/irs-taxpayer-assistance-centers-staffing-shortages.html
- 事件12：How falling oil prices can take pressure off the Fed and help stocks
  - 來源：CNBC；發布時間：Tue, 15 Dec 2026 19:55:58 GMT；台北時間：2026-12-16 03:55
  - 摘要：Every weekday, the Investing Club releases the Homestretch; an actionable afternoon update just in time for the last hour of trading.
  - 原文連結：https://www.cnbc.com/investingclub/2026/12/15/how-falling-oil-prices-can-take-pressure-off-the-fed-and-help-stocks.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202612 (日盤成交量最大者)；交易日期：2026-12-15

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 36,731 | 點 | TAIFEX Proxy |
| 最高價 | 36,786 | 點 | TAIFEX Proxy |
| 最低價 | 35,966 | 點 | TAIFEX Proxy |
| 收盤價 | 35,967 | 點 | TAIFEX Proxy |
| 漲跌點數 | -1,137 | 點 | TAIFEX Proxy |
| 漲跌幅 | -3.06 | % | TAIFEX Proxy |
| 成交量 | 97,778 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 36,786 / 35,966 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 36,034 | 點 | TAIFEX Proxy |
| 最高價 | 36,448 | 點 | TAIFEX Proxy |
| 最低價 | 35,730 | 點 | TAIFEX Proxy |
| 收盤價 | 35,788 | 點 | TAIFEX Proxy |
| 漲跌點數 | -196 | 點 | TAIFEX Proxy |
| 漲跌幅 | -0.54 | % | TAIFEX Proxy |
| 成交量 | 31,487 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 36,448 / 35,730 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 13,557 | TAIFEX Proxy |
| 外資空方 OI | 106,986 | TAIFEX Proxy |
| 外資多空淨 OI | -93,429 | TAIFEX Proxy |
| 投信多方 OI | 96,366 | TAIFEX Proxy |
| 投信空方 OI | 4,101 | TAIFEX Proxy |
| 投信多空淨 OI | +92,265 | TAIFEX Proxy |
| 自營商多方 OI | 4,261 | TAIFEX Proxy |
| 自營商空方 OI | 3,886 | TAIFEX Proxy |
| 自營商多空淨 OI | +375 | TAIFEX Proxy |
| 三大法人合計多方 OI | 114,184 | TAIFEX Proxy |
| 三大法人合計空方 OI | 114,973 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -789 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -1,497 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | -4,810 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | +2,610 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 9,645 | TAIFEX Proxy |
| 前十大交易人空方 OI | 12,830 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | -3,185 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-14→2026-12-15) | -10,774 | 前日報告基準 DATA_REPORT_20261214.md（2026-12-14 官方值） |
- 資料日期：2026-12-15 (TypeOfTraders=0 全部交易人；契約月份 202612)

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 105,845 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 107,312 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -1,467 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 21,032 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 21,138 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -106 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -1,361 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | -4,810 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | -4,810 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | +2,548 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | -388 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | +2,936 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | -3,729 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | -494 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -270.1 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | -36.4 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 35,967 | TAIFEX Proxy |
| 加權指數價格 | 36,102.06 | twse-proxy |
| 台指期與加權指數價差 | -135.06 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | -0.37 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | -135.06 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | -179 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 35,967 | 35,788 | +179 | TAIFEX Proxy |
| 成交量 | 97,778 | 31,487 | +66,291 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-3,697（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 105,845 | 107,312 | -1,467 | 21,032 | 21,138 | -106 | -1,361 | 13,557 | 106,986 | -93,429 | -1,497 | TAIFEX Proxy |
| 投信 | 38,614 | 43,424 | -4,810 | 0 | 0 | +0 | -4,810 | 96,366 | 4,101 | +92,265 | -4,810 | TAIFEX Proxy |
| 自營商 | 9,087 | 6,539 | +2,548 | 1,063 | 1,451 | -388 | +2,936 | 4,261 | 3,886 | +375 | +2,610 | TAIFEX Proxy |
| 三大法人合計 | 153,546 | 157,275 | -3,729 | 22,095 | 22,589 | -494 | -3,235 | 114,184 | 114,973 | -789 | -3,697 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 9,645 | TAIFEX Proxy |
| 前十大交易人空方 OI | 12,830 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | -3,185 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-14→2026-12-15) | -10,774 | 前日報告基準 DATA_REPORT_20261214.md（2026-12-14 官方值） |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 24.36% | TAIFEX Proxy |
| 夜盤漲跌點數 | -196 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -106 | TAIFEX Proxy |
| 流量分類 | 劇本三 | 規則對應 |
| 分類條件 | 夜盤下跌＋外資偏空 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-15 | TAIFEX Proxy |
| 到期月份／到期日 | 202612 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-16 08:31:54 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 170,790 | TAIFEX Proxy |
| Call 總未平倉量 OI | 130,081 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-14→2026-12-15) | +24,448 | TAIFEX Proxy snapshot bundle (2026-12-14→2026-12-15) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 173,310 | TAIFEX Proxy |
| Put 總未平倉量 OI | 83,627 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-14→2026-12-15) | +10,894 | TAIFEX Proxy snapshot bundle (2026-12-14→2026-12-15) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 0.99 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.56 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.64 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-14→2026-12-15) | -12.20 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-14→2026-12-15) | -2.15 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 51,380 | TAIFEX Proxy |
| 外資 Call日賣 | 51,997 | TAIFEX Proxy |
| 外資 Call日淨 | -617 | TAIFEX Proxy |
| 外資 Put日買 | 72,139 | TAIFEX Proxy |
| 外資 Put日賣 | 72,236 | TAIFEX Proxy |
| 外資 Put日淨 | -97 | TAIFEX Proxy |
| 外資 Call夜買 | 35,751 | TAIFEX Proxy |
| 外資 Call夜賣 | 36,233 | TAIFEX Proxy |
| 外資 Call夜淨 | -482 | TAIFEX Proxy |
| 外資 Put夜買 | 41,634 | TAIFEX Proxy |
| 外資 Put夜賣 | 41,747 | TAIFEX Proxy |
| 外資 Put夜淨 | -113 | TAIFEX Proxy |
| 外資 日盤淨總量 | -520 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | -135 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | +16 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 43,131 | TAIFEX Proxy |
| 自營商 Call日賣 | 51,476 | TAIFEX Proxy |
| 自營商 Call日淨 | -8,345 | TAIFEX Proxy |
| 自營商 Put日買 | 40,473 | TAIFEX Proxy |
| 自營商 Put日賣 | 40,743 | TAIFEX Proxy |
| 自營商 Put日淨 | -270 | TAIFEX Proxy |
| 自營商 Call夜買 | 14,700 | TAIFEX Proxy |
| 自營商 Call夜賣 | 21,128 | TAIFEX Proxy |
| 自營商 Call夜淨 | -6,428 | TAIFEX Proxy |
| 自營商 Put夜買 | 15,297 | TAIFEX Proxy |
| 自營商 Put夜賣 | 21,506 | TAIFEX Proxy |
| 自營商 Put夜淨 | -6,209 | TAIFEX Proxy |
| 自營商 日盤淨總量 | -8,075 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | -1,917 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | +5,939 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 36,600 | 6,546 | TAIFEX Proxy |
| Call OI 第2大履約價 | 36,500 | 6,065 | TAIFEX Proxy |
| Call OI 第3大履約價 | 38,000 | 5,838 | TAIFEX Proxy |
| Call OI 最大履約價 | 36,600 | 6,546 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 36,600 | 6,546 | 5.03% | TAIFEX Proxy |
| C2 | 36,500 | 6,065 | 4.66% | TAIFEX Proxy |
| C3 | 38,000 | 5,838 | 4.49% | TAIFEX Proxy |
| C4 | 46,000 | 5,098 | 3.92% | TAIFEX Proxy |
| C5 | 36,700 | 5,026 | 3.86% | TAIFEX Proxy |
| C6 | 40,000 | 3,985 | 3.06% | TAIFEX Proxy |
| C7 | 36,400 | 3,869 | 2.97% | TAIFEX Proxy |
| C8 | 37,000 | 3,152 | 2.42% | TAIFEX Proxy |
| C9 | 39,000 | 2,924 | 2.25% | TAIFEX Proxy |
| C10 | 37,900 | 2,767 | 2.13% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 28,000 | 6,394 | TAIFEX Proxy |
| Put OI 第2大履約價 | 25,200 | 5,094 | TAIFEX Proxy |
| Put OI 第3大履約價 | 30,000 | 4,622 | TAIFEX Proxy |
| Put OI 最大履約價 | 28,000 | 6,394 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 28,000 | 6,394 | 7.65% | TAIFEX Proxy |
| P2 | 25,200 | 5,094 | 6.09% | TAIFEX Proxy |
| P3 | 30,000 | 4,622 | 5.53% | TAIFEX Proxy |
| P4 | 36,000 | 4,028 | 4.82% | TAIFEX Proxy |
| P5 | 35,000 | 3,440 | 4.11% | TAIFEX Proxy |
| P6 | 49,800 | 3,399 | 4.06% | TAIFEX Proxy |
| P7 | 33,000 | 2,584 | 3.09% | TAIFEX Proxy |
| P8 | 34,000 | 2,506 | 3.0% | TAIFEX Proxy |
| P9 | 36,500 | 1,948 | 2.33% | TAIFEX Proxy |
| P10 | 37,000 | 1,909 | 2.28% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 36,600 (+2,888) | TAIFEX Proxy snapshot bundle (2026-12-14→2026-12-15) |
| Call OI 減少最多的履約價（共同合約） | 40,000 (-964) | TAIFEX Proxy snapshot bundle (2026-12-14→2026-12-15) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 33,000 (+928) | TAIFEX Proxy snapshot bundle (2026-12-14→2026-12-15) |
| Put OI 減少最多的履約價（共同合約） | 30,600 (-191) | TAIFEX Proxy snapshot bundle (2026-12-14→2026-12-15) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 36,600 | TAIFEX Proxy |
| 對應到期月份 | 202612 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-14→2026-12-15) | +100 | TAIFEX Proxy snapshots (2026-12-14) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 28,000 | TAIFEX Proxy |
| 對應到期月份 | 202612 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-14→2026-12-15) | +0 | TAIFEX Proxy snapshots (2026-12-14) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 36,600.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-16 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-16 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-15 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 35,770.81 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-16 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-15 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-16 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-15 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 130,081 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 129,661 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 83,627 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 83,627 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：32,491.85～39,712.27
- 搜尋步長／計算次數：10.00／329
- 起點／終點 Net GEX：-2,687,361,030.31／11,004,069.06
- 搜尋區間最低／最高 Net GEX：-4,643,254,556.58／11,004,069.06
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-15","chain_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612","expiry":"2026-12-16","chain_rows":744,"delta_rows":744},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":418,"delta_rows":418},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":286,"delta_rows":286},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":282,"delta_rows":282},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：30,686.75～41,517.37
- 搜尋步長／計算次數：10.00／1084
- 起點／終點 Net GEX：-1,720,701,016.78／4,512,490,213.52
- 搜尋區間最低／最高 Net GEX：-4,643,227,819.94／10,784,539,339.27
- 正負號交叉次數：1
- 擴大區間診斷 Flip：35,770.81

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 3,870,740,548.12 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 16,876,451,290.56 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 371 | 資料日期：2026-12-15 |
| 正 Net GEX 最大履約價 | 36,600 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 36,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：36,600（1,825,724,789.68 NT$）、36,500（1,500,039,215.35 NT$）、36,400（1,268,631,877.08 NT$）、36,700（1,225,097,140.16 NT$）、37,000（210,825,152.04 NT$）
- 負 Net GEX Top 5：36,000（-848,865,083.04 NT$）、35,000（-477,145,656.58 NT$）、35,500（-278,929,331.05 NT$）、35,950（-175,473,906.02 NT$）、35,600（-132,661,542.72 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-15","gex_date":"2026-12-15","flip_source":"options-gamma-levels","flip_date":"2026-12-15","underlying":36102.06,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":3870740548.1188073,"gross_gex_1pct":16876451290.55804,"gamma_diagnostics":{"chain_rows":744,"delta_rows":744,"matched_strike_keys":744,"positive_oi_settlement_eligible":629,"invalid_oi":115,"invalid_settlement":0,"below_intrinsic":48,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":581},"formal_flip_diagnostics":{"search_lower_underlying":32491.854,"search_upper_underlying":39712.266,"step":10,"evaluations":329,"start_net_gex_1pct":-2687361030.3057494,"end_net_gex_1pct":11004069.057922186,"min_net_gex_1pct":-4643254556.578275,"max_net_gex_1pct":11004069.057922186,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":35766.751,"upper_underlying":35776.751,"estimated_underlying":35770.8060741768,"lower_net_gex_1pct":-43056182.11097879,"upper_net_gex_1pct":63122349.36279996},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":30686.750999999997,"search_upper_underlying":41517.36899999999,"reference_underlying":36102.06,"step":10,"evaluations":1084,"start_net_gex_1pct":-1720701016.7763536,"end_net_gex_1pct":4512490213.519866,"min_net_gex_1pct":-4643227819.937689,"max_net_gex_1pct":10784539339.271284,"zero_crossings":1,"found":true,"selected_crossing_distance":331.2539258231991},"flip_diagnostics":{"search_lower_underlying":32491.854,"search_upper_underlying":39712.266,"step":10,"evaluations":329,"start_net_gex_1pct":-2687361030.3057494,"end_net_gex_1pct":11004069.057922186,"min_net_gex_1pct":-4643254556.578275,"max_net_gex_1pct":11004069.057922186,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":35766.751,"upper_underlying":35776.751,"estimated_underlying":35770.8060741768,"lower_net_gex_1pct":-43056182.11097879,"upper_net_gex_1pct":63122349.36279996},"wide_range_flip_diagnostics":{"search_lower_underlying":30686.750999999997,"search_upper_underlying":41517.36899999999,"reference_underlying":36102.06,"step":10,"evaluations":1084,"start_net_gex_1pct":-1720701016.7763536,"end_net_gex_1pct":4512490213.519866,"min_net_gex_1pct":-4643227819.937689,"max_net_gex_1pct":10784539339.271284,"zero_crossings":1,"found":true,"selected_crossing_distance":331.2539258231991},"expiry_selection_diagnostics":{"requested_date":"2026-12-15","chain_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612","expiry":"2026-12-16","chain_rows":744,"delta_rows":744},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":418,"delta_rows":418},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":286,"delta_rows":286},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":282,"delta_rows":282},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":25200.0,"call_gex_1pct":0.0,"put_gex_1pct":-415567.00797632075,"net_gex_1pct":-415567.00797632075,"gross_gex_1pct":415567.00797632075,"call_oi":0,"put_oi":5094},{"strike":25400.0,"call_gex_1pct":0.0,"put_gex_1pct":-14607.78309363055,"net_gex_1pct":-14607.78309363055,"gross_gex_1pct":14607.78309363055,"call_oi":0,"put_oi":172},{"strike":25600.0,"call_gex_1pct":0.0,"put_gex_1pct":-6546.426352123986,"net_gex_1pct":-6546.426352123986,"gross_gex_1pct":6546.426352123986,"call_oi":0,"put_oi":74},{"strike":25800.0,"call_gex_1pct":0.0,"put_gex_1pct":-4425.719351510882,"net_gex_1pct":-4425.719351510882,"gross_gex_1pct":4425.719351510882,"call_oi":0,"put_oi":48},{"strike":26000.0,"call_gex_1pct":0.0,"put_gex_1pct":-36154.711377521315,"net_gex_1pct":-36154.711377521315,"gross_gex_1pct":36154.711377521315,"call_oi":0,"put_oi":376},{"strike":26200.0,"call_gex_1pct":0.0,"put_gex_1pct":-8127.7899031226125,"net_gex_1pct":-8127.7899031226125,"gross_gex_1pct":8127.7899031226125,"call_oi":0,"put_oi":81},{"strike":26400.0,"call_gex_1pct":0.0,"put_gex_1pct":-6286.911912363765,"net_gex_1pct":-6286.911912363765,"gross_gex_1pct":6286.911912363765,"call_oi":0,"put_oi":60},{"strike":26600.0,"call_gex_1pct":0.0,"put_gex_1pct":-64491.34248989595,"net_gex_1pct":-64491.34248989595,"gross_gex_1pct":64491.34248989595,"call_oi":0,"put_oi":589},{"strike":26800.0,"call_gex_1pct":0.0,"put_gex_1pct":-33662.67477892589,"net_gex_1pct":-33662.67477892589,"gross_gex_1pct":33662.67477892589,"call_oi":0,"put_oi":294},{"strike":27000.0,"call_gex_1pct":0.0,"put_gex_1pct":-86273.78407521315,"net_gex_1pct":-86273.78407521315,"gross_gex_1pct":86273.78407521315,"call_oi":0,"put_oi":720},{"strike":27200.0,"call_gex_1pct":0.0,"put_gex_1pct":-10541.83614167595,"net_gex_1pct":-10541.83614167595,"gross_gex_1pct":10541.83614167595,"call_oi":0,"put_oi":84},{"strike":27400.0,"call_gex_1pct":0.0,"put_gex_1pct":-10787.075760492637,"net_gex_1pct":-10787.075760492637,"gross_gex_1pct":10787.075760492637,"call_oi":0,"put_oi":82},{"strike":27600.0,"call_gex_1pct":0.0,"put_gex_1pct":-6210.6265423826435,"net_gex_1pct":-6210.6265423826435,"gross_gex_1pct":6210.6265423826435,"call_oi":0,"put_oi":45},{"strike":27800.0,"call_gex_1pct":0.0,"put_gex_1pct":-45362.76076036201,"net_gex_1pct":-45362.76076036201,"gross_gex_1pct":45362.76076036201,"call_oi":0,"put_oi":313},{"strike":28000.0,"call_gex_1pct":0.0,"put_gex_1pct":-974046.4788091998,"net_gex_1pct":-974046.4788091998,"gross_gex_1pct":974046.4788091998,"call_oi":0,"put_oi":6394},{"strike":28200.0,"call_gex_1pct":0.0,"put_gex_1pct":-50490.670482394286,"net_gex_1pct":-50490.670482394286,"gross_gex_1pct":50490.670482394286,"call_oi":0,"put_oi":315},{"strike":28400.0,"call_gex_1pct":0.0,"put_gex_1pct":-56221.65058818613,"net_gex_1pct":-56221.65058818613,"gross_gex_1pct":56221.65058818613,"call_oi":0,"put_oi":333},{"strike":28600.0,"call_gex_1pct":0.0,"put_gex_1pct":-39702.11797843065,"net_gex_1pct":-39702.11797843065,"gross_gex_1pct":39702.11797843065,"call_oi":0,"put_oi":223},{"strike":28800.0,"call_gex_1pct":0.0,"put_gex_1pct":-49810.65914386813,"net_gex_1pct":-49810.65914386813,"gross_gex_1pct":49810.65914386813,"call_oi":0,"put_oi":265},{"strike":29000.0,"call_gex_1pct":0.0,"put_gex_1pct":-129153.22075138554,"net_gex_1pct":-129153.22075138554,"gross_gex_1pct":129153.22075138554,"call_oi":0,"put_oi":650},{"strike":29200.0,"call_gex_1pct":0.0,"put_gex_1pct":-78660.9250604233,"net_gex_1pct":-78660.9250604233,"gross_gex_1pct":78660.9250604233,"call_oi":0,"put_oi":374},{"strike":29400.0,"call_gex_1pct":0.0,"put_gex_1pct":-44589.04062044019,"net_gex_1pct":-44589.04062044019,"gross_gex_1pct":44589.04062044019,"call_oi":0,"put_oi":200},{"strike":29600.0,"call_gex_1pct":0.0,"put_gex_1pct":-48046.100619364086,"net_gex_1pct":-48046.100619364086,"gross_gex_1pct":48046.100619364086,"call_oi":0,"put_oi":203},{"strike":29800.0,"call_gex_1pct":0.0,"put_gex_1pct":-195794.5830832548,"net_gex_1pct":-195794.5830832548,"gross_gex_1pct":195794.5830832548,"call_oi":0,"put_oi":778},{"strike":30000.0,"call_gex_1pct":0.0,"put_gex_1pct":-1238941.095936418,"net_gex_1pct":-1238941.095936418,"gross_gex_1pct":1238941.095936418,"call_oi":0,"put_oi":4622},{"strike":30200.0,"call_gex_1pct":0.0,"put_gex_1pct":-34323.57222405214,"net_gex_1pct":-34323.57222405214,"gross_gex_1pct":34323.57222405214,"call_oi":0,"put_oi":120},{"strike":30400.0,"call_gex_1pct":0.0,"put_gex_1pct":-42476.716209500526,"net_gex_1pct":-42476.716209500526,"gross_gex_1pct":42476.716209500526,"call_oi":0,"put_oi":83},{"strike":30600.0,"call_gex_1pct":0.0,"put_gex_1pct":-72326.17356780075,"net_gex_1pct":-72326.17356780075,"gross_gex_1pct":72326.17356780075,"call_oi":0,"put_oi":132},{"strike":30700.0,"call_gex_1pct":0.0,"put_gex_1pct":-24398.924655215287,"net_gex_1pct":-24398.924655215287,"gross_gex_1pct":24398.924655215287,"call_oi":0,"put_oi":43},{"strike":30800.0,"call_gex_1pct":0.0,"put_gex_1pct":-38803.982076284155,"net_gex_1pct":-38803.982076284155,"gross_gex_1pct":38803.982076284155,"call_oi":0,"put_oi":66},{"strike":30900.0,"call_gex_1pct":0.0,"put_gex_1pct":-35964.45836497198,"net_gex_1pct":-35964.45836497198,"gross_gex_1pct":35964.45836497198,"call_oi":0,"put_oi":59},{"strike":31000.0,"call_gex_1pct":0.0,"put_gex_1pct":-545113.6677125267,"net_gex_1pct":-545113.6677125267,"gross_gex_1pct":545113.6677125267,"call_oi":0,"put_oi":862},{"strike":31100.0,"call_gex_1pct":0.0,"put_gex_1pct":-24946.036128372132,"net_gex_1pct":-24946.036128372132,"gross_gex_1pct":24946.036128372132,"call_oi":0,"put_oi":38},{"strike":31200.0,"call_gex_1pct":0.0,"put_gex_1pct":-37506.79806676605,"net_gex_1pct":-37506.79806676605,"gross_gex_1pct":37506.79806676605,"call_oi":0,"put_oi":55},{"strike":31300.0,"call_gex_1pct":0.0,"put_gex_1pct":-44660.1785009781,"net_gex_1pct":-44660.1785009781,"gross_gex_1pct":44660.1785009781,"call_oi":0,"put_oi":63},{"strike":31400.0,"call_gex_1pct":0.0,"put_gex_1pct":-34659.82954107478,"net_gex_1pct":-34659.82954107478,"gross_gex_1pct":34659.82954107478,"call_oi":0,"put_oi":47},{"strike":31500.0,"call_gex_1pct":0.0,"put_gex_1pct":-94430.4390665013,"net_gex_1pct":-94430.4390665013,"gross_gex_1pct":94430.4390665013,"call_oi":0,"put_oi":123},{"strike":31600.0,"call_gex_1pct":0.0,"put_gex_1pct":-97586.38756497957,"net_gex_1pct":-97586.38756497957,"gross_gex_1pct":97586.38756497957,"call_oi":0,"put_oi":122},{"strike":31700.0,"call_gex_1pct":0.0,"put_gex_1pct":-61722.470293051316,"net_gex_1pct":-61722.470293051316,"gross_gex_1pct":61722.470293051316,"call_oi":0,"put_oi":74},{"strike":31800.0,"call_gex_1pct":0.0,"put_gex_1pct":-176711.9715251177,"net_gex_1pct":-176711.9715251177,"gross_gex_1pct":176711.9715251177,"call_oi":0,"put_oi":203},{"strike":31900.0,"call_gex_1pct":0.0,"put_gex_1pct":-254612.7761628221,"net_gex_1pct":-254612.7761628221,"gross_gex_1pct":254612.7761628221,"call_oi":0,"put_oi":280},{"strike":32000.0,"call_gex_1pct":0.0,"put_gex_1pct":-1724743.4065518165,"net_gex_1pct":-1724743.4065518165,"gross_gex_1pct":1724743.4065518165,"call_oi":0,"put_oi":1814},{"strike":32100.0,"call_gex_1pct":0.0,"put_gex_1pct":-112451.1413490906,"net_gex_1pct":-112451.1413490906,"gross_gex_1pct":112451.1413490906,"call_oi":0,"put_oi":113},{"strike":32200.0,"call_gex_1pct":0.0,"put_gex_1pct":-284220.9094528962,"net_gex_1pct":-284220.9094528962,"gross_gex_1pct":284220.9094528962,"call_oi":0,"put_oi":204},{"strike":32300.0,"call_gex_1pct":0.0,"put_gex_1pct":-349143.2005440854,"net_gex_1pct":-349143.2005440854,"gross_gex_1pct":349143.2005440854,"call_oi":0,"put_oi":239},{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-568485.2119812852,"net_gex_1pct":-568485.2119812852,"gross_gex_1pct":568485.2119812852,"call_oi":0,"put_oi":303},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-1450694.4560570323,"net_gex_1pct":-1450694.4560570323,"gross_gex_1pct":1450694.4560570323,"call_oi":0,"put_oi":557},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-650313.8112455194,"net_gex_1pct":-650313.8112455194,"gross_gex_1pct":650313.8112455194,"call_oi":0,"put_oi":214},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-709932.1629195529,"net_gex_1pct":-709932.1629195529,"gross_gex_1pct":709932.1629195529,"call_oi":0,"put_oi":203},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-2778286.4772667526,"net_gex_1pct":-2778286.4772667526,"gross_gex_1pct":2778286.4772667526,"call_oi":0,"put_oi":524},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-2541122.2413566154,"net_gex_1pct":-2541122.2413566154,"gross_gex_1pct":2541122.2413566154,"call_oi":0,"put_oi":435},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-21295801.20890223,"net_gex_1pct":-21295801.20890223,"gross_gex_1pct":21295801.20890223,"call_oi":0,"put_oi":2584},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-3704506.021184008,"net_gex_1pct":-3704506.021184008,"gross_gex_1pct":3704506.021184008,"call_oi":0,"put_oi":380},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-6282363.918465385,"net_gex_1pct":-6282363.918465385,"gross_gex_1pct":6282363.918465385,"call_oi":0,"put_oi":457},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-6323085.141153258,"net_gex_1pct":-6323085.141153258,"gross_gex_1pct":6323085.141153258,"call_oi":0,"put_oi":392},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-5261148.6496654935,"net_gex_1pct":-5261148.6496654935,"gross_gex_1pct":5261148.6496654935,"call_oi":0,"put_oi":262},{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-12447538.416091688,"net_gex_1pct":-12447538.416091688,"gross_gex_1pct":12447538.416091688,"call_oi":0,"put_oi":520},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-6255663.373043729,"net_gex_1pct":-6255663.373043729,"gross_gex_1pct":6255663.373043729,"call_oi":0,"put_oi":214},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-10800633.175529879,"net_gex_1pct":-10800633.175529879,"gross_gex_1pct":10800633.175529879,"call_oi":0,"put_oi":327},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-18651411.215939496,"net_gex_1pct":-18651411.215939496,"gross_gex_1pct":18651411.215939496,"call_oi":0,"put_oi":498},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-14004173.74897152,"net_gex_1pct":-14004173.74897152,"gross_gex_1pct":14004173.74897152,"call_oi":0,"put_oi":336},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-121307096.21627094,"net_gex_1pct":-121307096.21627094,"gross_gex_1pct":121307096.21627094,"call_oi":0,"put_oi":2506},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-8835687.96790505,"net_gex_1pct":-8835687.96790505,"gross_gex_1pct":8835687.96790505,"call_oi":0,"put_oi":163},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-22796191.829366922,"net_gex_1pct":-22796191.829366922,"gross_gex_1pct":22796191.829366922,"call_oi":0,"put_oi":376},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-32860575.246043418,"net_gex_1pct":-32860575.246043418,"gross_gex_1pct":32860575.246043418,"call_oi":0,"put_oi":482},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-28421043.820628442,"net_gex_1pct":-28421043.820628442,"gross_gex_1pct":28421043.820628442,"call_oi":0,"put_oi":377},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-125470767.0152758,"net_gex_1pct":-125470767.0152758,"gross_gex_1pct":125470767.0152758,"call_oi":0,"put_oi":1491},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-57041218.23685994,"net_gex_1pct":-57041218.23685994,"gross_gex_1pct":57041218.23685994,"call_oi":0,"put_oi":609},{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-31412992.66279023,"net_gex_1pct":-31412992.66279023,"gross_gex_1pct":31412992.66279023,"call_oi":0,"put_oi":304},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-39848183.61345571,"net_gex_1pct":-39848183.61345571,"gross_gex_1pct":39848183.61345571,"call_oi":0,"put_oi":348},{"strike":34900.0,"call_gex_1pct":0.0,"put_gex_1pct":-36533561.13354496,"net_gex_1pct":-36533561.13354496,"gross_gex_1pct":36533561.13354496,"call_oi":0,"put_oi":290},{"strike":35000.0,"call_gex_1pct":0.0,"put_gex_1pct":-477145656.581139,"net_gex_1pct":-477145656.581139,"gross_gex_1pct":477145656.581139,"call_oi":0,"put_oi":3440},{"strike":35100.0,"call_gex_1pct":0.0,"put_gex_1pct":-37547375.448659256,"net_gex_1pct":-37547375.448659256,"gross_gex_1pct":37547375.448659256,"call_oi":0,"put_oi":247},{"strike":35200.0,"call_gex_1pct":0.0,"put_gex_1pct":-50995304.39111594,"net_gex_1pct":-50995304.39111594,"gross_gex_1pct":50995304.39111594,"call_oi":0,"put_oi":308},{"strike":35300.0,"call_gex_1pct":3683029.695169512,"put_gex_1pct":-71902390.31487358,"net_gex_1pct":-68219360.61970407,"gross_gex_1pct":75585420.01004308,"call_oi":23,"put_oi":399},{"strike":35400.0,"call_gex_1pct":4095792.2898996687,"put_gex_1pct":-52041008.995872766,"net_gex_1pct":-47945216.705973096,"gross_gex_1pct":56136801.285772435,"call_oi":19,"put_oi":268},{"strike":35500.0,"call_gex_1pct":9168232.033639522,"put_gex_1pct":-288097563.08364815,"net_gex_1pct":-278929331.0500086,"gross_gex_1pct":297265795.1172877,"call_oi":36,"put_oi":1382},{"strike":35600.0,"call_gex_1pct":7886665.928671037,"put_gex_1pct":-140548208.65064922,"net_gex_1pct":-132661542.72197819,"gross_gex_1pct":148434874.57932025,"call_oi":27,"put_oi":631},{"strike":35700.0,"call_gex_1pct":20192816.735006027,"put_gex_1pct":-100055930.30624743,"net_gex_1pct":-79863113.57124141,"gross_gex_1pct":120248747.04125345,"call_oi":63,"put_oi":429},{"strike":35750.0,"call_gex_1pct":9500772.962097112,"put_gex_1pct":-29578665.54589298,"net_gex_1pct":-20077892.583795868,"gross_gex_1pct":39079438.50799009,"call_oi":28,"put_oi":123},{"strike":35800.0,"call_gex_1pct":33100827.257743776,"put_gex_1pct":-156245528.15409842,"net_gex_1pct":-123144700.89635465,"gross_gex_1pct":189346355.4118422,"call_oi":99,"put_oi":639},{"strike":35850.0,"call_gex_1pct":16990151.537633795,"put_gex_1pct":-44683649.13840433,"net_gex_1pct":-27693497.600770537,"gross_gex_1pct":61673800.67603813,"call_oi":47,"put_oi":175},{"strike":35900.0,"call_gex_1pct":35191664.324423976,"put_gex_1pct":-120651190.47760805,"net_gex_1pct":-85459526.15318409,"gross_gex_1pct":155842854.80203202,"call_oi":96,"put_oi":474},{"strike":35950.0,"call_gex_1pct":22903380.004328758,"put_gex_1pct":-198377286.02837685,"net_gex_1pct":-175473906.0240481,"gross_gex_1pct":221280666.0327056,"call_oi":63,"put_oi":757},{"strike":36000.0,"call_gex_1pct":189794727.74519664,"put_gex_1pct":-1038659810.7849294,"net_gex_1pct":-848865083.0397327,"gross_gex_1pct":1228454538.530126,"call_oi":501,"put_oi":4028},{"strike":36050.0,"call_gex_1pct":56289553.2561608,"put_gex_1pct":-51644538.98635769,"net_gex_1pct":4645014.269803114,"gross_gex_1pct":107934092.24251848,"call_oi":150,"put_oi":200},{"strike":36100.0,"call_gex_1pct":128780240.74836552,"put_gex_1pct":-150093497.85349813,"net_gex_1pct":-21313257.10513261,"gross_gex_1pct":278873738.6018636,"call_oi":334,"put_oi":579},{"strike":36150.0,"call_gex_1pct":58116718.70853025,"put_gex_1pct":-33310386.327208854,"net_gex_1pct":24806332.381321393,"gross_gex_1pct":91427105.0357391,"call_oi":155,"put_oi":128},{"strike":36200.0,"call_gex_1pct":168851183.1139223,"put_gex_1pct":-162088997.28661153,"net_gex_1pct":6762185.827310771,"gross_gex_1pct":330940180.4005338,"call_oi":440,"put_oi":622},{"strike":36250.0,"call_gex_1pct":93170110.31005028,"put_gex_1pct":-25130911.499946065,"net_gex_1pct":68039198.81010422,"gross_gex_1pct":118301021.80999634,"call_oi":247,"put_oi":98},{"strike":36300.0,"call_gex_1pct":250820424.4411188,"put_gex_1pct":-115146337.92688252,"net_gex_1pct":135674086.51423627,"gross_gex_1pct":365966762.36800134,"call_oi":679,"put_oi":454},{"strike":36350.0,"call_gex_1pct":75469989.16913435,"put_gex_1pct":-29598823.94121707,"net_gex_1pct":45871165.227917284,"gross_gex_1pct":105068813.11035141,"call_oi":208,"put_oi":118},{"strike":36400.0,"call_gex_1pct":1372585694.1749349,"put_gex_1pct":-103953817.09884767,"net_gex_1pct":1268631877.0760872,"gross_gex_1pct":1476539511.2737825,"call_oi":3869,"put_oi":429},{"strike":36450.0,"call_gex_1pct":62222405.57787144,"put_gex_1pct":-34644741.61927978,"net_gex_1pct":27577663.958591662,"gross_gex_1pct":96867147.19715121,"call_oi":182,"put_oi":138},{"strike":36500.0,"call_gex_1pct":1966731014.681688,"put_gex_1pct":-466691799.3345146,"net_gex_1pct":1500039215.3471735,"gross_gex_1pct":2433422814.016203,"call_oi":6065,"put_oi":1948},{"strike":36550.0,"call_gex_1pct":96294212.1597024,"put_gex_1pct":-34127371.70244866,"net_gex_1pct":62166840.45725375,"gross_gex_1pct":130421583.86215106,"call_oi":313,"put_oi":149},{"strike":36600.0,"call_gex_1pct":1940282596.5455887,"put_gex_1pct":-114557806.86976992,"net_gex_1pct":1825724789.675819,"gross_gex_1pct":2054840403.4153585,"call_oi":6546,"put_oi":517},{"strike":36650.0,"call_gex_1pct":65394259.80703765,"put_gex_1pct":-42893734.41152448,"net_gex_1pct":22500525.39551317,"gross_gex_1pct":108287994.21856213,"call_oi":234,"put_oi":200},{"strike":36700.0,"call_gex_1pct":1323527003.6554785,"put_gex_1pct":-98429863.4919467,"net_gex_1pct":1225097140.1635318,"gross_gex_1pct":1421956867.1474252,"call_oi":5026,"put_oi":474},{"strike":36750.0,"call_gex_1pct":51841789.30489969,"put_gex_1pct":-19105275.605100453,"net_gex_1pct":32736513.69979924,"gross_gex_1pct":70947064.91000015,"call_oi":210,"put_oi":95},{"strike":36800.0,"call_gex_1pct":205642379.75119135,"put_gex_1pct":-98902668.29584508,"net_gex_1pct":106739711.45534627,"gross_gex_1pct":304545048.0470364,"call_oi":893,"put_oi":512},{"strike":36850.0,"call_gex_1pct":46946920.0392227,"put_gex_1pct":-21712828.650533304,"net_gex_1pct":25234091.3886894,"gross_gex_1pct":68659748.689756,"call_oi":219,"put_oi":116},{"strike":36900.0,"call_gex_1pct":117007082.28546456,"put_gex_1pct":-41408447.08136027,"net_gex_1pct":75598635.20410427,"gross_gex_1pct":158415529.36682484,"call_oi":592,"put_oi":230},{"strike":36950.0,"call_gex_1pct":47189861.36097602,"put_gex_1pct":-24424913.078013677,"net_gex_1pct":22764948.28296234,"gross_gex_1pct":71614774.4389897,"call_oi":258,"put_oi":140},{"strike":37000.0,"call_gex_1pct":529514197.03423303,"put_gex_1pct":-318689044.9968245,"net_gex_1pct":210825152.03740853,"gross_gex_1pct":848203242.0310576,"call_oi":3152,"put_oi":1909},{"strike":37050.0,"call_gex_1pct":39744474.23244995,"put_gex_1pct":-23623312.779120233,"net_gex_1pct":16121161.453329716,"gross_gex_1pct":63367787.011570185,"call_oi":257,"put_oi":146},{"strike":37100.0,"call_gex_1pct":93423671.89134552,"put_gex_1pct":-96208312.89956853,"net_gex_1pct":-2784641.008223012,"gross_gex_1pct":189631984.79091406,"call_oi":662,"put_oi":620},{"strike":37150.0,"call_gex_1pct":43085581.741410695,"put_gex_1pct":-15797549.741042614,"net_gex_1pct":27288032.00036808,"gross_gex_1pct":58883131.48245331,"call_oi":332,"put_oi":106},{"strike":37200.0,"call_gex_1pct":168657842.08228114,"put_gex_1pct":-69227756.94402386,"net_gex_1pct":99430085.13825728,"gross_gex_1pct":237885599.02630502,"call_oi":1438,"put_oi":483},{"strike":37250.0,"call_gex_1pct":38881741.36878016,"put_gex_1pct":-21271062.229962014,"net_gex_1pct":17610679.138818145,"gross_gex_1pct":60152803.59874217,"call_oi":356,"put_oi":153},{"strike":37300.0,"call_gex_1pct":92032816.08778685,"put_gex_1pct":-43125601.94283563,"net_gex_1pct":48907214.144951224,"gross_gex_1pct":135158418.03062248,"call_oi":939,"put_oi":322},{"strike":37350.0,"call_gex_1pct":21147997.09906175,"put_gex_1pct":-11495999.859303089,"net_gex_1pct":9651997.239758661,"gross_gex_1pct":32643996.958364837,"call_oi":230,"put_oi":89},{"strike":37400.0,"call_gex_1pct":55818561.43081486,"put_gex_1pct":-29556173.11891684,"net_gex_1pct":26262388.311898023,"gross_gex_1pct":85374734.5497317,"call_oi":662,"put_oi":237},{"strike":37450.0,"call_gex_1pct":21002826.754040632,"put_gex_1pct":-7954723.567308617,"net_gex_1pct":13048103.186732017,"gross_gex_1pct":28957550.32134925,"call_oi":277,"put_oi":66},{"strike":37500.0,"call_gex_1pct":156948517.18164417,"put_gex_1pct":-81965465.82833748,"net_gex_1pct":74983051.3533067,"gross_gex_1pct":238913983.00998163,"call_oi":2288,"put_oi":703},{"strike":37550.0,"call_gex_1pct":15070323.643257428,"put_gex_1pct":-16933685.27883197,"net_gex_1pct":-1863361.635574542,"gross_gex_1pct":32004008.922089398,"call_oi":235,"put_oi":150},{"strike":37600.0,"call_gex_1pct":33092962.325070854,"put_gex_1pct":-35722832.245987765,"net_gex_1pct":-2629869.920916911,"gross_gex_1pct":68815794.57105862,"call_oi":552,"put_oi":326},{"strike":37650.0,"call_gex_1pct":13722571.219000569,"put_gex_1pct":-6160397.965167084,"net_gex_1pct":7562173.253833485,"gross_gex_1pct":19882969.184167653,"call_oi":252,"put_oi":58},{"strike":37700.0,"call_gex_1pct":18086693.489268996,"put_gex_1pct":-12569992.169170458,"net_gex_1pct":5516701.320098538,"gross_gex_1pct":30656685.658439454,"call_oi":380,"put_oi":122},{"strike":37750.0,"call_gex_1pct":8282824.291332401,"put_gex_1pct":-3300717.1996240173,"net_gex_1pct":4982107.091708384,"gross_gex_1pct":11583541.490956418,"call_oi":188,"put_oi":33},{"strike":37800.0,"call_gex_1pct":30422766.49920303,"put_gex_1pct":-16032693.421479445,"net_gex_1pct":14390073.077723585,"gross_gex_1pct":46455459.920682475,"call_oi":742,"put_oi":165},{"strike":37850.0,"call_gex_1pct":12780399.678849047,"put_gex_1pct":-4156211.8704925966,"net_gex_1pct":8624187.80835645,"gross_gex_1pct":16936611.549341645,"call_oi":325,"put_oi":44},{"strike":37900.0,"call_gex_1pct":96924567.08307102,"put_gex_1pct":-13415318.030366922,"net_gex_1pct":83509249.0527041,"gross_gex_1pct":110339885.11343795,"call_oi":2767,"put_oi":146},{"strike":37950.0,"call_gex_1pct":7856105.73447167,"put_gex_1pct":-2414809.9948941385,"net_gex_1pct":5441295.739577532,"gross_gex_1pct":10270915.729365809,"call_oi":245,"put_oi":27},{"strike":38000.0,"call_gex_1pct":166414118.5515728,"put_gex_1pct":-118463710.55427222,"net_gex_1pct":47950407.99730058,"gross_gex_1pct":284877829.10584503,"call_oi":5838,"put_oi":1360},{"strike":38050.0,"call_gex_1pct":4551230.895590312,"put_gex_1pct":-2631360.9860746865,"net_gex_1pct":1919869.9095156253,"gross_gex_1pct":7182591.881664999,"call_oi":168,"put_oi":31},{"strike":38100.0,"call_gex_1pct":12982723.961171629,"put_gex_1pct":-8524384.569682816,"net_gex_1pct":4458339.391488813,"gross_gex_1pct":21507108.530854445,"call_oi":504,"put_oi":103},{"strike":38150.0,"call_gex_1pct":3734994.8781345827,"put_gex_1pct":-2825699.6828423026,"net_gex_1pct":909295.19529228,"gross_gex_1pct":6560694.560976885,"call_oi":159,"put_oi":35},{"strike":38200.0,"call_gex_1pct":33693426.41234237,"put_gex_1pct":-10716303.62599263,"net_gex_1pct":22977122.78634974,"gross_gex_1pct":44409730.038334996,"call_oi":1611,"put_oi":136},{"strike":38250.0,"call_gex_1pct":6290900.250427442,"put_gex_1pct":-1846600.4935788852,"net_gex_1pct":4444299.756848557,"gross_gex_1pct":8137500.744006326,"call_oi":336,"put_oi":24},{"strike":38300.0,"call_gex_1pct":17885664.751050156,"put_gex_1pct":-6389040.897302342,"net_gex_1pct":11496623.853747815,"gross_gex_1pct":24274705.648352496,"call_oi":1032,"put_oi":85},{"strike":38350.0,"call_gex_1pct":2898048.8670867383,"put_gex_1pct":-2277326.730373464,"net_gex_1pct":620722.1367132743,"gross_gex_1pct":5175375.597460203,"call_oi":196,"put_oi":31},{"strike":38400.0,"call_gex_1pct":20748575.785997745,"put_gex_1pct":-7757451.184907578,"net_gex_1pct":12991124.601090167,"gross_gex_1pct":28506026.970905323,"call_oi":1494,"put_oi":108},{"strike":38450.0,"call_gex_1pct":1772173.9456616598,"put_gex_1pct":-2178043.9531369517,"net_gex_1pct":-405870.00747529184,"gross_gex_1pct":3950217.8987986115,"call_oi":136,"put_oi":31},{"strike":38500.0,"call_gex_1pct":19267940.61524639,"put_gex_1pct":-55070465.724085495,"net_gex_1pct":-35802525.10883911,"gross_gex_1pct":74338406.33933188,"call_oi":1695,"put_oi":801},{"strike":38550.0,"call_gex_1pct":1317019.6847258515,"put_gex_1pct":-1682570.002995983,"net_gex_1pct":-365550.3182701315,"gross_gex_1pct":2999589.6877218345,"call_oi":136,"put_oi":25},{"strike":38600.0,"call_gex_1pct":10884651.209655164,"put_gex_1pct":-6986277.046867897,"net_gex_1pct":3898374.162787267,"gross_gex_1pct":17870928.25652306,"call_oi":1160,"put_oi":106},{"strike":38650.0,"call_gex_1pct":1437439.2829037234,"put_gex_1pct":-8199832.061903253,"net_gex_1pct":-6762392.77899953,"gross_gex_1pct":9637271.344806977,"call_oi":158,"put_oi":127},{"strike":38700.0,"call_gex_1pct":9064442.243538022,"put_gex_1pct":-4365771.295161929,"net_gex_1pct":4698670.948376093,"gross_gex_1pct":13430213.538699951,"call_oi":1027,"put_oi":69},{"strike":38750.0,"call_gex_1pct":1181196.5307483005,"put_gex_1pct":-372150.20989865455,"net_gex_1pct":809046.3208496459,"gross_gex_1pct":1553346.740646955,"call_oi":145,"put_oi":6},{"strike":38800.0,"call_gex_1pct":4004896.257761801,"put_gex_1pct":-30228623.15724098,"net_gex_1pct":-26223726.899479177,"gross_gex_1pct":34233519.41500278,"call_oi":535,"put_oi":497},{"strike":38850.0,"call_gex_1pct":967360.531999798,"put_gex_1pct":-1372208.7619877753,"net_gex_1pct":-404848.2299879773,"gross_gex_1pct":2339569.293987573,"call_oi":133,"put_oi":23},{"strike":38900.0,"call_gex_1pct":6983578.602268729,"put_gex_1pct":-14049639.279426193,"net_gex_1pct":-7066060.6771574635,"gross_gex_1pct":21033217.88169492,"call_oi":1050,"put_oi":240},{"strike":38950.0,"call_gex_1pct":1129788.761753458,"put_gex_1pct":-1896079.9511460457,"net_gex_1pct":-766291.1893925876,"gross_gex_1pct":3025868.7128995038,"call_oi":187,"put_oi":33},{"strike":39000.0,"call_gex_1pct":17187699.471262664,"put_gex_1pct":-40276623.71416988,"net_gex_1pct":-23088924.24290722,"gross_gex_1pct":57464323.185432546,"call_oi":2924,"put_oi":714},{"strike":39050.0,"call_gex_1pct":1605297.4305353092,"put_gex_1pct":-720161.7457598242,"net_gex_1pct":885135.6847754851,"gross_gex_1pct":2325459.1762951333,"call_oi":331,"put_oi":13},{"strike":39100.0,"call_gex_1pct":3791839.611169674,"put_gex_1pct":-5060782.967208376,"net_gex_1pct":-1268943.3560387022,"gross_gex_1pct":8852622.57837805,"call_oi":803,"put_oi":93},{"strike":39150.0,"call_gex_1pct":1301735.7485505615,"put_gex_1pct":-1443641.889140873,"net_gex_1pct":-141906.1405903115,"gross_gex_1pct":2745377.6376914345,"call_oi":283,"put_oi":27},{"strike":39200.0,"call_gex_1pct":2595408.7617532634,"put_gex_1pct":-3310601.3668205007,"net_gex_1pct":-715192.6050672373,"gross_gex_1pct":5906010.128573764,"call_oi":579,"put_oi":63},{"strike":39250.0,"call_gex_1pct":1110029.6663820911,"put_gex_1pct":-878198.1432447614,"net_gex_1pct":231831.52313732973,"gross_gex_1pct":1988227.8096268526,"call_oi":254,"put_oi":17},{"strike":39300.0,"call_gex_1pct":4871895.231025141,"put_gex_1pct":-5231928.037852226,"net_gex_1pct":-360032.8068270851,"gross_gex_1pct":10103823.268877367,"call_oi":1143,"put_oi":103},{"strike":39350.0,"call_gex_1pct":1372518.4810864266,"put_gex_1pct":-1248953.791081689,"net_gex_1pct":123564.69000473758,"gross_gex_1pct":2621472.2721681157,"call_oi":366,"put_oi":25},{"strike":39400.0,"call_gex_1pct":2283110.2571117477,"put_gex_1pct":-2653872.9686664836,"net_gex_1pct":-370762.7115547359,"gross_gex_1pct":4936983.225778231,"call_oi":706,"put_oi":54},{"strike":39450.0,"call_gex_1pct":243092.62151760855,"put_gex_1pct":-193429.16981163685,"net_gex_1pct":49663.4517059717,"gross_gex_1pct":436521.79132924543,"call_oi":77,"put_oi":4},{"strike":39500.0,"call_gex_1pct":3601151.0086961533,"put_gex_1pct":-4568797.668203715,"net_gex_1pct":-967646.6595075619,"gross_gex_1pct":8169948.676899869,"call_oi":1168,"put_oi":96},{"strike":39550.0,"call_gex_1pct":707844.3688343399,"put_gex_1pct":-140543.7007008645,"net_gex_1pct":567300.6681334754,"gross_gex_1pct":848388.0695352044,"call_oi":235,"put_oi":3},{"strike":39600.0,"call_gex_1pct":1489131.8684934708,"put_gex_1pct":-2721385.111950344,"net_gex_1pct":-1232253.243456873,"gross_gex_1pct":4210516.980443815,"call_oi":590,"put_oi":59},{"strike":39650.0,"call_gex_1pct":725340.1282225989,"put_gex_1pct":-45422.60851336066,"net_gex_1pct":679917.5197092383,"gross_gex_1pct":770762.7367359595,"call_oi":294,"put_oi":1},{"strike":39700.0,"call_gex_1pct":1252449.2655852474,"put_gex_1pct":-2013273.383350662,"net_gex_1pct":-760824.1177654145,"gross_gex_1pct":3265722.6489359094,"call_oi":635,"put_oi":45},{"strike":39750.0,"call_gex_1pct":347208.3863250964,"put_gex_1pct":-176299.23892820397,"net_gex_1pct":170909.14739689245,"gross_gex_1pct":523507.6252533004,"call_oi":180,"put_oi":4},{"strike":39800.0,"call_gex_1pct":688775.2949080871,"put_gex_1pct":-5392168.072144048,"net_gex_1pct":-4703392.7772359615,"gross_gex_1pct":6080943.367052135,"call_oi":365,"put_oi":126},{"strike":39850.0,"call_gex_1pct":51160.361581611745,"put_gex_1pct":-126499.25023532803,"net_gex_1pct":-75338.88865371628,"gross_gex_1pct":177659.61181693978,"call_oi":37,"put_oi":3},{"strike":39900.0,"call_gex_1pct":313956.59082474967,"put_gex_1pct":-1329744.7704203532,"net_gex_1pct":-1015788.1795956035,"gross_gex_1pct":1643701.3612451027,"call_oi":232,"put_oi":32},{"strike":39950.0,"call_gex_1pct":144405.71555763466,"put_gex_1pct":-81917.35215296454,"net_gex_1pct":62488.36340467012,"gross_gex_1pct":226323.0677105992,"call_oi":109,"put_oi":2},{"strike":40000.0,"call_gex_1pct":5169943.046516608,"put_gex_1pct":-52128350.43479634,"net_gex_1pct":-46958407.388279736,"gross_gex_1pct":57298293.481312945,"call_oi":3985,"put_oi":1291},{"strike":40050.0,"call_gex_1pct":105476.3846881188,"put_gex_1pct":-278689.20859862835,"net_gex_1pct":-173212.82391050956,"gross_gex_1pct":384165.5932867471,"call_oi":83,"put_oi":7},{"strike":40100.0,"call_gex_1pct":298830.72792685917,"put_gex_1pct":-1727508.0198300735,"net_gex_1pct":-1428677.2919032143,"gross_gex_1pct":2026338.7477569326,"call_oi":240,"put_oi":44},{"strike":40150.0,"call_gex_1pct":73217.75260920216,"put_gex_1pct":-271069.12492084375,"net_gex_1pct":-197851.37231164158,"gross_gex_1pct":344286.8775300459,"call_oi":60,"put_oi":7},{"strike":40200.0,"call_gex_1pct":636413.5046497252,"put_gex_1pct":-4584011.392647135,"net_gex_1pct":-3947597.88799741,"gross_gex_1pct":5220424.89729686,"call_oi":532,"put_oi":120},{"strike":40250.0,"call_gex_1pct":45747.12051884523,"put_gex_1pct":0.0,"net_gex_1pct":45747.12051884523,"gross_gex_1pct":45747.12051884523,"call_oi":39,"put_oi":0},{"strike":40300.0,"call_gex_1pct":251953.77703903997,"put_gex_1pct":-1413222.2949014762,"net_gex_1pct":-1161268.5178624364,"gross_gex_1pct":1665176.0719405161,"call_oi":219,"put_oi":38},{"strike":40350.0,"call_gex_1pct":28216.17045052107,"put_gex_1pct":-110109.6407034203,"net_gex_1pct":-81893.47025289923,"gross_gex_1pct":138325.81115394138,"call_oi":25,"put_oi":3},{"strike":40400.0,"call_gex_1pct":348860.02449684456,"put_gex_1pct":-2499727.015826415,"net_gex_1pct":-2150866.9913295703,"gross_gex_1pct":2848587.0403232593,"call_oi":315,"put_oi":69},{"strike":40450.0,"call_gex_1pct":108698.16286445096,"put_gex_1pct":-178819.05737647176,"net_gex_1pct":-70120.8945120208,"gross_gex_1pct":287517.2202409227,"call_oi":100,"put_oi":5},{"strike":40500.0,"call_gex_1pct":1040411.3462768935,"put_gex_1pct":-4166637.861294963,"net_gex_1pct":-3126226.515018069,"gross_gex_1pct":5207049.207571857,"call_oi":975,"put_oi":118},{"strike":40550.0,"call_gex_1pct":54484.95576651313,"put_gex_1pct":-104602.81885394477,"net_gex_1pct":-50117.863087431644,"gross_gex_1pct":159087.7746204579,"call_oi":52,"put_oi":3},{"strike":40600.0,"call_gex_1pct":222275.82868198585,"put_gex_1pct":-2754785.3242803547,"net_gex_1pct":-2532509.495598369,"gross_gex_1pct":2977061.1529623405,"call_oi":216,"put_oi":80},{"strike":40650.0,"call_gex_1pct":42456.423368654876,"put_gex_1pct":-136047.17200380375,"net_gex_1pct":-93590.74863514886,"gross_gex_1pct":178503.59537245863,"call_oi":42,"put_oi":4},{"strike":40700.0,"call_gex_1pct":110245.57208077177,"put_gex_1pct":-940750.1959279558,"net_gex_1pct":-830504.623847184,"gross_gex_1pct":1050995.7680087276,"call_oi":111,"put_oi":28},{"strike":40750.0,"call_gex_1pct":182519.9643309899,"put_gex_1pct":-165969.0007801283,"net_gex_1pct":16550.963550861605,"gross_gex_1pct":348488.96511111816,"call_oi":187,"put_oi":5},{"strike":40800.0,"call_gex_1pct":640856.0829973108,"put_gex_1pct":-10036261.686867442,"net_gex_1pct":-9395405.603870131,"gross_gex_1pct":10677117.769864753,"call_oi":668,"put_oi":306},{"strike":40850.0,"call_gex_1pct":38669.280221901674,"put_gex_1pct":-259290.12980314586,"net_gex_1pct":-220620.84958124417,"gross_gex_1pct":297959.41002504755,"call_oi":41,"put_oi":8},{"strike":40900.0,"call_gex_1pct":64917.17750408058,"put_gex_1pct":-1057076.1502656674,"net_gex_1pct":-992158.9727615868,"gross_gex_1pct":1121993.327769748,"call_oi":70,"put_oi":33},{"strike":40950.0,"call_gex_1pct":98501.80778018059,"put_gex_1pct":-126648.07532533961,"net_gex_1pct":-28146.26754515902,"gross_gex_1pct":225149.88310552022,"call_oi":108,"put_oi":4},{"strike":41000.0,"call_gex_1pct":1716216.7914245918,"put_gex_1pct":-20344509.81447456,"net_gex_1pct":-18628293.02304997,"gross_gex_1pct":22060726.60589915,"call_oi":1913,"put_oi":650},{"strike":41050.0,"call_gex_1pct":28243.608692074613,"put_gex_1pct":-123776.2254268223,"net_gex_1pct":-95532.61673474769,"gross_gex_1pct":152019.83411889692,"call_oi":32,"put_oi":4},{"strike":41100.0,"call_gex_1pct":301361.3027853854,"put_gex_1pct":-642520.7061600604,"net_gex_1pct":-341159.40337467496,"gross_gex_1pct":943882.0089454458,"call_oi":347,"put_oi":21},{"strike":41150.0,"call_gex_1pct":56410.90104541464,"put_gex_1pct":0.0,"net_gex_1pct":56410.90104541464,"gross_gex_1pct":56410.90104541464,"call_oi":66,"put_oi":0},{"strike":41200.0,"call_gex_1pct":330631.7781038284,"put_gex_1pct":-2453585.1291643735,"net_gex_1pct":-2122953.351060545,"gross_gex_1pct":2784216.907268202,"call_oi":393,"put_oi":82},{"strike":41250.0,"call_gex_1pct":43896.64267985964,"put_gex_1pct":-88784.2126655156,"net_gex_1pct":-44887.569985655966,"gross_gex_1pct":132680.85534537525,"call_oi":53,"put_oi":3},{"strike":41300.0,"call_gex_1pct":128850.17483308785,"put_gex_1pct":-2137019.5987114217,"net_gex_1pct":-2008169.4238783338,"gross_gex_1pct":2265869.7735445094,"call_oi":158,"put_oi":73},{"strike":41350.0,"call_gex_1pct":29714.60185963556,"put_gex_1pct":-57920.188037628046,"net_gex_1pct":-28205.586177992485,"gross_gex_1pct":87634.7898972636,"call_oi":37,"put_oi":2},{"strike":41400.0,"call_gex_1pct":78308.72419090521,"put_gex_1pct":-1203388.907504033,"net_gex_1pct":-1125080.1833131278,"gross_gex_1pct":1281697.6316949383,"call_oi":99,"put_oi":42},{"strike":41450.0,"call_gex_1pct":20259.1077818934,"put_gex_1pct":0.0,"net_gex_1pct":20259.1077818934,"gross_gex_1pct":20259.1077818934,"call_oi":26,"put_oi":0},{"strike":41500.0,"call_gex_1pct":703967.0886553753,"put_gex_1pct":-2047941.0225074927,"net_gex_1pct":-1343973.9338521175,"gross_gex_1pct":2751908.111162868,"call_oi":917,"put_oi":73},{"strike":41550.0,"call_gex_1pct":20424.230353533418,"put_gex_1pct":-555270.1238925953,"net_gex_1pct":-534845.8935390619,"gross_gex_1pct":575694.3542461287,"call_oi":27,"put_oi":20},{"strike":41600.0,"call_gex_1pct":164753.57317348645,"put_gex_1pct":-1511319.7228576883,"net_gex_1pct":-1346566.149684202,"gross_gex_1pct":1676073.2960311747,"call_oi":221,"put_oi":55},{"strike":41650.0,"call_gex_1pct":27922.056446090337,"put_gex_1pct":0.0,"net_gex_1pct":27922.056446090337,"gross_gex_1pct":27922.056446090337,"call_oi":38,"put_oi":0},{"strike":41700.0,"call_gex_1pct":101408.08769839004,"put_gex_1pct":-1238529.7687567447,"net_gex_1pct":-1137121.6810583547,"gross_gex_1pct":1339937.8564551347,"call_oi":140,"put_oi":46},{"strike":41750.0,"call_gex_1pct":62844.379822851784,"put_gex_1pct":0.0,"net_gex_1pct":62844.379822851784,"gross_gex_1pct":62844.379822851784,"call_oi":88,"put_oi":0},{"strike":41800.0,"call_gex_1pct":109147.07951821764,"put_gex_1pct":-1213981.9478525617,"net_gex_1pct":-1104834.8683343441,"gross_gex_1pct":1323129.0273707793,"call_oi":155,"put_oi":46},{"strike":41850.0,"call_gex_1pct":9027.69451688898,"put_gex_1pct":-52262.75819689884,"net_gex_1pct":-43235.06368000986,"gross_gex_1pct":61290.45271378782,"call_oi":13,"put_oi":2},{"strike":41900.0,"call_gex_1pct":283558.31122287177,"put_gex_1pct":-5459949.633440456,"net_gex_1pct":-5176391.322217585,"gross_gex_1pct":5743507.944663328,"call_oi":414,"put_oi":211},{"strike":41950.0,"call_gex_1pct":8107.488280108143,"put_gex_1pct":-51252.538230940925,"net_gex_1pct":-43145.049950832785,"gross_gex_1pct":59360.026511049065,"call_oi":12,"put_oi":2},{"strike":42000.0,"call_gex_1pct":1239084.9899667418,"put_gex_1pct":-10177561.93972687,"net_gex_1pct":-8938476.949760128,"gross_gex_1pct":11416646.929693613,"call_oi":1859,"put_oi":401},{"strike":42050.0,"call_gex_1pct":140078.21811754786,"put_gex_1pct":0.0,"net_gex_1pct":140078.21811754786,"gross_gex_1pct":140078.21811754786,"call_oi":213,"put_oi":0},{"strike":42100.0,"call_gex_1pct":338752.572936383,"put_gex_1pct":-2017040.6098773328,"net_gex_1pct":-1678288.0369409497,"gross_gex_1pct":2355793.1828137157,"call_oi":522,"put_oi":81},{"strike":42150.0,"call_gex_1pct":24977.486757976698,"put_gex_1pct":-98674.47264521693,"net_gex_1pct":-73696.98588724023,"gross_gex_1pct":123651.95940319363,"call_oi":39,"put_oi":4},{"strike":42200.0,"call_gex_1pct":334396.66076221305,"put_gex_1pct":-1393052.833218201,"net_gex_1pct":-1058656.172455988,"gross_gex_1pct":1727449.4939804142,"call_oi":529,"put_oi":57},{"strike":42250.0,"call_gex_1pct":36815.413480468625,"put_gex_1pct":-96857.40977359135,"net_gex_1pct":-60041.99629312273,"gross_gex_1pct":133672.82325405997,"call_oi":59,"put_oi":4},{"strike":42300.0,"call_gex_1pct":150925.85669332757,"put_gex_1pct":-10053070.906334685,"net_gex_1pct":-9902145.049641358,"gross_gex_1pct":10203996.763028013,"call_oi":245,"put_oi":419},{"strike":42350.0,"call_gex_1pct":24329.050295254365,"put_gex_1pct":-23775.401072799665,"net_gex_1pct":553.6492224547001,"gross_gex_1pct":48104.451368054026,"call_oi":40,"put_oi":1},{"strike":42400.0,"call_gex_1pct":31831.388195600954,"put_gex_1pct":-730404.5675249873,"net_gex_1pct":-698573.1793293863,"gross_gex_1pct":762235.9557205882,"call_oi":53,"put_oi":31},{"strike":42450.0,"call_gex_1pct":11269.225198649283,"put_gex_1pct":0.0,"net_gex_1pct":11269.225198649283,"gross_gex_1pct":11269.225198649283,"call_oi":19,"put_oi":0},{"strike":42500.0,"call_gex_1pct":1107155.1544836794,"put_gex_1pct":-1458078.2489534125,"net_gex_1pct":-350923.09446973307,"gross_gex_1pct":2565233.403437092,"call_oi":1890,"put_oi":63},{"strike":42550.0,"call_gex_1pct":152178.5445136078,"put_gex_1pct":-45881.11540377107,"net_gex_1pct":106297.42910983672,"gross_gex_1pct":198059.65991737889,"call_oi":263,"put_oi":2},{"strike":42600.0,"call_gex_1pct":206919.45312367548,"put_gex_1pct":-864132.4640047625,"net_gex_1pct":-657213.010881087,"gross_gex_1pct":1071051.917128438,"call_oi":362,"put_oi":38},{"strike":42650.0,"call_gex_1pct":8470.762139319346,"put_gex_1pct":0.0,"net_gex_1pct":8470.762139319346,"gross_gex_1pct":8470.762139319346,"call_oi":15,"put_oi":0},{"strike":42700.0,"call_gex_1pct":77000.14315673416,"put_gex_1pct":-469339.46385725035,"net_gex_1pct":-392339.32070051617,"gross_gex_1pct":546339.6070139845,"call_oi":138,"put_oi":21},{"strike":42750.0,"call_gex_1pct":6616.327697044697,"put_gex_1pct":0.0,"net_gex_1pct":6616.327697044697,"gross_gex_1pct":6616.327697044697,"call_oi":12,"put_oi":0},{"strike":42800.0,"call_gex_1pct":268080.7585782182,"put_gex_1pct":-373507.36319189565,"net_gex_1pct":-105426.60461367742,"gross_gex_1pct":641588.1217701139,"call_oi":492,"put_oi":17},{"strike":42850.0,"call_gex_1pct":10770.50742707881,"put_gex_1pct":0.0,"net_gex_1pct":10770.50742707881,"gross_gex_1pct":10770.50742707881,"call_oi":20,"put_oi":0},{"strike":42900.0,"call_gex_1pct":36728.32576866589,"put_gex_1pct":-518504.2334570487,"net_gex_1pct":-481775.90768838284,"gross_gex_1pct":555232.5592257146,"call_oi":69,"put_oi":24},{"strike":42950.0,"call_gex_1pct":2104.7356563843005,"put_gex_1pct":0.0,"net_gex_1pct":2104.7356563843005,"gross_gex_1pct":2104.7356563843005,"call_oi":4,"put_oi":0},{"strike":43000.0,"call_gex_1pct":1040900.5983425417,"put_gex_1pct":-2762362.353620625,"net_gex_1pct":-1721461.7552780835,"gross_gex_1pct":3803262.9519631667,"call_oi":2001,"put_oi":130},{"strike":43050.0,"call_gex_1pct":61717.244672975095,"put_gex_1pct":0.0,"net_gex_1pct":61717.244672975095,"gross_gex_1pct":61717.244672975095,"call_oi":120,"put_oi":0},{"strike":43100.0,"call_gex_1pct":94080.16768421703,"put_gex_1pct":-459895.1125404331,"net_gex_1pct":-365814.9448562161,"gross_gex_1pct":553975.2802246502,"call_oi":185,"put_oi":22},{"strike":43150.0,"call_gex_1pct":44253.48878660476,"put_gex_1pct":0.0,"net_gex_1pct":44253.48878660476,"gross_gex_1pct":44253.48878660476,"call_oi":88,"put_oi":0},{"strike":43200.0,"call_gex_1pct":62662.939312596296,"put_gex_1pct":-390830.46870331006,"net_gex_1pct":-328167.5293907138,"gross_gex_1pct":453493.40801590635,"call_oi":126,"put_oi":19},{"strike":43250.0,"call_gex_1pct":80175.1099737264,"put_gex_1pct":0.0,"net_gex_1pct":80175.1099737264,"gross_gex_1pct":80175.1099737264,"call_oi":163,"put_oi":0},{"strike":43300.0,"call_gex_1pct":125035.31304326637,"put_gex_1pct":-242947.27620551785,"net_gex_1pct":-117911.96316225147,"gross_gex_1pct":367982.58924878424,"call_oi":257,"put_oi":12},{"strike":43400.0,"call_gex_1pct":100933.70794640422,"put_gex_1pct":-597919.603410835,"net_gex_1pct":-496985.8954644308,"gross_gex_1pct":698853.3113572393,"call_oi":212,"put_oi":30},{"strike":43500.0,"call_gex_1pct":130961.93747612303,"put_gex_1pct":-255122.0555772575,"net_gex_1pct":-124160.11810113447,"gross_gex_1pct":386083.9930533805,"call_oi":281,"put_oi":13},{"strike":43600.0,"call_gex_1pct":52481.82290947205,"put_gex_1pct":-579827.8511582777,"net_gex_1pct":-527346.0282488057,"gross_gex_1pct":632309.6740677498,"call_oi":115,"put_oi":30},{"strike":43700.0,"call_gex_1pct":73309.04387299335,"put_gex_1pct":-304620.25848250114,"net_gex_1pct":-231311.2146095078,"gross_gex_1pct":377929.30235549447,"call_oi":164,"put_oi":16},{"strike":43800.0,"call_gex_1pct":90221.59089799879,"put_gex_1pct":-243853.39295091387,"net_gex_1pct":-153631.8020529151,"gross_gex_1pct":334074.98384891264,"call_oi":206,"put_oi":13},{"strike":43900.0,"call_gex_1pct":87134.96898357115,"put_gex_1pct":-203333.24116869882,"net_gex_1pct":-116198.27218512767,"gross_gex_1pct":290468.21015227,"call_oi":203,"put_oi":11},{"strike":44000.0,"call_gex_1pct":406652.9734641999,"put_gex_1pct":-4627658.074716445,"net_gex_1pct":-4221005.101252245,"gross_gex_1pct":5034311.048180645,"call_oi":1627,"put_oi":254},{"strike":44100.0,"call_gex_1pct":34305.06903593495,"put_gex_1pct":-143684.21306480016,"net_gex_1pct":-109379.14402886521,"gross_gex_1pct":177989.28210073512,"call_oi":140,"put_oi":8},{"strike":44200.0,"call_gex_1pct":30036.551939954083,"put_gex_1pct":-1363575.3018414471,"net_gex_1pct":-1333538.749901493,"gross_gex_1pct":1393611.8537814012,"call_oi":125,"put_oi":77},{"strike":44300.0,"call_gex_1pct":37947.99338968313,"put_gex_1pct":-139708.79308697852,"net_gex_1pct":-101760.79969729538,"gross_gex_1pct":177656.78647666165,"call_oi":161,"put_oi":8},{"strike":44400.0,"call_gex_1pct":58276.93132106152,"put_gex_1pct":-654541.1987853765,"net_gex_1pct":-596264.2674643149,"gross_gex_1pct":712818.1301064381,"call_oi":252,"put_oi":38},{"strike":44500.0,"call_gex_1pct":404885.1379471403,"put_gex_1pct":-118944.31147274749,"net_gex_1pct":285940.82647439284,"gross_gex_1pct":523829.4494198878,"call_oi":1784,"put_oi":7},{"strike":44600.0,"call_gex_1pct":24951.746544524914,"put_gex_1pct":-502956.1536856554,"net_gex_1pct":-478004.4071411305,"gross_gex_1pct":527907.9002301804,"call_oi":112,"put_oi":30},{"strike":44700.0,"call_gex_1pct":8530.924368271884,"put_gex_1pct":-82720.19188192753,"net_gex_1pct":-74189.26751365565,"gross_gex_1pct":91251.11625019941,"call_oi":39,"put_oi":5},{"strike":44800.0,"call_gex_1pct":23200.85669529494,"put_gex_1pct":-195940.10647829517,"net_gex_1pct":-172739.24978300024,"gross_gex_1pct":219140.9631735901,"call_oi":108,"put_oi":12},{"strike":44900.0,"call_gex_1pct":116061.8937480266,"put_gex_1pct":-32235.847695787317,"net_gex_1pct":83826.04605223928,"gross_gex_1pct":148297.74144381392,"call_oi":550,"put_oi":2},{"strike":45000.0,"call_gex_1pct":313280.82161704847,"put_gex_1pct":-2052725.3095922268,"net_gex_1pct":-1739444.4879751783,"gross_gex_1pct":2366006.131209275,"call_oi":1511,"put_oi":129},{"strike":45100.0,"call_gex_1pct":12428.968577991713,"put_gex_1pct":-94273.15702021008,"net_gex_1pct":-81844.18844221838,"gross_gex_1pct":106702.12559820179,"call_oi":61,"put_oi":6},{"strike":45200.0,"call_gex_1pct":8411.663665194517,"put_gex_1pct":-170681.90215982907,"net_gex_1pct":-162270.23849463454,"gross_gex_1pct":179093.5658250236,"call_oi":42,"put_oi":11},{"strike":45300.0,"call_gex_1pct":7088.459960596576,"put_gex_1pct":-245207.51946279954,"net_gex_1pct":-238119.05950220296,"gross_gex_1pct":252295.97942339611,"call_oi":36,"put_oi":16},{"strike":45400.0,"call_gex_1pct":11423.670228906643,"put_gex_1pct":-196804.91419417024,"net_gex_1pct":-185381.2439652636,"gross_gex_1pct":208228.58442307689,"call_oi":59,"put_oi":13},{"strike":45500.0,"call_gex_1pct":26470.264984952955,"put_gex_1pct":-239303.9751277815,"net_gex_1pct":-212833.71014282855,"gross_gex_1pct":265774.2401127345,"call_oi":139,"put_oi":16},{"strike":45600.0,"call_gex_1pct":6744.031485560425,"put_gex_1pct":-118226.44836084616,"net_gex_1pct":-111482.41687528574,"gross_gex_1pct":124970.47984640658,"call_oi":36,"put_oi":8},{"strike":45700.0,"call_gex_1pct":4976.642426835209,"put_gex_1pct":-14604.127704821823,"net_gex_1pct":-9627.485277986614,"gross_gex_1pct":19580.77013165703,"call_oi":27,"put_oi":1},{"strike":45800.0,"call_gex_1pct":11971.607304098066,"put_gex_1pct":-101036.84093873536,"net_gex_1pct":-89065.23363463729,"gross_gex_1pct":113008.44824283343,"call_oi":66,"put_oi":7},{"strike":45900.0,"call_gex_1pct":9105.276967255824,"put_gex_1pct":-42801.90761728099,"net_gex_1pct":-33696.63065002517,"gross_gex_1pct":51907.18458453681,"call_oi":51,"put_oi":3},{"strike":46000.0,"call_gex_1pct":896012.9040048682,"put_gex_1pct":-747533.9151851967,"net_gex_1pct":148478.98881967156,"gross_gex_1pct":1643546.819190065,"call_oi":5098,"put_oi":53},{"strike":46100.0,"call_gex_1pct":7268.262392338291,"put_gex_1pct":-13945.053543372353,"net_gex_1pct":-6676.791151034062,"gross_gex_1pct":21213.31593571064,"call_oi":42,"put_oi":1},{"strike":46200.0,"call_gex_1pct":7668.926967869599,"put_gex_1pct":-41367.34059850544,"net_gex_1pct":-33698.41363063584,"gross_gex_1pct":49036.26756637504,"call_oi":45,"put_oi":3},{"strike":46300.0,"call_gex_1pct":14267.708527054912,"put_gex_1pct":-68182.44334696268,"net_gex_1pct":-53914.73481990777,"gross_gex_1pct":82450.1518740176,"call_oi":85,"put_oi":5},{"strike":46400.0,"call_gex_1pct":11740.264175954873,"put_gex_1pct":-67435.3915411844,"net_gex_1pct":-55695.127365229535,"gross_gex_1pct":79175.65571713928,"call_oi":71,"put_oi":5},{"strike":46500.0,"call_gex_1pct":113066.20688072983,"put_gex_1pct":-13340.785752166685,"net_gex_1pct":99725.42112856315,"gross_gex_1pct":126406.99263289652,"call_oi":694,"put_oi":1},{"strike":46600.0,"call_gex_1pct":18141.529197100062,"put_gex_1pct":-131975.1806238141,"net_gex_1pct":-113833.65142671406,"gross_gex_1pct":150116.70982091417,"call_oi":113,"put_oi":10},{"strike":46700.0,"call_gex_1pct":6645.593748120018,"put_gex_1pct":-26114.37175993675,"net_gex_1pct":-19468.77801181673,"gross_gex_1pct":32759.965508056768,"call_oi":42,"put_oi":2},{"strike":46800.0,"call_gex_1pct":17000.657803145867,"put_gex_1pct":-64598.51628690212,"net_gex_1pct":-47597.85848375625,"gross_gex_1pct":81599.17409004799,"call_oi":109,"put_oi":5},{"strike":46900.0,"call_gex_1pct":14300.174816177181,"put_gex_1pct":-281269.7249839234,"net_gex_1pct":-266969.55016774626,"gross_gex_1pct":295569.8998001006,"call_oi":93,"put_oi":22},{"strike":47000.0,"call_gex_1pct":92484.85922511775,"put_gex_1pct":-670606.8276397807,"net_gex_1pct":-578121.968414663,"gross_gex_1pct":763091.6868648984,"call_oi":610,"put_oi":53},{"strike":47100.0,"call_gex_1pct":1943.6972890911036,"put_gex_1pct":-175329.57626515807,"net_gex_1pct":-173385.87897606698,"gross_gex_1pct":177273.27355424917,"call_oi":13,"put_oi":14},{"strike":47200.0,"call_gex_1pct":8847.935015990333,"put_gex_1pct":-99173.28111605292,"net_gex_1pct":-90325.3461000626,"gross_gex_1pct":108021.21613204325,"call_oi":60,"put_oi":8},{"strike":47300.0,"call_gex_1pct":1891.0335756881293,"put_gex_1pct":-85905.71383798342,"net_gex_1pct":-84014.6802622953,"gross_gex_1pct":87796.74741367155,"call_oi":13,"put_oi":7},{"strike":47400.0,"call_gex_1pct":14350.923133153103,"put_gex_1pct":-48600.90684502139,"net_gex_1pct":-34249.983711868284,"gross_gex_1pct":62951.82997817449,"call_oi":100,"put_oi":4},{"strike":47500.0,"call_gex_1pct":22514.307807658814,"put_gex_1pct":-144366.47640309823,"net_gex_1pct":-121852.16859543942,"gross_gex_1pct":166880.78421075706,"call_oi":159,"put_oi":12},{"strike":47600.0,"call_gex_1pct":8803.19503576106,"put_gex_1pct":0.0,"net_gex_1pct":8803.19503576106,"gross_gex_1pct":8803.19503576106,"call_oi":63,"put_oi":0},{"strike":47700.0,"call_gex_1pct":7860.8334563861745,"put_gex_1pct":0.0,"net_gex_1pct":7860.8334563861745,"gross_gex_1pct":7860.8334563861745,"call_oi":57,"put_oi":0},{"strike":47800.0,"call_gex_1pct":3947.6659634036987,"put_gex_1pct":-128533.23272401287,"net_gex_1pct":-124585.56676060916,"gross_gex_1pct":132480.89868741657,"call_oi":29,"put_oi":11},{"strike":47900.0,"call_gex_1pct":28757.993463330764,"put_gex_1pct":-115738.61651648614,"net_gex_1pct":-86980.62305315537,"gross_gex_1pct":144496.60997981692,"call_oi":214,"put_oi":10},{"strike":48000.0,"call_gex_1pct":104948.56981838585,"put_gex_1pct":-114649.18067736864,"net_gex_1pct":-9700.610858982793,"gross_gex_1pct":219597.75049575447,"call_oi":791,"put_oi":10},{"strike":48100.0,"call_gex_1pct":2882.238282876206,"put_gex_1pct":-113579.5520602552,"net_gex_1pct":-110697.313777379,"gross_gex_1pct":116461.7903431314,"call_oi":22,"put_oi":10},{"strike":48200.0,"call_gex_1pct":11773.532958123724,"put_gex_1pct":-112529.2149796352,"net_gex_1pct":-100755.68202151149,"gross_gex_1pct":124302.74793775892,"call_oi":91,"put_oi":10},{"strike":48300.0,"call_gex_1pct":8433.69229377948,"put_gex_1pct":-111497.67111980855,"net_gex_1pct":-103063.97882602908,"gross_gex_1pct":119931.36341358803,"call_oi":66,"put_oi":10},{"strike":48400.0,"call_gex_1pct":7825.701353436975,"put_gex_1pct":-110484.43881919779,"net_gex_1pct":-102658.73746576082,"gross_gex_1pct":118310.14017263477,"call_oi":62,"put_oi":10},{"strike":48500.0,"call_gex_1pct":166089.4765681675,"put_gex_1pct":-54744.526194736056,"net_gex_1pct":111344.95037343145,"gross_gex_1pct":220834.00276290358,"call_oi":1332,"put_oi":5},{"strike":48600.0,"call_gex_1pct":5174.176565511155,"put_gex_1pct":-54255.53073375602,"net_gex_1pct":-49081.35416824487,"gross_gex_1pct":59429.707299267175,"call_oi":42,"put_oi":5},{"strike":48700.0,"call_gex_1pct":3895.3184844516436,"put_gex_1pct":-75285.02127886222,"net_gex_1pct":-71389.70279441058,"gross_gex_1pct":79180.33976331385,"call_oi":32,"put_oi":7},{"strike":48800.0,"call_gex_1pct":7458.164215836267,"put_gex_1pct":0.0,"net_gex_1pct":7458.164215836267,"gross_gex_1pct":7458.164215836267,"call_oi":62,"put_oi":0},{"strike":48900.0,"call_gex_1pct":1545.5260991392602,"put_gex_1pct":-73974.02266888211,"net_gex_1pct":-72428.49656974286,"gross_gex_1pct":75519.54876802137,"call_oi":13,"put_oi":7},{"strike":49000.0,"call_gex_1pct":323149.27235863317,"put_gex_1pct":-251434.91575701424,"net_gex_1pct":71714.35660161893,"gross_gex_1pct":574584.1881156474,"call_oi":2750,"put_oi":24},{"strike":49100.0,"call_gex_1pct":1277.746572164038,"put_gex_1pct":-10386.727419058494,"net_gex_1pct":-9108.980846894456,"gross_gex_1pct":11664.473991222532,"call_oi":11,"put_oi":1},{"strike":49200.0,"call_gex_1pct":4823.09976258037,"put_gex_1pct":-10298.498271946013,"net_gex_1pct":-5475.398509365643,"gross_gex_1pct":15121.598034526383,"call_oi":42,"put_oi":1},{"strike":49300.0,"call_gex_1pct":1135.3886837498046,"put_gex_1pct":0.0,"net_gex_1pct":1135.3886837498046,"gross_gex_1pct":1135.3886837498046,"call_oi":10,"put_oi":0},{"strike":49400.0,"call_gex_1pct":3143.4910832286446,"put_gex_1pct":-81011.13864130207,"net_gex_1pct":-77867.64755807343,"gross_gex_1pct":84154.6297245307,"call_oi":28,"put_oi":8},{"strike":49500.0,"call_gex_1pct":5884.114314378854,"put_gex_1pct":0.0,"net_gex_1pct":5884.114314378854,"gross_gex_1pct":5884.114314378854,"call_oi":53,"put_oi":0},{"strike":49600.0,"call_gex_1pct":1866.5771509830292,"put_gex_1pct":-9959.86303574389,"net_gex_1pct":-8093.285884760861,"gross_gex_1pct":11826.440186726919,"call_oi":17,"put_oi":1},{"strike":49700.0,"call_gex_1pct":2063.395902192864,"put_gex_1pct":0.0,"net_gex_1pct":2063.395902192864,"gross_gex_1pct":2063.395902192864,"call_oi":19,"put_oi":0},{"strike":49800.0,"call_gex_1pct":10205.259501953893,"put_gex_1pct":-33305621.284064762,"net_gex_1pct":-33295416.02456281,"gross_gex_1pct":33315826.543566715,"call_oi":95,"put_oi":3399},{"strike":49900.0,"call_gex_1pct":13921.376689427754,"put_gex_1pct":0.0,"net_gex_1pct":13921.376689427754,"gross_gex_1pct":13921.376689427754,"call_oi":131,"put_oi":0},{"strike":50000.0,"call_gex_1pct":290180.8814094856,"put_gex_1pct":-1475305.5314446047,"net_gex_1pct":-1185124.6500351191,"gross_gex_1pct":1765486.4128540903,"call_oi":2760,"put_oi":153},{"strike":50100.0,"call_gex_1pct":5409.407521193606,"put_gex_1pct":0.0,"net_gex_1pct":5409.407521193606,"gross_gex_1pct":5409.407521193606,"call_oi":52,"put_oi":0},{"strike":50200.0,"call_gex_1pct":1646.9873039542738,"put_gex_1pct":-18982.471430173446,"net_gex_1pct":-17335.484126219173,"gross_gex_1pct":20629.45873412772,"call_oi":16,"put_oi":2},{"strike":50300.0,"call_gex_1pct":3972.789155669335,"put_gex_1pct":0.0,"net_gex_1pct":3972.789155669335,"gross_gex_1pct":3972.789155669335,"call_oi":39,"put_oi":0},{"strike":50400.0,"call_gex_1pct":5242.411356778271,"put_gex_1pct":-46722.92904644177,"net_gex_1pct":-41480.5176896635,"gross_gex_1pct":51965.34040322004,"call_oi":52,"put_oi":5},{"strike":50500.0,"call_gex_1pct":10676.87250887431,"put_gex_1pct":-9272.934920652706,"net_gex_1pct":1403.9375882216045,"gross_gex_1pct":19949.807429527016,"call_oi":107,"put_oi":1},{"strike":50600.0,"call_gex_1pct":1975.4133328201758,"put_gex_1pct":-18404.735051545293,"net_gex_1pct":-16429.321718725118,"gross_gex_1pct":20380.148384365468,"call_oi":20,"put_oi":2},{"strike":50700.0,"call_gex_1pct":2053.287052916743,"put_gex_1pct":0.0,"net_gex_1pct":2053.287052916743,"gross_gex_1pct":2053.287052916743,"call_oi":21,"put_oi":0},{"strike":50800.0,"call_gex_1pct":1258.3756706952588,"put_gex_1pct":0.0,"net_gex_1pct":1258.3756706952588,"gross_gex_1pct":1258.3756706952588,"call_oi":13,"put_oi":0},{"strike":50900.0,"call_gex_1pct":2108.433708395161,"put_gex_1pct":0.0,"net_gex_1pct":2108.433708395161,"gross_gex_1pct":2108.433708395161,"call_oi":22,"put_oi":0},{"strike":51000.0,"call_gex_1pct":13475.01260981278,"put_gex_1pct":-26791.415273921684,"net_gex_1pct":-13316.402664108904,"gross_gex_1pct":40266.42788373446,"call_oi":142,"put_oi":3},{"strike":51100.0,"call_gex_1pct":1221.576176108635,"put_gex_1pct":0.0,"net_gex_1pct":1221.576176108635,"gross_gex_1pct":1221.576176108635,"call_oi":13,"put_oi":0},{"strike":51200.0,"call_gex_1pct":1209.7322908739875,"put_gex_1pct":0.0,"net_gex_1pct":1209.7322908739875,"gross_gex_1pct":1209.7322908739875,"call_oi":13,"put_oi":0},{"strike":51300.0,"call_gex_1pct":921.6086757715408,"put_gex_1pct":0.0,"net_gex_1pct":921.6086757715408,"gross_gex_1pct":921.6086757715408,"call_oi":10,"put_oi":0},{"strike":51400.0,"call_gex_1pct":2373.2966197840437,"put_gex_1pct":0.0,"net_gex_1pct":2373.2966197840437,"gross_gex_1pct":2373.2966197840437,"call_oi":26,"put_oi":0},{"strike":51500.0,"call_gex_1pct":2893.2891123710137,"put_gex_1pct":0.0,"net_gex_1pct":2893.2891123710137,"gross_gex_1pct":2893.2891123710137,"call_oi":32,"put_oi":0},{"strike":51600.0,"call_gex_1pct":806.0800930624528,"put_gex_1pct":0.0,"net_gex_1pct":806.0800930624528,"gross_gex_1pct":806.0800930624528,"call_oi":9,"put_oi":0},{"strike":51700.0,"call_gex_1pct":3549.112412766628,"put_gex_1pct":0.0,"net_gex_1pct":3549.112412766628,"gross_gex_1pct":3549.112412766628,"call_oi":40,"put_oi":0},{"strike":51800.0,"call_gex_1pct":1670.1954264845497,"put_gex_1pct":0.0,"net_gex_1pct":1670.1954264845497,"gross_gex_1pct":1670.1954264845497,"call_oi":19,"put_oi":0},{"strike":51900.0,"call_gex_1pct":609.670403599654,"put_gex_1pct":0.0,"net_gex_1pct":609.670403599654,"gross_gex_1pct":609.670403599654,"call_oi":7,"put_oi":0},{"strike":52000.0,"call_gex_1pct":92685.93035428012,"put_gex_1pct":-8316.118630714835,"net_gex_1pct":84369.81172356529,"gross_gex_1pct":101002.04898499495,"call_oi":1074,"put_oi":1},{"strike":52100.0,"call_gex_1pct":2052.3996616187605,"put_gex_1pct":0.0,"net_gex_1pct":2052.3996616187605,"gross_gex_1pct":2052.3996616187605,"call_oi":24,"put_oi":0},{"strike":52200.0,"call_gex_1pct":847.4619069516608,"put_gex_1pct":0.0,"net_gex_1pct":847.4619069516608,"gross_gex_1pct":847.4619069516608,"call_oi":10,"put_oi":0},{"strike":52300.0,"call_gex_1pct":1175.8331138598387,"put_gex_1pct":0.0,"net_gex_1pct":1175.8331138598387,"gross_gex_1pct":1175.8331138598387,"call_oi":14,"put_oi":0},{"strike":52400.0,"call_gex_1pct":4078.8601323778717,"put_gex_1pct":0.0,"net_gex_1pct":4078.8601323778717,"gross_gex_1pct":4078.8601323778717,"call_oi":49,"put_oi":0},{"strike":52500.0,"call_gex_1pct":22194.60216677748,"put_gex_1pct":0.0,"net_gex_1pct":22194.60216677748,"gross_gex_1pct":22194.60216677748,"call_oi":269,"put_oi":0},{"strike":52600.0,"call_gex_1pct":3925.68638317691,"put_gex_1pct":0.0,"net_gex_1pct":3925.68638317691,"gross_gex_1pct":3925.68638317691,"call_oi":48,"put_oi":0},{"strike":52700.0,"call_gex_1pct":3729.3922819506583,"put_gex_1pct":0.0,"net_gex_1pct":3729.3922819506583,"gross_gex_1pct":3729.3922819506583,"call_oi":46,"put_oi":0},{"strike":52800.0,"call_gex_1pct":3616.8032549169016,"put_gex_1pct":0.0,"net_gex_1pct":3616.8032549169016,"gross_gex_1pct":3616.8032549169016,"call_oi":45,"put_oi":0},{"strike":52900.0,"call_gex_1pct":3346.722754185549,"put_gex_1pct":0.0,"net_gex_1pct":3346.722754185549,"gross_gex_1pct":3346.722754185549,"call_oi":42,"put_oi":0},{"strike":53000.0,"call_gex_1pct":106656.64341787998,"put_gex_1pct":0.0,"net_gex_1pct":106656.64341787998,"gross_gex_1pct":106656.64341787998,"call_oi":1350,"put_oi":0},{"strike":53100.0,"call_gex_1pct":2741.771107825712,"put_gex_1pct":0.0,"net_gex_1pct":2741.771107825712,"gross_gex_1pct":2741.771107825712,"call_oi":35,"put_oi":0},{"strike":53200.0,"call_gex_1pct":4427.637111348592,"put_gex_1pct":0.0,"net_gex_1pct":4427.637111348592,"gross_gex_1pct":4427.637111348592,"call_oi":57,"put_oi":0},{"strike":53300.0,"call_gex_1pct":1155.4393062730448,"put_gex_1pct":0.0,"net_gex_1pct":1155.4393062730448,"gross_gex_1pct":1155.4393062730448,"call_oi":15,"put_oi":0},{"strike":53400.0,"call_gex_1pct":1069.4661343028095,"put_gex_1pct":0.0,"net_gex_1pct":1069.4661343028095,"gross_gex_1pct":1069.4661343028095,"call_oi":14,"put_oi":0},{"strike":53500.0,"call_gex_1pct":1363.699702483796,"put_gex_1pct":0.0,"net_gex_1pct":1363.699702483796,"gross_gex_1pct":1363.699702483796,"call_oi":18,"put_oi":0},{"strike":53600.0,"call_gex_1pct":976.8337672976709,"put_gex_1pct":0.0,"net_gex_1pct":976.8337672976709,"gross_gex_1pct":976.8337672976709,"call_oi":13,"put_oi":0},{"strike":53700.0,"call_gex_1pct":745.3013937405323,"put_gex_1pct":0.0,"net_gex_1pct":745.3013937405323,"gross_gex_1pct":745.3013937405323,"call_oi":10,"put_oi":0},{"strike":53800.0,"call_gex_1pct":961.0659315515451,"put_gex_1pct":0.0,"net_gex_1pct":961.0659315515451,"gross_gex_1pct":961.0659315515451,"call_oi":13,"put_oi":0},{"strike":53900.0,"call_gex_1pct":733.3490447939668,"put_gex_1pct":0.0,"net_gex_1pct":733.3490447939668,"gross_gex_1pct":733.3490447939668,"call_oi":10,"put_oi":0},{"strike":54000.0,"call_gex_1pct":26772.084505868006,"put_gex_1pct":0.0,"net_gex_1pct":26772.084505868006,"gross_gex_1pct":26772.084505868006,"call_oi":368,"put_oi":0},{"strike":54100.0,"call_gex_1pct":577.3916096112151,"put_gex_1pct":0.0,"net_gex_1pct":577.3916096112151,"gross_gex_1pct":577.3916096112151,"call_oi":8,"put_oi":0},{"strike":54200.0,"call_gex_1pct":1217.300313143122,"put_gex_1pct":0.0,"net_gex_1pct":1217.300313143122,"gross_gex_1pct":1217.300313143122,"call_oi":17,"put_oi":0},{"strike":54300.0,"call_gex_1pct":213.13774274097455,"put_gex_1pct":0.0,"net_gex_1pct":213.13774274097455,"gross_gex_1pct":213.13774274097455,"call_oi":3,"put_oi":0},{"strike":54400.0,"call_gex_1pct":493.4568218522826,"put_gex_1pct":0.0,"net_gex_1pct":493.4568218522826,"gross_gex_1pct":493.4568218522826,"call_oi":7,"put_oi":0},{"strike":54500.0,"call_gex_1pct":909.3434639128058,"put_gex_1pct":0.0,"net_gex_1pct":909.3434639128058,"gross_gex_1pct":909.3434639128058,"call_oi":13,"put_oi":0},{"strike":54600.0,"call_gex_1pct":694.1275886790798,"put_gex_1pct":0.0,"net_gex_1pct":694.1275886790798,"gross_gex_1pct":694.1275886790798,"call_oi":10,"put_oi":0},{"strike":54700.0,"call_gex_1pct":206.65040537098972,"put_gex_1pct":0.0,"net_gex_1pct":206.65040537098972,"gross_gex_1pct":206.65040537098972,"call_oi":3,"put_oi":0},{"strike":54800.0,"call_gex_1pct":205.08444450217561,"put_gex_1pct":0.0,"net_gex_1pct":205.08444450217561,"gross_gex_1pct":205.08444450217561,"call_oi":3,"put_oi":0},{"strike":54900.0,"call_gex_1pct":271.38662835127553,"put_gex_1pct":0.0,"net_gex_1pct":271.38662835127553,"gross_gex_1pct":271.38662835127553,"call_oi":4,"put_oi":0},{"strike":55000.0,"call_gex_1pct":13265.754980989006,"put_gex_1pct":0.0,"net_gex_1pct":13265.754980989006,"gross_gex_1pct":13265.754980989006,"call_oi":197,"put_oi":0},{"strike":55100.0,"call_gex_1pct":668.3794946683427,"put_gex_1pct":0.0,"net_gex_1pct":668.3794946683427,"gross_gex_1pct":668.3794946683427,"call_oi":10,"put_oi":0},{"strike":55200.0,"call_gex_1pct":265.37520541363966,"put_gex_1pct":0.0,"net_gex_1pct":265.37520541363966,"gross_gex_1pct":265.37520541363966,"call_oi":4,"put_oi":0},{"strike":55300.0,"call_gex_1pct":658.5628577831803,"put_gex_1pct":0.0,"net_gex_1pct":658.5628577831803,"gross_gex_1pct":658.5628577831803,"call_oi":10,"put_oi":0},{"strike":55400.0,"call_gex_1pct":980.629172436327,"put_gex_1pct":0.0,"net_gex_1pct":980.629172436327,"gross_gex_1pct":980.629172436327,"call_oi":15,"put_oi":0},{"strike":55500.0,"call_gex_1pct":454.30459837969744,"put_gex_1pct":0.0,"net_gex_1pct":454.30459837969744,"gross_gex_1pct":454.30459837969744,"call_oi":7,"put_oi":0},{"strike":55600.0,"call_gex_1pct":386.5938199596109,"put_gex_1pct":0.0,"net_gex_1pct":386.5938199596109,"gross_gex_1pct":386.5938199596109,"call_oi":6,"put_oi":0},{"strike":55700.0,"call_gex_1pct":191.9103045846483,"put_gex_1pct":0.0,"net_gex_1pct":191.9103045846483,"gross_gex_1pct":191.9103045846483,"call_oi":3,"put_oi":0},{"strike":55800.0,"call_gex_1pct":889.1951371235974,"put_gex_1pct":0.0,"net_gex_1pct":889.1951371235974,"gross_gex_1pct":889.1951371235974,"call_oi":14,"put_oi":0},{"strike":55900.0,"call_gex_1pct":1009.0192535084152,"put_gex_1pct":0.0,"net_gex_1pct":1009.0192535084152,"gross_gex_1pct":1009.0192535084152,"call_oi":16,"put_oi":0},{"strike":56000.0,"call_gex_1pct":1690.7207909722615,"put_gex_1pct":0.0,"net_gex_1pct":1690.7207909722615,"gross_gex_1pct":1690.7207909722615,"call_oi":27,"put_oi":0},{"strike":56100.0,"call_gex_1pct":248.72235434187965,"put_gex_1pct":0.0,"net_gex_1pct":248.72235434187965,"gross_gex_1pct":248.72235434187965,"call_oi":4,"put_oi":0},{"strike":56200.0,"call_gex_1pct":308.73750233695637,"put_gex_1pct":0.0,"net_gex_1pct":308.73750233695637,"gross_gex_1pct":308.73750233695637,"call_oi":5,"put_oi":0},{"strike":56400.0,"call_gex_1pct":60.897759672495894,"put_gex_1pct":0.0,"net_gex_1pct":60.897759672495894,"gross_gex_1pct":60.897759672495894,"call_oi":1,"put_oi":0},{"strike":56500.0,"call_gex_1pct":12519.548915451243,"put_gex_1pct":0.0,"net_gex_1pct":12519.548915451243,"gross_gex_1pct":12519.548915451243,"call_oi":207,"put_oi":0},{"strike":56600.0,"call_gex_1pct":13695.79779930964,"put_gex_1pct":0.0,"net_gex_1pct":13695.79779930964,"gross_gex_1pct":13695.79779930964,"call_oi":228,"put_oi":0},{"strike":56700.0,"call_gex_1pct":11992.221952120863,"put_gex_1pct":0.0,"net_gex_1pct":11992.221952120863,"gross_gex_1pct":11992.221952120863,"call_oi":201,"put_oi":0},{"strike":56800.0,"call_gex_1pct":23763.79913826331,"put_gex_1pct":0.0,"net_gex_1pct":23763.79913826331,"gross_gex_1pct":23763.79913826331,"call_oi":401,"put_oi":0},{"strike":56900.0,"call_gex_1pct":11831.834246729893,"put_gex_1pct":0.0,"net_gex_1pct":11831.834246729893,"gross_gex_1pct":11831.834246729893,"call_oi":201,"put_oi":0},{"strike":57000.0,"call_gex_1pct":32686.528616946864,"put_gex_1pct":0.0,"net_gex_1pct":32686.528616946864,"gross_gex_1pct":32686.528616946864,"call_oi":559,"put_oi":0},{"strike":57100.0,"call_gex_1pct":26196.953911725,"put_gex_1pct":0.0,"net_gex_1pct":26196.953911725,"gross_gex_1pct":26196.953911725,"call_oi":451,"put_oi":0},{"strike":57200.0,"call_gex_1pct":29659.97382127966,"put_gex_1pct":-754477.1325205677,"net_gex_1pct":-724817.158699288,"gross_gex_1pct":784137.1063418475,"call_oi":514,"put_oi":123},{"strike":57300.0,"call_gex_1pct":27516.81988125026,"put_gex_1pct":0.0,"net_gex_1pct":27516.81988125026,"gross_gex_1pct":27516.81988125026,"call_oi":480,"put_oi":0},{"strike":57400.0,"call_gex_1pct":96650.48051851879,"put_gex_1pct":0.0,"net_gex_1pct":96650.48051851879,"gross_gex_1pct":96650.48051851879,"call_oi":1697,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 36,700 | TAIFEX Proxy |
| 對應到期月份 | 202612 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-14→2026-12-15) | -300 | TAIFEX Proxy snapshots (2026-12-14) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 123,616 | 124,136 | -520 | 77,498 | 77,867 | -369 | -151 | TAIFEX Proxy |
| 投信 | 80 | 2,879 | -2,799 | 0 | 0 | +0 | -2,799 | TAIFEX Proxy |
| 自營商 | 83,874 | 91,949 | -8,075 | 36,206 | 36,425 | -219 | -7,856 | TAIFEX Proxy |
| 三大法人合計 | 207,570 | 218,964 | -11,394 | 113,704 | 114,292 | -588 | -10,806 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 15.29 | 15.04 | +0.25 | 6.60 | 6.54 | +0.06 | +0.19 | TAIFEX Proxy |
| 投信 | 0.00 | 0.19 | -0.19 | 0.00 | 0.00 | +0 | -0.19 | TAIFEX Proxy |
| 自營商 | 7.69 | 9.44 | -1.75 | 3.36 | 2.95 | +0.41 | -2.16 | TAIFEX Proxy |
| 三大法人合計 | 22.98 | 24.68 | -1.69 | 9.96 | 9.49 | +0.47 | -2.16 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 59,719 | TAIFEX Proxy |
| 買權空方 OI | 83,647 | TAIFEX Proxy |
| 買權多空淨 OI | -23,928 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-14→2026-12-15) | -11,530 | TAIFEX Proxy snapshots (2026-12-14) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 45,287 | TAIFEX Proxy |
| 賣權空方 OI | 35,542 | TAIFEX Proxy |
| 賣權多空淨 OI | +9,745 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-14→2026-12-15) | -795 | TAIFEX Proxy snapshots (2026-12-14) |
- 資料日期：買權 2026-12-15／賣權 2026-12-15 (TypeOfTraders=0 全部交易人；契約月份 202612)

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | -10,774 | 2026-12-14→2026-12-15 | 前日報告基準 DATA_REPORT_20261214.md（2026-12-14 官方值） |
| 買權前十大 | -11,530 | 2026-12-14→2026-12-15 | TAIFEX Proxy snapshots (2026-12-14) |
| 賣權前十大 | -795 | 2026-12-14→2026-12-15 | TAIFEX Proxy snapshots (2026-12-14) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-15；本次報告產製時間：2026-12-16 08:31:54；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-15`；collection_status `partial`；coverage.complete `false`
- Worker KV Bundle：available `top10opt, fut_trade_night, opt_pos_day`；missing `top10fut, chain, fut_trade_day, walls`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-14`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-14）：日期 `2026-12-14`；collection_status `partial`；coverage.complete `false`
- Worker KV 前日快照：available `top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `top10fut`
- 部分取得欄位 (0)：無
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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-15；估值 1252 檔；8 檔採最近有效收盤價（價格日期 20261209 至 20261215）；Blave 同 T0 交叉驗證 146.6230%；差異 0.041 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；8 檔採最近有效收盤價（價格日期 20261209 至 20261215）。Blave 同 T0 交叉驗證 146.6230%；差異 0.041 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-15 與預期夜盤交易日 2026-12-16 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | -89.8 | -93,429 | -1,467 | -106 | -520 | -369 | 趨勢偏空 | 趨勢偏空 | twse-proxy／TAIFEX Proxy |
| 投信 | -198.7 | +92,265 | -4,810 | +0 | -2,799 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | +5.3 | +375 | +2,548 | -388 | -8,075 | -219 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
