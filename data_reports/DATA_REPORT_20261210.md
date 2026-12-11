# DATA_REPORT_20261210

- 報告日期：`2026-12-11`
- T0 交易日期：`2026-12-10`
- 首次資料產出時間：`2026-12-11 10:40:12`
- 本次更新開始時間：`2026-12-11 10:40:12`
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
| 加權指數 | 38,880.12 | 點 | twse-proxy |
| 開盤 | 39,108.59 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 39,600.83 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 38,738.29 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 38,880.12 | 點 | twse-proxy |
| 漲跌點數 | 246.83 | 點 | twse-proxy |
| 漲跌幅 | +0.64 | % | twse-proxy |
| 成交金額 | 6,063.7 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 853 | twse-proxy |
| 下跌家數 | 145 | twse-proxy |
| 平盤家數 | 74 | twse-proxy |
| 漲停家數 | 22 | twse-proxy |
| 跌停家數 | 0 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 637 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 164 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 74 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 34 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 0 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | -83.0 | 億元 | twse-proxy /institutional |
| 投信 | +18.4 | 億元 | twse-proxy /institutional |
| 自營商 | -4.6 | 億元 | twse-proxy /institutional |
| 三大法人合計 | -69.1 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-10；估值 1252 檔；8 檔採最近有效收盤價（價格日期 20261202 至 20261210）；Blave 同 T0 交叉驗證 161.2770%；差異 0.033 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,676.8 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +49.1 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 224,718 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 11,688 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 161.31 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-10；估值 1252 檔；8 檔採最近有效收盤價（價格日期 20261202 至 20261210）；Blave 同 T0 交叉驗證 161.2770%；差異 0.033 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用上市 TWSE TWT93U 與上櫃 TPEx S47，缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,341,177 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,577,204.296 | 2,006,383.54 | 19,583,587.836 | 張 |
| 借券賣出增減 | -30,295.057 | +4,073.216 | -26,221.841 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261210`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-11T10:40:24+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261210`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-11T10:40:27+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 6,063.7 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,463.9 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 7,527.7 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,046.57 | -211.50 | -2.91 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 23,334.34 | -729.04 | -3.03 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 25,980.12 | -872.32 | -3.25 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 49,148.59 | -1,586.58 | -3.13 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 8,794.94 | -433.19 | -4.69 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 26.23 | 5.50 | +26.53 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 59,814.04 | 459.05 | +0.77 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | Asia/Tokyo | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 韓國KOSPI | ^KS11 | 5,351.09 | 90.21 | +1.71 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | Asia/Seoul | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 香港恆生 | ^HSI | 22,424.43 | -18.86 | -0.08 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 上海綜合 | 000001.SS | 3,652.71 | 17.64 | +0.49 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | Asia/Shanghai | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 深圳成分 | 399001.SZ | 10,795.10 | 127.65 | +1.20 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | Asia/Shanghai | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,026.50 | -237.75 | -3.27 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 25,780.25 | -1,104.00 | -4.11 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 49,086.00 | -1,707.00 | -3.36 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,646.80 | -92.00 | -3.36 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.78 | 0.00 | 10-DEC-26 | 2026-12-11T02:40:34+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.93 | -0.01 | 2026-12-10 | 2026-12-11T02:40:34+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.35 | 0.00 | 10-DEC-26 | 2026-12-11T02:40:34+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.30 | -0.01 | 2026-12-10 | 2026-12-11T02:40:34+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.08 | 0.08 | +0.25 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 105.61 | 0.95 | +0.91 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.61 | 0.51 | +0.32 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,333.50 | 16.40 | +1.25 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 324.26 | -17.17 | -5.03 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 13.06 | -0.57 | -4.18 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 31.22 | -1.76 | -5.34 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 80.28 | -1.73 | -2.11 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,673.20 | -128.60 | -3.38 | 2026-12-10 | 2026-12-11T02:40:32+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 47,003.26 | -3,416.87 | -6.78 | 2026-12-11 | 2026-12-11T02:40:32+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：｜退休宅挑選攻略｜
  - 來源：Yahoo 台股；發布時間：2026-12-09T07:21:08Z；台北時間：2026-12-09 15:21
  - 摘要：當孩子長大搬出家裡，是不是就是換屋的時機？退休宅又要怎麼換比較好呢？當步入退休階段或家中人口減少，面對老舊爬梯公寓與過大閒置空間，「以大換小」換至電梯大樓成為提升晚年生活品質的重要決策。本文就為你整理評估換退休宅的4大關鍵重點，幫助你可以正
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%80%80%E4%BC%91%E5%AE%85%E6%80%8E%E9%BA%BC%E9%81%B8%EF%BC%9F-4-%E5%A4%A7%E8%A9%95%E4%BC%B0%E6%A2%9D%E4%BB%B6%E3%80%81%E5%9D%AA%E6%95%B8%E6%8C%91%E9%81%B8%E8%88%87%E4%BB%A5%E5%A4%A7%E6%8F%9B%E5%B0%8F%E7%AF%80%E7%A8%85%E5%85%A8%E6%94%BB%E7%95%A5%EF%BC%81-072108625.html
- 事件2：聯發科11月營收單月新高 開盤卻大跌逾6%
  - 來源：Yahoo 台股；發布時間：2026-12-11T01:06:00Z；台北時間：2026-12-11 09:06
  - 摘要：【記者蕭文康／台北報導】聯發科（2454）公布11月合併營收715.05億元，月增29.95%、年增52.48%，創下單月歷史新高；累計今年前11月合併營收達5959.22億元，年增9.4%則創同期新高。法人預估，聯發科12月營收僅需達83
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%81%AF%E7%99%BC%E7%A7%9111%E6%9C%88%E7%87%9F%E6%94%B6%E6%9C%88%E5%A2%9E%E9%80%BE52-%E5%89%B5%E5%96%AE%E6%9C%88%E6%96%B0%E9%AB%98-%E4%BB%8A%E9%96%8B%E7%9B%A4%E5%8D%BB%E5%A4%A7%E8%B7%8C%E9%80%BE6-010600552.html
- 事件3：0050價近兩周最低 散戶半小時零股狂掃逾1400萬股
  - 來源：Yahoo 台股；發布時間：2026-12-11T01:50:49Z；台北時間：2026-12-11 09:50
  - 摘要：台積電摔百元，國民ETF「0050」也跟著跳水！0050今（11）日早盤重挫逾5%下探86.45元，一舉創下11月26日以來新低。但散戶完全沒在怕，反而越跌越買，開盤2分鐘整張成交量就衝破2.1萬張，盤中零股更在不到半小時內狂爆逾1,400
  - 原文連結：https://tw.stock.yahoo.com/news/0050%E7%9B%A4%E4%B8%AD%E8%B7%8C%E9%80%BE5%EF%BC%85%E3%80%81%E8%BF%91%E5%85%A9%E5%91%A8%E6%9C%80%E4%BD%8E%EF%BC%81%E6%95%A3%E6%88%B6%E6%B2%92%E5%9C%A8%E6%80%95-%E5%8D%8A%E5%B0%8F%E6%99%82%E9%9B%B6%E8%82%A1%E7%8B%82%E6%8E%83%E9%80%BE1400%E8%90%AC%E8%82%A1-015049993.html
- 事件4：台股崩跌逾2000點 16檔千金股臉綠台達電跌破千元
  - 來源：Yahoo 台股；發布時間：2026-12-11T01:59:55Z；台北時間：2026-12-11 09:59
  - 摘要：AI融資危機浮現，美股四大指數全面重挫，台股今（11）日開盤大跌1,121.27點，加權指數報37,758.85點，盤中跌勢加劇，一度崩跌逾2,000點至36,795.7點，失守3萬7千點大關。電子權值股成為殺盤重心，台積電（2330）、聯
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E5%B4%A9%E9%80%BE2000%E9%BB%9E%EF%BC%81%E8%82%A1%E7%8E%8B%E4%BF%A1%E9%A9%8A%E8%82%A1%E5%90%8E%E5%89%B5%E6%84%8F16%E6%AA%94%E5%8D%83%E9%87%91%E8%82%A1%E8%B7%8C%E5%81%9C-%E5%8F%B0%E9%81%94%E9%9B%BB%E9%87%8D%E6%8C%AB%E9%80%BE9%E6%91%94%E5%87%BA%E5%8D%83%E5%85%83%E4%BF%B1%E6%A8%82%E9%83%A8-015955835.html
- 事件5：黃仁勳再赴閉門聽證會 眾議員批不適任CEO
  - 來源：Yahoo 台股；發布時間：2026-12-10T23:00:41Z；台北時間：2026-12-11 07:00
  - 摘要：[NOWNEWS今日新聞]Nvidia（輝達）執行長黃仁勳再度面臨美國國會強烈質疑，他當地時間週四出席美國眾議院情報委員會的閉門機密聽證會，針對與疑似中國間諜的中國女商人黃樂（AliceHuang）的...
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%B5%B4%E6%83%85%E5%A0%B1%E5%A7%94%E5%93%A1%E6%9C%83%E8%81%BD%E8%AD%89-%E9%BB%83%E4%BB%81%E5%8B%B3%E6%8C%A8%E6%89%B9%E4%B8%8D%E9%81%A9%E4%BB%BBceo-221926551.html
- 事件6：電子五哥11月業績全出爐 和碩月減幅度最大
  - 來源：Yahoo 台股；發布時間：2026-12-10T09:34:36Z；台北時間：2026-12-10 17:34
  - 摘要：電子五哥11月營收全數出爐，五家公司均較去年同期成長，月增表現則呈現三增二減。緯創（3231）以5,608.67億元居冠，單月營收首度突破5,000億元，連續四個月超車廣達（2382）；和碩（4938）則因資訊產品組合改變、消費性電子與通訊
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%9B%BB%E5%AD%90%E4%BA%94%E5%93%A511%E6%9C%88%E7%87%9F%E6%94%B6%E4%B8%80%E8%A1%A8%E7%9C%8B%EF%BC%81%E5%92%8C%E7%A2%A9%E5%87%BA%E8%B2%A8%E9%AB%98%E5%B3%B0%E5%B7%B2%E9%81%8E%E6%9C%88%E6%B8%9B%E8%BF%913%E6%88%90%E5%B9%85%E5%BA%A6%E6%9C%80%E5%A4%A7-093436656.html
- 事件7：Federal Reserve issues FOMC statement
  - 來源：Federal Reserve；發布時間：Wed, 9 Dec 2026 19:00:00 GMT；台北時間：2026-12-10 03:00
  - 摘要：Federal Reserve issues FOMC statement
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm
- 事件8：Federal Reserve Board and Federal Open Market Committee release economic projections from the December 8-9 FOMC meeting
  - 來源：Federal Reserve；發布時間：Wed, 9 Dec 2026 19:00:00 GMT；台北時間：2026-12-10 03:00
  - 摘要：Federal Reserve Board and Federal Open Market Committee release economic projections from the December 8-9 FOMC meeting
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209b.htm
- 事件9：Federal Reserve Board announces approval of application by First Bancorp
  - 來源：Federal Reserve；發布時間：Fri, 4 Dec 2026 21:30:00 GMT；台北時間：2026-12-05 05:30
  - 摘要：Federal Reserve Board announces approval of application by First Bancorp
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/orders20261204a.htm
- 事件10：Here's the inflation breakdown for November 2026 — in one chart
  - 來源：CNBC；發布時間：Thu, 10 Dec 2026 19:05:08 GMT；台北時間：2026-12-11 03:05
  - 摘要：The consumer price index declined in November on the back of lower gasoline prices. However, inflation rose for certain staples like food and electric
  - 原文連結：https://www.cnbc.com/2026/12/10/cpi-inflation-november-2026-in-one-chart.html
- 事件11：Trump says Fed Chairman Warsh ‘doesn’t want to take on the board’
  - 來源：CNBC；發布時間：Thu, 10 Dec 2026 17:06:47 GMT；台北時間：2026-12-11 01:06
  - 摘要：Trump's latest comments on the Fed's interest rate decision show him standing by Chairman Kevin Warsh, even as he hints at new shades of discontent.
  - 原文連結：https://www.cnbc.com/2026/12/10/trump-warsh-fed-board-interest-rates.html
- 事件12：Unemployment cyberattacks disrupt state benefits websites. What jobless workers should know
  - 來源：CNBC；發布時間：Thu, 10 Dec 2026 19:35:59 GMT；台北時間：2026-12-11 03:35
  - 摘要：Cyberattacks have disrupted state unemployment sites. Here’s how to file a claim, protect your benefits and keep your data safe during the outage, exp
  - 原文連結：https://www.cnbc.com/2026/12/10/unemployment-cyberattacks-state-sites.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202612 (日盤成交量最大者)；交易日期：2026-12-10

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 39,638 | 點 | TAIFEX Proxy |
| 最高價 | 39,736 | 點 | TAIFEX Proxy |
| 最低價 | 38,668 | 點 | TAIFEX Proxy |
| 收盤價 | 38,930 | 點 | TAIFEX Proxy |
| 漲跌點數 | +306 | 點 | TAIFEX Proxy |
| 漲跌幅 | +0.79 | % | TAIFEX Proxy |
| 成交量 | 61,374 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 39,736 / 38,668 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 39,017 | 點 | TAIFEX Proxy |
| 最高價 | 39,433 | 點 | TAIFEX Proxy |
| 最低價 | 37,650 | 點 | TAIFEX Proxy |
| 收盤價 | 37,695 | 點 | TAIFEX Proxy |
| 漲跌點數 | -1,273 | 點 | TAIFEX Proxy |
| 漲跌幅 | -3.27 | % | TAIFEX Proxy |
| 成交量 | 55,421 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 39,433 / 37,650 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 9,739 | TAIFEX Proxy |
| 外資空方 OI | 109,740 | TAIFEX Proxy |
| 外資多空淨 OI | -100,001 | TAIFEX Proxy |
| 投信多方 OI | 102,704 | TAIFEX Proxy |
| 投信空方 OI | 3,523 | TAIFEX Proxy |
| 投信多空淨 OI | +99,181 | TAIFEX Proxy |
| 自營商多方 OI | 2,577 | TAIFEX Proxy |
| 自營商空方 OI | 4,864 | TAIFEX Proxy |
| 自營商多空淨 OI | -2,287 | TAIFEX Proxy |
| 三大法人合計多方 OI | 115,020 | TAIFEX Proxy |
| 三大法人合計空方 OI | 118,127 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -3,107 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -2,538 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | +2,293 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -594 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 98,637 | TAIFEX Proxy |
| 前十大交易人空方 OI | 82,491 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +16,146 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-09→2026-12-10) | +376 | TAIFEX Proxy snapshots (2026-12-09) |
- 資料日期：2026-12-10 (TypeOfTraders=0 全部交易人；契約月份 202612)

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 68,993 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 71,533 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -2,540 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 33,654 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 32,048 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +1,606 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -4,146 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | +2,293 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | +2,293 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | -547 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | +100 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -647 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | -794 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | +1,706 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -62.9 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | +131.5 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 38,930 | TAIFEX Proxy |
| 加權指數價格 | 38,880.12 | twse-proxy |
| 台指期與加權指數價差 | +49.88 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.13 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +49.88 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | -1,235 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 38,930 | 37,695 | +1,235 | TAIFEX Proxy |
| 成交量 | 61,374 | 55,421 | +5,953 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-839（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 68,993 | 71,533 | -2,540 | 33,654 | 32,048 | +1,606 | -4,146 | 9,739 | 109,740 | -100,001 | -2,538 | TAIFEX Proxy |
| 投信 | 4,760 | 2,467 | +2,293 | 0 | 0 | +0 | +2,293 | 102,704 | 3,523 | +99,181 | +2,293 | TAIFEX Proxy |
| 自營商 | 3,703 | 4,250 | -547 | 874 | 774 | +100 | -647 | 2,577 | 4,864 | -2,287 | -594 | TAIFEX Proxy |
| 三大法人合計 | 77,456 | 78,250 | -794 | 34,528 | 32,822 | +1,706 | -2,500 | 115,020 | 118,127 | -3,107 | -839 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 98,637 | TAIFEX Proxy |
| 前十大交易人空方 OI | 82,491 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +16,146 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-09→2026-12-10) | +376 | TAIFEX Proxy snapshots (2026-12-09) |

#### 7.4 夜盤劇本分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 47.45% | TAIFEX Proxy |
| 夜盤漲跌點數 | -1,273 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +1,606 | TAIFEX Proxy |
| 劇本分類 | 劇本四 | 規則對應 |
| 劇本條件 | 夜盤下跌＋外資偏多 | 規則對應 |
| 劇本特徵 | 先跌、開低反彈 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-10 | TAIFEX Proxy |
| 到期月份／到期日 | 202612F2 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-11 10:40:12 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 145,209 | TAIFEX Proxy |
| Call 總未平倉量 OI | 72,031 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-09→2026-12-10) | +38,693 | TAIFEX Proxy futures-options-chain 備援（2026-12-09→2026-12-10；快照 chain 缺失） |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 122,896 | TAIFEX Proxy |
| Put 總未平倉量 OI | 28,331 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-09→2026-12-10) | +18,898 | TAIFEX Proxy futures-options-chain 備援（2026-12-09→2026-12-10；快照 chain 缺失） |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.18 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 2.54 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.39 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-09→2026-12-10) | -3.20 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-09→2026-12-10) | 2.22 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 40,198 | TAIFEX Proxy |
| 外資 Call日賣 | 39,923 | TAIFEX Proxy |
| 外資 Call日淨 | +275 | TAIFEX Proxy |
| 外資 Put日買 | 46,786 | TAIFEX Proxy |
| 外資 Put日賣 | 46,896 | TAIFEX Proxy |
| 外資 Put日淨 | -110 | TAIFEX Proxy |
| 外資 Call夜買 | 40,679 | TAIFEX Proxy |
| 外資 Call夜賣 | 43,043 | TAIFEX Proxy |
| 外資 Call夜淨 | -2,364 | TAIFEX Proxy |
| 外資 Put夜買 | 48,962 | TAIFEX Proxy |
| 外資 Put夜賣 | 48,023 | TAIFEX Proxy |
| 外資 Put夜淨 | +939 | TAIFEX Proxy |
| 外資 日盤淨總量 | +385 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +2,639 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | -1,049 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 41,128 | TAIFEX Proxy |
| 自營商 Call日賣 | 39,505 | TAIFEX Proxy |
| 自營商 Call日淨 | +1,623 | TAIFEX Proxy |
| 自營商 Put日買 | 34,751 | TAIFEX Proxy |
| 自營商 Put日賣 | 34,927 | TAIFEX Proxy |
| 自營商 Put日淨 | -176 | TAIFEX Proxy |
| 自營商 Call夜買 | 18,078 | TAIFEX Proxy |
| 自營商 Call夜賣 | 23,422 | TAIFEX Proxy |
| 自營商 Call夜淨 | -5,344 | TAIFEX Proxy |
| 自營商 Put夜買 | 19,738 | TAIFEX Proxy |
| 自營商 Put夜賣 | 22,172 | TAIFEX Proxy |
| 自營商 Put夜淨 | -2,434 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +1,799 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | +6,967 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | +2,258 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 42,000 | 5,908 | TAIFEX Proxy |
| Call OI 第2大履約價 | 43,000 | 5,232 | TAIFEX Proxy |
| Call OI 第3大履約價 | 40,600 | 3,792 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,000 | 5,908 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612F2)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,000 | 5,908 | 8.2% | TAIFEX Proxy |
| C2 | 43,000 | 5,232 | 7.26% | TAIFEX Proxy |
| C3 | 40,600 | 3,792 | 5.26% | TAIFEX Proxy |
| C4 | 40,700 | 3,783 | 5.25% | TAIFEX Proxy |
| C5 | 38,100 | 3,606 | 5.01% | TAIFEX Proxy |
| C6 | 37,900 | 3,601 | 5.0% | TAIFEX Proxy |
| C7 | 38,200 | 2,860 | 3.97% | TAIFEX Proxy |
| C8 | 40,000 | 2,710 | 3.76% | TAIFEX Proxy |
| C9 | 38,900 | 2,592 | 3.6% | TAIFEX Proxy |
| C10 | 39,700 | 2,532 | 3.52% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 37,000 | 2,086 | TAIFEX Proxy |
| Put OI 第2大履約價 | 34,900 | 1,885 | TAIFEX Proxy |
| Put OI 第3大履約價 | 36,000 | 1,595 | TAIFEX Proxy |
| Put OI 最大履約價 | 37,000 | 2,086 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612F2)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 37,000 | 2,086 | 7.36% | TAIFEX Proxy |
| P2 | 34,900 | 1,885 | 6.65% | TAIFEX Proxy |
| P3 | 36,000 | 1,595 | 5.63% | TAIFEX Proxy |
| P4 | 38,000 | 1,386 | 4.89% | TAIFEX Proxy |
| P5 | 35,000 | 1,047 | 3.7% | TAIFEX Proxy |
| P6 | 39,000 | 1,018 | 3.59% | TAIFEX Proxy |
| P7 | 36,500 | 1,016 | 3.59% | TAIFEX Proxy |
| P8 | 38,500 | 856 | 3.02% | TAIFEX Proxy |
| P9 | 35,200 | 752 | 2.65% | TAIFEX Proxy |
| P10 | 37,500 | 729 | 2.57% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 42,000 (+4,628) | TAIFEX Proxy futures-options-chain 備援（2026-12-09→2026-12-10；快照 chain 缺失） |
| Call OI 減少最多的履約價（共同合約） | 39,850 (-158) | TAIFEX Proxy futures-options-chain 備援（2026-12-09→2026-12-10；快照 chain 缺失） |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 36,000 (+1,202) | TAIFEX Proxy futures-options-chain 備援（2026-12-09→2026-12-10；快照 chain 缺失） |
| Put OI 減少最多的履約價（共同合約） | 38,250 (-156) | TAIFEX Proxy futures-options-chain 備援（2026-12-09→2026-12-10；快照 chain 缺失） |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,000 | TAIFEX Proxy |
| 對應到期月份 | 202612F2 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-09→2026-12-10) | +3,900 | TAIFEX Proxy snapshots (2026-12-09) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 37,000 | TAIFEX Proxy |
| 對應到期月份 | 202612F2 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-09→2026-12-10) | +0 | TAIFEX Proxy snapshots (2026-12-09) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 38,100.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612F2 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-11 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612F2 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-11 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612F2 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-10 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 37,559.28 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612F2 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-11 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-10 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612F2 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-11 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-10 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612F2 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 72,031 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 72,023 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 28,331 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 28,331 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：34,992.11～42,768.13
- 搜尋步長／計算次數：10.00／258
- 起點／終點 Net GEX：-2,179,566,236.67／7,608,101.73
- 搜尋區間最低／最高 Net GEX：-2,623,502,156.35／7,608,101.73
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-10","chain_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F2","expiry":"2026-12-11","chain_rows":350,"delta_rows":350},{"contract_month":"202612","expiry":"2026-12-16","chain_rows":708,"delta_rows":708},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":350,"delta_rows":350},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":218,"delta_rows":218},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：33,048.10～44,712.14
- 搜尋步長／計算次數：10.00／1167
- 起點／終點 Net GEX：-343,317,995.50／1,859,829,643.78
- 搜尋區間最低／最高 Net GEX：-2,623,505,441.12／11,397,362,541.90
- 正負號交叉次數：1
- 擴大區間診斷 Flip：37,559.28

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 4,454,267,000.60 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 10,782,214,178.73 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 171 | 資料日期：2026-12-10 |
| 正 Net GEX 最大履約價 | 38,100 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 38,500 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：38,100（705,083,746.54 NT$）、37,900（613,000,371.20 NT$）、38,900（611,385,984.34 NT$）、38,200（554,963,072.57 NT$）、39,700（530,680,216.45 NT$）
- 負 Net GEX Top 5：38,500（-158,461,098.55 NT$）、37,000（-156,452,315.51 NT$）、38,000（-118,762,852.72 NT$）、37,500（-88,992,349.26 NT$）、39,000（-66,918,662.53 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-10","gex_date":"2026-12-10","flip_source":"options-gamma-levels","flip_date":"2026-12-10","underlying":38880.12,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":4454267000.59781,"gross_gex_1pct":10782214178.731962,"gamma_diagnostics":{"chain_rows":350,"delta_rows":350,"matched_strike_keys":350,"positive_oi_settlement_eligible":288,"invalid_oi":62,"invalid_settlement":0,"below_intrinsic":7,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":281},"formal_flip_diagnostics":{"search_lower_underlying":34992.108,"search_upper_underlying":42768.132000000005,"step":10,"evaluations":258,"start_net_gex_1pct":-2179566236.666401,"end_net_gex_1pct":7608101.725552412,"min_net_gex_1pct":-2623502156.351452,"max_net_gex_1pct":7608101.725552412,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":37558.102,"upper_underlying":37568.102,"estimated_underlying":37559.2845024802,"lower_net_gex_1pct":-3190127.302958866,"upper_net_gex_1pct":23787636.857195877},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":33048.102,"search_upper_underlying":44712.138,"reference_underlying":38880.12,"step":10,"evaluations":1167,"start_net_gex_1pct":-343317995.5040615,"end_net_gex_1pct":1859829643.7764714,"min_net_gex_1pct":-2623505441.122318,"max_net_gex_1pct":11397362541.895597,"zero_crossings":1,"found":true,"selected_crossing_distance":1320.8354975198017},"flip_diagnostics":{"search_lower_underlying":34992.108,"search_upper_underlying":42768.132000000005,"step":10,"evaluations":258,"start_net_gex_1pct":-2179566236.666401,"end_net_gex_1pct":7608101.725552412,"min_net_gex_1pct":-2623502156.351452,"max_net_gex_1pct":7608101.725552412,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":37558.102,"upper_underlying":37568.102,"estimated_underlying":37559.2845024802,"lower_net_gex_1pct":-3190127.302958866,"upper_net_gex_1pct":23787636.857195877},"wide_range_flip_diagnostics":{"search_lower_underlying":33048.102,"search_upper_underlying":44712.138,"reference_underlying":38880.12,"step":10,"evaluations":1167,"start_net_gex_1pct":-343317995.5040615,"end_net_gex_1pct":1859829643.7764714,"min_net_gex_1pct":-2623505441.122318,"max_net_gex_1pct":11397362541.895597,"zero_crossings":1,"found":true,"selected_crossing_distance":1320.8354975198017},"expiry_selection_diagnostics":{"requested_date":"2026-12-10","chain_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F2","expiry":"2026-12-11","chain_rows":350,"delta_rows":350},{"contract_month":"202612","expiry":"2026-12-16","chain_rows":708,"delta_rows":708},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":350,"delta_rows":350},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":218,"delta_rows":218},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-195132.5216573994,"net_gex_1pct":-195132.5216573994,"gross_gex_1pct":195132.5216573994,"call_oi":0,"put_oi":302},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-572441.9510367605,"net_gex_1pct":-572441.9510367605,"gross_gex_1pct":572441.9510367605,"call_oi":0,"put_oi":381},{"strike":34900.0,"call_gex_1pct":0.0,"put_gex_1pct":-2963229.995882684,"net_gex_1pct":-2963229.995882684,"gross_gex_1pct":2963229.995882684,"call_oi":0,"put_oi":1885},{"strike":35000.0,"call_gex_1pct":0.0,"put_gex_1pct":-2791143.2676790543,"net_gex_1pct":-2791143.2676790543,"gross_gex_1pct":2791143.2676790543,"call_oi":0,"put_oi":1047},{"strike":35100.0,"call_gex_1pct":0.0,"put_gex_1pct":-2343757.1896122876,"net_gex_1pct":-2343757.1896122876,"gross_gex_1pct":2343757.1896122876,"call_oi":0,"put_oi":691},{"strike":35200.0,"call_gex_1pct":0.0,"put_gex_1pct":-3101000.607773559,"net_gex_1pct":-3101000.607773559,"gross_gex_1pct":3101000.607773559,"call_oi":0,"put_oi":752},{"strike":35300.0,"call_gex_1pct":0.0,"put_gex_1pct":-1558212.2911262617,"net_gex_1pct":-1558212.2911262617,"gross_gex_1pct":1558212.2911262617,"call_oi":0,"put_oi":360},{"strike":35400.0,"call_gex_1pct":0.0,"put_gex_1pct":-2033331.4104946784,"net_gex_1pct":-2033331.4104946784,"gross_gex_1pct":2033331.4104946784,"call_oi":0,"put_oi":397},{"strike":35500.0,"call_gex_1pct":0.0,"put_gex_1pct":-3486279.6494702324,"net_gex_1pct":-3486279.6494702324,"gross_gex_1pct":3486279.6494702324,"call_oi":0,"put_oi":561},{"strike":35600.0,"call_gex_1pct":0.0,"put_gex_1pct":-2822660.5575671433,"net_gex_1pct":-2822660.5575671433,"gross_gex_1pct":2822660.5575671433,"call_oi":0,"put_oi":372},{"strike":35700.0,"call_gex_1pct":0.0,"put_gex_1pct":-2546472.7614936926,"net_gex_1pct":-2546472.7614936926,"gross_gex_1pct":2546472.7614936926,"call_oi":0,"put_oi":276},{"strike":35800.0,"call_gex_1pct":0.0,"put_gex_1pct":-3082466.6120705046,"net_gex_1pct":-3082466.6120705046,"gross_gex_1pct":3082466.6120705046,"call_oi":0,"put_oi":295},{"strike":35900.0,"call_gex_1pct":0.0,"put_gex_1pct":-4324514.011788466,"net_gex_1pct":-4324514.011788466,"gross_gex_1pct":4324514.011788466,"call_oi":0,"put_oi":321},{"strike":36000.0,"call_gex_1pct":0.0,"put_gex_1pct":-26202562.50153621,"net_gex_1pct":-26202562.50153621,"gross_gex_1pct":26202562.50153621,"call_oi":0,"put_oi":1595},{"strike":36100.0,"call_gex_1pct":0.0,"put_gex_1pct":-3149222.242930854,"net_gex_1pct":-3149222.242930854,"gross_gex_1pct":3149222.242930854,"call_oi":0,"put_oi":170},{"strike":36200.0,"call_gex_1pct":0.0,"put_gex_1pct":-4229044.226058586,"net_gex_1pct":-4229044.226058586,"gross_gex_1pct":4229044.226058586,"call_oi":0,"put_oi":191},{"strike":36300.0,"call_gex_1pct":0.0,"put_gex_1pct":-6251137.11557171,"net_gex_1pct":-6251137.11557171,"gross_gex_1pct":6251137.11557171,"call_oi":0,"put_oi":221},{"strike":36400.0,"call_gex_1pct":0.0,"put_gex_1pct":-7140096.91565403,"net_gex_1pct":-7140096.91565403,"gross_gex_1pct":7140096.91565403,"call_oi":0,"put_oi":227},{"strike":36500.0,"call_gex_1pct":0.0,"put_gex_1pct":-38534275.37771992,"net_gex_1pct":-38534275.37771992,"gross_gex_1pct":38534275.37771992,"call_oi":0,"put_oi":1016},{"strike":36600.0,"call_gex_1pct":0.0,"put_gex_1pct":-16910009.416302744,"net_gex_1pct":-16910009.416302744,"gross_gex_1pct":16910009.416302744,"call_oi":0,"put_oi":382},{"strike":36700.0,"call_gex_1pct":0.0,"put_gex_1pct":-12978876.693837687,"net_gex_1pct":-12978876.693837687,"gross_gex_1pct":12978876.693837687,"call_oi":0,"put_oi":254},{"strike":36800.0,"call_gex_1pct":0.0,"put_gex_1pct":-39775584.05580135,"net_gex_1pct":-39775584.05580135,"gross_gex_1pct":39775584.05580135,"call_oi":0,"put_oi":695},{"strike":36900.0,"call_gex_1pct":0.0,"put_gex_1pct":-18437865.265780702,"net_gex_1pct":-18437865.265780702,"gross_gex_1pct":18437865.265780702,"call_oi":0,"put_oi":286},{"strike":37000.0,"call_gex_1pct":638212.495256106,"put_gex_1pct":-157090528.0004642,"net_gex_1pct":-156452315.5052081,"gross_gex_1pct":157728740.4957203,"call_oi":14,"put_oi":2086},{"strike":37100.0,"call_gex_1pct":262688.51087605866,"put_gex_1pct":-29899267.226234775,"net_gex_1pct":-29636578.715358716,"gross_gex_1pct":30161955.737110835,"call_oi":4,"put_oi":356},{"strike":37200.0,"call_gex_1pct":142460.9929896868,"put_gex_1pct":-18383060.083880756,"net_gex_1pct":-18240599.09089107,"gross_gex_1pct":18525521.07687044,"call_oi":2,"put_oi":198},{"strike":37300.0,"call_gex_1pct":264981.6260721714,"put_gex_1pct":-23195873.218719803,"net_gex_1pct":-22930891.59264763,"gross_gex_1pct":23460854.844791975,"call_oi":3,"put_oi":225},{"strike":37400.0,"call_gex_1pct":103648.01351193513,"put_gex_1pct":-41517808.522752635,"net_gex_1pct":-41414160.5092407,"gross_gex_1pct":41621456.53626457,"call_oi":1,"put_oi":365},{"strike":37500.0,"call_gex_1pct":2366865.6167171802,"put_gex_1pct":-91359214.87936224,"net_gex_1pct":-88992349.26264507,"gross_gex_1pct":93726080.49607942,"call_oi":20,"put_oi":729},{"strike":37550.0,"call_gex_1pct":0.0,"put_gex_1pct":-1706741.1787846363,"net_gex_1pct":-1706741.1787846363,"gross_gex_1pct":1706741.1787846363,"call_oi":0,"put_oi":13},{"strike":37600.0,"call_gex_1pct":931420.469238036,"put_gex_1pct":-29615800.370158993,"net_gex_1pct":-28684379.900920957,"gross_gex_1pct":30547220.839397028,"call_oi":7,"put_oi":215},{"strike":37650.0,"call_gex_1pct":424684.48653892695,"put_gex_1pct":-4891349.606211963,"net_gex_1pct":-4466665.119673036,"gross_gex_1pct":5316034.09275089,"call_oi":3,"put_oi":34},{"strike":37700.0,"call_gex_1pct":1644596.0429463228,"put_gex_1pct":-46267710.22211524,"net_gex_1pct":-44623114.17916892,"gross_gex_1pct":47912306.265061565,"call_oi":11,"put_oi":308},{"strike":37750.0,"call_gex_1pct":156622.6939566427,"put_gex_1pct":-15503706.75495806,"net_gex_1pct":-15347084.061001416,"gross_gex_1pct":15660329.448914703,"call_oi":1,"put_oi":99},{"strike":37800.0,"call_gex_1pct":8395018.04811196,"put_gex_1pct":-75252042.80973516,"net_gex_1pct":-66857024.761623204,"gross_gex_1pct":83647060.85784712,"call_oi":51,"put_oi":461},{"strike":37850.0,"call_gex_1pct":8789774.886798035,"put_gex_1pct":-13239316.118361227,"net_gex_1pct":-4449541.231563192,"gross_gex_1pct":22029091.005159263,"call_oi":51,"put_oi":78},{"strike":37900.0,"call_gex_1pct":647982733.4971893,"put_gex_1pct":-34982362.29708638,"net_gex_1pct":613000371.2001029,"gross_gex_1pct":682965095.7942756,"call_oi":3601,"put_oi":197},{"strike":37950.0,"call_gex_1pct":9373976.092691028,"put_gex_1pct":-39281332.60150074,"net_gex_1pct":-29907356.508809716,"gross_gex_1pct":48655308.69419177,"call_oi":50,"put_oi":214},{"strike":38000.0,"call_gex_1pct":143924317.2084968,"put_gex_1pct":-262687169.92855304,"net_gex_1pct":-118762852.72005624,"gross_gex_1pct":406611487.13704985,"call_oi":738,"put_oi":1386},{"strike":38050.0,"call_gex_1pct":2799772.3761375765,"put_gex_1pct":-41146602.02004772,"net_gex_1pct":-38346829.64391014,"gross_gex_1pct":43946374.396185294,"call_oi":14,"put_oi":210},{"strike":38100.0,"call_gex_1pct":758513570.5347264,"put_gex_1pct":-53429823.99532083,"net_gex_1pct":705083746.5394056,"gross_gex_1pct":811943394.5300472,"call_oi":3606,"put_oi":262},{"strike":38150.0,"call_gex_1pct":14073585.245776936,"put_gex_1pct":-47809780.41814364,"net_gex_1pct":-33736195.1723667,"gross_gex_1pct":61883365.663920574,"call_oi":65,"put_oi":228},{"strike":38200.0,"call_gex_1pct":641861195.6949918,"put_gex_1pct":-86898123.122746,"net_gex_1pct":554963072.5722458,"gross_gex_1pct":728759318.8177378,"call_oi":2860,"put_oi":400},{"strike":38250.0,"call_gex_1pct":15443683.08435054,"put_gex_1pct":-24461461.575746626,"net_gex_1pct":-9017778.491396086,"gross_gex_1pct":39905144.66009717,"call_oi":67,"put_oi":111},{"strike":38300.0,"call_gex_1pct":34386662.35716136,"put_gex_1pct":-54817780.42837308,"net_gex_1pct":-20431118.071211725,"gross_gex_1pct":89204442.78553444,"call_oi":144,"put_oi":242},{"strike":38350.0,"call_gex_1pct":2204876.3549263086,"put_gex_1pct":-30083122.104474626,"net_gex_1pct":-27878245.749548316,"gross_gex_1pct":32287998.459400937,"call_oi":9,"put_oi":127},{"strike":38400.0,"call_gex_1pct":13314884.246928819,"put_gex_1pct":-69912563.51305455,"net_gex_1pct":-56597679.26612573,"gross_gex_1pct":83227447.75998336,"call_oi":53,"put_oi":287},{"strike":38450.0,"call_gex_1pct":7211537.115742332,"put_gex_1pct":-40986010.60641756,"net_gex_1pct":-33774473.490675226,"gross_gex_1pct":48197547.72215989,"call_oi":28,"put_oi":167},{"strike":38500.0,"call_gex_1pct":54372521.770464,"put_gex_1pct":-212833620.3179667,"net_gex_1pct":-158461098.5475027,"gross_gex_1pct":267206142.0884307,"call_oi":215,"put_oi":856},{"strike":38550.0,"call_gex_1pct":33454443.712007247,"put_gex_1pct":-18802591.149608858,"net_gex_1pct":14651852.562398389,"gross_gex_1pct":52257034.861616105,"call_oi":125,"put_oi":72},{"strike":38600.0,"call_gex_1pct":69432465.46584415,"put_gex_1pct":-127517174.750491,"net_gex_1pct":-58084709.28464684,"gross_gex_1pct":196949640.21633515,"call_oi":256,"put_oi":498},{"strike":38650.0,"call_gex_1pct":23371550.41243027,"put_gex_1pct":-55774848.627170615,"net_gex_1pct":-32403298.214740343,"gross_gex_1pct":79146399.03960088,"call_oi":87,"put_oi":217},{"strike":38700.0,"call_gex_1pct":33522452.580272768,"put_gex_1pct":-91544285.37015215,"net_gex_1pct":-58021832.78987938,"gross_gex_1pct":125066737.95042491,"call_oi":126,"put_oi":348},{"strike":38750.0,"call_gex_1pct":20874827.562991567,"put_gex_1pct":-42381322.25399653,"net_gex_1pct":-21506494.69100496,"gross_gex_1pct":63256149.816988096,"call_oi":74,"put_oi":157},{"strike":38800.0,"call_gex_1pct":52718162.811366186,"put_gex_1pct":-68462247.6632164,"net_gex_1pct":-15744084.851850212,"gross_gex_1pct":121180410.47458258,"call_oi":184,"put_oi":251},{"strike":38850.0,"call_gex_1pct":19844930.249486826,"put_gex_1pct":-29902610.7024384,"net_gex_1pct":-10057680.452951573,"gross_gex_1pct":49747540.951925226,"call_oi":70,"put_oi":107},{"strike":38900.0,"call_gex_1pct":755380601.0531425,"put_gex_1pct":-143994616.71787542,"net_gex_1pct":611385984.3352671,"gross_gex_1pct":899375217.771018,"call_oi":2592,"put_oi":511},{"strike":38950.0,"call_gex_1pct":29495906.133853488,"put_gex_1pct":-34503150.389429845,"net_gex_1pct":-5007244.255576357,"gross_gex_1pct":63999056.52328333,"call_oi":105,"put_oi":122},{"strike":39000.0,"call_gex_1pct":216033642.69460127,"put_gex_1pct":-282952305.2285446,"net_gex_1pct":-66918662.533943325,"gross_gex_1pct":498985947.9231459,"call_oi":743,"put_oi":1018},{"strike":39050.0,"call_gex_1pct":29431383.550491802,"put_gex_1pct":-32389906.362446908,"net_gex_1pct":-2958522.8119551055,"gross_gex_1pct":61821289.912938714,"call_oi":105,"put_oi":118},{"strike":39100.0,"call_gex_1pct":95225337.07098483,"put_gex_1pct":-53798245.912000425,"net_gex_1pct":41427091.1589844,"gross_gex_1pct":149023582.98298526,"call_oi":337,"put_oi":198},{"strike":39150.0,"call_gex_1pct":30893117.408199143,"put_gex_1pct":-23924692.86547185,"net_gex_1pct":6968424.542727292,"gross_gex_1pct":54817810.273670994,"call_oi":110,"put_oi":86},{"strike":39200.0,"call_gex_1pct":75936896.94774044,"put_gex_1pct":-36600170.22735673,"net_gex_1pct":39336726.7203837,"gross_gex_1pct":112537067.17509717,"call_oi":269,"put_oi":136},{"strike":39250.0,"call_gex_1pct":119430976.00408116,"put_gex_1pct":-17093531.135963213,"net_gex_1pct":102337444.86811794,"gross_gex_1pct":136524507.14004436,"call_oi":427,"put_oi":67},{"strike":39300.0,"call_gex_1pct":82257672.70838742,"put_gex_1pct":-38589952.79410742,"net_gex_1pct":43667719.91428,"gross_gex_1pct":120847625.50249484,"call_oi":299,"put_oi":145},{"strike":39350.0,"call_gex_1pct":30347826.576600198,"put_gex_1pct":-17695206.498308063,"net_gex_1pct":12652620.078292135,"gross_gex_1pct":48043033.07490826,"call_oi":111,"put_oi":68},{"strike":39400.0,"call_gex_1pct":92437426.97448719,"put_gex_1pct":-34787743.774134666,"net_gex_1pct":57649683.20035252,"gross_gex_1pct":127225170.74862185,"call_oi":340,"put_oi":134},{"strike":39450.0,"call_gex_1pct":33500298.878446423,"put_gex_1pct":-13054056.326266825,"net_gex_1pct":20446242.552179597,"gross_gex_1pct":46554355.20471325,"call_oi":127,"put_oi":51},{"strike":39500.0,"call_gex_1pct":324918964.59250957,"put_gex_1pct":-39805585.76457172,"net_gex_1pct":285113378.82793784,"gross_gex_1pct":364724550.3570813,"call_oi":1268,"put_oi":164},{"strike":39550.0,"call_gex_1pct":32815147.79449613,"put_gex_1pct":-7613664.283895984,"net_gex_1pct":25201483.510600146,"gross_gex_1pct":40428812.07839212,"call_oi":132,"put_oi":33},{"strike":39600.0,"call_gex_1pct":92782277.00665441,"put_gex_1pct":-35526168.04122169,"net_gex_1pct":57256108.96543272,"gross_gex_1pct":128308445.0478761,"call_oi":386,"put_oi":154},{"strike":39650.0,"call_gex_1pct":37734666.7823388,"put_gex_1pct":-4677216.557929969,"net_gex_1pct":33057450.224408828,"gross_gex_1pct":42411883.34026877,"call_oi":164,"put_oi":21},{"strike":39700.0,"call_gex_1pct":563759247.2193995,"put_gex_1pct":-33079030.77427517,"net_gex_1pct":530680216.44512427,"gross_gex_1pct":596838277.9936746,"call_oi":2532,"put_oi":152},{"strike":39750.0,"call_gex_1pct":35739157.897342846,"put_gex_1pct":-7457466.414609401,"net_gex_1pct":28281691.482733443,"gross_gex_1pct":43196624.31195225,"call_oi":168,"put_oi":36},{"strike":39800.0,"call_gex_1pct":268005638.10592568,"put_gex_1pct":-30241056.057801306,"net_gex_1pct":237764582.04812437,"gross_gex_1pct":298246694.163727,"call_oi":1319,"put_oi":151},{"strike":39850.0,"call_gex_1pct":45603451.965973966,"put_gex_1pct":-5381377.71306046,"net_gex_1pct":40222074.252913505,"gross_gex_1pct":50984829.67903443,"call_oi":236,"put_oi":28},{"strike":39900.0,"call_gex_1pct":54347942.720086336,"put_gex_1pct":-12105807.080191754,"net_gex_1pct":42242135.63989458,"gross_gex_1pct":66453749.80027809,"call_oi":296,"put_oi":66},{"strike":39950.0,"call_gex_1pct":61221547.01439578,"put_gex_1pct":-3863950.438946922,"net_gex_1pct":57357596.575448856,"gross_gex_1pct":65085497.453342706,"call_oi":353,"put_oi":22},{"strike":40000.0,"call_gex_1pct":441117362.8664095,"put_gex_1pct":-18430554.47055182,"net_gex_1pct":422686808.3958577,"gross_gex_1pct":459547917.33696127,"call_oi":2710,"put_oi":110},{"strike":40050.0,"call_gex_1pct":44826975.13941291,"put_gex_1pct":-4328279.148342465,"net_gex_1pct":40498695.99107044,"gross_gex_1pct":49155254.28775538,"call_oi":291,"put_oi":27},{"strike":40100.0,"call_gex_1pct":62130597.381360315,"put_gex_1pct":-3956996.7179864347,"net_gex_1pct":58173600.66337388,"gross_gex_1pct":66087594.09934675,"call_oi":435,"put_oi":26},{"strike":40150.0,"call_gex_1pct":13108732.760185728,"put_gex_1pct":-4733752.4110788815,"net_gex_1pct":8374980.349106846,"gross_gex_1pct":17842485.17126461,"call_oi":97,"put_oi":33},{"strike":40200.0,"call_gex_1pct":219694659.5539867,"put_gex_1pct":-2475015.88036403,"net_gex_1pct":217219643.67362267,"gross_gex_1pct":222169675.43435073,"call_oi":1765,"put_oi":18},{"strike":40250.0,"call_gex_1pct":16486884.661191707,"put_gex_1pct":-1715705.2156569958,"net_gex_1pct":14771179.445534712,"gross_gex_1pct":18202589.876848705,"call_oi":144,"put_oi":13},{"strike":40300.0,"call_gex_1pct":61257638.319222726,"put_gex_1pct":-3815960.0588210495,"net_gex_1pct":57441678.26040167,"gross_gex_1pct":65073598.37804378,"call_oi":579,"put_oi":31},{"strike":40350.0,"call_gex_1pct":14428635.24806043,"put_gex_1pct":-946366.2619114865,"net_gex_1pct":13482268.986148942,"gross_gex_1pct":15375001.509971917,"call_oi":152,"put_oi":8},{"strike":40400.0,"call_gex_1pct":123459420.46396358,"put_gex_1pct":-1024336.8986827391,"net_gex_1pct":122435083.56528084,"gross_gex_1pct":124483757.36264633,"call_oi":1358,"put_oi":9},{"strike":40450.0,"call_gex_1pct":10163697.41210454,"put_gex_1pct":-626324.777781389,"net_gex_1pct":9537372.63432315,"gross_gex_1pct":10790022.18988593,"call_oi":124,"put_oi":6},{"strike":40500.0,"call_gex_1pct":142636414.0794129,"put_gex_1pct":-6232566.834212868,"net_gex_1pct":136403847.24520004,"gross_gex_1pct":148868980.91362578,"call_oi":1873,"put_oi":62},{"strike":40550.0,"call_gex_1pct":11182206.477353625,"put_gex_1pct":-290715.8049823479,"net_gex_1pct":10891490.672371278,"gross_gex_1pct":11472922.282335972,"call_oi":163,"put_oi":3},{"strike":40600.0,"call_gex_1pct":238614050.79006386,"put_gex_1pct":-841556.995279756,"net_gex_1pct":237772493.7947841,"gross_gex_1pct":239455607.78534362,"call_oi":3792,"put_oi":9},{"strike":40650.0,"call_gex_1pct":9811182.448370136,"put_gex_1pct":-722477.4639431513,"net_gex_1pct":9088704.984426985,"gross_gex_1pct":10533659.912313288,"call_oi":168,"put_oi":8},{"strike":40700.0,"call_gex_1pct":199040322.25286084,"put_gex_1pct":-611089.9472651432,"net_gex_1pct":198429232.3055957,"gross_gex_1pct":199651412.200126,"call_oi":3783,"put_oi":7},{"strike":40750.0,"call_gex_1pct":10628938.292668382,"put_gex_1pct":-422289.92066244147,"net_gex_1pct":10206648.37200594,"gross_gex_1pct":11051228.213330824,"call_oi":225,"put_oi":5},{"strike":40800.0,"call_gex_1pct":26653618.790892236,"put_gex_1pct":-751578.5233592597,"net_gex_1pct":25902040.267532974,"gross_gex_1pct":27405197.314251497,"call_oi":610,"put_oi":10},{"strike":40850.0,"call_gex_1pct":5242173.425646083,"put_gex_1pct":-509205.23936937406,"net_gex_1pct":4732968.18627671,"gross_gex_1pct":5751378.665015457,"call_oi":144,"put_oi":7},{"strike":40900.0,"call_gex_1pct":15689917.031626565,"put_gex_1pct":-563681.3688916174,"net_gex_1pct":15126235.662734948,"gross_gex_1pct":16253598.400518183,"call_oi":451,"put_oi":8},{"strike":40950.0,"call_gex_1pct":4251846.497841596,"put_gex_1pct":-341488.54877423553,"net_gex_1pct":3910357.9490673603,"gross_gex_1pct":4593335.046615832,"call_oi":129,"put_oi":5},{"strike":41000.0,"call_gex_1pct":70724507.4967078,"put_gex_1pct":-6889721.50393655,"net_gex_1pct":63834785.992771246,"gross_gex_1pct":77614229.00064434,"call_oi":2335,"put_oi":104},{"strike":41050.0,"call_gex_1pct":4124613.2940754467,"put_gex_1pct":-385805.64267577406,"net_gex_1pct":3738807.6513996725,"gross_gex_1pct":4510418.93675122,"call_oi":144,"put_oi":6},{"strike":41100.0,"call_gex_1pct":7283979.192722422,"put_gex_1pct":-499609.87745185726,"net_gex_1pct":6784369.3152705645,"gross_gex_1pct":7783589.07017428,"call_oi":263,"put_oi":8},{"strike":41150.0,"call_gex_1pct":3643235.713856177,"put_gex_1pct":-485532.2516574293,"net_gex_1pct":3157703.462198748,"gross_gex_1pct":4128767.965513606,"call_oi":148,"put_oi":8},{"strike":41200.0,"call_gex_1pct":10524579.8999539,"put_gex_1pct":-708188.9160482403,"net_gex_1pct":9816390.98390566,"gross_gex_1pct":11232768.81600214,"call_oi":482,"put_oi":12},{"strike":41250.0,"call_gex_1pct":2311888.1161548505,"put_gex_1pct":-746437.9675063327,"net_gex_1pct":1565450.1486485177,"gross_gex_1pct":3058326.0836611832,"call_oi":113,"put_oi":13},{"strike":41300.0,"call_gex_1pct":5827195.361651438,"put_gex_1pct":-335364.7391187129,"net_gex_1pct":5491830.622532725,"gross_gex_1pct":6162560.100770151,"call_oi":337,"put_oi":6},{"strike":41350.0,"call_gex_1pct":1376040.4641394129,"put_gex_1pct":-544385.2366647639,"net_gex_1pct":831655.227474649,"gross_gex_1pct":1920425.7008041767,"call_oi":84,"put_oi":10},{"strike":41400.0,"call_gex_1pct":3002865.315660898,"put_gex_1pct":-106094.42545817845,"net_gex_1pct":2896770.8902027197,"gross_gex_1pct":3108959.7411190765,"call_oi":189,"put_oi":2},{"strike":41450.0,"call_gex_1pct":1363663.7784809289,"put_gex_1pct":-155148.71605748008,"net_gex_1pct":1208515.0624234488,"gross_gex_1pct":1518812.494538409,"call_oi":101,"put_oi":3},{"strike":41500.0,"call_gex_1pct":20648431.738438386,"put_gex_1pct":-201767.83647394108,"net_gex_1pct":20446663.901964445,"gross_gex_1pct":20850199.57491233,"call_oi":1625,"put_oi":4},{"strike":41550.0,"call_gex_1pct":9386316.818489563,"put_gex_1pct":0.0,"net_gex_1pct":9386316.818489563,"gross_gex_1pct":9386316.818489563,"call_oi":786,"put_oi":0},{"strike":41600.0,"call_gex_1pct":4166331.329396069,"put_gex_1pct":-144150.86355279366,"net_gex_1pct":4022180.465843275,"gross_gex_1pct":4310482.192948863,"call_oi":386,"put_oi":3},{"strike":41650.0,"call_gex_1pct":1058449.64804616,"put_gex_1pct":-610049.8325632728,"net_gex_1pct":448399.8154828871,"gross_gex_1pct":1668499.4806094328,"call_oi":105,"put_oi":13},{"strike":41700.0,"call_gex_1pct":4489804.354878914,"put_gex_1pct":-45848.21119500591,"net_gex_1pct":4443956.143683908,"gross_gex_1pct":4535652.56607392,"call_oi":501,"put_oi":1},{"strike":41750.0,"call_gex_1pct":1400525.7167538595,"put_gex_1pct":0.0,"net_gex_1pct":1400525.7167538595,"gross_gex_1pct":1400525.7167538595,"call_oi":169,"put_oi":0},{"strike":41800.0,"call_gex_1pct":10106497.691167254,"put_gex_1pct":-175260.48122840404,"net_gex_1pct":9931237.20993885,"gross_gex_1pct":10281758.172395658,"call_oi":1253,"put_oi":4},{"strike":41850.0,"call_gex_1pct":1025118.5757347663,"put_gex_1pct":-42856.28631987029,"net_gex_1pct":982262.289414896,"gross_gex_1pct":1067974.8620546367,"call_oi":138,"put_oi":1},{"strike":41900.0,"call_gex_1pct":993405.0404377719,"put_gex_1pct":-377398.96540607023,"net_gex_1pct":616006.0750317017,"gross_gex_1pct":1370804.0058438422,"call_oi":146,"put_oi":9},{"strike":41950.0,"call_gex_1pct":756333.367168791,"put_gex_1pct":-123132.16885837617,"net_gex_1pct":633201.1983104148,"gross_gex_1pct":879465.5360271672,"call_oi":132,"put_oi":3},{"strike":42000.0,"call_gex_1pct":27238100.25669009,"put_gex_1pct":-241122.37956064494,"net_gex_1pct":26996977.877129443,"gross_gex_1pct":27479222.636250734,"call_oi":5908,"put_oi":6},{"strike":42050.0,"call_gex_1pct":822538.2854049805,"put_gex_1pct":-511688.00824634917,"net_gex_1pct":310850.27715863136,"gross_gex_1pct":1334226.2936513298,"call_oi":183,"put_oi":13},{"strike":42100.0,"call_gex_1pct":1512406.5928334624,"put_gex_1pct":-115689.5874031474,"net_gex_1pct":1396717.005430315,"gross_gex_1pct":1628096.18023661,"call_oi":345,"put_oi":3},{"strike":42150.0,"call_gex_1pct":748518.149810901,"put_gex_1pct":-37793.38021454365,"net_gex_1pct":710724.7695963574,"gross_gex_1pct":786311.5300254447,"call_oi":175,"put_oi":1},{"strike":42200.0,"call_gex_1pct":830801.8653195262,"put_gex_1pct":-259348.85081491285,"net_gex_1pct":571453.0145046134,"gross_gex_1pct":1090150.716134439,"call_oi":199,"put_oi":7},{"strike":42250.0,"call_gex_1pct":572600.0018406871,"put_gex_1pct":-145325.24577363543,"net_gex_1pct":427274.75606705167,"gross_gex_1pct":717925.2476143226,"call_oi":159,"put_oi":4},{"strike":42300.0,"call_gex_1pct":1195863.811007819,"put_gex_1pct":-213819.79155796743,"net_gex_1pct":982044.0194498515,"gross_gex_1pct":1409683.6025657863,"call_oi":340,"put_oi":6},{"strike":42350.0,"call_gex_1pct":213056.70299485163,"put_gex_1pct":0.0,"net_gex_1pct":213056.70299485163,"gross_gex_1pct":213056.70299485163,"call_oi":62,"put_oi":0},{"strike":42400.0,"call_gex_1pct":480272.8913240824,"put_gex_1pct":0.0,"net_gex_1pct":480272.8913240824,"gross_gex_1pct":480272.8913240824,"call_oi":143,"put_oi":0},{"strike":42450.0,"call_gex_1pct":407160.7825709137,"put_gex_1pct":0.0,"net_gex_1pct":407160.7825709137,"gross_gex_1pct":407160.7825709137,"call_oi":124,"put_oi":0},{"strike":42500.0,"call_gex_1pct":3644786.3696455765,"put_gex_1pct":-33075.22207137284,"net_gex_1pct":3611711.1475742036,"gross_gex_1pct":3677861.5917169494,"call_oi":1135,"put_oi":1},{"strike":42550.0,"call_gex_1pct":185782.0801245822,"put_gex_1pct":0.0,"net_gex_1pct":185782.0801245822,"gross_gex_1pct":185782.0801245822,"call_oi":69,"put_oi":0},{"strike":42600.0,"call_gex_1pct":400450.0431443759,"put_gex_1pct":0.0,"net_gex_1pct":400450.0431443759,"gross_gex_1pct":400450.0431443759,"call_oi":152,"put_oi":0},{"strike":42650.0,"call_gex_1pct":134087.336561287,"put_gex_1pct":0.0,"net_gex_1pct":134087.336561287,"gross_gex_1pct":134087.336561287,"call_oi":52,"put_oi":0},{"strike":42700.0,"call_gex_1pct":212065.3069494603,"put_gex_1pct":0.0,"net_gex_1pct":212065.3069494603,"gross_gex_1pct":212065.3069494603,"call_oi":84,"put_oi":0},{"strike":42750.0,"call_gex_1pct":143399.3738257274,"put_gex_1pct":0.0,"net_gex_1pct":143399.3738257274,"gross_gex_1pct":143399.3738257274,"call_oi":58,"put_oi":0},{"strike":42800.0,"call_gex_1pct":123520.27073405156,"put_gex_1pct":-59574.50888626394,"net_gex_1pct":63945.761847787624,"gross_gex_1pct":183094.7796203155,"call_oi":51,"put_oi":2},{"strike":42850.0,"call_gex_1pct":66449.50544819128,"put_gex_1pct":0.0,"net_gex_1pct":66449.50544819128,"gross_gex_1pct":66449.50544819128,"call_oi":28,"put_oi":0},{"strike":42900.0,"call_gex_1pct":65128.54611650495,"put_gex_1pct":-28815.383033871145,"net_gex_1pct":36313.16308263381,"gross_gex_1pct":93943.92915037609,"call_oi":28,"put_oi":1},{"strike":42950.0,"call_gex_1pct":57009.097643273984,"put_gex_1pct":0.0,"net_gex_1pct":57009.097643273984,"gross_gex_1pct":57009.097643273984,"call_oi":25,"put_oi":0},{"strike":43000.0,"call_gex_1pct":11699604.618314808,"put_gex_1pct":0.0,"net_gex_1pct":11699604.618314808,"gross_gex_1pct":11699604.618314808,"call_oi":5232,"put_oi":0},{"strike":43050.0,"call_gex_1pct":129407.85686647876,"put_gex_1pct":0.0,"net_gex_1pct":129407.85686647876,"gross_gex_1pct":129407.85686647876,"call_oi":59,"put_oi":0},{"strike":43100.0,"call_gex_1pct":101875.32712744104,"put_gex_1pct":0.0,"net_gex_1pct":101875.32712744104,"gross_gex_1pct":101875.32712744104,"call_oi":58,"put_oi":0},{"strike":43150.0,"call_gex_1pct":101683.6080113024,"put_gex_1pct":0.0,"net_gex_1pct":101683.6080113024,"gross_gex_1pct":101683.6080113024,"call_oi":59,"put_oi":0},{"strike":43200.0,"call_gex_1pct":199589.7494456595,"put_gex_1pct":-26207.31079874697,"net_gex_1pct":173382.43864691252,"gross_gex_1pct":225797.06024440646,"call_oi":118,"put_oi":1},{"strike":43250.0,"call_gex_1pct":91321.55772751721,"put_gex_1pct":0.0,"net_gex_1pct":91321.55772751721,"gross_gex_1pct":91321.55772751721,"call_oi":55,"put_oi":0},{"strike":43300.0,"call_gex_1pct":282036.9654770584,"put_gex_1pct":-25427.957248688297,"net_gex_1pct":256609.00822837008,"gross_gex_1pct":307464.92272574664,"call_oi":173,"put_oi":1},{"strike":43400.0,"call_gex_1pct":108513.54927721039,"put_gex_1pct":0.0,"net_gex_1pct":108513.54927721039,"gross_gex_1pct":108513.54927721039,"call_oi":69,"put_oi":0},{"strike":43500.0,"call_gex_1pct":150314.2411840665,"put_gex_1pct":0.0,"net_gex_1pct":150314.2411840665,"gross_gex_1pct":150314.2411840665,"call_oi":99,"put_oi":0},{"strike":43600.0,"call_gex_1pct":51470.02367657102,"put_gex_1pct":0.0,"net_gex_1pct":51470.02367657102,"gross_gex_1pct":51470.02367657102,"call_oi":47,"put_oi":0},{"strike":43700.0,"call_gex_1pct":53988.990554589,"put_gex_1pct":-22680.041660657786,"net_gex_1pct":31308.948893931214,"gross_gex_1pct":76669.03221524679,"call_oi":51,"put_oi":1},{"strike":43800.0,"call_gex_1pct":47107.150722145336,"put_gex_1pct":0.0,"net_gex_1pct":47107.150722145336,"gross_gex_1pct":47107.150722145336,"call_oi":46,"put_oi":0},{"strike":43900.0,"call_gex_1pct":10095.069649548383,"put_gex_1pct":-21494.343370825976,"net_gex_1pct":-11399.273721277594,"gross_gex_1pct":31589.41302037436,"call_oi":17,"put_oi":1},{"strike":44000.0,"call_gex_1pct":292684.0687278825,"put_gex_1pct":0.0,"net_gex_1pct":292684.0687278825,"gross_gex_1pct":292684.0687278825,"call_oi":509,"put_oi":0},{"strike":44100.0,"call_gex_1pct":2228.670124096216,"put_gex_1pct":-40826.58673292277,"net_gex_1pct":-38597.916608826556,"gross_gex_1pct":43055.25685701898,"call_oi":4,"put_oi":2},{"strike":44200.0,"call_gex_1pct":4321.685384276125,"put_gex_1pct":-39815.98996804311,"net_gex_1pct":-35494.304583766985,"gross_gex_1pct":44137.67535231924,"call_oi":8,"put_oi":2},{"strike":44300.0,"call_gex_1pct":3144.5209719247214,"put_gex_1pct":0.0,"net_gex_1pct":3144.5209719247214,"gross_gex_1pct":3144.5209719247214,"call_oi":6,"put_oi":0},{"strike":44400.0,"call_gex_1pct":2543.7034212275803,"put_gex_1pct":0.0,"net_gex_1pct":2543.7034212275803,"gross_gex_1pct":2543.7034212275803,"call_oi":5,"put_oi":0},{"strike":44500.0,"call_gex_1pct":122048.0138144257,"put_gex_1pct":0.0,"net_gex_1pct":122048.0138144257,"gross_gex_1pct":122048.0138144257,"call_oi":247,"put_oi":0},{"strike":44600.0,"call_gex_1pct":3361.2790659393813,"put_gex_1pct":-18090.382416673918,"net_gex_1pct":-14729.103350734536,"gross_gex_1pct":21451.6614826133,"call_oi":7,"put_oi":1},{"strike":44800.0,"call_gex_1pct":908.3564443925652,"put_gex_1pct":0.0,"net_gex_1pct":908.3564443925652,"gross_gex_1pct":908.3564443925652,"call_oi":2,"put_oi":0},{"strike":44900.0,"call_gex_1pct":1768.1463987200566,"put_gex_1pct":0.0,"net_gex_1pct":1768.1463987200566,"gross_gex_1pct":1768.1463987200566,"call_oi":4,"put_oi":0},{"strike":45000.0,"call_gex_1pct":742049.1432417701,"put_gex_1pct":0.0,"net_gex_1pct":742049.1432417701,"gross_gex_1pct":742049.1432417701,"call_oi":1724,"put_oi":0},{"strike":45100.0,"call_gex_1pct":1677.2244273337944,"put_gex_1pct":0.0,"net_gex_1pct":1677.2244273337944,"gross_gex_1pct":1677.2244273337944,"call_oi":4,"put_oi":0},{"strike":45200.0,"call_gex_1pct":1634.6291187215581,"put_gex_1pct":0.0,"net_gex_1pct":1634.6291187215581,"gross_gex_1pct":1634.6291187215581,"call_oi":4,"put_oi":0},{"strike":45300.0,"call_gex_1pct":2390.698323638829,"put_gex_1pct":0.0,"net_gex_1pct":2390.698323638829,"gross_gex_1pct":2390.698323638829,"call_oi":6,"put_oi":0},{"strike":45500.0,"call_gex_1pct":7205.956502660891,"put_gex_1pct":0.0,"net_gex_1pct":7205.956502660891,"gross_gex_1pct":7205.956502660891,"call_oi":19,"put_oi":0},{"strike":45600.0,"call_gex_1pct":1480.9401311226716,"put_gex_1pct":-14627.25172183497,"net_gex_1pct":-13146.311590712297,"gross_gex_1pct":16108.191852957641,"call_oi":4,"put_oi":1},{"strike":45700.0,"call_gex_1pct":7231.221980764163,"put_gex_1pct":0.0,"net_gex_1pct":7231.221980764163,"gross_gex_1pct":7231.221980764163,"call_oi":20,"put_oi":0},{"strike":45900.0,"call_gex_1pct":2071.1734077518654,"put_gex_1pct":0.0,"net_gex_1pct":2071.1734077518654,"gross_gex_1pct":2071.1734077518654,"call_oi":6,"put_oi":0},{"strike":46000.0,"call_gex_1pct":211931.3404222398,"put_gex_1pct":0.0,"net_gex_1pct":211931.3404222398,"gross_gex_1pct":211931.3404222398,"call_oi":628,"put_oi":0},{"strike":46100.0,"call_gex_1pct":330.02935384991207,"put_gex_1pct":0.0,"net_gex_1pct":330.02935384991207,"gross_gex_1pct":330.02935384991207,"call_oi":1,"put_oi":0},{"strike":46300.0,"call_gex_1pct":7266.721909930871,"put_gex_1pct":0.0,"net_gex_1pct":7266.721909930871,"gross_gex_1pct":7266.721909930871,"call_oi":23,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 38,150 | TAIFEX Proxy |
| 對應到期月份 | 202612F2 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-09→2026-12-10) | +250 | TAIFEX Proxy snapshots (2026-12-09) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 87,094 | 86,709 | +385 | 88,702 | 92,005 | -3,303 | +3,688 | TAIFEX Proxy |
| 投信 | 514 | 3,528 | -3,014 | 0 | 0 | +0 | -3,014 | TAIFEX Proxy |
| 自營商 | 76,055 | 74,256 | +1,799 | 40,250 | 43,160 | -2,910 | +4,709 | TAIFEX Proxy |
| 三大法人合計 | 163,663 | 164,493 | -830 | 128,952 | 135,165 | -6,213 | +5,383 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 11.45 | 11.83 | -0.38 | 8.27 | 8.64 | -0.37 | -0.01 | TAIFEX Proxy |
| 投信 | 0.02 | 0.37 | -0.35 | 0.00 | 0.00 | +0 | -0.35 | TAIFEX Proxy |
| 自營商 | 9.54 | 8.89 | +0.66 | 4.11 | 4.16 | -0.04 | +0.70 | TAIFEX Proxy |
| 三大法人合計 | 21.02 | 21.09 | -0.07 | 12.38 | 12.79 | -0.41 | +0.34 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 31,502 | TAIFEX Proxy |
| 買權空方 OI | 36,867 | TAIFEX Proxy |
| 買權多空淨 OI | -5,365 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-09→2026-12-10) | -1,561 | TAIFEX Proxy snapshots (2026-12-09) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 24,795 | TAIFEX Proxy |
| 賣權空方 OI | 24,025 | TAIFEX Proxy |
| 賣權多空淨 OI | +770 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-09→2026-12-10) | +1,420 | TAIFEX Proxy snapshots (2026-12-09) |
- 資料日期：買權 2026-12-10／賣權 2026-12-10 (TypeOfTraders=0 全部交易人；契約月份 202612)

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +376 | 2026-12-09→2026-12-10 | TAIFEX Proxy snapshots (2026-12-09) |
| 買權前十大 | -1,561 | 2026-12-09→2026-12-10 | TAIFEX Proxy snapshots (2026-12-09) |
| 賣權前十大 | +1,420 | 2026-12-09→2026-12-10 | TAIFEX Proxy snapshots (2026-12-09) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-10；本次報告產製時間：2026-12-11 10:40:12；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-10`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-09`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-09）：日期 `2026-12-09`；collection_status `partial`；coverage.complete `false`
- Worker KV 前日快照：available `top10fut, top10opt, fut_trade_night, opt_pos_day`；missing `chain, fut_trade_day, walls`
- 選擇權 OI 前日 Chain 來源：Worker 端點備援（快照 chain 缺失），資料日期 `2026-12-09`
- 部分取得欄位 (0)：無
- 未取得欄位 (1)：options.pos_change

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-10；估值 1252 檔；8 檔採最近有效收盤價（價格日期 20261202 至 20261210）；Blave 同 T0 交叉驗證 161.2770%；差異 0.033 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；8 檔採最近有效收盤價（價格日期 20261202 至 20261210）。Blave 同 T0 交叉驗證 161.2770%；差異 0.033 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-10 與預期夜盤交易日 2026-12-11 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 OI 前日比較採 Worker 端點備援：T-1 快照 chain 缺失，改以 futures-options-chain?date=2026-12-09 取得前日 chain（資料日期 2026-12-09）
- TAIFEX 註記：選擇權 OI 前日變化採共同有效合約計算：主力=202612F2; 共同合約=342; 本日有效/識別合約=350/350（覆蓋率 97.7%，OI 缺值/無效 0）；前日有效/識別合約=342/342（覆蓋率 100.0%，OI 缺值/無效 0）；僅本日/僅前日有效合約=8 / 0，未補零
- TAIFEX 註記：前日快照主力月份無法確認（快照值：缺失）；選擇權比較仍僅按當日主力月份及共同合約判定
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | -83.0 | -100,001 | -2,540 | +1,606 | +385 | -3,303 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 投信 | +18.4 | +99,181 | +2,293 | +0 | -3,014 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | -4.6 | -2,287 | -547 | +100 | +1,799 | -2,910 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
