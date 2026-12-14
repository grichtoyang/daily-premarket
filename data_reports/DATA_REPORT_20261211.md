# DATA_REPORT_20261211

- 報告日期：`2026-12-12`
- T0 交易日期：`2026-12-11`
- 首次資料產出時間：`2026-12-12 08:33:12`
- 本次更新開始時間：`2026-12-14 08:33:15`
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
| 加權指數 | 36,814.39 | 點 | twse-proxy |
| 開盤 | 37,758.85 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 37,758.85 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 36,743.82 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 36,814.39 | 點 | twse-proxy |
| 漲跌點數 | -2,065.73 | 點 | twse-proxy |
| 漲跌幅 | -5.31 | % | twse-proxy |
| 成交金額 | 6,196.8 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 45 | twse-proxy |
| 下跌家數 | 1,009 | twse-proxy |
| 平盤家數 | 24 | twse-proxy |
| 漲停家數 | 4 | twse-proxy |
| 跌停家數 | 75 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 99 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 725 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 39 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 7 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 63 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | -501.9 | 億元 | twse-proxy /institutional |
| 投信 | -97.2 | 億元 | twse-proxy /institutional |
| 自營商 | -108.5 | 億元 | twse-proxy /institutional |
| 三大法人合計 | -707.5 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-11；估值 1253 檔；3 檔採最近有效收盤價（價格日期 20261202 至 20261211）；Blave 同 T0 交叉驗證 150.4010%；差異 0.028 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,554.8 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | -122.0 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 227,630 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 2,912 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 150.43 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-11；估值 1253 檔；3 檔採最近有效收盤價（價格日期 20261202 至 20261211）；Blave 同 T0 交叉驗證 150.4010%；差異 0.028 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,628,014 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,623,088.476 | 2,000,269.123 | 19,623,357.599 | 張 |
| 借券賣出增減 | +45,884.18 | -6,114.417 | +39,769.763 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261211`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-14T08:33:27+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261211`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-14T08:33:26+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 6,196.8 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 851.6 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 7,048.4 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,066.17 | 19.60 | +0.28 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 23,587.96 | 253.62 | +1.09 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 26,312.85 | 332.73 | +1.28 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 48,993.88 | -154.71 | -0.31 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,167.84 | 372.89 | +4.24 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 23.25 | -2.98 | -11.36 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 57,564.61 | -2,249.43 | -3.76 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | Asia/Tokyo | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 韓國KOSPI | ^KS11 | 5,064.32 | -286.77 | -5.36 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | Asia/Seoul | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 香港恆生 | ^HSI | 22,227.41 | -197.02 | -0.88 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,629.10 | -23.61 | -0.65 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,684.36 | -110.74 | -1.03 | 2026-12-11 | 2026-12-12T00:34:36+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,082.75 | 29.75 | +0.42 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 26,348.50 | 333.50 | +1.28 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 49,102.00 | -82.00 | -0.17 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,650.20 | -4.90 | -0.18 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.74 | -0.04 | 11-DEC-26 | 2026-12-14T00:33:34+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.88 | -0.05 | 2026-12-11 | 2026-12-12T00:34:39+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.30 | -0.05 | 11-DEC-26 | 2026-12-14T00:33:34+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.27 | -0.04 | 2026-12-11 | 2026-12-12T00:34:39+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.04 | 0.01 | +0.02 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 105.49 | -0.18 | -0.17 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.37 | -0.19 | -0.12 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,324.97 | -0.94 | -0.07 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 330.97 | 6.71 | +2.07 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 13.14 | 0.08 | +0.61 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 31.20 | -0.02 | -0.06 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 76.95 | -4.96 | -6.06 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,753.40 | 7.60 | +0.20 | 2026-12-11 | 2026-12-12T00:34:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 47,747.81 | 145.75 | +0.31 | 2026-12-14 | 2026-12-14T00:33:32+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：｜退休宅挑選攻略｜
  - 來源：Yahoo 台股；發布時間：2026-12-09T07:21:08Z；台北時間：2026-12-09 15:21
  - 摘要：當孩子長大搬出家裡，是不是就是換屋的時機？退休宅又要怎麼換比較好呢？當步入退休階段或家中人口減少，面對老舊爬梯公寓與過大閒置空間，「以大換小」換至電梯大樓成為提升晚年生活品質的重要決策。本文就為你整理評估換退休宅的4大關鍵重點，幫助你可以正
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%80%80%E4%BC%91%E5%AE%85%E6%80%8E%E9%BA%BC%E9%81%B8%EF%BC%9F-4-%E5%A4%A7%E8%A9%95%E4%BC%B0%E6%A2%9D%E4%BB%B6%E3%80%81%E5%9D%AA%E6%95%B8%E6%8C%91%E9%81%B8%E8%88%87%E4%BB%A5%E5%A4%A7%E6%8F%9B%E5%B0%8F%E7%AF%80%E7%A8%85%E5%85%A8%E6%94%BB%E7%95%A5%EF%BC%81-072108625.html
- 事件2：台股周線慘摔4149點 生技資安撐起一片紅
  - 來源：Yahoo 台股；發布時間：2026-12-11T09:01:57Z；台北時間：2026-12-11 17:01
  - 摘要：台股重挫2,065點，失守3萬7千點！加權指數今(11)日開低走低，終場下跌2,065.73點、跌幅5.31%，收在36,814.39點，寫下史上第六大單日收盤跌點。周線重挫4,149.07點、跌幅10.13%，中止連兩周收紅，今日成交金額
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E8%B7%8C%E7%A0%B43%E8%90%AC7%E4%B8%80%E5%91%A8%E6%91%94%E6%8E%894149%E9%BB%9E%EF%BC%81%E8%82%A1%E7%8E%8B%E8%82%A1%E5%90%8E%E9%9B%99%E9%9B%99%E8%BA%BA%E8%B7%8C%E5%81%9C%E3%80%81%E8%B3%87%E5%AE%89%E6%8F%AA%E7%94%9F%E6%8A%80%E9%80%86%E9%A2%A8%E6%92%90%E7%B4%85%E5%82%98%EF%BD%9Cyahoo%E8%B2%A1%E7%B6%93%E6%8E%83%E6%8F%8F-090157934.html
- 事件3：股價因黃仁勳醜聞大跌逾3成　輝達為新進員工加股留人
  - 來源：Yahoo 台股；發布時間：2026-12-12T00:04:47Z；台北時間：2026-12-12 08:04
  - 摘要：美國AI晶片設計龍頭輝達近日因執行長黃仁勳的婚外情醜聞而股價大跌。為了補償新進員工的實際報酬損失，據傳輝達正加發額外股票獎勵，防止人才流失。
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%82%A1%E5%83%B9%E5%9B%A0%E9%BB%83%E4%BB%81%E5%8B%B3%E9%86%9C%E8%81%9E%E5%A4%A7%E8%B7%8C%E9%80%BE3%E6%88%90-%E8%BC%9D%E9%81%94%E7%82%BA%E6%96%B0%E9%80%B2%E5%93%A1%E5%B7%A5%E5%8A%A0%E8%82%A1%E7%95%99%E4%BA%BA-000447460.html
- 事件4：【一文看懂】國安基金該擴大到1兆還是2兆元？笨蛋，關鍵在「實際可動支額度」
  - 來源：Yahoo 台股；發布時間：2026-12-12T00:00:00Z；台北時間：2026-12-12 08:00
  - 摘要：立法院財政委員會12月7日原議程安排審查朝野立委提案的《國家金融安定基金設置及管理條例》，藍綠立委皆有共識讓國安基金可操作資金上限，從現行5000億元擴大，但具體要擴大到1兆元或2兆元？未有共識。為求慎重起見，最終同意在下周四（12/17）
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%96%87%E7%9C%8B%E6%87%82-%E5%9C%8B%E5%AE%89%E5%9F%BA%E9%87%91%E8%A9%B2%E6%93%B4%E5%A4%A7%E5%88%B01%E5%85%86%E9%82%84%E6%98%AF2%E5%85%86%E5%85%83-%E7%AC%A8%E8%9B%8B-%E9%97%9C%E9%8D%B5%E5%9C%A8-%E5%AF%A6%E9%9A%9B%E5%8F%AF%E5%8B%95%E6%94%AF%E9%A1%8D%E5%BA%A6-000000799.html
- 事件5：台股重摔2065點「史上收盤第6大」！　金管會說話了
  - 來源：Yahoo 台股；發布時間：2026-12-11T23:40:00Z；台北時間：2026-12-12 07:40
  - 摘要：[FTNN新聞網]記者陳宣穎／綜合報導台股週五（11日）重挫2,065.73點，跌幅達5.31%，收在36,814.39點，創史上單日第6大收盤跌點紀錄。面對台股劇烈波動，金管會...
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E9%87%8D%E6%91%942065%E9%BB%9E-%E5%8F%B2%E4%B8%8A%E6%94%B6%E7%9B%A4%E7%AC%AC6%E5%A4%A7-%E9%87%91%E7%AE%A1%E6%9C%83%E8%AA%AA%E8%A9%B1%E4%BA%86-234000331.html
- 事件6：西進M型化》塑化股深陷紅海 南亞1家烤肉12家被烤
  - 來源：Yahoo 台股；發布時間：2026-12-11T23:35:00Z；台北時間：2026-12-12 07:35
  - 摘要：中國石化產能盲目擴張、低價流血競爭，台股上市塑化股西進持續陷入紅海。根據2026年前3季台股塑膠工業20家赴中投資上市公司申報數據，全行業表面上由去年同期的淨虧損62億元，翻轉為淨獲利67億元，看似走出谷底，但真相「1家烤肉、12家被烤」，
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%A5%BF%E9%80%B2m%E5%9E%8B%E5%8C%96-%E5%A1%91%E5%8C%96%E8%82%A1%E6%B7%B1%E9%99%B7%E7%B4%85%E6%B5%B7-%E5%8D%97%E4%BA%9E1%E5%AE%B6%E7%83%A4%E8%82%8912%E5%AE%B6%E8%A2%AB%E7%83%A4-233500185.html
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
- 事件10：Fed's Goolsbee worries that inflation is 'getting worse'; Waller presses case for more hikes
  - 來源：CNBC；發布時間：Fri, 11 Dec 2026 19:52:02 GMT；台北時間：2026-12-12 03:52
  - 摘要：Goolsbee cited services inflation and items that are tied to the artificial intelligence buildout as worrying areas.
  - 原文連結：https://www.cnbc.com/2026/12/11/chicago-fed-president-goolsbee-worries-that-inflation-is-getting-worse.html
- 事件11：The 10-year Treasury yield is falling fast in December as investors flip between relief and fear
  - 來源：MarketWatch；發布時間：Fri, 11 Dec 2026 21:41:00 GMT；台北時間：2026-12-12 05:41
  - 摘要：The 10-year Treasury yield now sits below the September level when the Fed raised rates for the first time in three years &#x2014; suggesting the rate
  - 原文連結：https://www.marketwatch.com/story/the-10-year-treasury-yield-is-falling-fast-in-december-as-investors-flip-between-relief-and-fear-c25de9fb?mod=mw_rss_topstories
- 事件12：U.S. naval blockade against Iran could trigger escalation as Tehran runs out of oil revenue
  - 來源：CNBC；發布時間：Fri, 11 Dec 2026 20:23:20 GMT；台北時間：2026-12-12 04:23
  - 摘要：A major military escalation in the Middle East would erase oil supply forecasts that have pushed crude prices lower.
  - 原文連結：https://www.cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202612 (日盤成交量最大者)；交易日期：2026-12-11

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 37,500 | 點 | TAIFEX Proxy |
| 最高價 | 37,584 | 點 | TAIFEX Proxy |
| 最低價 | 36,480 | 點 | TAIFEX Proxy |
| 收盤價 | 36,554 | 點 | TAIFEX Proxy |
| 漲跌點數 | -2,414 | 點 | TAIFEX Proxy |
| 漲跌幅 | -6.19 | % | TAIFEX Proxy |
| 成交量 | 94,863 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 37,584 / 36,480 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 36,659 | 點 | TAIFEX Proxy |
| 最高價 | 37,499 | 點 | TAIFEX Proxy |
| 最低價 | 36,180 | 點 | TAIFEX Proxy |
| 收盤價 | 37,301 | 點 | TAIFEX Proxy |
| 漲跌點數 | +779 | 點 | TAIFEX Proxy |
| 漲跌幅 | +2.13 | % | TAIFEX Proxy |
| 成交量 | 45,089 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 37,499 / 36,180 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 11,818 | TAIFEX Proxy |
| 外資空方 OI | 108,471 | TAIFEX Proxy |
| 外資多空淨 OI | -96,653 | TAIFEX Proxy |
| 投信多方 OI | 98,674 | TAIFEX Proxy |
| 投信空方 OI | 3,939 | TAIFEX Proxy |
| 投信多空淨 OI | +94,735 | TAIFEX Proxy |
| 自營商多方 OI | 4,045 | TAIFEX Proxy |
| 自營商空方 OI | 3,649 | TAIFEX Proxy |
| 自營商多空淨 OI | +396 | TAIFEX Proxy |
| 三大法人合計多方 OI | 114,537 | TAIFEX Proxy |
| 三大法人合計空方 OI | 116,059 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -1,522 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | +3,348 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | -4,446 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | +2,683 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 84,873 | TAIFEX Proxy |
| 前十大交易人空方 OI | 74,907 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +9,966 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-10→2026-12-11) | -6,180 | TAIFEX Proxy snapshots (2026-12-10) |
- 資料日期：2026-12-11 (TypeOfTraders=0 全部交易人；契約月份 202612)

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 100,156 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 96,770 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | +3,386 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 28,199 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 26,175 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +2,024 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | +1,362 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | -4,446 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | -4,446 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | +2,613 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | -232 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | +2,845 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | +1,553 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | +1,792 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | +122.5 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | +131.2 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 36,554 | TAIFEX Proxy |
| 加權指數價格 | 36,814.39 | twse-proxy |
| 台指期與加權指數價差 | -260.39 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | -0.71 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | -260.39 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | +747 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 36,554 | 37,301 | -747 | TAIFEX Proxy |
| 成交量 | 94,863 | 45,089 | +49,774 | TAIFEX Proxy |
- 台指期總 OI 前日變化：+1,585（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 100,156 | 96,770 | +3,386 | 28,199 | 26,175 | +2,024 | +1,362 | 11,818 | 108,471 | -96,653 | +3,348 | TAIFEX Proxy |
| 投信 | 9,581 | 14,027 | -4,446 | 0 | 0 | +0 | -4,446 | 98,674 | 3,939 | +94,735 | -4,446 | TAIFEX Proxy |
| 自營商 | 10,379 | 7,766 | +2,613 | 493 | 725 | -232 | +2,845 | 4,045 | 3,649 | +396 | +2,683 | TAIFEX Proxy |
| 三大法人合計 | 120,116 | 118,563 | +1,553 | 28,692 | 26,900 | +1,792 | -239 | 114,537 | 116,059 | -1,522 | +1,585 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 84,873 | TAIFEX Proxy |
| 前十大交易人空方 OI | 74,907 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +9,966 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-10→2026-12-11) | -6,180 | TAIFEX Proxy snapshots (2026-12-10) |

#### 7.4 夜盤劇本分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 32.22% | TAIFEX Proxy |
| 夜盤漲跌點數 | +779 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +2,024 | TAIFEX Proxy |
| 劇本分類 | 劇本一 | 規則對應 |
| 劇本條件 | 夜盤上漲＋外資偏多 | 規則對應 |
| 劇本特徵 | 開高、續漲機率高 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-11 | TAIFEX Proxy |
| 到期月份／到期日 | 202612F2 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-14 08:33:15 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 312,507 | TAIFEX Proxy |
| Call 總未平倉量 OI | 111,897 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-10→2026-12-11) | +39,866 | TAIFEX Proxy snapshot bundle (2026-12-10→2026-12-11) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 284,904 | TAIFEX Proxy |
| Put 總未平倉量 OI | 50,223 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-10→2026-12-11) | +21,892 | TAIFEX Proxy snapshot bundle (2026-12-10→2026-12-11) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.10 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 2.23 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.45 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-10→2026-12-11) | -3.81 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-10→2026-12-11) | 0.92 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 115,423 | TAIFEX Proxy |
| 外資 Call日賣 | 108,001 | TAIFEX Proxy |
| 外資 Call日淨 | +7,422 | TAIFEX Proxy |
| 外資 Put日買 | 116,577 | TAIFEX Proxy |
| 外資 Put日賣 | 116,265 | TAIFEX Proxy |
| 外資 Put日淨 | +312 | TAIFEX Proxy |
| 外資 Call夜買 | 14,554 | TAIFEX Proxy |
| 外資 Call夜賣 | 14,203 | TAIFEX Proxy |
| 外資 Call夜淨 | +351 | TAIFEX Proxy |
| 外資 Put夜買 | 15,478 | TAIFEX Proxy |
| 外資 Put夜賣 | 15,912 | TAIFEX Proxy |
| 外資 Put夜淨 | -434 | TAIFEX Proxy |
| 外資 日盤淨總量 | +7,110 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +7,071 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | +746 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 71,401 | TAIFEX Proxy |
| 自營商 Call日賣 | 93,260 | TAIFEX Proxy |
| 自營商 Call日淨 | -21,859 | TAIFEX Proxy |
| 自營商 Put日買 | 60,855 | TAIFEX Proxy |
| 自營商 Put日賣 | 72,336 | TAIFEX Proxy |
| 自營商 Put日淨 | -11,481 | TAIFEX Proxy |
| 自營商 Call夜買 | 6,723 | TAIFEX Proxy |
| 自營商 Call夜賣 | 7,637 | TAIFEX Proxy |
| 自營商 Call夜淨 | -914 | TAIFEX Proxy |
| 自營商 Put夜買 | 6,270 | TAIFEX Proxy |
| 自營商 Put夜賣 | 8,015 | TAIFEX Proxy |
| 自營商 Put夜淨 | -1,745 | TAIFEX Proxy |
| 自營商 日盤淨總量 | -10,378 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | -20,945 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -9,736 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 42,000 | 5,694 | TAIFEX Proxy |
| Call OI 第2大履約價 | 43,000 | 5,184 | TAIFEX Proxy |
| Call OI 第3大履約價 | 37,900 | 4,140 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,000 | 5,694 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612F2)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,000 | 5,694 | 5.09% | TAIFEX Proxy |
| C2 | 43,000 | 5,184 | 4.63% | TAIFEX Proxy |
| C3 | 37,900 | 4,140 | 3.7% | TAIFEX Proxy |
| C4 | 38,100 | 4,092 | 3.66% | TAIFEX Proxy |
| C5 | 40,000 | 3,731 | 3.33% | TAIFEX Proxy |
| C6 | 38,200 | 3,661 | 3.27% | TAIFEX Proxy |
| C7 | 38,000 | 3,482 | 3.11% | TAIFEX Proxy |
| C8 | 40,600 | 3,298 | 2.95% | TAIFEX Proxy |
| C9 | 40,700 | 3,210 | 2.87% | TAIFEX Proxy |
| C10 | 37,500 | 3,121 | 2.79% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 36,900 | 4,574 | TAIFEX Proxy |
| Put OI 第2大履約價 | 36,000 | 3,686 | TAIFEX Proxy |
| Put OI 第3大履約價 | 36,800 | 2,823 | TAIFEX Proxy |
| Put OI 最大履約價 | 36,900 | 4,574 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612F2)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 36,900 | 4,574 | 9.11% | TAIFEX Proxy |
| P2 | 36,000 | 3,686 | 7.34% | TAIFEX Proxy |
| P3 | 36,800 | 2,823 | 5.62% | TAIFEX Proxy |
| P4 | 36,500 | 2,772 | 5.52% | TAIFEX Proxy |
| P5 | 36,700 | 2,368 | 4.71% | TAIFEX Proxy |
| P6 | 35,000 | 1,966 | 3.91% | TAIFEX Proxy |
| P7 | 35,500 | 1,882 | 3.75% | TAIFEX Proxy |
| P8 | 37,000 | 1,859 | 3.7% | TAIFEX Proxy |
| P9 | 36,600 | 1,639 | 3.26% | TAIFEX Proxy |
| P10 | 34,900 | 1,573 | 3.13% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 37,500 (+3,101) | TAIFEX Proxy snapshot bundle (2026-12-10→2026-12-11) |
| Call OI 減少最多的履約價（共同合約） | 40,700 (-573) | TAIFEX Proxy snapshot bundle (2026-12-10→2026-12-11) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 36,900 (+4,288) | TAIFEX Proxy snapshot bundle (2026-12-10→2026-12-11) |
| Put OI 減少最多的履約價（共同合約） | 34,800 (-316) | TAIFEX Proxy snapshot bundle (2026-12-10→2026-12-11) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,000 | TAIFEX Proxy |
| 對應到期月份 | 202612F2 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-10→2026-12-11) | +0 | TAIFEX Proxy snapshots (2026-12-10) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 36,900 | TAIFEX Proxy |
| 對應到期月份 | 202612F2 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-10→2026-12-11) | -100 | TAIFEX Proxy snapshots (2026-12-10) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 36,600.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-16 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-16 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612F2 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-11 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 35,190.46 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-16 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-11 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-16 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-11 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612F2 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 79,749 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 79,464 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 51,168 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 51,168 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：33,132.95～40,495.83
- 搜尋步長／計算次數：10.00／207
- 起點／終點 Net GEX：-1,254,584,255.44／2,990,011.52
- 搜尋區間最低／最高 Net GEX：-1,254,584,255.44／2,990,011.52
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-11","chain_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F2","expiry":"2026-12-11","chain_rows":350,"delta_rows":0},{"contract_month":"202612","expiry":"2026-12-16","chain_rows":708,"delta_rows":708},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":350,"delta_rows":350},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":218,"delta_rows":218},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":206,"delta_rows":206},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：31,292.23～42,336.55
- 搜尋步長／計算次數：10.00／1105
- 起點／終點 Net GEX：-1,116,339,630.61／3,261,659,936.01
- 搜尋區間最低／最高 Net GEX：-1,259,922,563.25／3,261,659,936.01
- 正負號交叉次數：1
- 擴大區間診斷 Flip：35,190.46

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 1,966,138,223.90 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 6,156,332,115.53 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 353 | 資料日期：2026-12-11 |
| 正 Net GEX 最大履約價 | 36,600 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 35,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：36,600（592,715,463.16 NT$）、36,400（587,990,016.16 NT$）、36,700（520,917,403.94 NT$）、37,900（327,683,543.66 NT$）、36,500（229,465,796.17 NT$）
- 負 Net GEX Top 5：35,000（-146,394,233.25 NT$）、36,000（-121,812,992.89 NT$）、34,500（-75,267,818.86 NT$）、34,000（-56,836,707.34 NT$）、37,000（-56,088,406.52 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-11","gex_date":"2026-12-11","flip_source":"options-gamma-levels","flip_date":"2026-12-11","underlying":36814.39,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":1966138223.8951206,"gross_gex_1pct":6156332115.526167,"gamma_diagnostics":{"chain_rows":708,"delta_rows":708,"matched_strike_keys":708,"positive_oi_settlement_eligible":593,"invalid_oi":115,"invalid_settlement":0,"below_intrinsic":43,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":550},"formal_flip_diagnostics":{"search_lower_underlying":33132.951,"search_upper_underlying":40495.829000000005,"step":10,"evaluations":207,"start_net_gex_1pct":-1254584255.435596,"end_net_gex_1pct":2990011.517023542,"min_net_gex_1pct":-1254584255.435596,"max_net_gex_1pct":2990011.517023542,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":35182.231499999994,"upper_underlying":35192.231499999994,"estimated_underlying":35190.462506672004,"lower_net_gex_1pct":-9884881.344012806,"upper_net_gex_1pct":2124441.13366712},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":31292.231499999998,"search_upper_underlying":42336.5485,"reference_underlying":36814.39,"step":10,"evaluations":1105,"start_net_gex_1pct":-1116339630.6085682,"end_net_gex_1pct":3261659936.014859,"min_net_gex_1pct":-1259922563.245527,"max_net_gex_1pct":3261659936.014859,"zero_crossings":1,"found":true,"selected_crossing_distance":1623.9274933279958},"flip_diagnostics":{"search_lower_underlying":33132.951,"search_upper_underlying":40495.829000000005,"step":10,"evaluations":207,"start_net_gex_1pct":-1254584255.435596,"end_net_gex_1pct":2990011.517023542,"min_net_gex_1pct":-1254584255.435596,"max_net_gex_1pct":2990011.517023542,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":35182.231499999994,"upper_underlying":35192.231499999994,"estimated_underlying":35190.462506672004,"lower_net_gex_1pct":-9884881.344012806,"upper_net_gex_1pct":2124441.13366712},"wide_range_flip_diagnostics":{"search_lower_underlying":31292.231499999998,"search_upper_underlying":42336.5485,"reference_underlying":36814.39,"step":10,"evaluations":1105,"start_net_gex_1pct":-1116339630.6085682,"end_net_gex_1pct":3261659936.014859,"min_net_gex_1pct":-1259922563.245527,"max_net_gex_1pct":3261659936.014859,"zero_crossings":1,"found":true,"selected_crossing_distance":1623.9274933279958},"expiry_selection_diagnostics":{"requested_date":"2026-12-11","chain_expiries":[{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202612F3","expiry":"2026-12-18"},{"contract_month":"202612W4","expiry":"2026-12-23"},{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F3","expiry":"2026-12-18","delta_contract_month":"202612F3","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W4","expiry":"2026-12-23","delta_contract_month":"202612W4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F4","expiry":"2026-12-28","delta_contract_month":"202612F4","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F2","expiry":"2026-12-11","chain_rows":350,"delta_rows":0},{"contract_month":"202612","expiry":"2026-12-16","chain_rows":708,"delta_rows":708},{"contract_month":"202612F3","expiry":"2026-12-18","chain_rows":350,"delta_rows":350},{"contract_month":"202612W4","expiry":"2026-12-23","chain_rows":218,"delta_rows":218},{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":206,"delta_rows":206},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":25200.0,"call_gex_1pct":0.0,"put_gex_1pct":-662290.7334041501,"net_gex_1pct":-662290.7334041501,"gross_gex_1pct":662290.7334041501,"call_oi":0,"put_oi":5249},{"strike":25400.0,"call_gex_1pct":0.0,"put_gex_1pct":-22016.788315193513,"net_gex_1pct":-22016.788315193513,"gross_gex_1pct":22016.788315193513,"call_oi":0,"put_oi":168},{"strike":25600.0,"call_gex_1pct":0.0,"put_gex_1pct":-10077.609654810307,"net_gex_1pct":-10077.609654810307,"gross_gex_1pct":10077.609654810307,"call_oi":0,"put_oi":74},{"strike":25800.0,"call_gex_1pct":0.0,"put_gex_1pct":-6937.773057543302,"net_gex_1pct":-6937.773057543302,"gross_gex_1pct":6937.773057543302,"call_oi":0,"put_oi":49},{"strike":26000.0,"call_gex_1pct":0.0,"put_gex_1pct":-55377.84900942874,"net_gex_1pct":-55377.84900942874,"gross_gex_1pct":55377.84900942874,"call_oi":0,"put_oi":376},{"strike":26200.0,"call_gex_1pct":0.0,"put_gex_1pct":-12569.609573873982,"net_gex_1pct":-12569.609573873982,"gross_gex_1pct":12569.609573873982,"call_oi":0,"put_oi":82},{"strike":26400.0,"call_gex_1pct":0.0,"put_gex_1pct":-12303.81638075503,"net_gex_1pct":-12303.81638075503,"gross_gex_1pct":12303.81638075503,"call_oi":0,"put_oi":57},{"strike":26600.0,"call_gex_1pct":0.0,"put_gex_1pct":-60940.19405961427,"net_gex_1pct":-60940.19405961427,"gross_gex_1pct":60940.19405961427,"call_oi":0,"put_oi":271},{"strike":26800.0,"call_gex_1pct":0.0,"put_gex_1pct":-64324.41326331653,"net_gex_1pct":-64324.41326331653,"gross_gex_1pct":64324.41326331653,"call_oi":0,"put_oi":189},{"strike":27000.0,"call_gex_1pct":0.0,"put_gex_1pct":-443082.4059150407,"net_gex_1pct":-443082.4059150407,"gross_gex_1pct":443082.4059150407,"call_oi":0,"put_oi":577},{"strike":27200.0,"call_gex_1pct":0.0,"put_gex_1pct":-68856.08995646631,"net_gex_1pct":-68856.08995646631,"gross_gex_1pct":68856.08995646631,"call_oi":0,"put_oi":79},{"strike":27400.0,"call_gex_1pct":0.0,"put_gex_1pct":-74650.36024455044,"net_gex_1pct":-74650.36024455044,"gross_gex_1pct":74650.36024455044,"call_oi":0,"put_oi":79},{"strike":27600.0,"call_gex_1pct":0.0,"put_gex_1pct":-43397.579814225464,"net_gex_1pct":-43397.579814225464,"gross_gex_1pct":43397.579814225464,"call_oi":0,"put_oi":41},{"strike":27800.0,"call_gex_1pct":0.0,"put_gex_1pct":-341572.8561395842,"net_gex_1pct":-341572.8561395842,"gross_gex_1pct":341572.8561395842,"call_oi":0,"put_oi":290},{"strike":28000.0,"call_gex_1pct":0.0,"put_gex_1pct":-7272225.24108159,"net_gex_1pct":-7272225.24108159,"gross_gex_1pct":7272225.24108159,"call_oi":0,"put_oi":5578},{"strike":28200.0,"call_gex_1pct":0.0,"put_gex_1pct":-403512.57633047237,"net_gex_1pct":-403512.57633047237,"gross_gex_1pct":403512.57633047237,"call_oi":0,"put_oi":274},{"strike":28400.0,"call_gex_1pct":0.0,"put_gex_1pct":-519776.57278578,"net_gex_1pct":-519776.57278578,"gross_gex_1pct":519776.57278578,"call_oi":0,"put_oi":315},{"strike":28600.0,"call_gex_1pct":0.0,"put_gex_1pct":-185554.36219151548,"net_gex_1pct":-185554.36219151548,"gross_gex_1pct":185554.36219151548,"call_oi":0,"put_oi":101},{"strike":28800.0,"call_gex_1pct":0.0,"put_gex_1pct":-616949.5564027753,"net_gex_1pct":-616949.5564027753,"gross_gex_1pct":616949.5564027753,"call_oi":0,"put_oi":244},{"strike":29000.0,"call_gex_1pct":0.0,"put_gex_1pct":-1846794.990297473,"net_gex_1pct":-1846794.990297473,"gross_gex_1pct":1846794.990297473,"call_oi":0,"put_oi":566},{"strike":29200.0,"call_gex_1pct":0.0,"put_gex_1pct":-855850.1369040689,"net_gex_1pct":-855850.1369040689,"gross_gex_1pct":855850.1369040689,"call_oi":0,"put_oi":248},{"strike":29400.0,"call_gex_1pct":0.0,"put_gex_1pct":-634075.7114136864,"net_gex_1pct":-634075.7114136864,"gross_gex_1pct":634075.7114136864,"call_oi":0,"put_oi":158},{"strike":29600.0,"call_gex_1pct":0.0,"put_gex_1pct":-925123.583255021,"net_gex_1pct":-925123.583255021,"gross_gex_1pct":925123.583255021,"call_oi":0,"put_oi":179},{"strike":29800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1021364.9348132837,"net_gex_1pct":-1021364.9348132837,"gross_gex_1pct":1021364.9348132837,"call_oi":0,"put_oi":184},{"strike":30000.0,"call_gex_1pct":0.0,"put_gex_1pct":-19607511.472352736,"net_gex_1pct":-19607511.472352736,"gross_gex_1pct":19607511.472352736,"call_oi":0,"put_oi":2957},{"strike":30200.0,"call_gex_1pct":0.0,"put_gex_1pct":-510528.6754695108,"net_gex_1pct":-510528.6754695108,"gross_gex_1pct":510528.6754695108,"call_oi":0,"put_oi":68},{"strike":30400.0,"call_gex_1pct":0.0,"put_gex_1pct":-422029.26351411745,"net_gex_1pct":-422029.26351411745,"gross_gex_1pct":422029.26351411745,"call_oi":0,"put_oi":48},{"strike":30600.0,"call_gex_1pct":0.0,"put_gex_1pct":-673770.4412792147,"net_gex_1pct":-673770.4412792147,"gross_gex_1pct":673770.4412792147,"call_oi":0,"put_oi":68},{"strike":30700.0,"call_gex_1pct":0.0,"put_gex_1pct":-210460.9566363769,"net_gex_1pct":-210460.9566363769,"gross_gex_1pct":210460.9566363769,"call_oi":0,"put_oi":20},{"strike":30800.0,"call_gex_1pct":0.0,"put_gex_1pct":-269476.4136227918,"net_gex_1pct":-269476.4136227918,"gross_gex_1pct":269476.4136227918,"call_oi":0,"put_oi":24},{"strike":30900.0,"call_gex_1pct":0.0,"put_gex_1pct":-225377.93709584602,"net_gex_1pct":-225377.93709584602,"gross_gex_1pct":225377.93709584602,"call_oi":0,"put_oi":19},{"strike":31000.0,"call_gex_1pct":0.0,"put_gex_1pct":-7246007.564580284,"net_gex_1pct":-7246007.564580284,"gross_gex_1pct":7246007.564580284,"call_oi":0,"put_oi":569},{"strike":31100.0,"call_gex_1pct":0.0,"put_gex_1pct":-410609.5633629044,"net_gex_1pct":-410609.5633629044,"gross_gex_1pct":410609.5633629044,"call_oi":0,"put_oi":31},{"strike":31200.0,"call_gex_1pct":0.0,"put_gex_1pct":-461820.4951537919,"net_gex_1pct":-461820.4951537919,"gross_gex_1pct":461820.4951537919,"call_oi":0,"put_oi":33},{"strike":31300.0,"call_gex_1pct":0.0,"put_gex_1pct":-770930.1908907116,"net_gex_1pct":-770930.1908907116,"gross_gex_1pct":770930.1908907116,"call_oi":0,"put_oi":53},{"strike":31400.0,"call_gex_1pct":0.0,"put_gex_1pct":-501297.5089448974,"net_gex_1pct":-501297.5089448974,"gross_gex_1pct":501297.5089448974,"call_oi":0,"put_oi":33},{"strike":31500.0,"call_gex_1pct":0.0,"put_gex_1pct":-631498.574839054,"net_gex_1pct":-631498.574839054,"gross_gex_1pct":631498.574839054,"call_oi":0,"put_oi":40},{"strike":31600.0,"call_gex_1pct":0.0,"put_gex_1pct":-1089798.740382234,"net_gex_1pct":-1089798.740382234,"gross_gex_1pct":1089798.740382234,"call_oi":0,"put_oi":64},{"strike":31700.0,"call_gex_1pct":0.0,"put_gex_1pct":-774061.292450701,"net_gex_1pct":-774061.292450701,"gross_gex_1pct":774061.292450701,"call_oi":0,"put_oi":43},{"strike":31800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1295529.8417381826,"net_gex_1pct":-1295529.8417381826,"gross_gex_1pct":1295529.8417381826,"call_oi":0,"put_oi":68},{"strike":31900.0,"call_gex_1pct":0.0,"put_gex_1pct":-1739200.183573278,"net_gex_1pct":-1739200.183573278,"gross_gex_1pct":1739200.183573278,"call_oi":0,"put_oi":88},{"strike":32000.0,"call_gex_1pct":0.0,"put_gex_1pct":-20309514.597873047,"net_gex_1pct":-20309514.597873047,"gross_gex_1pct":20309514.597873047,"call_oi":0,"put_oi":963},{"strike":32100.0,"call_gex_1pct":0.0,"put_gex_1pct":-1610064.399210538,"net_gex_1pct":-1610064.399210538,"gross_gex_1pct":1610064.399210538,"call_oi":0,"put_oi":74},{"strike":32200.0,"call_gex_1pct":0.0,"put_gex_1pct":-1444755.666270601,"net_gex_1pct":-1444755.666270601,"gross_gex_1pct":1444755.666270601,"call_oi":0,"put_oi":64},{"strike":32300.0,"call_gex_1pct":0.0,"put_gex_1pct":-1638100.63433097,"net_gex_1pct":-1638100.63433097,"gross_gex_1pct":1638100.63433097,"call_oi":0,"put_oi":68},{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-2066219.0299389022,"net_gex_1pct":-2066219.0299389022,"gross_gex_1pct":2066219.0299389022,"call_oi":0,"put_oi":82},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-2282592.9259396284,"net_gex_1pct":-2282592.9259396284,"gross_gex_1pct":2282592.9259396284,"call_oi":0,"put_oi":86},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-2809984.2415610147,"net_gex_1pct":-2809984.2415610147,"gross_gex_1pct":2809984.2415610147,"call_oi":0,"put_oi":101},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-2251840.519795347,"net_gex_1pct":-2251840.519795347,"gross_gex_1pct":2251840.519795347,"call_oi":0,"put_oi":78},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-2646682.503308305,"net_gex_1pct":-2646682.503308305,"gross_gex_1pct":2646682.503308305,"call_oi":0,"put_oi":87},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-2521788.598873894,"net_gex_1pct":-2521788.598873894,"gross_gex_1pct":2521788.598873894,"call_oi":0,"put_oi":79},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-41430843.12822666,"net_gex_1pct":-41430843.12822666,"gross_gex_1pct":41430843.12822666,"call_oi":0,"put_oi":1238},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-3716388.8396866303,"net_gex_1pct":-3716388.8396866303,"gross_gex_1pct":3716388.8396866303,"call_oi":0,"put_oi":106},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-10722762.087050093,"net_gex_1pct":-10722762.087050093,"gross_gex_1pct":10722762.087050093,"call_oi":0,"put_oi":290},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-4047264.279515164,"net_gex_1pct":-4047264.279515164,"gross_gex_1pct":4047264.279515164,"call_oi":0,"put_oi":105},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-2634994.598545936,"net_gex_1pct":-2634994.598545936,"gross_gex_1pct":2634994.598545936,"call_oi":0,"put_oi":65},{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-6761374.904725256,"net_gex_1pct":-6761374.904725256,"gross_gex_1pct":6761374.904725256,"call_oi":0,"put_oi":160},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-2400061.4059306877,"net_gex_1pct":-2400061.4059306877,"gross_gex_1pct":2400061.4059306877,"call_oi":0,"put_oi":54},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-2510806.207072905,"net_gex_1pct":-2510806.207072905,"gross_gex_1pct":2510806.207072905,"call_oi":0,"put_oi":54},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-4029941.2415592824,"net_gex_1pct":-4029941.2415592824,"gross_gex_1pct":4029941.2415592824,"call_oi":0,"put_oi":83},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-8099323.939763878,"net_gex_1pct":-8099323.939763878,"gross_gex_1pct":8099323.939763878,"call_oi":0,"put_oi":159},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-56836707.337134145,"net_gex_1pct":-56836707.337134145,"gross_gex_1pct":56836707.337134145,"call_oi":0,"put_oi":1068},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-1670544.8783435011,"net_gex_1pct":-1670544.8783435011,"gross_gex_1pct":1670544.8783435011,"call_oi":0,"put_oi":30},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-6050659.829157458,"net_gex_1pct":-6050659.829157458,"gross_gex_1pct":6050659.829157458,"call_oi":0,"put_oi":104},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-8381252.129404527,"net_gex_1pct":-8381252.129404527,"gross_gex_1pct":8381252.129404527,"call_oi":0,"put_oi":138},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-7412144.885074643,"net_gex_1pct":-7412144.885074643,"gross_gex_1pct":7412144.885074643,"call_oi":0,"put_oi":117},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-75267818.85567029,"net_gex_1pct":-75267818.85567029,"gross_gex_1pct":75267818.85567029,"call_oi":0,"put_oi":1140},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-8730404.63569891,"net_gex_1pct":-8730404.63569891,"gross_gex_1pct":8730404.63569891,"call_oi":0,"put_oi":127},{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-10451231.199866693,"net_gex_1pct":-10451231.199866693,"gross_gex_1pct":10451231.199866693,"call_oi":0,"put_oi":146},{"strike":34800.0,"call_gex_1pct":27916.70154935276,"put_gex_1pct":-9592101.07680564,"net_gex_1pct":-9564184.375256287,"gross_gex_1pct":9620017.778354993,"call_oi":1,"put_oi":129},{"strike":34900.0,"call_gex_1pct":173843.90294814782,"put_gex_1pct":-8340111.642273286,"net_gex_1pct":-8166267.739325139,"gross_gex_1pct":8513955.545221435,"call_oi":3,"put_oi":108},{"strike":35000.0,"call_gex_1pct":7075725.051404169,"put_gex_1pct":-153469958.29831272,"net_gex_1pct":-146394233.24690855,"gross_gex_1pct":160545683.3497169,"call_oi":96,"put_oi":1919},{"strike":35100.0,"call_gex_1pct":85267.02151923734,"put_gex_1pct":-7229125.610881448,"net_gex_1pct":-7143858.589362211,"gross_gex_1pct":7314392.632400685,"call_oi":1,"put_oi":87},{"strike":35200.0,"call_gex_1pct":664096.0484403835,"put_gex_1pct":-7130794.882432167,"net_gex_1pct":-6466698.833991784,"gross_gex_1pct":7794890.930872551,"call_oi":7,"put_oi":83},{"strike":35300.0,"call_gex_1pct":206853.2886465052,"put_gex_1pct":-6102762.325407777,"net_gex_1pct":-5895909.036761272,"gross_gex_1pct":6309615.614054282,"call_oi":2,"put_oi":69},{"strike":35400.0,"call_gex_1pct":668442.6287733357,"put_gex_1pct":-7109361.062950343,"net_gex_1pct":-6440918.4341770075,"gross_gex_1pct":7777803.691723678,"call_oi":6,"put_oi":77},{"strike":35500.0,"call_gex_1pct":3572976.4888643706,"put_gex_1pct":-53773415.65990553,"net_gex_1pct":-50200439.17104116,"gross_gex_1pct":57346392.1487699,"call_oi":30,"put_oi":568},{"strike":35600.0,"call_gex_1pct":502903.08672222256,"put_gex_1pct":-7307752.338991583,"net_gex_1pct":-6804849.252269361,"gross_gex_1pct":7810655.4257138055,"call_oi":4,"put_oi":75},{"strike":35700.0,"call_gex_1pct":2898501.9363281773,"put_gex_1pct":-6837003.160737114,"net_gex_1pct":-3938501.2244089367,"gross_gex_1pct":9735505.097065292,"call_oi":22,"put_oi":68},{"strike":35800.0,"call_gex_1pct":3572976.92327107,"put_gex_1pct":-14175689.592560284,"net_gex_1pct":-10602712.669289215,"gross_gex_1pct":17748666.515831355,"call_oi":26,"put_oi":139},{"strike":35900.0,"call_gex_1pct":2286534.185457919,"put_gex_1pct":-17658661.075851552,"net_gex_1pct":-15372126.890393633,"gross_gex_1pct":19945195.26130947,"call_oi":16,"put_oi":169},{"strike":36000.0,"call_gex_1pct":9020692.180833962,"put_gex_1pct":-130833685.073382,"net_gex_1pct":-121812992.89254804,"gross_gex_1pct":139854377.25421596,"call_oi":60,"put_oi":1216},{"strike":36100.0,"call_gex_1pct":4920820.276884075,"put_gex_1pct":-8511086.62558879,"net_gex_1pct":-3590266.3487047143,"gross_gex_1pct":13431906.902472865,"call_oi":32,"put_oi":78},{"strike":36200.0,"call_gex_1pct":2568268.7325870134,"put_gex_1pct":-9265125.892987244,"net_gex_1pct":-6696857.16040023,"gross_gex_1pct":11833394.625574257,"call_oi":16,"put_oi":82},{"strike":36300.0,"call_gex_1pct":6387751.379370785,"put_gex_1pct":-16598923.067711351,"net_gex_1pct":-10211171.688340567,"gross_gex_1pct":22986674.447082136,"call_oi":39,"put_oi":148},{"strike":36400.0,"call_gex_1pct":617452689.926293,"put_gex_1pct":-29462673.76577554,"net_gex_1pct":587990016.1605175,"gross_gex_1pct":646915363.6920686,"call_oi":3755,"put_oi":255},{"strike":36500.0,"call_gex_1pct":316384963.2545507,"put_gex_1pct":-86919167.08360228,"net_gex_1pct":229465796.17094842,"gross_gex_1pct":403304130.338153,"call_oi":1903,"put_oi":742},{"strike":36600.0,"call_gex_1pct":621454742.3079405,"put_gex_1pct":-28739279.146983474,"net_gex_1pct":592715463.160957,"gross_gex_1pct":650194021.454924,"call_oi":3640,"put_oi":246},{"strike":36700.0,"call_gex_1pct":539139226.611092,"put_gex_1pct":-18221822.670121063,"net_gex_1pct":520917403.9409709,"gross_gex_1pct":557361049.281213,"call_oi":3124,"put_oi":153},{"strike":36800.0,"call_gex_1pct":24549158.308802992,"put_gex_1pct":-27705866.23242232,"net_gex_1pct":-3156707.923619326,"gross_gex_1pct":52255024.541225314,"call_oi":143,"put_oi":232},{"strike":36900.0,"call_gex_1pct":17525634.614667036,"put_gex_1pct":-7067134.861695442,"net_gex_1pct":10458499.752971593,"gross_gex_1pct":24592769.476362478,"call_oi":101,"put_oi":60},{"strike":37000.0,"call_gex_1pct":75857346.90522048,"put_gex_1pct":-131945753.42646378,"net_gex_1pct":-56088406.521243304,"gross_gex_1pct":207803100.33168426,"call_oi":443,"put_oi":1105},{"strike":37100.0,"call_gex_1pct":18369087.887786075,"put_gex_1pct":-35999904.465582736,"net_gex_1pct":-17630816.57779666,"gross_gex_1pct":54368992.35336881,"call_oi":107,"put_oi":304},{"strike":37200.0,"call_gex_1pct":19895187.481459215,"put_gex_1pct":-17734728.211191464,"net_gex_1pct":2160459.270267751,"gross_gex_1pct":37629915.692650676,"call_oi":118,"put_oi":151},{"strike":37300.0,"call_gex_1pct":9339366.157967173,"put_gex_1pct":-9435325.264290018,"net_gex_1pct":-95959.10632284544,"gross_gex_1pct":18774691.422257192,"call_oi":57,"put_oi":81},{"strike":37400.0,"call_gex_1pct":13656814.540506365,"put_gex_1pct":-10512723.70577659,"net_gex_1pct":3144090.834729774,"gross_gex_1pct":24169538.246282957,"call_oi":85,"put_oi":91},{"strike":37500.0,"call_gex_1pct":62369789.002417155,"put_gex_1pct":-39908615.48401663,"net_gex_1pct":22461173.518400528,"gross_gex_1pct":102278404.48643377,"call_oi":400,"put_oi":352},{"strike":37550.0,"call_gex_1pct":6856375.16657318,"put_gex_1pct":-3129190.775880971,"net_gex_1pct":3727184.390692209,"gross_gex_1pct":9985565.942454152,"call_oi":44,"put_oi":28},{"strike":37600.0,"call_gex_1pct":25130330.781016413,"put_gex_1pct":-26152623.633745346,"net_gex_1pct":-1022292.8527289331,"gross_gex_1pct":51282954.41476176,"call_oi":165,"put_oi":235},{"strike":37650.0,"call_gex_1pct":6948356.92611745,"put_gex_1pct":-1218932.508055024,"net_gex_1pct":5729424.418062426,"gross_gex_1pct":8167289.434172474,"call_oi":46,"put_oi":11},{"strike":37700.0,"call_gex_1pct":10400414.135425413,"put_gex_1pct":-8193485.86157859,"net_gex_1pct":2206928.273846823,"gross_gex_1pct":18593899.997004002,"call_oi":70,"put_oi":75},{"strike":37750.0,"call_gex_1pct":1725677.9938629982,"put_gex_1pct":-1508065.7919323507,"net_gex_1pct":217612.20193064748,"gross_gex_1pct":3233743.7857953487,"call_oi":12,"put_oi":14},{"strike":37800.0,"call_gex_1pct":16220135.1230496,"put_gex_1pct":-9758990.224968396,"net_gex_1pct":6461144.898081204,"gross_gex_1pct":25979125.348017998,"call_oi":114,"put_oi":91},{"strike":37850.0,"call_gex_1pct":7578176.065356914,"put_gex_1pct":-846013.5794835489,"net_gex_1pct":6732162.485873365,"gross_gex_1pct":8424189.644840462,"call_oi":54,"put_oi":8},{"strike":37900.0,"call_gex_1pct":340616056.55443114,"put_gex_1pct":-12932512.896306427,"net_gex_1pct":327683543.6581247,"gross_gex_1pct":353548569.4507376,"call_oi":2476,"put_oi":124},{"strike":37950.0,"call_gex_1pct":6463963.588069014,"put_gex_1pct":-2263096.016990177,"net_gex_1pct":4200867.571078837,"gross_gex_1pct":8727059.605059192,"call_oi":48,"put_oi":22},{"strike":38000.0,"call_gex_1pct":342715509.0750014,"put_gex_1pct":-150379247.79176092,"net_gex_1pct":192336261.2832405,"gross_gex_1pct":493094756.86676234,"call_oi":2608,"put_oi":1482},{"strike":38050.0,"call_gex_1pct":2573585.038878573,"put_gex_1pct":-2302302.840627897,"net_gex_1pct":271282.19825067604,"gross_gex_1pct":4875887.879506471,"call_oi":20,"put_oi":23},{"strike":38100.0,"call_gex_1pct":15188121.095758716,"put_gex_1pct":-7801664.299316384,"net_gex_1pct":7386456.796442332,"gross_gex_1pct":22989785.395075098,"call_oi":121,"put_oi":79},{"strike":38150.0,"call_gex_1pct":7678801.146158954,"put_gex_1pct":-2728157.8664296316,"net_gex_1pct":4950643.2797293225,"gross_gex_1pct":10406959.012588587,"call_oi":63,"put_oi":28},{"strike":38200.0,"call_gex_1pct":173993721.1810379,"put_gex_1pct":-10574898.957469089,"net_gex_1pct":163418822.22356883,"gross_gex_1pct":184568620.13850698,"call_oi":1452,"put_oi":110},{"strike":38250.0,"call_gex_1pct":2910987.230456381,"put_gex_1pct":-1517718.8174811373,"net_gex_1pct":1393268.4129752438,"gross_gex_1pct":4428706.047937518,"call_oi":25,"put_oi":16},{"strike":38300.0,"call_gex_1pct":9214233.46241621,"put_gex_1pct":-7019900.2578533515,"net_gex_1pct":2194333.2045628577,"gross_gex_1pct":16234133.72026956,"call_oi":81,"put_oi":75},{"strike":38350.0,"call_gex_1pct":1881098.0337043542,"put_gex_1pct":-2124227.7971986826,"net_gex_1pct":-243129.76349432836,"gross_gex_1pct":4005325.8309030365,"call_oi":17,"put_oi":23},{"strike":38400.0,"call_gex_1pct":10660428.964547627,"put_gex_1pct":-9770520.737109883,"net_gex_1pct":889908.2274377439,"gross_gex_1pct":20430949.70165751,"call_oi":99,"put_oi":108},{"strike":38450.0,"call_gex_1pct":5336582.9812158905,"put_gex_1pct":-2589275.078551329,"net_gex_1pct":2747307.9026645613,"gross_gex_1pct":7925858.05976722,"call_oi":51,"put_oi":29},{"strike":38500.0,"call_gex_1pct":102686241.16241372,"put_gex_1pct":-70893462.56577261,"net_gex_1pct":31792778.59664111,"gross_gex_1pct":173579703.7281863,"call_oi":1010,"put_oi":799},{"strike":38550.0,"call_gex_1pct":2173205.688973034,"put_gex_1pct":-2174001.48192,"net_gex_1pct":-795.792946966365,"gross_gex_1pct":4347207.170893034,"call_oi":22,"put_oi":25},{"strike":38600.0,"call_gex_1pct":52856086.818683796,"put_gex_1pct":-9293297.130136585,"net_gex_1pct":43562789.68854721,"gross_gex_1pct":62149383.94882038,"call_oi":552,"put_oi":109},{"strike":38650.0,"call_gex_1pct":3061832.2974452656,"put_gex_1pct":-10771231.291656647,"net_gex_1pct":-7709398.994211381,"gross_gex_1pct":13833063.589101912,"call_oi":33,"put_oi":128},{"strike":38700.0,"call_gex_1pct":29432947.568163753,"put_gex_1pct":-5315172.020217344,"net_gex_1pct":24117775.54794641,"gross_gex_1pct":34748119.5883811,"call_oi":327,"put_oi":64},{"strike":38750.0,"call_gex_1pct":4531019.522320565,"put_gex_1pct":-488879.07705146185,"net_gex_1pct":4042140.445269103,"gross_gex_1pct":5019898.5993720265,"call_oi":52,"put_oi":6},{"strike":38800.0,"call_gex_1pct":29538851.323427346,"put_gex_1pct":-46482085.569222756,"net_gex_1pct":-16943234.24579541,"gross_gex_1pct":76020936.8926501,"call_oi":351,"put_oi":578},{"strike":38850.0,"call_gex_1pct":5386324.084326216,"put_gex_1pct":-1894466.4450239653,"net_gex_1pct":3491857.639302251,"gross_gex_1pct":7280790.529350181,"call_oi":66,"put_oi":24},{"strike":38900.0,"call_gex_1pct":15536026.52459072,"put_gex_1pct":-19376318.063189108,"net_gex_1pct":-3840291.5385983884,"gross_gex_1pct":34912344.58777983,"call_oi":198,"put_oi":250},{"strike":38950.0,"call_gex_1pct":3943780.2975321836,"put_gex_1pct":-2524751.2092674207,"net_gex_1pct":1419029.088264763,"gross_gex_1pct":6468531.506799605,"call_oi":52,"put_oi":33},{"strike":39000.0,"call_gex_1pct":83870499.55685994,"put_gex_1pct":-57842655.4104287,"net_gex_1pct":26027844.146431237,"gross_gex_1pct":141713154.96728864,"call_oi":1145,"put_oi":766},{"strike":39050.0,"call_gex_1pct":3816735.8536001476,"put_gex_1pct":-1038578.041691333,"net_gex_1pct":2778157.8119088146,"gross_gex_1pct":4855313.895291481,"call_oi":54,"put_oi":14},{"strike":39100.0,"call_gex_1pct":9469757.044444911,"put_gex_1pct":-6809112.707780727,"net_gex_1pct":2660644.336664184,"gross_gex_1pct":16278869.752225637,"call_oi":139,"put_oi":93},{"strike":39150.0,"call_gex_1pct":5018029.772825105,"put_gex_1pct":-1942824.7565471241,"net_gex_1pct":3075205.016277981,"gross_gex_1pct":6960854.529372229,"call_oi":76,"put_oi":27},{"strike":39200.0,"call_gex_1pct":30267229.796235997,"put_gex_1pct":-4473770.231648798,"net_gex_1pct":25793459.5645872,"gross_gex_1pct":34741000.027884796,"call_oi":484,"put_oi":63},{"strike":39250.0,"call_gex_1pct":3266543.4083203226,"put_gex_1pct":-1186875.822571731,"net_gex_1pct":2079667.5857485917,"gross_gex_1pct":4453419.230892054,"call_oi":54,"put_oi":17},{"strike":39300.0,"call_gex_1pct":6719143.171098702,"put_gex_1pct":-6934478.716013706,"net_gex_1pct":-215335.54491500463,"gross_gex_1pct":13653621.887112409,"call_oi":116,"put_oi":101},{"strike":39350.0,"call_gex_1pct":3051752.0101257893,"put_gex_1pct":-1693894.4570635504,"net_gex_1pct":1357857.553062239,"gross_gex_1pct":4745646.46718934,"call_oi":55,"put_oi":25},{"strike":39400.0,"call_gex_1pct":10557357.836361593,"put_gex_1pct":-3599342.1442701602,"net_gex_1pct":6958015.692091432,"gross_gex_1pct":14156699.980631754,"call_oi":196,"put_oi":54},{"strike":39450.0,"call_gex_1pct":2717915.1999619002,"put_gex_1pct":-262347.5724457863,"net_gex_1pct":2455567.627516114,"gross_gex_1pct":2980262.7724076863,"call_oi":53,"put_oi":4},{"strike":39500.0,"call_gex_1pct":26945814.83279865,"put_gex_1pct":-6584253.445847098,"net_gex_1pct":20361561.38695155,"gross_gex_1pct":33530068.278645746,"call_oi":554,"put_oi":102},{"strike":39550.0,"call_gex_1pct":2556091.5736606186,"put_gex_1pct":-191109.0055731082,"net_gex_1pct":2364982.5680875103,"gross_gex_1pct":2747200.579233727,"call_oi":54,"put_oi":3},{"strike":39600.0,"call_gex_1pct":5964950.565551503,"put_gex_1pct":-3700254.1710877474,"net_gex_1pct":2264696.394463755,"gross_gex_1pct":9665204.73663925,"call_oi":130,"put_oi":59},{"strike":39650.0,"call_gex_1pct":727567.126413831,"put_gex_1pct":-61758.0927595568,"net_gex_1pct":665809.0336542742,"gross_gex_1pct":789325.2191733879,"call_oi":17,"put_oi":1},{"strike":39700.0,"call_gex_1pct":5270824.514789943,"put_gex_1pct":-2737239.5538557274,"net_gex_1pct":2533584.960934215,"gross_gex_1pct":8008064.06864567,"call_oi":128,"put_oi":45},{"strike":39750.0,"call_gex_1pct":938516.0133606498,"put_gex_1pct":-239693.52483522077,"net_gex_1pct":698822.488525429,"gross_gex_1pct":1178209.5381958706,"call_oi":24,"put_oi":4},{"strike":39800.0,"call_gex_1pct":8781168.034967199,"put_gex_1pct":-7569253.601542084,"net_gex_1pct":1211914.4334251154,"gross_gex_1pct":16350421.636509283,"call_oi":231,"put_oi":128},{"strike":39850.0,"call_gex_1pct":1427506.8196664215,"put_gex_1pct":-174812.75337324143,"net_gex_1pct":1252694.06629318,"gross_gex_1pct":1602319.573039663,"call_oi":40,"put_oi":3},{"strike":39900.0,"call_gex_1pct":3258506.6782555985,"put_gex_1pct":-2010076.5154483665,"net_gex_1pct":1248430.162807232,"gross_gex_1pct":5268583.193703965,"call_oi":94,"put_oi":35},{"strike":39950.0,"call_gex_1pct":1711140.889940283,"put_gex_1pct":-113226.73604776642,"net_gex_1pct":1597914.1538925166,"gross_gex_1pct":1824367.6259880494,"call_oi":53,"put_oi":2},{"strike":40000.0,"call_gex_1pct":95407906.29950634,"put_gex_1pct":-75019194.81294532,"net_gex_1pct":20388711.486561015,"gross_gex_1pct":170427101.11245167,"call_oi":3046,"put_oi":1344},{"strike":40050.0,"call_gex_1pct":855082.6942400273,"put_gex_1pct":-385303.5456027863,"net_gex_1pct":469779.14863724104,"gross_gex_1pct":1240386.2398428137,"call_oi":29,"put_oi":7},{"strike":40100.0,"call_gex_1pct":4135155.5207987623,"put_gex_1pct":-2389886.5192200853,"net_gex_1pct":1745269.001578677,"gross_gex_1pct":6525042.040018847,"call_oi":148,"put_oi":44},{"strike":40150.0,"call_gex_1pct":848563.4242732388,"put_gex_1pct":-375016.1785408416,"net_gex_1pct":473547.24573239713,"gross_gex_1pct":1223579.6028140804,"call_oi":31,"put_oi":7},{"strike":40200.0,"call_gex_1pct":10523288.485888066,"put_gex_1pct":-6183556.72395289,"net_gex_1pct":4339731.761935175,"gross_gex_1pct":16706845.209840957,"call_oi":424,"put_oi":117},{"strike":40250.0,"call_gex_1pct":462142.11380156147,"put_gex_1pct":0.0,"net_gex_1pct":462142.11380156147,"gross_gex_1pct":462142.11380156147,"call_oi":19,"put_oi":0},{"strike":40300.0,"call_gex_1pct":1859848.8808161207,"put_gex_1pct":-2006923.0155054438,"net_gex_1pct":-147074.13468932314,"gross_gex_1pct":3866771.8963215644,"call_oi":78,"put_oi":39},{"strike":40350.0,"call_gex_1pct":329297.9768895862,"put_gex_1pct":-152369.18812511308,"net_gex_1pct":176928.7887644731,"gross_gex_1pct":481667.1650146993,"call_oi":15,"put_oi":3},{"strike":40400.0,"call_gex_1pct":4379119.095004719,"put_gex_1pct":-3459404.383153747,"net_gex_1pct":919714.7118509719,"gross_gex_1pct":7838523.478158466,"call_oi":207,"put_oi":69},{"strike":40450.0,"call_gex_1pct":799437.9084416014,"put_gex_1pct":-247493.40209376518,"net_gex_1pct":551944.5063478362,"gross_gex_1pct":1046931.3105353666,"call_oi":40,"put_oi":5},{"strike":40500.0,"call_gex_1pct":10431001.723101074,"put_gex_1pct":-5962912.168945887,"net_gex_1pct":4468089.554155187,"gross_gex_1pct":16393913.892046962,"call_oi":532,"put_oi":122},{"strike":40550.0,"call_gex_1pct":1299594.9423980021,"put_gex_1pct":-144806.13671689265,"net_gex_1pct":1154788.8056811094,"gross_gex_1pct":1444401.0791148948,"call_oi":72,"put_oi":3},{"strike":40600.0,"call_gex_1pct":2037125.9108547196,"put_gex_1pct":-3814025.8991030944,"net_gex_1pct":-1776899.9882483748,"gross_gex_1pct":5851151.8099578135,"call_oi":115,"put_oi":80},{"strike":40650.0,"call_gex_1pct":679260.0622622216,"put_gex_1pct":-188382.723240009,"net_gex_1pct":490877.33902221255,"gross_gex_1pct":867642.7855022306,"call_oi":40,"put_oi":4},{"strike":40700.0,"call_gex_1pct":1528376.2919727296,"put_gex_1pct":-1301267.8818947542,"net_gex_1pct":227108.41007797536,"gross_gex_1pct":2829644.1738674836,"call_oi":94,"put_oi":28},{"strike":40750.0,"call_gex_1pct":2944548.760894853,"put_gex_1pct":-229581.11808098323,"net_gex_1pct":2714967.6428138698,"gross_gex_1pct":3174129.8789758366,"call_oi":196,"put_oi":5},{"strike":40800.0,"call_gex_1pct":1349321.9587476328,"put_gex_1pct":-13883583.636687204,"net_gex_1pct":-12534261.677939571,"gross_gex_1pct":15232905.595434837,"call_oi":92,"put_oi":306},{"strike":40850.0,"call_gex_1pct":533069.1724304722,"put_gex_1pct":-358706.6819556014,"net_gex_1pct":174362.49047487084,"gross_gex_1pct":891775.8543860735,"call_oi":37,"put_oi":8},{"strike":40900.0,"call_gex_1pct":764311.2559174872,"put_gex_1pct":-1506787.1798119098,"net_gex_1pct":-742475.9238944226,"gross_gex_1pct":2271098.435729397,"call_oi":55,"put_oi":34},{"strike":40950.0,"call_gex_1pct":1071657.6821542212,"put_gex_1pct":-175230.45998265842,"net_gex_1pct":896427.2221715628,"gross_gex_1pct":1246888.1421368797,"call_oi":80,"put_oi":4},{"strike":41000.0,"call_gex_1pct":19661403.869817022,"put_gex_1pct":-28670563.592940867,"net_gex_1pct":-9009159.723123845,"gross_gex_1pct":48331967.462757885,"call_oi":1545,"put_oi":662},{"strike":41050.0,"call_gex_1pct":367245.0982594952,"put_gex_1pct":-171284.4141907825,"net_gex_1pct":195960.68406871273,"gross_gex_1pct":538529.5124502777,"call_oi":30,"put_oi":4},{"strike":41100.0,"call_gex_1pct":4097349.1050782204,"put_gex_1pct":-889214.9220291289,"net_gex_1pct":3208134.1830490916,"gross_gex_1pct":4986564.02710735,"call_oi":351,"put_oi":21},{"strike":41150.0,"call_gex_1pct":711036.3401106664,"put_gex_1pct":0.0,"net_gex_1pct":711036.3401106664,"gross_gex_1pct":711036.3401106664,"call_oi":64,"put_oi":0},{"strike":41200.0,"call_gex_1pct":2810439.447169057,"put_gex_1pct":-3396303.864748538,"net_gex_1pct":-585864.4175794809,"gross_gex_1pct":6206743.311917596,"call_oi":264,"put_oi":82},{"strike":41250.0,"call_gex_1pct":539921.8188743788,"put_gex_1pct":-122910.1423981211,"net_gex_1pct":417011.67647625774,"gross_gex_1pct":662831.9612724999,"call_oi":53,"put_oi":3},{"strike":41300.0,"call_gex_1pct":1743858.519223482,"put_gex_1pct":-2958757.3348536934,"net_gex_1pct":-1214898.8156302113,"gross_gex_1pct":4702615.854077175,"call_oi":174,"put_oi":73},{"strike":41350.0,"call_gex_1pct":371181.0470669672,"put_gex_1pct":-80201.38638087023,"net_gex_1pct":290979.66068609693,"gross_gex_1pct":451382.4334478374,"call_oi":38,"put_oi":2},{"strike":41400.0,"call_gex_1pct":752068.3256341502,"put_gex_1pct":-1706201.2545099633,"net_gex_1pct":-954132.9288758131,"gross_gex_1pct":2458269.5801441134,"call_oi":79,"put_oi":43},{"strike":41450.0,"call_gex_1pct":241220.8588632941,"put_gex_1pct":0.0,"net_gex_1pct":241220.8588632941,"gross_gex_1pct":241220.8588632941,"call_oi":26,"put_oi":0},{"strike":41500.0,"call_gex_1pct":1863258.8968314603,"put_gex_1pct":-2953422.411812007,"net_gex_1pct":-1090163.5149805467,"gross_gex_1pct":4816681.308643468,"call_oi":204,"put_oi":76},{"strike":41550.0,"call_gex_1pct":178045.66135863867,"put_gex_1pct":-769273.2808642368,"net_gex_1pct":-591227.6195055981,"gross_gex_1pct":947318.9422228754,"call_oi":20,"put_oi":20},{"strike":41600.0,"call_gex_1pct":1978185.7219664026,"put_gex_1pct":-2094080.6485030125,"net_gex_1pct":-115894.92653660988,"gross_gex_1pct":4072266.370469415,"call_oi":228,"put_oi":55},{"strike":41650.0,"call_gex_1pct":324731.00002568454,"put_gex_1pct":0.0,"net_gex_1pct":324731.00002568454,"gross_gex_1pct":324731.00002568454,"call_oi":38,"put_oi":0},{"strike":41700.0,"call_gex_1pct":674664.369670944,"put_gex_1pct":-1716603.1286609853,"net_gex_1pct":-1041938.7589900412,"gross_gex_1pct":2391267.4983319296,"call_oi":81,"put_oi":46},{"strike":41750.0,"call_gex_1pct":308468.05680683925,"put_gex_1pct":0.0,"net_gex_1pct":308468.05680683925,"gross_gex_1pct":308468.05680683925,"call_oi":38,"put_oi":0},{"strike":41800.0,"call_gex_1pct":1159836.1541188632,"put_gex_1pct":-1756271.4169277402,"net_gex_1pct":-596435.262808877,"gross_gex_1pct":2916107.5710466034,"call_oi":145,"put_oi":48},{"strike":41850.0,"call_gex_1pct":79789.77256388769,"put_gex_1pct":-72469.7458831993,"net_gex_1pct":7320.026680688388,"gross_gex_1pct":152259.51844708697,"call_oi":11,"put_oi":2},{"strike":41900.0,"call_gex_1pct":1532393.2733712774,"put_gex_1pct":-7572212.695970169,"net_gex_1pct":-6039819.422598892,"gross_gex_1pct":9104605.969341446,"call_oi":233,"put_oi":211},{"strike":41950.0,"call_gex_1pct":60821.02365245112,"put_gex_1pct":-71091.97575939588,"net_gex_1pct":-10270.952106944758,"gross_gex_1pct":131912.999411847,"call_oi":10,"put_oi":2},{"strike":42000.0,"call_gex_1pct":10090095.997234678,"put_gex_1pct":-14225194.58056448,"net_gex_1pct":-4135098.5833298024,"gross_gex_1pct":24315290.577799156,"call_oi":1683,"put_oi":404},{"strike":42050.0,"call_gex_1pct":1400182.0610136066,"put_gex_1pct":0.0,"net_gex_1pct":1400182.0610136066,"gross_gex_1pct":1400182.0610136066,"call_oi":241,"put_oi":0},{"strike":42100.0,"call_gex_1pct":2563849.9507041294,"put_gex_1pct":-2799239.7434536805,"net_gex_1pct":-235389.79274955112,"gross_gex_1pct":5363089.69415781,"call_oi":464,"put_oi":81},{"strike":42150.0,"call_gex_1pct":78637.79680120057,"put_gex_1pct":-136963.82802762283,"net_gex_1pct":-58326.03122642226,"gross_gex_1pct":215601.6248288234,"call_oi":15,"put_oi":4},{"strike":42200.0,"call_gex_1pct":2492512.034003909,"put_gex_1pct":-1933950.2431835446,"net_gex_1pct":558561.7908203646,"gross_gex_1pct":4426462.277187454,"call_oi":492,"put_oi":57},{"strike":42250.0,"call_gex_1pct":73385.8295736936,"put_gex_1pct":-134489.43467617992,"net_gex_1pct":-61103.605102486326,"gross_gex_1pct":207875.26424987352,"call_oi":15,"put_oi":4},{"strike":42300.0,"call_gex_1pct":1019985.2854972109,"put_gex_1pct":-13961516.678974085,"net_gex_1pct":-12941531.393476874,"gross_gex_1pct":14981501.964471295,"call_oi":232,"put_oi":419},{"strike":42350.0,"call_gex_1pct":46574.540999497214,"put_gex_1pct":-33024.87075093346,"net_gex_1pct":13549.67024856375,"gross_gex_1pct":79599.41175043068,"call_oi":12,"put_oi":1},{"strike":42400.0,"call_gex_1pct":197039.70080840972,"put_gex_1pct":-1014745.232115612,"net_gex_1pct":-817705.5313072023,"gross_gex_1pct":1211784.9329240217,"call_oi":59,"put_oi":31},{"strike":42450.0,"call_gex_1pct":55103.125519268186,"put_gex_1pct":0.0,"net_gex_1pct":55103.125519268186,"gross_gex_1pct":55103.125519268186,"call_oi":19,"put_oi":0},{"strike":42500.0,"call_gex_1pct":1370183.4525607645,"put_gex_1pct":-2090788.3898760523,"net_gex_1pct":-720604.9373152878,"gross_gex_1pct":3460971.8424368165,"call_oi":503,"put_oi":65},{"strike":42550.0,"call_gex_1pct":141805.2715820253,"put_gex_1pct":-63778.30483226962,"net_gex_1pct":78026.9667497557,"gross_gex_1pct":205583.57641429492,"call_oi":59,"put_oi":2},{"strike":42600.0,"call_gex_1pct":317802.90856629785,"put_gex_1pct":-1201441.3727569124,"net_gex_1pct":-883638.4641906145,"gross_gex_1pct":1519244.2813232103,"call_oi":134,"put_oi":38},{"strike":42650.0,"call_gex_1pct":37307.907851693155,"put_gex_1pct":0.0,"net_gex_1pct":37307.907851693155,"gross_gex_1pct":37307.907851693155,"call_oi":17,"put_oi":0},{"strike":42700.0,"call_gex_1pct":155950.3253110257,"put_gex_1pct":-652796.4724116946,"net_gex_1pct":-496846.14710066887,"gross_gex_1pct":808746.7977227203,"call_oi":72,"put_oi":21},{"strike":42750.0,"call_gex_1pct":21890.811040809855,"put_gex_1pct":0.0,"net_gex_1pct":21890.811040809855,"gross_gex_1pct":21890.811040809855,"call_oi":11,"put_oi":0},{"strike":42800.0,"call_gex_1pct":873469.3058284508,"put_gex_1pct":-519709.6085781284,"net_gex_1pct":353759.69725032244,"gross_gex_1pct":1393178.9144065792,"call_oi":482,"put_oi":17},{"strike":42850.0,"call_gex_1pct":25046.554715604238,"put_gex_1pct":0.0,"net_gex_1pct":25046.554715604238,"gross_gex_1pct":25046.554715604238,"call_oi":14,"put_oi":0},{"strike":42900.0,"call_gex_1pct":123647.68067744149,"put_gex_1pct":-721750.1631637735,"net_gex_1pct":-598102.482486332,"gross_gex_1pct":845397.843841215,"call_oi":70,"put_oi":24},{"strike":42950.0,"call_gex_1pct":6361.809954498554,"put_gex_1pct":0.0,"net_gex_1pct":6361.809954498554,"gross_gex_1pct":6361.809954498554,"call_oi":4,"put_oi":0},{"strike":43000.0,"call_gex_1pct":3408201.884210372,"put_gex_1pct":-3905896.674078309,"net_gex_1pct":-497694.7898679371,"gross_gex_1pct":7314098.55828868,"call_oi":2170,"put_oi":132},{"strike":43050.0,"call_gex_1pct":232674.18519734655,"put_gex_1pct":0.0,"net_gex_1pct":232674.18519734655,"gross_gex_1pct":232674.18519734655,"call_oi":150,"put_oi":0},{"strike":43100.0,"call_gex_1pct":306424.89737235015,"put_gex_1pct":-640685.6443931898,"net_gex_1pct":-334260.74702083966,"gross_gex_1pct":947110.5417655399,"call_oi":200,"put_oi":22},{"strike":43150.0,"call_gex_1pct":193725.21834430282,"put_gex_1pct":0.0,"net_gex_1pct":193725.21834430282,"gross_gex_1pct":193725.21834430282,"call_oi":128,"put_oi":0},{"strike":43200.0,"call_gex_1pct":236243.425849714,"put_gex_1pct":-544694.3027166867,"net_gex_1pct":-308450.8768669728,"gross_gex_1pct":780937.7285664007,"call_oi":158,"put_oi":19},{"strike":43250.0,"call_gex_1pct":278572.3077192203,"put_gex_1pct":0.0,"net_gex_1pct":278572.3077192203,"gross_gex_1pct":278572.3077192203,"call_oi":210,"put_oi":0},{"strike":43300.0,"call_gex_1pct":386664.8815464937,"put_gex_1pct":-338731.8602865607,"net_gex_1pct":47933.02125993295,"gross_gex_1pct":725396.7418330545,"call_oi":295,"put_oi":12},{"strike":43400.0,"call_gex_1pct":307212.49842282705,"put_gex_1pct":-834002.9973039461,"net_gex_1pct":-526790.4988811191,"gross_gex_1pct":1141215.495726773,"call_oi":240,"put_oi":30},{"strike":43500.0,"call_gex_1pct":371418.76159766427,"put_gex_1pct":-356003.8494653549,"net_gex_1pct":15414.912132309342,"gross_gex_1pct":727422.6110630191,"call_oi":297,"put_oi":13},{"strike":43600.0,"call_gex_1pct":229776.14032765062,"put_gex_1pct":-809447.2565867534,"net_gex_1pct":-579671.1162591028,"gross_gex_1pct":1039223.396914404,"call_oi":188,"put_oi":30},{"strike":43700.0,"call_gex_1pct":252129.9873245897,"put_gex_1pct":-425433.66887073516,"net_gex_1pct":-173303.68154614547,"gross_gex_1pct":677563.6561953248,"call_oi":211,"put_oi":16},{"strike":43800.0,"call_gex_1pct":241912.41791661482,"put_gex_1pct":-340710.99313697964,"net_gex_1pct":-98798.57522036482,"gross_gex_1pct":582623.4110535944,"call_oi":207,"put_oi":13},{"strike":43900.0,"call_gex_1pct":234387.2438488592,"put_gex_1pct":-284217.33501828054,"net_gex_1pct":-49830.09116942136,"gross_gex_1pct":518604.57886713976,"call_oi":205,"put_oi":11},{"strike":44000.0,"call_gex_1pct":1892162.5204954466,"put_gex_1pct":-6420303.610106553,"net_gex_1pct":-4528141.089611107,"gross_gex_1pct":8312466.130601999,"call_oi":1691,"put_oi":252},{"strike":44100.0,"call_gex_1pct":175270.174054665,"put_gex_1pct":-201012.10006101438,"net_gex_1pct":-25741.926006349386,"gross_gex_1pct":376282.2741156794,"call_oi":160,"put_oi":8},{"strike":44200.0,"call_gex_1pct":187730.14165127094,"put_gex_1pct":-1896156.830349919,"net_gex_1pct":-1708426.688698648,"gross_gex_1pct":2083886.9720011898,"call_oi":175,"put_oi":77},{"strike":44300.0,"call_gex_1pct":203862.20050286056,"put_gex_1pct":-194341.07903078452,"net_gex_1pct":9521.121472076047,"gross_gex_1pct":398203.2795336451,"call_oi":194,"put_oi":8},{"strike":44400.0,"call_gex_1pct":250582.21642716211,"put_gex_1pct":-910802.9318005702,"net_gex_1pct":-660220.715373408,"gross_gex_1pct":1161385.1482277324,"call_oi":277,"put_oi":38},{"strike":44500.0,"call_gex_1pct":1603853.4099786405,"put_gex_1pct":-165568.76276978277,"net_gex_1pct":1438284.6472088578,"gross_gex_1pct":1769422.1727484232,"call_oi":1809,"put_oi":7},{"strike":44600.0,"call_gex_1pct":97346.7304609611,"put_gex_1pct":-700346.2247232639,"net_gex_1pct":-602999.4942623028,"gross_gex_1pct":797692.955184225,"call_oi":112,"put_oi":30},{"strike":44700.0,"call_gex_1pct":34092.51862396077,"put_gex_1pct":-115223.93468920242,"net_gex_1pct":-81131.41606524165,"gross_gex_1pct":149316.4533131632,"call_oi":40,"put_oi":5},{"strike":44800.0,"call_gex_1pct":90288.84830113569,"put_gex_1pct":-273025.6806877917,"net_gex_1pct":-182736.83238665602,"gross_gex_1pct":363314.5289889274,"call_oi":108,"put_oi":12},{"strike":44900.0,"call_gex_1pct":451125.0510477934,"put_gex_1pct":-44933.33580579915,"net_gex_1pct":406191.71524199424,"gross_gex_1pct":496058.3868535926,"call_oi":550,"put_oi":2},{"strike":45000.0,"call_gex_1pct":1249279.828437682,"put_gex_1pct":-2862267.115838659,"net_gex_1pct":-1612987.287400977,"gross_gex_1pct":4111546.9442763412,"call_oi":1552,"put_oi":129},{"strike":45100.0,"call_gex_1pct":50569.53094550246,"put_gex_1pct":-131497.47718478017,"net_gex_1pct":-80927.94623927772,"gross_gex_1pct":182067.00813028263,"call_oi":64,"put_oi":6},{"strike":45200.0,"call_gex_1pct":41893.65554630649,"put_gex_1pct":-238159.0666839753,"net_gex_1pct":-196265.41113766882,"gross_gex_1pct":280052.7222302818,"call_oi":54,"put_oi":11},{"strike":45300.0,"call_gex_1pct":33734.62973366598,"put_gex_1pct":-342266.0951818547,"net_gex_1pct":-308531.4654481887,"gross_gex_1pct":376000.72491552064,"call_oi":52,"put_oi":16},{"strike":45400.0,"call_gex_1pct":56711.85853108846,"put_gex_1pct":-274799.92445089354,"net_gex_1pct":-218088.06591980509,"gross_gex_1pct":331511.782981982,"call_oi":89,"put_oi":13},{"strike":45500.0,"call_gex_1pct":111432.80235783201,"put_gex_1pct":-334257.5558939311,"net_gex_1pct":-222824.75353609904,"gross_gex_1pct":445690.3582517631,"call_oi":178,"put_oi":16},{"strike":45600.0,"call_gex_1pct":26452.476572666634,"put_gex_1pct":-165194.90331764225,"net_gex_1pct":-138742.42674497562,"gross_gex_1pct":191647.3798903089,"call_oi":43,"put_oi":8},{"strike":45700.0,"call_gex_1pct":13233.244630251022,"put_gex_1pct":-20413.068442770975,"net_gex_1pct":-7179.823812519953,"gross_gex_1pct":33646.313073022,"call_oi":27,"put_oi":1},{"strike":45800.0,"call_gex_1pct":31797.605811222074,"put_gex_1pct":-141274.26164030592,"net_gex_1pct":-109476.65582908384,"gross_gex_1pct":173071.867451528,"call_oi":66,"put_oi":7},{"strike":45900.0,"call_gex_1pct":24157.86079082437,"put_gex_1pct":-59868.3021163672,"net_gex_1pct":-35710.44132554284,"gross_gex_1pct":84026.16290719157,"call_oi":51,"put_oi":3},{"strike":46000.0,"call_gex_1pct":2378454.4813430724,"put_gex_1pct":-1065695.2092893696,"net_gex_1pct":1312759.2720537027,"gross_gex_1pct":3444149.690632442,"call_oi":5106,"put_oi":54},{"strike":46100.0,"call_gex_1pct":19243.101310552607,"put_gex_1pct":-19518.869398633564,"net_gex_1pct":-275.76808808095666,"gross_gex_1pct":38761.97070918617,"call_oi":42,"put_oi":1},{"strike":46200.0,"call_gex_1pct":20283.09304130948,"put_gex_1pct":-57921.81174621838,"net_gex_1pct":-37638.7187049089,"gross_gex_1pct":78204.90478752786,"call_oi":45,"put_oi":3},{"strike":46300.0,"call_gex_1pct":27906.059823229487,"put_gex_1pct":-95500.78569105554,"net_gex_1pct":-67594.72586782606,"gross_gex_1pct":123406.84551428503,"call_oi":85,"put_oi":5},{"strike":46400.0,"call_gex_1pct":23583.623029972638,"put_gex_1pct":-94486.95960250568,"net_gex_1pct":-70903.33657253304,"gross_gex_1pct":118070.58263247833,"call_oi":73,"put_oi":5},{"strike":46500.0,"call_gex_1pct":220665.66688653603,"put_gex_1pct":-18698.84323390204,"net_gex_1pct":201966.823652634,"gross_gex_1pct":239364.51012043806,"call_oi":694,"put_oi":1},{"strike":46600.0,"call_gex_1pct":35681.7129230648,"put_gex_1pct":-185043.8456894794,"net_gex_1pct":-149362.1327664146,"gross_gex_1pct":220725.5586125442,"call_oi":114,"put_oi":10},{"strike":46700.0,"call_gex_1pct":13251.076507489997,"put_gex_1pct":-36627.788702311635,"net_gex_1pct":-23376.712194821637,"gross_gex_1pct":49878.86520980163,"call_oi":43,"put_oi":2},{"strike":46800.0,"call_gex_1pct":33076.978509547705,"put_gex_1pct":-90636.27852376077,"net_gex_1pct":-57559.30001421307,"gross_gex_1pct":123713.25703330847,"call_oi":109,"put_oi":5},{"strike":46900.0,"call_gex_1pct":27795.35142322646,"put_gex_1pct":-394775.8370551445,"net_gex_1pct":-366980.485631918,"gross_gex_1pct":422571.18847837095,"call_oi":93,"put_oi":22},{"strike":47000.0,"call_gex_1pct":184005.55144633114,"put_gex_1pct":-941549.6529602668,"net_gex_1pct":-757544.1015139357,"gross_gex_1pct":1125555.204406598,"call_oi":625,"put_oi":53},{"strike":47100.0,"call_gex_1pct":3770.737771922454,"put_gex_1pct":-246250.84851808348,"net_gex_1pct":-242480.11074616102,"gross_gex_1pct":250021.58629000594,"call_oi":13,"put_oi":14},{"strike":47200.0,"call_gex_1pct":17148.86202970655,"put_gex_1pct":-139336.25307208378,"net_gex_1pct":-122187.39104237723,"gross_gex_1pct":156485.11510179035,"call_oi":60,"put_oi":8},{"strike":47300.0,"call_gex_1pct":2164.3609543165494,"put_gex_1pct":-120736.33066768959,"net_gex_1pct":-118571.96971337304,"gross_gex_1pct":122900.69162200614,"call_oi":13,"put_oi":7},{"strike":47400.0,"call_gex_1pct":16407.866224031175,"put_gex_1pct":-68329.20072672355,"net_gex_1pct":-51921.33450269237,"gross_gex_1pct":84737.06695075473,"call_oi":100,"put_oi":4},{"strike":47500.0,"call_gex_1pct":25876.393466889753,"put_gex_1pct":-203036.4106238017,"net_gex_1pct":-177160.01715691196,"gross_gex_1pct":228912.80409069144,"call_oi":160,"put_oi":12},{"strike":47600.0,"call_gex_1pct":10044.321742507915,"put_gex_1pct":0.0,"net_gex_1pct":10044.321742507915,"gross_gex_1pct":10044.321742507915,"call_oi":63,"put_oi":0},{"strike":47700.0,"call_gex_1pct":8960.1372325664,"put_gex_1pct":0.0,"net_gex_1pct":8960.1372325664,"gross_gex_1pct":8960.1372325664,"call_oi":57,"put_oi":0},{"strike":47800.0,"call_gex_1pct":4650.322376967482,"put_gex_1pct":-180949.3541251475,"net_gex_1pct":-176299.03174818002,"gross_gex_1pct":185599.676502115,"call_oi":30,"put_oi":11},{"strike":47900.0,"call_gex_1pct":32715.88681432879,"put_gex_1pct":-162990.99631010572,"net_gex_1pct":-130275.10949577694,"gross_gex_1pct":195706.8831244345,"call_oi":214,"put_oi":10},{"strike":48000.0,"call_gex_1pct":125914.14503042313,"put_gex_1pct":-161510.03466563628,"net_gex_1pct":-35595.889635213156,"gross_gex_1pct":287424.17969605944,"call_oi":835,"put_oi":10},{"strike":48100.0,"call_gex_1pct":3272.7495278005217,"put_gex_1pct":-160055.8056249654,"net_gex_1pct":-156783.0560971649,"gross_gex_1pct":163328.5551527659,"call_oi":22,"put_oi":10},{"strike":48200.0,"call_gex_1pct":13356.460653907308,"put_gex_1pct":-158627.61163074174,"net_gex_1pct":-145271.15097683444,"gross_gex_1pct":171984.07228464904,"call_oi":91,"put_oi":10},{"strike":48300.0,"call_gex_1pct":9558.960790043466,"put_gex_1pct":-157224.77881142264,"net_gex_1pct":-147665.81802137918,"gross_gex_1pct":166783.7396014661,"call_oi":66,"put_oi":10},{"strike":48400.0,"call_gex_1pct":8861.985205903473,"put_gex_1pct":-155846.65599348515,"net_gex_1pct":-146984.67078758168,"gross_gex_1pct":164708.64119938863,"call_oi":62,"put_oi":10},{"strike":48500.0,"call_gex_1pct":188060.21631263077,"put_gex_1pct":-77246.30688119162,"net_gex_1pct":110813.90943143916,"gross_gex_1pct":265306.52319382236,"call_oi":1333,"put_oi":5},{"strike":48600.0,"call_gex_1pct":5849.2130122496,"put_gex_1pct":-76581.0217847427,"net_gex_1pct":-70731.8087724931,"gross_gex_1pct":82430.2347969923,"call_oi":42,"put_oi":5},{"strike":48700.0,"call_gex_1pct":4399.795380168984,"put_gex_1pct":-106298.04981767166,"net_gex_1pct":-101898.25443750268,"gross_gex_1pct":110697.84519784065,"call_oi":32,"put_oi":7},{"strike":48800.0,"call_gex_1pct":8417.064031530923,"put_gex_1pct":0.0,"net_gex_1pct":8417.064031530923,"gross_gex_1pct":8417.064031530923,"call_oi":62,"put_oi":0},{"strike":48900.0,"call_gex_1pct":1742.8095893616523,"put_gex_1pct":-104513.76261438557,"net_gex_1pct":-102770.95302502392,"gross_gex_1pct":106256.57220374723,"call_oi":13,"put_oi":7},{"strike":49000.0,"call_gex_1pct":364502.7384357267,"put_gex_1pct":-355351.19054523,"net_gex_1pct":9151.547890496673,"gross_gex_1pct":719853.9289809567,"call_oi":2753,"put_oi":24},{"strike":49100.0,"call_gex_1pct":1438.5493862385583,"put_gex_1pct":-14684.133088890268,"net_gex_1pct":-13245.583702651711,"gross_gex_1pct":16122.682475128826,"call_oi":11,"put_oi":1},{"strike":49200.0,"call_gex_1pct":5425.847494506544,"put_gex_1pct":-14563.987980862335,"net_gex_1pct":-9138.140486355791,"gross_gex_1pct":19989.83547536888,"call_oi":42,"put_oi":1},{"strike":49300.0,"call_gex_1pct":1276.2988897962277,"put_gex_1pct":0.0,"net_gex_1pct":1276.2988897962277,"gross_gex_1pct":1276.2988897962277,"call_oi":10,"put_oi":0},{"strike":49400.0,"call_gex_1pct":3530.9505996163,"put_gex_1pct":-114636.55877783675,"net_gex_1pct":-111105.60817822044,"gross_gex_1pct":118167.50937745305,"call_oi":28,"put_oi":8},{"strike":49500.0,"call_gex_1pct":6604.456114324115,"put_gex_1pct":0.0,"net_gex_1pct":6604.456114324115,"gross_gex_1pct":6604.456114324115,"call_oi":53,"put_oi":0},{"strike":49600.0,"call_gex_1pct":2093.549857518797,"put_gex_1pct":-14102.675667845695,"net_gex_1pct":-12009.125810326897,"gross_gex_1pct":16196.225525364493,"call_oi":17,"put_oi":1},{"strike":49700.0,"call_gex_1pct":2312.6295970212987,"put_gex_1pct":0.0,"net_gex_1pct":2312.6295970212987,"gross_gex_1pct":2312.6295970212987,"call_oi":19,"put_oi":0},{"strike":49800.0,"call_gex_1pct":11429.792933561006,"put_gex_1pct":-47188175.165141694,"net_gex_1pct":-47176745.37220813,"gross_gex_1pct":47199604.958075255,"call_oi":95,"put_oi":3399},{"strike":49900.0,"call_gex_1pct":15580.874435099207,"put_gex_1pct":0.0,"net_gex_1pct":15580.874435099207,"gross_gex_1pct":15580.874435099207,"call_oi":131,"put_oi":0},{"strike":50000.0,"call_gex_1pct":326193.7111978458,"put_gex_1pct":-2091523.9538673938,"net_gex_1pct":-1765330.242669548,"gross_gex_1pct":2417717.6650652396,"call_oi":2774,"put_oi":153},{"strike":50100.0,"call_gex_1pct":6045.931556290193,"put_gex_1pct":0.0,"net_gex_1pct":6045.931556290193,"gross_gex_1pct":6045.931556290193,"call_oi":52,"put_oi":0},{"strike":50200.0,"call_gex_1pct":1839.5522858929396,"put_gex_1pct":-26927.534415264894,"net_gex_1pct":-25087.982129371954,"gross_gex_1pct":28767.086701157834,"call_oi":16,"put_oi":2},{"strike":50300.0,"call_gex_1pct":4434.349465265862,"put_gex_1pct":0.0,"net_gex_1pct":4434.349465265862,"gross_gex_1pct":4434.349465265862,"call_oi":39,"put_oi":0},{"strike":50400.0,"call_gex_1pct":5847.659499758871,"put_gex_1pct":-66318.48432709734,"net_gex_1pct":-60470.82482733847,"gross_gex_1pct":72166.1438268562,"call_oi":52,"put_oi":5},{"strike":50500.0,"call_gex_1pct":11901.88086178311,"put_gex_1pct":-13165.920930414728,"net_gex_1pct":-1264.0400686316189,"gross_gex_1pct":25067.80179219784,"call_oi":107,"put_oi":1},{"strike":50600.0,"call_gex_1pct":2200.6652193070913,"put_gex_1pct":-26139.214630870974,"net_gex_1pct":-23938.549411563883,"gross_gex_1pct":28339.879850178066,"call_oi":20,"put_oi":2},{"strike":50700.0,"call_gex_1pct":2285.9879637604,"put_gex_1pct":0.0,"net_gex_1pct":2285.9879637604,"gross_gex_1pct":2285.9879637604,"call_oi":21,"put_oi":0},{"strike":50800.0,"call_gex_1pct":1400.1242921450628,"put_gex_1pct":0.0,"net_gex_1pct":1400.1242921450628,"gross_gex_1pct":1400.1242921450628,"call_oi":13,"put_oi":0},{"strike":50900.0,"call_gex_1pct":2344.5089408876474,"put_gex_1pct":0.0,"net_gex_1pct":2344.5089408876474,"gross_gex_1pct":2344.5089408876474,"call_oi":22,"put_oi":0},{"strike":51000.0,"call_gex_1pct":14974.777233221299,"put_gex_1pct":-38095.06537343529,"net_gex_1pct":-23120.28814021399,"gross_gex_1pct":53069.84260665659,"call_oi":142,"put_oi":3},{"strike":51100.0,"call_gex_1pct":1356.733355116915,"put_gex_1pct":0.0,"net_gex_1pct":1356.733355116915,"gross_gex_1pct":1356.733355116915,"call_oi":13,"put_oi":0},{"strike":51200.0,"call_gex_1pct":1342.7940797425301,"put_gex_1pct":0.0,"net_gex_1pct":1342.7940797425301,"gross_gex_1pct":1342.7940797425301,"call_oi":13,"put_oi":0},{"strike":51300.0,"call_gex_1pct":1022.3892288097412,"put_gex_1pct":0.0,"net_gex_1pct":1022.3892288097412,"gross_gex_1pct":1022.3892288097412,"call_oi":10,"put_oi":0},{"strike":51400.0,"call_gex_1pct":2631.325658179406,"put_gex_1pct":0.0,"net_gex_1pct":2631.325658179406,"gross_gex_1pct":2631.325658179406,"call_oi":26,"put_oi":0},{"strike":51500.0,"call_gex_1pct":4708.888403862112,"put_gex_1pct":0.0,"net_gex_1pct":4708.888403862112,"gross_gex_1pct":4708.888403862112,"call_oi":47,"put_oi":0},{"strike":51600.0,"call_gex_1pct":892.7218426165794,"put_gex_1pct":0.0,"net_gex_1pct":892.7218426165794,"gross_gex_1pct":892.7218426165794,"call_oi":9,"put_oi":0},{"strike":51700.0,"call_gex_1pct":2553.4859182265523,"put_gex_1pct":0.0,"net_gex_1pct":2553.4859182265523,"gross_gex_1pct":2553.4859182265523,"call_oi":26,"put_oi":0},{"strike":51800.0,"call_gex_1pct":1847.7069248432283,"put_gex_1pct":0.0,"net_gex_1pct":1847.7069248432283,"gross_gex_1pct":1847.7069248432283,"call_oi":19,"put_oi":0},{"strike":51900.0,"call_gex_1pct":674.1077836574719,"put_gex_1pct":0.0,"net_gex_1pct":674.1077836574719,"gross_gex_1pct":674.1077836574719,"call_oi":7,"put_oi":0},{"strike":52000.0,"call_gex_1pct":105861.51552949997,"put_gex_1pct":-11858.5073058238,"net_gex_1pct":94003.00822367617,"gross_gex_1pct":117720.02283532378,"call_oi":1110,"put_oi":1},{"strike":52100.0,"call_gex_1pct":2266.949135985175,"put_gex_1pct":0.0,"net_gex_1pct":2266.949135985175,"gross_gex_1pct":2266.949135985175,"call_oi":24,"put_oi":0},{"strike":52200.0,"call_gex_1pct":935.5717436431036,"put_gex_1pct":0.0,"net_gex_1pct":935.5717436431036,"gross_gex_1pct":935.5717436431036,"call_oi":10,"put_oi":0},{"strike":52300.0,"call_gex_1pct":1297.4255232959417,"put_gex_1pct":0.0,"net_gex_1pct":1297.4255232959417,"gross_gex_1pct":1297.4255232959417,"call_oi":14,"put_oi":0},{"strike":52400.0,"call_gex_1pct":4498.400539373901,"put_gex_1pct":0.0,"net_gex_1pct":4498.400539373901,"gross_gex_1pct":4498.400539373901,"call_oi":49,"put_oi":0},{"strike":52500.0,"call_gex_1pct":24465.376363755273,"put_gex_1pct":0.0,"net_gex_1pct":24465.376363755273,"gross_gex_1pct":24465.376363755273,"call_oi":269,"put_oi":0},{"strike":52600.0,"call_gex_1pct":4325.217822349517,"put_gex_1pct":0.0,"net_gex_1pct":4325.217822349517,"gross_gex_1pct":4325.217822349517,"call_oi":48,"put_oi":0},{"strike":52700.0,"call_gex_1pct":4106.963724630626,"put_gex_1pct":0.0,"net_gex_1pct":4106.963724630626,"gross_gex_1pct":4106.963724630626,"call_oi":46,"put_oi":0},{"strike":52800.0,"call_gex_1pct":3981.07743398634,"put_gex_1pct":0.0,"net_gex_1pct":3981.07743398634,"gross_gex_1pct":3981.07743398634,"call_oi":45,"put_oi":0},{"strike":52900.0,"call_gex_1pct":3682.0602918728764,"put_gex_1pct":0.0,"net_gex_1pct":3682.0602918728764,"gross_gex_1pct":3682.0602918728764,"call_oi":42,"put_oi":0},{"strike":53000.0,"call_gex_1pct":117288.90279558965,"put_gex_1pct":0.0,"net_gex_1pct":117288.90279558965,"gross_gex_1pct":117288.90279558965,"call_oi":1350,"put_oi":0},{"strike":53100.0,"call_gex_1pct":3013.70299578563,"put_gex_1pct":0.0,"net_gex_1pct":3013.70299578563,"gross_gex_1pct":3013.70299578563,"call_oi":35,"put_oi":0},{"strike":53200.0,"call_gex_1pct":4864.563344738567,"put_gex_1pct":0.0,"net_gex_1pct":4864.563344738567,"gross_gex_1pct":4864.563344738567,"call_oi":57,"put_oi":0},{"strike":53300.0,"call_gex_1pct":1268.8897149793547,"put_gex_1pct":0.0,"net_gex_1pct":1268.8897149793547,"gross_gex_1pct":1268.8897149793547,"call_oi":15,"put_oi":0},{"strike":53400.0,"call_gex_1pct":1173.9536145707918,"put_gex_1pct":0.0,"net_gex_1pct":1173.9536145707918,"gross_gex_1pct":1173.9536145707918,"call_oi":14,"put_oi":0},{"strike":53500.0,"call_gex_1pct":1496.2771121519856,"put_gex_1pct":0.0,"net_gex_1pct":1496.2771121519856,"gross_gex_1pct":1496.2771121519856,"call_oi":18,"put_oi":0},{"strike":53600.0,"call_gex_1pct":1071.3355696299334,"put_gex_1pct":0.0,"net_gex_1pct":1071.3355696299334,"gross_gex_1pct":1071.3355696299334,"call_oi":13,"put_oi":0},{"strike":53700.0,"call_gex_1pct":817.0535401468509,"put_gex_1pct":0.0,"net_gex_1pct":817.0535401468509,"gross_gex_1pct":817.0535401468509,"call_oi":10,"put_oi":0},{"strike":53800.0,"call_gex_1pct":1053.1436161231868,"put_gex_1pct":0.0,"net_gex_1pct":1053.1436161231868,"gross_gex_1pct":1053.1436161231868,"call_oi":13,"put_oi":0},{"strike":53900.0,"call_gex_1pct":803.2727941704738,"put_gex_1pct":0.0,"net_gex_1pct":803.2727941704738,"gross_gex_1pct":803.2727941704738,"call_oi":10,"put_oi":0},{"strike":54000.0,"call_gex_1pct":29312.608385834228,"put_gex_1pct":0.0,"net_gex_1pct":29312.608385834228,"gross_gex_1pct":29312.608385834228,"call_oi":368,"put_oi":0},{"strike":54100.0,"call_gex_1pct":631.9237888207128,"put_gex_1pct":0.0,"net_gex_1pct":631.9237888207128,"gross_gex_1pct":631.9237888207128,"call_oi":8,"put_oi":0},{"strike":54200.0,"call_gex_1pct":1331.729130561883,"put_gex_1pct":0.0,"net_gex_1pct":1331.729130561883,"gross_gex_1pct":1331.729130561883,"call_oi":17,"put_oi":0},{"strike":54300.0,"call_gex_1pct":233.07967155613653,"put_gex_1pct":0.0,"net_gex_1pct":233.07967155613653,"gross_gex_1pct":233.07967155613653,"call_oi":3,"put_oi":0},{"strike":54400.0,"call_gex_1pct":539.4124542863856,"put_gex_1pct":0.0,"net_gex_1pct":539.4124542863856,"gross_gex_1pct":539.4124542863856,"call_oi":7,"put_oi":0},{"strike":54500.0,"call_gex_1pct":993.6407966155966,"put_gex_1pct":0.0,"net_gex_1pct":993.6407966155966,"gross_gex_1pct":993.6407966155966,"call_oi":13,"put_oi":0},{"strike":54600.0,"call_gex_1pct":758.17990305194,"put_gex_1pct":0.0,"net_gex_1pct":758.17990305194,"gross_gex_1pct":758.17990305194,"call_oi":10,"put_oi":0},{"strike":54700.0,"call_gex_1pct":225.6329576435979,"put_gex_1pct":0.0,"net_gex_1pct":225.6329576435979,"gross_gex_1pct":225.6329576435979,"call_oi":3,"put_oi":0},{"strike":54800.0,"call_gex_1pct":223.8381424754352,"put_gex_1pct":0.0,"net_gex_1pct":223.8381424754352,"gross_gex_1pct":223.8381424754352,"call_oi":3,"put_oi":0},{"strike":54900.0,"call_gex_1pct":296.0919990656733,"put_gex_1pct":0.0,"net_gex_1pct":296.0919990656733,"gross_gex_1pct":296.0919990656733,"call_oi":4,"put_oi":0},{"strike":55000.0,"call_gex_1pct":14468.009349548545,"put_gex_1pct":0.0,"net_gex_1pct":14468.009349548545,"gross_gex_1pct":14468.009349548545,"call_oi":197,"put_oi":0},{"strike":55100.0,"call_gex_1pct":728.6856379330193,"put_gex_1pct":0.0,"net_gex_1pct":728.6856379330193,"gross_gex_1pct":728.6856379330193,"call_oi":10,"put_oi":0},{"strike":55200.0,"call_gex_1pct":289.2140533823331,"put_gex_1pct":0.0,"net_gex_1pct":289.2140533823331,"gross_gex_1pct":289.2140533823331,"call_oi":4,"put_oi":0},{"strike":55300.0,"call_gex_1pct":717.4636224891752,"put_gex_1pct":0.0,"net_gex_1pct":717.4636224891752,"gross_gex_1pct":717.4636224891752,"call_oi":10,"put_oi":0},{"strike":55400.0,"call_gex_1pct":1067.954343307966,"put_gex_1pct":0.0,"net_gex_1pct":1067.954343307966,"gross_gex_1pct":1067.954343307966,"call_oi":15,"put_oi":0},{"strike":55500.0,"call_gex_1pct":494.5860137617319,"put_gex_1pct":0.0,"net_gex_1pct":494.5860137617319,"gross_gex_1pct":494.5860137617319,"call_oi":7,"put_oi":0},{"strike":55600.0,"call_gex_1pct":420.72468807037876,"put_gex_1pct":0.0,"net_gex_1pct":420.72468807037876,"gross_gex_1pct":420.72468807037876,"call_oi":6,"put_oi":0},{"strike":55700.0,"call_gex_1pct":208.78116804153976,"put_gex_1pct":0.0,"net_gex_1pct":208.78116804153976,"gross_gex_1pct":208.78116804153976,"call_oi":3,"put_oi":0},{"strike":55800.0,"call_gex_1pct":967.0336092903829,"put_gex_1pct":0.0,"net_gex_1pct":967.0336092903829,"gross_gex_1pct":967.0336092903829,"call_oi":14,"put_oi":0},{"strike":55900.0,"call_gex_1pct":1096.97543699582,"put_gex_1pct":0.0,"net_gex_1pct":1096.97543699582,"gross_gex_1pct":1096.97543699582,"call_oi":16,"put_oi":0},{"strike":56000.0,"call_gex_1pct":1837.4849059274059,"put_gex_1pct":0.0,"net_gex_1pct":1837.4849059274059,"gross_gex_1pct":1837.4849059274059,"call_oi":27,"put_oi":0},{"strike":56100.0,"call_gex_1pct":270.22317862088687,"put_gex_1pct":0.0,"net_gex_1pct":270.22317862088687,"gross_gex_1pct":270.22317862088687,"call_oi":4,"put_oi":0},{"strike":56200.0,"call_gex_1pct":335.3161632559949,"put_gex_1pct":0.0,"net_gex_1pct":335.3161632559949,"gross_gex_1pct":335.3161632559949,"call_oi":5,"put_oi":0},{"strike":56400.0,"call_gex_1pct":66.09753689356077,"put_gex_1pct":0.0,"net_gex_1pct":66.09753689356077,"gross_gex_1pct":66.09753689356077,"call_oi":1,"put_oi":0},{"strike":56500.0,"call_gex_1pct":13584.202099097885,"put_gex_1pct":0.0,"net_gex_1pct":13584.202099097885,"gross_gex_1pct":13584.202099097885,"call_oi":207,"put_oi":0},{"strike":56600.0,"call_gex_1pct":14855.78583994411,"put_gex_1pct":0.0,"net_gex_1pct":14855.78583994411,"gross_gex_1pct":14855.78583994411,"call_oi":228,"put_oi":0},{"strike":56700.0,"call_gex_1pct":13003.855134273377,"put_gex_1pct":0.0,"net_gex_1pct":13003.855134273377,"gross_gex_1pct":13003.855134273377,"call_oi":201,"put_oi":0},{"strike":56800.0,"call_gex_1pct":25760.472087355716,"put_gex_1pct":0.0,"net_gex_1pct":25760.472087355716,"gross_gex_1pct":25760.472087355716,"call_oi":401,"put_oi":0},{"strike":56900.0,"call_gex_1pct":12822.030096083696,"put_gex_1pct":0.0,"net_gex_1pct":12822.030096083696,"gross_gex_1pct":12822.030096083696,"call_oi":201,"put_oi":0},{"strike":57000.0,"call_gex_1pct":35411.27440759749,"put_gex_1pct":0.0,"net_gex_1pct":35411.27440759749,"gross_gex_1pct":35411.27440759749,"call_oi":559,"put_oi":0},{"strike":57100.0,"call_gex_1pct":28372.189239927302,"put_gex_1pct":0.0,"net_gex_1pct":28372.189239927302,"gross_gex_1pct":28372.189239927302,"call_oi":451,"put_oi":0},{"strike":57200.0,"call_gex_1pct":32113.182361531355,"put_gex_1pct":-1080992.5703178989,"net_gex_1pct":-1048879.3879563676,"gross_gex_1pct":1113105.7526794302,"call_oi":514,"put_oi":122},{"strike":57300.0,"call_gex_1pct":29783.968995349656,"put_gex_1pct":0.0,"net_gex_1pct":29783.968995349656,"gross_gex_1pct":29783.968995349656,"call_oi":480,"put_oi":0},{"strike":57400.0,"call_gex_1pct":104583.0482212223,"put_gex_1pct":0.0,"net_gex_1pct":104583.0482212223,"gross_gex_1pct":104583.0482212223,"call_oi":1697,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 37,400 | TAIFEX Proxy |
| 對應到期月份 | 202612F2 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-10→2026-12-11) | -750 | TAIFEX Proxy snapshots (2026-12-10) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 231,688 | 224,578 | +7,110 | 30,466 | 29,681 | +785 | +6,325 | TAIFEX Proxy |
| 投信 | 4,830 | 22,333 | -17,503 | 0 | 0 | +0 | -17,503 | TAIFEX Proxy |
| 自營商 | 143,737 | 154,115 | -10,378 | 14,738 | 13,907 | +831 | -11,209 | TAIFEX Proxy |
| 三大法人合計 | 380,255 | 401,026 | -20,771 | 45,204 | 43,588 | +1,616 | -22,387 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 24.71 | 18.83 | +5.87 | 4.40 | 4.24 | +0.15 | +5.72 | TAIFEX Proxy |
| 投信 | 0.71 | 9.61 | -8.90 | 0.00 | 0.00 | +0 | -8.90 | TAIFEX Proxy |
| 自營商 | 16.52 | 15.82 | +0.70 | 2.31 | 1.87 | +0.45 | +0.25 | TAIFEX Proxy |
| 三大法人合計 | 41.93 | 44.26 | -2.33 | 6.71 | 6.11 | +0.60 | -2.93 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 44,065 | TAIFEX Proxy |
| 買權空方 OI | 54,619 | TAIFEX Proxy |
| 買權多空淨 OI | -10,554 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-10→2026-12-11) | -5,189 | TAIFEX Proxy snapshots (2026-12-10) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 30,599 | TAIFEX Proxy |
| 賣權空方 OI | 26,381 | TAIFEX Proxy |
| 賣權多空淨 OI | +4,218 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-10→2026-12-11) | +3,448 | TAIFEX Proxy snapshots (2026-12-10) |
- 資料日期：買權 2026-12-11／賣權 2026-12-11 (TypeOfTraders=0 全部交易人；契約月份 202612)

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | -6,180 | 2026-12-10→2026-12-11 | TAIFEX Proxy snapshots (2026-12-10) |
| 買權前十大 | -5,189 | 2026-12-10→2026-12-11 | TAIFEX Proxy snapshots (2026-12-10) |
| 賣權前十大 | +3,448 | 2026-12-10→2026-12-11 | TAIFEX Proxy snapshots (2026-12-10) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-11；本次報告產製時間：2026-12-14 08:33:15；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-11`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-10`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-10）：日期 `2026-12-10`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `無`
- 部分取得欄位 (0)：無
- 註記：同 T0 穩定：67 格新舊皆有值，沿用前版（不再靜默覆寫）；涉及資料列：二、重要市場／1. 美股指數／S&P 500、二、重要市場／1. 美股指數／Nasdaq Composite、二、重要市場／1. 美股指數／Nasdaq 100、二、重要市場／1. 美股指數／Dow Jones、二、重要市場／1. 美股指數／費城半導體 SOX、二、重要市場／1. 美股指數／VIX、二、重要市場／2. 亞洲主要指數／日經225、二、重要市場／2. 亞洲主要指數／韓國KOSPI、二、重要市場／2. 亞洲主要指數／香港恆生、二、重要市場／2. 亞洲主要指數／上海綜合、二、重要市場／2. 亞洲主要指數／深圳成分、二、重要市場／3. 美股指數期貨／S&P500期貨、二、重要市場／3. 美股指數期貨／Nasdaq100期貨、二、重要市場／3. 美股指數期貨／道瓊期貨、二、重要市場／3. 美股指數期貨／Russell2000期貨、二、重要市場／4. 美國國債殖利率／美國 10 年期殖利率、二、重要市場／4. 美國國債殖利率／美國 30 年期殖利率、二、重要市場／5. 主要匯率／USD/TWD、二、重要市場／5. 主要匯率／DXY美元指數、二、重要市場／5. 主要匯率／USD/JPY、二、重要市場／5. 主要匯率／USD/KRW、二、重要市場／6. 台灣相關ADR／台積電ADR、二、重要市場／6. 台灣相關ADR／聯電ADR、二、重要市場／6. 台灣相關ADR／日月光ADR、二、重要市場／7. 原油黃金Bitcoin／WTI原油期貨、二、重要市場／7. 原油黃金Bitcoin／黃金期貨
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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-11；估值 1253 檔；3 檔採最近有效收盤價（價格日期 20261202 至 20261211）；Blave 同 T0 交叉驗證 150.4010%；差異 0.028 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；3 檔採最近有效收盤價（價格日期 20261202 至 20261211）。Blave 同 T0 交叉驗證 150.4010%；差異 0.028 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-11 與預期夜盤交易日 2026-12-14 不一致，視為非本次夜盤節次，不採用
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：Gamma GEX 實際使用到期月份 202612（到期日 2026-12-16）與 Options Key Levels 主到期月份 202612F2 不同；GEX 數值應以實際使用到期月份為準；當日 Chain/Delta 無共同到期日，依最早未來共同到期日規則選用 202612；Key Levels 主到期月份仍獨立呈現
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | -501.9 | -96,653 | +3,386 | +2,024 | +7,110 | +785 | 避險／對沖 | 對沖避險 | twse-proxy／TAIFEX Proxy |
| 投信 | -97.2 | +94,735 | -4,446 | +0 | -17,503 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | -108.5 | +396 | +2,613 | -232 | -10,378 | +831 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
