# DATA_REPORT_20261230

- 報告日期：`2026-12-31`
- T0 交易日期：`2026-12-30`
- 首次資料產出時間：`2026-12-31 08:28:46`
- 本次更新開始時間：`2026-12-31 08:28:46`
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
| 加權指數 | 39,075.91 | 點 | twse-proxy |
| 開盤 | 38,718.55 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 39,122.56 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 38,373.31 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 39,075.91 | 點 | twse-proxy |
| 漲跌點數 | 301.47 | 點 | twse-proxy |
| 漲跌幅 | +0.78 | % | twse-proxy |
| 成交金額 | 4,750.2 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 521 | twse-proxy |
| 下跌家數 | 441 | twse-proxy |
| 平盤家數 | 104 | twse-proxy |
| 漲停家數 | 16 | twse-proxy |
| 跌停家數 | 1 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 420 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 352 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 92 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 34 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 2 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | -164.4 | 億元 | twse-proxy /institutional |
| 投信 | +19.6 | 億元 | twse-proxy /institutional |
| 自營商 | +64.0 | 億元 | twse-proxy /institutional |
| 三大法人合計 | -80.8 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-12-30；估值 1254 檔；12 檔採最近有效收盤價（價格日期 20261228 至 20261230）；Blave 同 T0 交叉驗證 159.3650%；差異 0.068 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,537.0 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +37.6 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 240,415 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | -4,637 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 159.43 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-12-30；估值 1254 檔；12 檔採最近有效收盤價（價格日期 20261228 至 20261230）；Blave 同 T0 交叉驗證 159.3650%；差異 0.068 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx OpenAPI tpex_margin_sbl（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,035,530 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 16,998,211.607 | 1,964,681.856 | 18,962,893.463 | 張 |
| 借券賣出增減 | -143,133.643 | -2,189 | -145,322.643 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx OpenAPI tpex_margin_sbl（上櫃）；增減來源：TPEx OpenAPI tpex_margin_sbl（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261230`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-31T08:29:12+08:00`；狀態：`available_after_schedule`
- TPEx OpenAPI tpex_margin_sbl（上櫃）：資料日期：`20261230`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-31T08:29:35+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 4,750.2 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,536.0 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 6,286.2 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,331.44 | -61.96 | -0.84 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 24,729.82 | -206.51 | -0.83 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,555.18 | -200.59 | -0.72 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 49,962.51 | -493.43 | -0.98 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,491.35 | -143.45 | -1.49 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 16.82 | 1.27 | +8.17 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 61,060.46 | 304.65 | +0.50 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | Asia/Tokyo | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 韓國KOSPI | ^KS11 | 5,177.80 | -60.64 | -1.16 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | Asia/Seoul | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 香港恆生 | ^HSI | 22,723.81 | 227.72 | +1.01 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,583.57 | 21.07 | +0.59 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,324.18 | 6.37 | +0.06 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,383.75 | -71.25 | -0.96 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 27,793.75 | -227.00 | -0.81 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,280.00 | -532.00 | -1.05 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,662.20 | -42.70 | -1.58 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.83 | -0.02 | 30-DEC-26 | 2026-12-31T00:28:52+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 5.06 | -0.01 | 2026-12-30 | 2026-12-31T00:28:52+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.50 | 0.01 | 30-DEC-26 | 2026-12-31T00:28:52+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.47 | 0.01 | 2026-12-30 | 2026-12-31T00:28:52+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.07 | 0.06 | +0.18 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.98 | 0.17 | +0.16 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 162.35 | -0.38 | -0.24 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,332.40 | 1.85 | +0.14 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 341.38 | -1.21 | -0.35 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.38 | -0.12 | -0.96 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 30.63 | -0.22 | -0.71 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 77.24 | -1.69 | -2.14 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,530.10 | -34.10 | -0.96 | 2026-12-30 | 2026-12-31T00:28:49+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 50,789.33 | 2,756.25 | +5.74 | 2026-12-31 | 2026-12-31T00:28:49+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：台指期夜盤狂瀉720點 封關日三大觀察重點
  - 來源：Yahoo 台股；發布時間：2026-12-30T22:24:00Z；台北時間：2026-12-31 06:24
  - 摘要：聯準會（Fed）會議紀錄釋出鷹派訊號，加上AI資安風暴延燒，美股四大指數全面收黑，道瓊失守5萬點，台指期夜盤重挫720點，台積電期貨盤後下跌41元、外資昨賣超164.4億元，台股今（31）日恐中斷反彈漲勢。
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%9B%A4%E5%89%8D-%E8%81%AF%E6%BA%96%E6%9C%83%E6%94%BE%E9%B7%B9%E7%BE%8E%E8%82%A1%E9%80%A33%E9%BB%91-%E5%8F%B0%E6%8C%87%E5%A4%9C%E7%9B%A4%E7%8B%82%E7%80%89720%E9%BB%9E-%E5%8F%B0%E8%82%A1%E6%BC%B2%E5%8B%A2%E6%81%90%E4%B8%AD%E6%96%B7-222400229.html
- 事件2：Fed會議紀錄曝鷹訊 美三大指數連三黑、費半挫近1.5%
  - 來源：Yahoo 台股；發布時間：2026-12-30T21:56:46Z；台北時間：2026-12-31 05:56
  - 摘要：美股三大指數連3日收黑，道瓊跌493點失守5萬點；Fed會議紀錄顯示幾乎全員支持續升息，通膨風險仍偏高。 AI資安風險升溫拖累科技股，輝達跌2.46%、台積電ADR跌0.35%；資安股逆勢上漲，BUG ETF創新高。
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-fed%E6%9C%83%E8%AD%B0%E7%B4%80%E9%8C%84%E6%9B%9D%E9%B7%B9%E8%A8%8A-%E9%81%93%E7%93%8A%E8%B7%8C%E8%BF%91500%E9%BB%9E%E5%A4%B1%E5%AE%885%E8%90%AC%E9%BB%9E%E5%A4%A7%E9%97%9C-%E8%BC%9D%E9%81%94%E6%8C%AB%E9%80%BE2-215646718.html
- 事件3：239款舊筆電爆高風險漏洞 華碩不再修補建議停用
  - 來源：Yahoo 台股；發布時間：2026-12-30T14:24:00Z；台北時間：2026-12-30 22:24
  - 摘要：華碩近日發布資安警示，旗下觸控板驅動程式爆出高風險漏洞（CVE-2026-137719），因該元件已停止維護將不再修補，官方強烈建議用戶停止使用受影響的239款舊型筆電。此漏洞可能遭惡意利用取得系統最高權限，攻擊者須先具備裝置存取權。用戶可
  - 原文連結：https://tw.stock.yahoo.com/news/%E8%8F%AF%E7%A2%A9%E8%A7%B8%E6%8E%A7%E6%9D%BF%E9%A9%85%E5%8B%95%E6%BC%8F%E6%B4%9E%E4%B8%8D%E8%A3%9C%E4%BA%86-239%E6%AC%BE%E8%88%8A%E7%AD%86%E9%9B%BB%E9%81%AD%E9%BB%9E%E5%90%8D%E5%BB%BA%E8%AD%B0%E5%81%9C%E7%94%A8-142400664.html
- 事件4：半導體客戶提資安認證需求 達明AI機器人搶當全球首家
  - 來源：Yahoo 台股；發布時間：2026-12-30T09:29:00Z；台北時間：2026-12-30 17:29
  - 摘要：AI越來越強大，反而致使企業資安危機從偶發事件變成日常，不只企業希望機器人不會被駭客入侵，政府法規與業界標準組織也開始朝向這個方向努力，全球AI協作機器人大廠達明宣布，旗下S系列成為全球首家取得資安認證的內建視覺AI協作機器人。
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%B2%92%E8%B3%87%E5%AE%89%E8%AA%8D%E8%AD%89%E6%81%90%E8%B3%A3%E4%B8%8D%E9%80%B2%E5%8D%8A%E5%B0%8E%E9%AB%94%E5%AE%A2%E6%88%B6-%E9%81%94%E6%98%8Eai%E6%A9%9F%E5%99%A8%E4%BA%BA%E6%90%B6%E7%95%B6%E5%85%A8%E7%90%83%E7%AC%AC-%E5%AE%B6-092900708.html
- 事件5：2026十大財經事件 黃仁勳風暴、央行升息半碼全入列
  - 來源：Yahoo 台股；發布時間：2026-12-30T22:41:59Z；台北時間：2026-12-31 06:41
  - 摘要：牽動今年國內經濟情勢的關鍵因素非ＡＩ莫屬，今年經濟成長率可望創四十八年新高，就是受惠ＡＩ帶動，台股也因此屢創新高，衍生「四貸同堂」現象。但今年第四季面臨ＡＩ疑慮升高、輝達黃仁勳請辭風波、美國加嚴出口管制等逆風，台股漲幅收斂，投資人ＡＩ紅利縮
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%9B%9E%E9%A1%A72026%E5%B9%B410%E5%A4%A7%E8%B2%A1%E7%B6%93%E4%BA%8B%E4%BB%B6-ai%E6%98%AF%E9%97%9C%E9%8D%B5%E8%A6%81%E8%A7%92-224159969.html
- 事件6：SpaceX月球建星鏈 法人看好穩懋、華通等業績有望升空
  - 來源：Yahoo 台股；發布時間：2026-12-30T22:44:48Z；台北時間：2026-12-31 06:44
  - 摘要：全球首富馬斯克旗下的SpaceX通吃太空商機，除低軌通訊、太空資料中心，更提出新計劃，要打造「Lunarlink」月球通訊網路，已向美國政府申請部署605顆衛星，將負責環繞月球通訊及支援地球與月球間太空船通訊。
  - 原文連結：https://tw.stock.yahoo.com/news/spacex%E6%9C%88%E7%90%83%E5%BB%BA%E6%98%9F%E9%8F%88-%E6%B3%95%E4%BA%BA%E7%9C%8B%E5%A5%BD%E7%A9%A9%E6%87%8B-%E8%8F%AF%E9%80%9A%E7%AD%89%E6%A5%AD%E7%B8%BE%E6%9C%89%E6%9C%9B%E5%8D%87%E7%A9%BA-224448486.html
- 事件7：Minutes of the Federal Open Market Committee, December 8-9, 2026
  - 來源：Federal Reserve；發布時間：Wed, 30 Dec 2026 19:00:00 GMT；台北時間：2026-12-31 03:00
  - 摘要：Minutes of the Federal Open Market Committee, December 8-9, 2026
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/monetary20261230a.htm
- 事件8：Short-term Treasury yields inch lower as investors assess Fed minutes
  - 來源：CNBC；發布時間：Wed, 30 Dec 2026 21:17:47 GMT；台北時間：2026-12-31 05:17
  - 摘要：Investors weighed the minutes from the Federal Reserve's December meeting.
  - 原文連結：https://www.cnbc.com/2026/12/30/us-treasurys-bonds-yields.html
- 事件9：Fed officials backed more aggressive rate hikes in 2027 after inflation fight &#x2018;stalled'
  - 來源：MarketWatch；發布時間：Wed, 30 Dec 2026 19:42:00 GMT；台北時間：2026-12-31 03:42
  - 摘要：The Federal Reserve was so worried about unyielding U.S. inflation in early December that top officials signaled they were willing to raise interest r
  - 原文連結：https://www.marketwatch.com/story/how-far-is-the-fed-willing-to-go-to-smother-inflation-meeting-minutes-may-offer-more-clues-about-the-december-vote-and-the-next-one-494a11a5?mod=mw_rss_topstories
- 事件10：The 10-year Treasury yield is on track to finish the year above 5% for the first time since 2001. Here's how stocks have typically performed.
  - 來源：MarketWatch；發布時間：Wed, 30 Dec 2026 19:41:00 GMT；台北時間：2026-12-31 03:41
  - 摘要：10-year and 30-year Treasurys have seen an usually long stretch of rising yields this month.
  - 原文連結：https://www.marketwatch.com/story/the-10-year-treasury-yield-is-on-track-to-finish-the-year-above-5-for-the-first-time-since-2001-heres-how-stocks-have-typically-performed-827c3ae4?mod=mw_rss_topstories
- 事件11：Inside India newsletter: Gold’s worst drop since 2013 puts India’s booming loan industry at risk
  - 來源：CNBC；發布時間：Thu, 31 Dec 2026 00:24:13 GMT；台北時間：2026-12-31 08:24
  - 摘要：Bain Capital, Blackstone and Japanese financial behemoth MUFG invested in Indian shadow lenders earlier this year to get a slice of the growing demand
  - 原文連結：https://www.cnbc.com/2026/12/31/india-gold-loan-bain-blackstone.html
- 事件12：How Trump is wielding Venezuela's oil to push for regime change in Cuba
  - 來源：CNBC；發布時間：Wed, 30 Dec 2026 16:35:48 GMT；台北時間：2026-12-31 00:35
  - 摘要：Havana's crude imports this year have cratered with the exception of some Russian supplies entering the island nation in March, according to the Kpler
  - 原文連結：https://www.cnbc.com/2026/12/30/trump-cuba-attack-venezuela-oil.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-30

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,856 | 點 | TAIFEX Proxy |
| 最高價 | 39,329 | 點 | TAIFEX Proxy |
| 最低價 | 38,580 | 點 | TAIFEX Proxy |
| 收盤價 | 39,205 | 點 | TAIFEX Proxy |
| 漲跌點數 | +126 | 點 | TAIFEX Proxy |
| 漲跌幅 | +0.32 | % | TAIFEX Proxy |
| 成交量 | 43,102 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 39,329 / 38,580 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 39,178 | 點 | TAIFEX Proxy |
| 最高價 | 39,358 | 點 | TAIFEX Proxy |
| 最低價 | 38,215 | 點 | TAIFEX Proxy |
| 收盤價 | 38,470 | 點 | TAIFEX Proxy |
| 漲跌點數 | -720 | 點 | TAIFEX Proxy |
| 漲跌幅 | -1.84 | % | TAIFEX Proxy |
| 成交量 | 28,447 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 39,358 / 38,215 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 4,192 | TAIFEX Proxy |
| 外資空方 OI | 108,744 | TAIFEX Proxy |
| 外資多空淨 OI | -104,552 | TAIFEX Proxy |
| 投信多方 OI | 104,239 | TAIFEX Proxy |
| 投信空方 OI | 3,568 | TAIFEX Proxy |
| 投信多空淨 OI | +100,671 | TAIFEX Proxy |
| 自營商多方 OI | 1,715 | TAIFEX Proxy |
| 自營商空方 OI | 5,131 | TAIFEX Proxy |
| 自營商多空淨 OI | -3,416 | TAIFEX Proxy |
| 三大法人合計多方 OI | 110,146 | TAIFEX Proxy |
| 三大法人合計空方 OI | 117,443 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -7,297 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -2,558 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | -640 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | +948 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 104,693 | TAIFEX Proxy |
| 前十大交易人空方 OI | 88,443 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +16,250 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-29→2026-12-30) | -3,127 | TAIFEX Proxy snapshots (2026-12-29) |
- 資料日期：2026-12-30 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-30；多方 OI 104,800；空方 OI 89,255；淨 OI +15,545

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 38,632 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 41,023 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | -2,391 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 16,696 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 16,321 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +375 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -2,766 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | -640 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | -640 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | +994 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | +48 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | +946 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | -2,037 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | +423 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -158.9 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | +32.2 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 39,205 | TAIFEX Proxy |
| 加權指數價格 | 39,075.91 | twse-proxy |
| 台指期與加權指數價差 | +129.09 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.33 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +129.09 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | -735 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 39,205 | 38,470 | +735 | TAIFEX Proxy |
| 成交量 | 43,102 | 28,447 | +14,655 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-2,250（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 38,632 | 41,023 | -2,391 | 16,696 | 16,321 | +375 | -2,766 | 4,192 | 108,744 | -104,552 | -2,558 | TAIFEX Proxy |
| 投信 | 388 | 1,028 | -640 | 0 | 0 | +0 | -640 | 104,239 | 3,568 | +100,671 | -640 | TAIFEX Proxy |
| 自營商 | 3,061 | 2,067 | +994 | 325 | 277 | +48 | +946 | 1,715 | 5,131 | -3,416 | +948 | TAIFEX Proxy |
| 三大法人合計 | 42,081 | 44,118 | -2,037 | 17,021 | 16,598 | +423 | -2,460 | 110,146 | 117,443 | -7,297 | -2,250 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 104,693 | TAIFEX Proxy |
| 前十大交易人空方 OI | 88,443 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +16,250 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-29→2026-12-30) | -3,127 | TAIFEX Proxy snapshots (2026-12-29) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 39.76% | TAIFEX Proxy |
| 夜盤漲跌點數 | -720 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | +375 | TAIFEX Proxy |
| 流量分類 | 劇本四 | 規則對應 |
| 分類條件 | 夜盤下跌＋外資偏多 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-30 | TAIFEX Proxy |
| 到期月份／到期日 | 202701 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-31 08:28:46 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 2,966 | TAIFEX Proxy |
| Call 總未平倉量 OI | 20,827 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-29→2026-12-30) | +456 | TAIFEX Proxy snapshot bundle (2026-12-29→2026-12-30) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 2,314 | TAIFEX Proxy |
| Put 總未平倉量 OI | 13,541 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-29→2026-12-30) | +470 | TAIFEX Proxy snapshot bundle (2026-12-29→2026-12-30) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.28 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.54 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.65 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-29→2026-12-30) | -56.90 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-29→2026-12-30) | -17.92 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 121,666 | TAIFEX Proxy |
| 外資 Call日賣 | 113,344 | TAIFEX Proxy |
| 外資 Call日淨 | +8,322 | TAIFEX Proxy |
| 外資 Put日買 | 91,802 | TAIFEX Proxy |
| 外資 Put日賣 | 92,604 | TAIFEX Proxy |
| 外資 Put日淨 | -802 | TAIFEX Proxy |
| 外資 Call夜買 | 14,362 | TAIFEX Proxy |
| 外資 Call夜賣 | 14,684 | TAIFEX Proxy |
| 外資 Call夜淨 | -322 | TAIFEX Proxy |
| 外資 Put夜買 | 11,654 | TAIFEX Proxy |
| 外資 Put夜賣 | 11,274 | TAIFEX Proxy |
| 外資 Put夜淨 | +380 | TAIFEX Proxy |
| 外資 日盤淨總量 | +9,124 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +8,644 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | -1,182 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 62,297 | TAIFEX Proxy |
| 自營商 Call日賣 | 67,216 | TAIFEX Proxy |
| 自營商 Call日淨 | -4,919 | TAIFEX Proxy |
| 自營商 Put日買 | 42,193 | TAIFEX Proxy |
| 自營商 Put日賣 | 50,289 | TAIFEX Proxy |
| 自營商 Put日淨 | -8,096 | TAIFEX Proxy |
| 自營商 Call夜買 | 3,641 | TAIFEX Proxy |
| 自營商 Call夜賣 | 5,191 | TAIFEX Proxy |
| 自營商 Call夜淨 | -1,550 | TAIFEX Proxy |
| 自營商 Put夜買 | 3,830 | TAIFEX Proxy |
| 自營商 Put夜賣 | 3,431 | TAIFEX Proxy |
| 自營商 Put夜淨 | +399 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +3,177 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | -3,369 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -8,495 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 42,000 | 1,679 | TAIFEX Proxy |
| Call OI 第2大履約價 | 40,000 | 1,270 | TAIFEX Proxy |
| Call OI 第3大履約價 | 44,000 | 1,082 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,000 | 1,679 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,000 | 1,679 | 8.06% | TAIFEX Proxy |
| C2 | 40,000 | 1,270 | 6.1% | TAIFEX Proxy |
| C3 | 44,000 | 1,082 | 5.2% | TAIFEX Proxy |
| C4 | 43,000 | 1,081 | 5.19% | TAIFEX Proxy |
| C5 | 50,000 | 1,018 | 4.89% | TAIFEX Proxy |
| C6 | 38,100 | 915 | 4.39% | TAIFEX Proxy |
| C7 | 46,000 | 844 | 4.05% | TAIFEX Proxy |
| C8 | 41,000 | 794 | 3.81% | TAIFEX Proxy |
| C9 | 38,000 | 702 | 3.37% | TAIFEX Proxy |
| C10 | 45,000 | 700 | 3.36% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 30,600 | 1,475 | TAIFEX Proxy |
| Put OI 第2大履約價 | 37,000 | 1,133 | TAIFEX Proxy |
| Put OI 第3大履約價 | 35,000 | 742 | TAIFEX Proxy |
| Put OI 最大履約價 | 30,600 | 1,475 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 30,600 | 1,475 | 10.89% | TAIFEX Proxy |
| P2 | 37,000 | 1,133 | 8.37% | TAIFEX Proxy |
| P3 | 35,000 | 742 | 5.48% | TAIFEX Proxy |
| P4 | 36,000 | 736 | 5.44% | TAIFEX Proxy |
| P5 | 40,000 | 632 | 4.67% | TAIFEX Proxy |
| P6 | 38,000 | 508 | 3.75% | TAIFEX Proxy |
| P7 | 39,000 | 475 | 3.51% | TAIFEX Proxy |
| P8 | 35,500 | 426 | 3.15% | TAIFEX Proxy |
| P9 | 31,000 | 414 | 3.06% | TAIFEX Proxy |
| P10 | 32,000 | 394 | 2.91% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 41,200 (+93) | TAIFEX Proxy snapshot bundle (2026-12-29→2026-12-30) |
| Call OI 減少最多的履約價（共同合約） | 39,000 (-112) | TAIFEX Proxy snapshot bundle (2026-12-29→2026-12-30) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 30,600 (+135) | TAIFEX Proxy snapshot bundle (2026-12-29→2026-12-30) |
| Put OI 減少最多的履約價（共同合約） | 39,500 (-49) | TAIFEX Proxy snapshot bundle (2026-12-29→2026-12-30) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-29→2026-12-30) | +0 | TAIFEX Proxy snapshots (2026-12-29) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 30,600 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-29→2026-12-30) | +0 | TAIFEX Proxy snapshots (2026-12-29) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 37,900.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202701F1 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2027-01-04 | options-gamma-levels |
| GEX 實際使用到期月份 | 202701F1 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2027-01-04 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202701 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-30 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 35,430.85 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202701F1 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2027-01-04 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-30 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202701F1 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2027-01-04 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-30 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202701 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 25,994 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 25,980 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 6,351 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 6,351 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：35,168.32～42,983.50
- 搜尋步長／計算次數：10.00／28
- 起點／終點 Net GEX：-175,678,392.96／6,187,613.15
- 搜尋區間最低／最高 Net GEX：-175,678,392.96／6,187,613.15
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-30","chain_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701W2","expiry":"2027-01-13"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701W2","expiry":"2027-01-13"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W2","expiry":"2027-01-13","chain_expiry":"2027-01-13","delta_expiry":"2027-01-13","delta_contract_month":"202701W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W2","expiry":"2027-01-13","chain_expiry":"2027-01-13","delta_expiry":"2027-01-13","delta_contract_month":"202701W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W2","expiry":"2027-01-13","chain_expiry":"2027-01-13","delta_expiry":"2027-01-13","delta_contract_month":"202701W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":0},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":292,"delta_rows":292},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":260,"delta_rows":260},{"contract_month":"202701F2","expiry":"2027-01-08","chain_rows":240,"delta_rows":240},{"contract_month":"202701W2","expiry":"2027-01-13","chain_rows":206,"delta_rows":206},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：33,214.52～44,937.30
- 搜尋步長／計算次數：10.00／1173
- 起點／終點 Net GEX：-234,173,291.06／477,776,768.45
- 搜尋區間最低／最高 Net GEX：-341,787,068.79／3,319,427,823.66
- 正負號交叉次數：1
- 擴大區間診斷 Flip：35,430.85

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 2,565,724,932.05 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 3,557,214,212.33 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 146 | 資料日期：2026-12-30 |
| 正 Net GEX 最大履約價 | 37,900 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 37,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：37,900（538,035,388.06 NT$）、38,000（506,199,850.07 NT$）、37,500（322,328,643.24 NT$）、38,500（307,500,040.25 NT$）、37,300（241,890,867.10 NT$）
- 負 Net GEX Top 5：37,000（-15,012,657.97 NT$）、36,500（-11,882,222.10 NT$）、36,000（-11,407,065.24 NT$）、38,300（-10,818,432.07 NT$）、39,400（-10,125,474.73 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-30","gex_date":"2026-12-30","flip_source":"options-gamma-levels","flip_date":"2026-12-30","underlying":39075.91,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":2565724932.0540338,"gross_gex_1pct":3557214212.3260493,"gamma_diagnostics":{"chain_rows":292,"delta_rows":292,"matched_strike_keys":292,"positive_oi_settlement_eligible":206,"invalid_oi":86,"invalid_settlement":0,"below_intrinsic":3,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":203},"formal_flip_diagnostics":{"search_lower_underlying":35168.319,"search_upper_underlying":42983.501000000004,"step":10,"evaluations":28,"start_net_gex_1pct":-175678392.95827177,"end_net_gex_1pct":6187613.147281976,"min_net_gex_1pct":-175678392.95827177,"max_net_gex_1pct":6187613.147281976,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":35424.5235,"upper_underlying":35434.5235,"estimated_underlying":35430.84985214362,"lower_net_gex_1pct":-5213075.767225486,"upper_net_gex_1pct":3027179.6736341645},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":33214.5235,"search_upper_underlying":44937.296500000004,"reference_underlying":39075.91,"step":10,"evaluations":1173,"start_net_gex_1pct":-234173291.06312263,"end_net_gex_1pct":477776768.4509712,"min_net_gex_1pct":-341787068.78962207,"max_net_gex_1pct":3319427823.663153,"zero_crossings":1,"found":true,"selected_crossing_distance":3645.060147856384},"flip_diagnostics":{"search_lower_underlying":35168.319,"search_upper_underlying":42983.501000000004,"step":10,"evaluations":28,"start_net_gex_1pct":-175678392.95827177,"end_net_gex_1pct":6187613.147281976,"min_net_gex_1pct":-175678392.95827177,"max_net_gex_1pct":6187613.147281976,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":35424.5235,"upper_underlying":35434.5235,"estimated_underlying":35430.84985214362,"lower_net_gex_1pct":-5213075.767225486,"upper_net_gex_1pct":3027179.6736341645},"wide_range_flip_diagnostics":{"search_lower_underlying":33214.5235,"search_upper_underlying":44937.296500000004,"reference_underlying":39075.91,"step":10,"evaluations":1173,"start_net_gex_1pct":-234173291.06312263,"end_net_gex_1pct":477776768.4509712,"min_net_gex_1pct":-341787068.78962207,"max_net_gex_1pct":3319427823.663153,"zero_crossings":1,"found":true,"selected_crossing_distance":3645.060147856384},"expiry_selection_diagnostics":{"requested_date":"2026-12-30","chain_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701W2","expiry":"2027-01-13"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701W2","expiry":"2027-01-13"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W2","expiry":"2027-01-13","chain_expiry":"2027-01-13","delta_expiry":"2027-01-13","delta_contract_month":"202701W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W2","expiry":"2027-01-13","chain_expiry":"2027-01-13","delta_expiry":"2027-01-13","delta_contract_month":"202701W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W2","expiry":"2027-01-13","chain_expiry":"2027-01-13","delta_expiry":"2027-01-13","delta_contract_month":"202701W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":0},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":292,"delta_rows":292},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":260,"delta_rows":260},{"contract_month":"202701F2","expiry":"2027-01-08","chain_rows":240,"delta_rows":240},{"contract_month":"202701W2","expiry":"2027-01-13","chain_rows":206,"delta_rows":206},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-912909.199463007,"net_gex_1pct":-912909.199463007,"gross_gex_1pct":912909.199463007,"call_oi":0,"put_oi":538},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-644943.8626161823,"net_gex_1pct":-644943.8626161823,"gross_gex_1pct":644943.8626161823,"call_oi":0,"put_oi":265},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-276592.7138550438,"net_gex_1pct":-276592.7138550438,"gross_gex_1pct":276592.7138550438,"call_oi":0,"put_oi":100},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-68677.98041392311,"net_gex_1pct":-68677.98041392311,"gross_gex_1pct":68677.98041392311,"call_oi":0,"put_oi":24},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-17773.41477765854,"net_gex_1pct":-17773.41477765854,"gross_gex_1pct":17773.41477765854,"call_oi":0,"put_oi":6},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-220807.4945414457,"net_gex_1pct":-220807.4945414457,"gross_gex_1pct":220807.4945414457,"call_oi":0,"put_oi":69},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-6632.949136407281,"net_gex_1pct":-6632.949136407281,"gross_gex_1pct":6632.949136407281,"call_oi":0,"put_oi":2},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-55028.336747144465,"net_gex_1pct":-55028.336747144465,"gross_gex_1pct":55028.336747144465,"call_oi":0,"put_oi":16},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-15402.080358014173,"net_gex_1pct":-15402.080358014173,"gross_gex_1pct":15402.080358014173,"call_oi":0,"put_oi":4},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-114668.87860743102,"net_gex_1pct":-114668.87860743102,"gross_gex_1pct":114668.87860743102,"call_oi":0,"put_oi":26},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-101886.24167784055,"net_gex_1pct":-101886.24167784055,"gross_gex_1pct":101886.24167784055,"call_oi":0,"put_oi":21},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-78005.30974579675,"net_gex_1pct":-78005.30974579675,"gross_gex_1pct":78005.30974579675,"call_oi":0,"put_oi":14},{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-74181.41555754976,"net_gex_1pct":-74181.41555754976,"gross_gex_1pct":74181.41555754976,"call_oi":0,"put_oi":12},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1542617.918922475,"net_gex_1pct":-1542617.918922475,"gross_gex_1pct":1542617.918922475,"call_oi":0,"put_oi":208},{"strike":34900.0,"call_gex_1pct":0.0,"put_gex_1pct":-95529.22499925793,"net_gex_1pct":-95529.22499925793,"gross_gex_1pct":95529.22499925793,"call_oi":0,"put_oi":12},{"strike":35000.0,"call_gex_1pct":0.0,"put_gex_1pct":-2894116.840137803,"net_gex_1pct":-2894116.840137803,"gross_gex_1pct":2894116.840137803,"call_oi":0,"put_oi":339},{"strike":35100.0,"call_gex_1pct":0.0,"put_gex_1pct":-934575.6345568347,"net_gex_1pct":-934575.6345568347,"gross_gex_1pct":934575.6345568347,"call_oi":0,"put_oi":89},{"strike":35200.0,"call_gex_1pct":0.0,"put_gex_1pct":-321426.08235149545,"net_gex_1pct":-321426.08235149545,"gross_gex_1pct":321426.08235149545,"call_oi":0,"put_oi":27},{"strike":35300.0,"call_gex_1pct":0.0,"put_gex_1pct":-466892.06253325305,"net_gex_1pct":-466892.06253325305,"gross_gex_1pct":466892.06253325305,"call_oi":0,"put_oi":35},{"strike":35400.0,"call_gex_1pct":0.0,"put_gex_1pct":-1638913.539260792,"net_gex_1pct":-1638913.539260792,"gross_gex_1pct":1638913.539260792,"call_oi":0,"put_oi":106},{"strike":35500.0,"call_gex_1pct":0.0,"put_gex_1pct":-1831744.5395726338,"net_gex_1pct":-1831744.5395726338,"gross_gex_1pct":1831744.5395726338,"call_oi":0,"put_oi":109},{"strike":35600.0,"call_gex_1pct":0.0,"put_gex_1pct":-1357706.3768369409,"net_gex_1pct":-1357706.3768369409,"gross_gex_1pct":1357706.3768369409,"call_oi":0,"put_oi":76},{"strike":35700.0,"call_gex_1pct":0.0,"put_gex_1pct":-1024690.7240628616,"net_gex_1pct":-1024690.7240628616,"gross_gex_1pct":1024690.7240628616,"call_oi":0,"put_oi":50},{"strike":35800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1881560.22866755,"net_gex_1pct":-1881560.22866755,"gross_gex_1pct":1881560.22866755,"call_oi":0,"put_oi":80},{"strike":35900.0,"call_gex_1pct":0.0,"put_gex_1pct":-2169194.9785585706,"net_gex_1pct":-2169194.9785585706,"gross_gex_1pct":2169194.9785585706,"call_oi":0,"put_oi":84},{"strike":36000.0,"call_gex_1pct":0.0,"put_gex_1pct":-11407065.238091573,"net_gex_1pct":-11407065.238091573,"gross_gex_1pct":11407065.238091573,"call_oi":0,"put_oi":404},{"strike":36100.0,"call_gex_1pct":0.0,"put_gex_1pct":-730102.2334836066,"net_gex_1pct":-730102.2334836066,"gross_gex_1pct":730102.2334836066,"call_oi":0,"put_oi":24},{"strike":36200.0,"call_gex_1pct":0.0,"put_gex_1pct":-1588228.6233026108,"net_gex_1pct":-1588228.6233026108,"gross_gex_1pct":1588228.6233026108,"call_oi":0,"put_oi":47},{"strike":36250.0,"call_gex_1pct":0.0,"put_gex_1pct":-1590999.7427921025,"net_gex_1pct":-1590999.7427921025,"gross_gex_1pct":1590999.7427921025,"call_oi":0,"put_oi":45},{"strike":36300.0,"call_gex_1pct":0.0,"put_gex_1pct":-1155596.6625176207,"net_gex_1pct":-1155596.6625176207,"gross_gex_1pct":1155596.6625176207,"call_oi":0,"put_oi":31},{"strike":36350.0,"call_gex_1pct":0.0,"put_gex_1pct":-988180.9407277115,"net_gex_1pct":-988180.9407277115,"gross_gex_1pct":988180.9407277115,"call_oi":0,"put_oi":25},{"strike":36400.0,"call_gex_1pct":0.0,"put_gex_1pct":-947762.6308570718,"net_gex_1pct":-947762.6308570718,"gross_gex_1pct":947762.6308570718,"call_oi":0,"put_oi":23},{"strike":36450.0,"call_gex_1pct":0.0,"put_gex_1pct":-870151.1923294431,"net_gex_1pct":-870151.1923294431,"gross_gex_1pct":870151.1923294431,"call_oi":0,"put_oi":20},{"strike":36500.0,"call_gex_1pct":0.0,"put_gex_1pct":-11882222.095451768,"net_gex_1pct":-11882222.095451768,"gross_gex_1pct":11882222.095451768,"call_oi":0,"put_oi":264},{"strike":36550.0,"call_gex_1pct":0.0,"put_gex_1pct":-232858.37461658884,"net_gex_1pct":-232858.37461658884,"gross_gex_1pct":232858.37461658884,"call_oi":0,"put_oi":5},{"strike":36600.0,"call_gex_1pct":0.0,"put_gex_1pct":-2616502.198422517,"net_gex_1pct":-2616502.198422517,"gross_gex_1pct":2616502.198422517,"call_oi":0,"put_oi":52},{"strike":36650.0,"call_gex_1pct":0.0,"put_gex_1pct":-1160597.232639839,"net_gex_1pct":-1160597.232639839,"gross_gex_1pct":1160597.232639839,"call_oi":0,"put_oi":22},{"strike":36700.0,"call_gex_1pct":0.0,"put_gex_1pct":-2574542.2962650503,"net_gex_1pct":-2574542.2962650503,"gross_gex_1pct":2574542.2962650503,"call_oi":0,"put_oi":47},{"strike":36750.0,"call_gex_1pct":0.0,"put_gex_1pct":-1159909.8896401129,"net_gex_1pct":-1159909.8896401129,"gross_gex_1pct":1159909.8896401129,"call_oi":0,"put_oi":20},{"strike":36800.0,"call_gex_1pct":0.0,"put_gex_1pct":-4604647.156209079,"net_gex_1pct":-4604647.156209079,"gross_gex_1pct":4604647.156209079,"call_oi":0,"put_oi":76},{"strike":36850.0,"call_gex_1pct":0.0,"put_gex_1pct":-1138457.6190512395,"net_gex_1pct":-1138457.6190512395,"gross_gex_1pct":1138457.6190512395,"call_oi":0,"put_oi":18},{"strike":36900.0,"call_gex_1pct":94599.9853054281,"put_gex_1pct":-2757373.854313205,"net_gex_1pct":-2662773.869007777,"gross_gex_1pct":2851973.839618633,"call_oi":4,"put_oi":41},{"strike":36950.0,"call_gex_1pct":147274.12506842887,"put_gex_1pct":-3623555.39334485,"net_gex_1pct":-3476281.268276421,"gross_gex_1pct":3770829.5184132787,"call_oi":6,"put_oi":52},{"strike":37000.0,"call_gex_1pct":943348.0699585725,"put_gex_1pct":-15956006.041537557,"net_gex_1pct":-15012657.971578984,"gross_gex_1pct":16899354.11149613,"call_oi":37,"put_oi":218},{"strike":37050.0,"call_gex_1pct":817762.9116310547,"put_gex_1pct":-1150721.919145538,"net_gex_1pct":-332959.0075144833,"gross_gex_1pct":1968484.8307765927,"call_oi":17,"put_oi":15},{"strike":37100.0,"call_gex_1pct":1147854.416566338,"put_gex_1pct":-2860786.627614161,"net_gex_1pct":-1712932.211047823,"gross_gex_1pct":4008641.044180499,"call_oi":23,"put_oi":36},{"strike":37150.0,"call_gex_1pct":725486.714741724,"put_gex_1pct":-914463.8264024556,"net_gex_1pct":-188977.1116607316,"gross_gex_1pct":1639950.5411441796,"call_oi":14,"put_oi":11},{"strike":37200.0,"call_gex_1pct":1319576.928298462,"put_gex_1pct":-5746680.24088919,"net_gex_1pct":-4427103.312590728,"gross_gex_1pct":7066257.169187652,"call_oi":20,"put_oi":66},{"strike":37250.0,"call_gex_1pct":548054.0440653329,"put_gex_1pct":-1627553.7527595395,"net_gex_1pct":-1079499.7086942066,"gross_gex_1pct":2175607.7968248725,"call_oi":8,"put_oi":18},{"strike":37300.0,"call_gex_1pct":256304191.2087517,"put_gex_1pct":-14413324.11233518,"net_gex_1pct":241890867.09641653,"gross_gex_1pct":270717515.3210869,"call_oi":3600,"put_oi":152},{"strike":37350.0,"call_gex_1pct":1036842.57958583,"put_gex_1pct":-2776068.8897221894,"net_gex_1pct":-1739226.3101363594,"gross_gex_1pct":3812911.4693080196,"call_oi":14,"put_oi":28},{"strike":37400.0,"call_gex_1pct":1465224.229888093,"put_gex_1pct":-4622060.648090646,"net_gex_1pct":-3156836.418202553,"gross_gex_1pct":6087284.877978738,"call_oi":19,"put_oi":45},{"strike":37450.0,"call_gex_1pct":1616632.422900827,"put_gex_1pct":-3856616.676939353,"net_gex_1pct":-2239984.2540385257,"gross_gex_1pct":5473249.09984018,"call_oi":17,"put_oi":36},{"strike":37500.0,"call_gex_1pct":340618606.09129286,"put_gex_1pct":-18289962.85469961,"net_gex_1pct":322328643.23659325,"gross_gex_1pct":358908568.94599247,"call_oi":3301,"put_oi":164},{"strike":37550.0,"call_gex_1pct":3642831.653381185,"put_gex_1pct":-6725960.622494896,"net_gex_1pct":-3083128.969113711,"gross_gex_1pct":10368792.27587608,"call_oi":33,"put_oi":58},{"strike":37600.0,"call_gex_1pct":2067026.0047985879,"put_gex_1pct":-7102286.478571023,"net_gex_1pct":-5035260.4737724345,"gross_gex_1pct":9169312.483369611,"call_oi":18,"put_oi":59},{"strike":37650.0,"call_gex_1pct":1338611.2002369028,"put_gex_1pct":-4991832.423599248,"net_gex_1pct":-3653221.2233623452,"gross_gex_1pct":6330443.62383615,"call_oi":11,"put_oi":40},{"strike":37700.0,"call_gex_1pct":5636372.504949702,"put_gex_1pct":-7106626.843218902,"net_gex_1pct":-1470254.3382692002,"gross_gex_1pct":12742999.348168604,"call_oi":44,"put_oi":55},{"strike":37750.0,"call_gex_1pct":1207659.7109061508,"put_gex_1pct":-4945864.950122021,"net_gex_1pct":-3738205.2392158704,"gross_gex_1pct":6153524.661028172,"call_oi":9,"put_oi":37},{"strike":37800.0,"call_gex_1pct":1680480.3867546564,"put_gex_1pct":-9832259.095446046,"net_gex_1pct":-8151778.70869139,"gross_gex_1pct":11512739.482200703,"call_oi":12,"put_oi":71},{"strike":37850.0,"call_gex_1pct":582948.457106239,"put_gex_1pct":-3849525.806588632,"net_gex_1pct":-3266577.349482393,"gross_gex_1pct":4432474.263694871,"call_oi":4,"put_oi":27},{"strike":37900.0,"call_gex_1pct":545702313.2617514,"put_gex_1pct":-7666925.205210531,"net_gex_1pct":538035388.0565408,"gross_gex_1pct":553369238.466962,"call_oi":3606,"put_oi":52},{"strike":37950.0,"call_gex_1pct":1254959.3882459195,"put_gex_1pct":-6201250.075833175,"net_gex_1pct":-4946290.687587256,"gross_gex_1pct":7456209.464079095,"call_oi":8,"put_oi":41},{"strike":38000.0,"call_gex_1pct":558459957.9271523,"put_gex_1pct":-52260107.85955187,"net_gex_1pct":506199850.0676004,"gross_gex_1pct":610720065.7867042,"call_oi":3412,"put_oi":336},{"strike":38050.0,"call_gex_1pct":2686841.156354896,"put_gex_1pct":-2896309.268519095,"net_gex_1pct":-209468.11216419935,"gross_gex_1pct":5583150.424873991,"call_oi":16,"put_oi":18},{"strike":38100.0,"call_gex_1pct":4511302.800925909,"put_gex_1pct":-8384134.150230795,"net_gex_1pct":-3872831.3493048865,"gross_gex_1pct":12895436.951156704,"call_oi":26,"put_oi":51},{"strike":38150.0,"call_gex_1pct":6371946.162891477,"put_gex_1pct":-1671368.388274368,"net_gex_1pct":4700577.774617109,"gross_gex_1pct":8043314.551165845,"call_oi":36,"put_oi":10},{"strike":38200.0,"call_gex_1pct":8578049.152744113,"put_gex_1pct":-6887560.6774010835,"net_gex_1pct":1690488.475343029,"gross_gex_1pct":15465609.830145195,"call_oi":47,"put_oi":40},{"strike":38250.0,"call_gex_1pct":4961408.005124061,"put_gex_1pct":-4975124.421371663,"net_gex_1pct":-13716.41624760162,"gross_gex_1pct":9936532.426495723,"call_oi":26,"put_oi":28},{"strike":38300.0,"call_gex_1pct":4266956.856551005,"put_gex_1pct":-15085388.931535535,"net_gex_1pct":-10818432.07498453,"gross_gex_1pct":19352345.78808654,"call_oi":22,"put_oi":85},{"strike":38350.0,"call_gex_1pct":2929757.524971094,"put_gex_1pct":-1798560.4526107446,"net_gex_1pct":1131197.0723603494,"gross_gex_1pct":4728317.977581838,"call_oi":15,"put_oi":10},{"strike":38400.0,"call_gex_1pct":4389738.355091558,"put_gex_1pct":-14402042.58752726,"net_gex_1pct":-10012304.232435703,"gross_gex_1pct":18791780.942618817,"call_oi":22,"put_oi":78},{"strike":38450.0,"call_gex_1pct":3233498.4567823624,"put_gex_1pct":-2303890.86837324,"net_gex_1pct":929607.5884091225,"gross_gex_1pct":5537389.325155603,"call_oi":16,"put_oi":12},{"strike":38500.0,"call_gex_1pct":335411659.14002275,"put_gex_1pct":-27911618.892575957,"net_gex_1pct":307500040.2474468,"gross_gex_1pct":363323278.03259873,"call_oi":1626,"put_oi":144},{"strike":38550.0,"call_gex_1pct":3130740.9044245635,"put_gex_1pct":-1931093.005388499,"net_gex_1pct":1199647.8990360645,"gross_gex_1pct":5061833.909813062,"call_oi":15,"put_oi":10},{"strike":38600.0,"call_gex_1pct":12777320.00376601,"put_gex_1pct":-5114130.0526877595,"net_gex_1pct":7663189.95107825,"gross_gex_1pct":17891450.05645377,"call_oi":60,"put_oi":26},{"strike":38650.0,"call_gex_1pct":4128437.193792605,"put_gex_1pct":-4503615.5805114005,"net_gex_1pct":-375178.38671879563,"gross_gex_1pct":8632052.774304006,"call_oi":19,"put_oi":23},{"strike":38700.0,"call_gex_1pct":7552228.99906091,"put_gex_1pct":-5245060.337136198,"net_gex_1pct":2307168.6619247124,"gross_gex_1pct":12797289.336197108,"call_oi":35,"put_oi":26},{"strike":38750.0,"call_gex_1pct":3081339.0763395107,"put_gex_1pct":-1971045.2305981577,"net_gex_1pct":1110293.845741353,"gross_gex_1pct":5052384.3069376685,"call_oi":14,"put_oi":10},{"strike":38800.0,"call_gex_1pct":9919928.832465665,"put_gex_1pct":-6926743.765912702,"net_gex_1pct":2993185.066552963,"gross_gex_1pct":16846672.598378368,"call_oi":45,"put_oi":34},{"strike":38850.0,"call_gex_1pct":7420783.47847691,"put_gex_1pct":-9007028.94811584,"net_gex_1pct":-1586245.4696389306,"gross_gex_1pct":16427812.42659275,"call_oi":33,"put_oi":44},{"strike":38900.0,"call_gex_1pct":9546492.783131838,"put_gex_1pct":-8565605.291482646,"net_gex_1pct":980887.4916491918,"gross_gex_1pct":18112098.074614484,"call_oi":42,"put_oi":42},{"strike":38950.0,"call_gex_1pct":13555717.086603003,"put_gex_1pct":-4736788.011475155,"net_gex_1pct":8818929.075127847,"gross_gex_1pct":18292505.098078158,"call_oi":59,"put_oi":23},{"strike":39000.0,"call_gex_1pct":92340095.39843756,"put_gex_1pct":-17789213.94328923,"net_gex_1pct":74550881.45514832,"gross_gex_1pct":110129309.3417268,"call_oi":409,"put_oi":87},{"strike":39050.0,"call_gex_1pct":9767470.735460319,"put_gex_1pct":-624751.1647577897,"net_gex_1pct":9142719.570702529,"gross_gex_1pct":10392221.900218109,"call_oi":42,"put_oi":3},{"strike":39100.0,"call_gex_1pct":12341404.530403616,"put_gex_1pct":-1639991.1903422999,"net_gex_1pct":10701413.340061316,"gross_gex_1pct":13981395.720745916,"call_oi":53,"put_oi":8},{"strike":39150.0,"call_gex_1pct":11451926.040772354,"put_gex_1pct":-1242040.4945896487,"net_gex_1pct":10209885.546182705,"gross_gex_1pct":12693966.535362003,"call_oi":51,"put_oi":6},{"strike":39200.0,"call_gex_1pct":21233142.152314156,"put_gex_1pct":-7809800.010052517,"net_gex_1pct":13423342.14226164,"gross_gex_1pct":29042942.162366673,"call_oi":92,"put_oi":38},{"strike":39250.0,"call_gex_1pct":4771362.930625093,"put_gex_1pct":0.0,"net_gex_1pct":4771362.930625093,"gross_gex_1pct":4771362.930625093,"call_oi":21,"put_oi":0},{"strike":39300.0,"call_gex_1pct":11741437.822969561,"put_gex_1pct":-838256.8942655501,"net_gex_1pct":10903180.928704012,"gross_gex_1pct":12579694.71723511,"call_oi":52,"put_oi":4},{"strike":39350.0,"call_gex_1pct":5267176.701784656,"put_gex_1pct":-409089.82727819565,"net_gex_1pct":4858086.8745064605,"gross_gex_1pct":5676266.529062852,"call_oi":23,"put_oi":2},{"strike":39400.0,"call_gex_1pct":14653361.630455213,"put_gex_1pct":-24778836.356503572,"net_gex_1pct":-10125474.72604836,"gross_gex_1pct":39432197.98695879,"call_oi":65,"put_oi":120},{"strike":39450.0,"call_gex_1pct":3596618.407824139,"put_gex_1pct":-2015972.6935661426,"net_gex_1pct":1580645.7142579965,"gross_gex_1pct":5612591.101390282,"call_oi":16,"put_oi":10},{"strike":39500.0,"call_gex_1pct":134576102.8580259,"put_gex_1pct":-42679229.62494534,"net_gex_1pct":91896873.23308057,"gross_gex_1pct":177255332.48297125,"call_oi":606,"put_oi":215},{"strike":39550.0,"call_gex_1pct":3227658.939510266,"put_gex_1pct":0.0,"net_gex_1pct":3227658.939510266,"gross_gex_1pct":3227658.939510266,"call_oi":15,"put_oi":0},{"strike":39600.0,"call_gex_1pct":15328826.042421537,"put_gex_1pct":-6663534.057564081,"net_gex_1pct":8665291.984857455,"gross_gex_1pct":21992360.09998562,"call_oi":71,"put_oi":33},{"strike":39650.0,"call_gex_1pct":5188611.6410560375,"put_gex_1pct":0.0,"net_gex_1pct":5188611.6410560375,"gross_gex_1pct":5188611.6410560375,"call_oi":25,"put_oi":0},{"strike":39700.0,"call_gex_1pct":11024137.023051277,"put_gex_1pct":0.0,"net_gex_1pct":11024137.023051277,"gross_gex_1pct":11024137.023051277,"call_oi":53,"put_oi":0},{"strike":39750.0,"call_gex_1pct":4515734.197371175,"put_gex_1pct":0.0,"net_gex_1pct":4515734.197371175,"gross_gex_1pct":4515734.197371175,"call_oi":22,"put_oi":0},{"strike":39800.0,"call_gex_1pct":23757415.805053044,"put_gex_1pct":-183727.45781330403,"net_gex_1pct":23573688.34723974,"gross_gex_1pct":23941143.262866348,"call_oi":119,"put_oi":1},{"strike":39850.0,"call_gex_1pct":2133442.7924028574,"put_gex_1pct":-182092.19399914236,"net_gex_1pct":1951350.598403715,"gross_gex_1pct":2315534.986402,"call_oi":11,"put_oi":1},{"strike":39900.0,"call_gex_1pct":8386807.640035268,"put_gex_1pct":0.0,"net_gex_1pct":8386807.640035268,"gross_gex_1pct":8386807.640035268,"call_oi":44,"put_oi":0},{"strike":39950.0,"call_gex_1pct":2042507.061259025,"put_gex_1pct":0.0,"net_gex_1pct":2042507.061259025,"gross_gex_1pct":2042507.061259025,"call_oi":11,"put_oi":0},{"strike":40000.0,"call_gex_1pct":160908782.43928605,"put_gex_1pct":0.0,"net_gex_1pct":160908782.43928605,"gross_gex_1pct":160908782.43928605,"call_oi":883,"put_oi":0},{"strike":40050.0,"call_gex_1pct":3025946.52461387,"put_gex_1pct":-335983.35434586863,"net_gex_1pct":2689963.170268001,"gross_gex_1pct":3361929.8789597386,"call_oi":17,"put_oi":2},{"strike":40100.0,"call_gex_1pct":6955196.671121273,"put_gex_1pct":0.0,"net_gex_1pct":6955196.671121273,"gross_gex_1pct":6955196.671121273,"call_oi":40,"put_oi":0},{"strike":40150.0,"call_gex_1pct":2361330.035756241,"put_gex_1pct":0.0,"net_gex_1pct":2361330.035756241,"gross_gex_1pct":2361330.035756241,"call_oi":14,"put_oi":0},{"strike":40200.0,"call_gex_1pct":12922074.176313067,"put_gex_1pct":0.0,"net_gex_1pct":12922074.176313067,"gross_gex_1pct":12922074.176313067,"call_oi":79,"put_oi":0},{"strike":40250.0,"call_gex_1pct":3327663.574630907,"put_gex_1pct":0.0,"net_gex_1pct":3327663.574630907,"gross_gex_1pct":3327663.574630907,"call_oi":21,"put_oi":0},{"strike":40300.0,"call_gex_1pct":9557281.53170086,"put_gex_1pct":0.0,"net_gex_1pct":9557281.53170086,"gross_gex_1pct":9557281.53170086,"call_oi":62,"put_oi":0},{"strike":40350.0,"call_gex_1pct":9976867.424564078,"put_gex_1pct":0.0,"net_gex_1pct":9976867.424564078,"gross_gex_1pct":9976867.424564078,"call_oi":67,"put_oi":0},{"strike":40400.0,"call_gex_1pct":11814921.437938288,"put_gex_1pct":0.0,"net_gex_1pct":11814921.437938288,"gross_gex_1pct":11814921.437938288,"call_oi":82,"put_oi":0},{"strike":40450.0,"call_gex_1pct":10714998.13018255,"put_gex_1pct":0.0,"net_gex_1pct":10714998.13018255,"gross_gex_1pct":10714998.13018255,"call_oi":77,"put_oi":0},{"strike":40500.0,"call_gex_1pct":35454474.95032289,"put_gex_1pct":0.0,"net_gex_1pct":35454474.95032289,"gross_gex_1pct":35454474.95032289,"call_oi":264,"put_oi":0},{"strike":40550.0,"call_gex_1pct":7505201.022957337,"put_gex_1pct":0.0,"net_gex_1pct":7505201.022957337,"gross_gex_1pct":7505201.022957337,"call_oi":58,"put_oi":0},{"strike":40600.0,"call_gex_1pct":13458797.522753824,"put_gex_1pct":0.0,"net_gex_1pct":13458797.522753824,"gross_gex_1pct":13458797.522753824,"call_oi":108,"put_oi":0},{"strike":40650.0,"call_gex_1pct":6346604.366875052,"put_gex_1pct":0.0,"net_gex_1pct":6346604.366875052,"gross_gex_1pct":6346604.366875052,"call_oi":53,"put_oi":0},{"strike":40700.0,"call_gex_1pct":9529658.494557455,"put_gex_1pct":0.0,"net_gex_1pct":9529658.494557455,"gross_gex_1pct":9529658.494557455,"call_oi":83,"put_oi":0},{"strike":40800.0,"call_gex_1pct":7902979.272863281,"put_gex_1pct":-1562895.6581818415,"net_gex_1pct":6340083.6146814395,"gross_gex_1pct":9465874.931045122,"call_oi":75,"put_oi":14},{"strike":40900.0,"call_gex_1pct":8170641.267602453,"put_gex_1pct":0.0,"net_gex_1pct":8170641.267602453,"gross_gex_1pct":8170641.267602453,"call_oi":85,"put_oi":0},{"strike":41000.0,"call_gex_1pct":55608748.54314745,"put_gex_1pct":0.0,"net_gex_1pct":55608748.54314745,"gross_gex_1pct":55608748.54314745,"call_oi":648,"put_oi":0},{"strike":41100.0,"call_gex_1pct":19730515.090741467,"put_gex_1pct":0.0,"net_gex_1pct":19730515.090741467,"gross_gex_1pct":19730515.090741467,"call_oi":257,"put_oi":0},{"strike":41200.0,"call_gex_1pct":20861479.715099726,"put_gex_1pct":0.0,"net_gex_1pct":20861479.715099726,"gross_gex_1pct":20861479.715099726,"call_oi":305,"put_oi":0},{"strike":41300.0,"call_gex_1pct":5151818.935238106,"put_gex_1pct":0.0,"net_gex_1pct":5151818.935238106,"gross_gex_1pct":5151818.935238106,"call_oi":82,"put_oi":0},{"strike":41400.0,"call_gex_1pct":4577825.9679218605,"put_gex_1pct":0.0,"net_gex_1pct":4577825.9679218605,"gross_gex_1pct":4577825.9679218605,"call_oi":80,"put_oi":0},{"strike":41500.0,"call_gex_1pct":7485553.005394998,"put_gex_1pct":0.0,"net_gex_1pct":7485553.005394998,"gross_gex_1pct":7485553.005394998,"call_oi":152,"put_oi":0},{"strike":41600.0,"call_gex_1pct":2944105.7606090624,"put_gex_1pct":0.0,"net_gex_1pct":2944105.7606090624,"gross_gex_1pct":2944105.7606090624,"call_oi":68,"put_oi":0},{"strike":41700.0,"call_gex_1pct":1325032.8044868298,"put_gex_1pct":0.0,"net_gex_1pct":1325032.8044868298,"gross_gex_1pct":1325032.8044868298,"call_oi":34,"put_oi":0},{"strike":41800.0,"call_gex_1pct":4276085.984166027,"put_gex_1pct":0.0,"net_gex_1pct":4276085.984166027,"gross_gex_1pct":4276085.984166027,"call_oi":119,"put_oi":0},{"strike":41900.0,"call_gex_1pct":2216859.388909504,"put_gex_1pct":0.0,"net_gex_1pct":2216859.388909504,"gross_gex_1pct":2216859.388909504,"call_oi":67,"put_oi":0},{"strike":42000.0,"call_gex_1pct":11875512.362639232,"put_gex_1pct":0.0,"net_gex_1pct":11875512.362639232,"gross_gex_1pct":11875512.362639232,"call_oi":437,"put_oi":0},{"strike":42100.0,"call_gex_1pct":458601.67148209916,"put_gex_1pct":0.0,"net_gex_1pct":458601.67148209916,"gross_gex_1pct":458601.67148209916,"call_oi":19,"put_oi":0},{"strike":42200.0,"call_gex_1pct":409663.5404284047,"put_gex_1pct":0.0,"net_gex_1pct":409663.5404284047,"gross_gex_1pct":409663.5404284047,"call_oi":18,"put_oi":0},{"strike":42300.0,"call_gex_1pct":6301404.616865883,"put_gex_1pct":0.0,"net_gex_1pct":6301404.616865883,"gross_gex_1pct":6301404.616865883,"call_oi":314,"put_oi":0},{"strike":42400.0,"call_gex_1pct":147793.18029478166,"put_gex_1pct":0.0,"net_gex_1pct":147793.18029478166,"gross_gex_1pct":147793.18029478166,"call_oi":8,"put_oi":0},{"strike":42500.0,"call_gex_1pct":10223587.648591442,"put_gex_1pct":0.0,"net_gex_1pct":10223587.648591442,"gross_gex_1pct":10223587.648591442,"call_oi":657,"put_oi":0},{"strike":42600.0,"call_gex_1pct":155167.25971132147,"put_gex_1pct":0.0,"net_gex_1pct":155167.25971132147,"gross_gex_1pct":155167.25971132147,"call_oi":11,"put_oi":0},{"strike":42700.0,"call_gex_1pct":36567.025835304405,"put_gex_1pct":0.0,"net_gex_1pct":36567.025835304405,"gross_gex_1pct":36567.025835304405,"call_oi":3,"put_oi":0},{"strike":42800.0,"call_gex_1pct":553533.86816027,"put_gex_1pct":0.0,"net_gex_1pct":553533.86816027,"gross_gex_1pct":553533.86816027,"call_oi":48,"put_oi":0},{"strike":42900.0,"call_gex_1pct":32240.59496264124,"put_gex_1pct":0.0,"net_gex_1pct":32240.59496264124,"gross_gex_1pct":32240.59496264124,"call_oi":3,"put_oi":0},{"strike":43000.0,"call_gex_1pct":647239.2430381015,"put_gex_1pct":0.0,"net_gex_1pct":647239.2430381015,"gross_gex_1pct":647239.2430381015,"call_oi":67,"put_oi":0},{"strike":43100.0,"call_gex_1pct":1684613.246473504,"put_gex_1pct":0.0,"net_gex_1pct":1684613.246473504,"gross_gex_1pct":1684613.246473504,"call_oi":200,"put_oi":0},{"strike":43200.0,"call_gex_1pct":1358371.2655791498,"put_gex_1pct":0.0,"net_gex_1pct":1358371.2655791498,"gross_gex_1pct":1358371.2655791498,"call_oi":184,"put_oi":0},{"strike":43300.0,"call_gex_1pct":1746963.984910437,"put_gex_1pct":0.0,"net_gex_1pct":1746963.984910437,"gross_gex_1pct":1746963.984910437,"call_oi":252,"put_oi":0},{"strike":43400.0,"call_gex_1pct":1678852.614014967,"put_gex_1pct":0.0,"net_gex_1pct":1678852.614014967,"gross_gex_1pct":1678852.614014967,"call_oi":283,"put_oi":0},{"strike":43500.0,"call_gex_1pct":5890015.48320825,"put_gex_1pct":0.0,"net_gex_1pct":5890015.48320825,"gross_gex_1pct":5890015.48320825,"call_oi":1384,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 38,400 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-29→2026-12-30) | +0 | TAIFEX Proxy snapshots (2026-12-29) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 214,270 | 205,146 | +9,124 | 25,636 | 26,338 | -702 | +9,826 | TAIFEX Proxy |
| 投信 | 160 | 15,580 | -15,420 | 0 | 0 | +0 | -15,420 | TAIFEX Proxy |
| 自營商 | 112,586 | 109,409 | +3,177 | 7,072 | 9,021 | -1,949 | +5,126 | TAIFEX Proxy |
| 三大法人合計 | 327,016 | 330,135 | -3,119 | 32,708 | 35,359 | -2,651 | -468 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 17.35 | 11.49 | +5.86 | 2.93 | 3.03 | -0.10 | +5.96 | TAIFEX Proxy |
| 投信 | 0.00 | 9.15 | -9.15 | 0.00 | 0.00 | +0 | -9.15 | TAIFEX Proxy |
| 自營商 | 8.67 | 5.81 | +2.86 | 0.97 | 1.44 | -0.47 | +3.33 | TAIFEX Proxy |
| 三大法人合計 | 26.02 | 26.45 | -0.43 | 3.90 | 4.46 | -0.56 | +0.14 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 10,448 | TAIFEX Proxy |
| 買權空方 OI | 11,901 | TAIFEX Proxy |
| 買權多空淨 OI | -1,453 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-29→2026-12-30) | -237 | TAIFEX Proxy snapshots (2026-12-29) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 8,235 | TAIFEX Proxy |
| 賣權空方 OI | 8,169 | TAIFEX Proxy |
| 賣權多空淨 OI | +66 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-29→2026-12-30) | -7 | TAIFEX Proxy snapshots (2026-12-29) |
- 資料日期：買權 2026-12-30／賣權 2026-12-30 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-30；多方 OI 44,652；空方 OI 50,557；淨 OI -5,905
- 賣權所有契約前十大基準：資料日期 2026-12-30；多方 OI 18,682；空方 OI 20,353；淨 OI -1,671

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | -3,127 | 2026-12-29→2026-12-30 | TAIFEX Proxy snapshots (2026-12-29) |
| 買權前十大 | -237 | 2026-12-29→2026-12-30 | TAIFEX Proxy snapshots (2026-12-29) |
| 賣權前十大 | -7 | 2026-12-29→2026-12-30 | TAIFEX Proxy snapshots (2026-12-29) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-30；本次報告產製時間：2026-12-31 08:28:46；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-30`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-29`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-29）：日期 `2026-12-29`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- 部分取得欄位 (0)：無
- 真實缺失：0 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (0)：無（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-30；到期月份 202701；到期日 20270120；合約 30600:P:1475;30700:P:65;30800:P:84;30900:P:14;31000:C:1;31000:P:414;31100:P:32;31200:P:24;31300:P:22;31400:P:5;31500:P:257;31600:P:31;31700:P:19;31800:C:7;31800:P:15;31900:P:7;32000:P:394;32100:P:5;32200:P:44;32300:P:14;32400:P:17;32500:P:38;32600:P:25;32700:C:1;32700:P:16;32800:P:25;32900:P:19;33000:C:1;33000:P:380;33100:P:78;33200:P:18;33300:P:31;33400:P:56;33500:P:169;33600:C:1;33600:P:27;33700:P:47;33800:C:5;33800:P:42;33900:P:24;34000:P:262;34100:C:1;34100:P:16;34200:P:8;34300:P:63;34400:P:47;34500:C:6;34500:P:231;34600:P:30;34700:P:12;34800:P:14;34900:P:109;35000:C:9;35000:P:742;35100:C:2;35100:P:5;35200:C:2;35200:P:42;35300:P:18;35400:P:54;35500:C:4;35500:P:426;35600:C:1;35600:P:155;35700:C:3;35700:P:71;35800:C:3;35800:P:41;35900:C:4;35900:P:48;36000:C:60;36000:P:736;36100:C:1;36100:P:95;36200:C:9;36200:P:46;36300:C:7;36300:P:125;36400:C:7;36400:P:65;36500:C:13;36500:P:378;36600:C:1;36600:P:59;36700:C:2;36700:P:58;36800:C:40;36800:P:75;36900:C:5;36900:P:63;37000:C:108;37000:P:1133;37100:C:23;37100:P:106;37200:C:18;37200:P:94;37300:C:29;37300:P:107;37400:C:21;37400:P:28;37500:C:44;37500:P:135;37600:C:57;37600:P:75;37700:C:54;37700:P:52;37800:C:25;37800:P:74;37900:C:14;37900:P:31;38000:C:702;38000:P:508;38100:C:915;38100:P:63;38200:C:519;38200:P:76;38300:C:124;38300:P:54;38400:C:137;38400:P:33;38500:C:124;38500:P:76;38600:C:89;38600:P:32;38700:C:132;38700:P:42;38800:C:122;38800:P:38;38900:C:55;38900:P:117;39000:C:495;39000:P:475;39100:C:35;39100:P:19;39200:C:132;39200:P:15;39300:C:56;39300:P:26;39400:C:54;39400:P:24;39500:C:618;39500:P:261;39600:C:58;39600:P:34;39700:C:31;39700:P:24;39800:C:82;39800:P:22;39900:C:114;39900:P:12;40000:C:1270;40000:P:632;40100:C:133;40100:P:13;40200:C:188;40200:P:13;40300:C:202;40300:P:15;40400:C:75;40400:P:18;40500:C:180;40500:P:23;40600:C:57;40600:P:15;40700:C:40;40700:P:28;40800:C:74;40800:P:36;40900:C:133;40900:P:12;41000:C:794;41000:P:106;41100:C:62;41100:P:9;41200:C:114;41200:P:16;41300:C:158;41300:P:75;41400:C:36;41400:P:12;41500:C:118;41500:P:5;41600:C:103;41600:P:6;41700:C:21;41700:P:2;41800:C:35;41800:P:3;41900:C:36;41900:P:90;42000:C:1679;42000:P:166;42100:C:116;42200:C:61;42200:P:5;42300:C:54;42300:P:5;42400:C:36;42400:P:1;42500:C:263;42500:P:12;42600:C:68;42700:C:39;42700:P:1;42800:C:11;42900:C:31;42900:P:14;43000:C:1081;43000:P:207;43100:C:76;43100:P:5;43200:C:72;43200:P:6;43300:C:61;43400:C:65;43500:C:171;43600:C:85;43600:P:1;43700:C:60;43800:C:89;43900:C:74;44000:C:1082;44000:P:63;44100:C:29;44200:C:21;44300:C:33;44400:C:37;44500:C:161;44600:C:43;44700:C:81;44800:C:88;44900:C:134;45000:C:700;45000:P:25;45100:C:125;45100:P:40;45200:C:121;45200:P:24;45300:C:33;45400:C:35;45500:C:203;45600:C:25;45700:C:16;45800:C:50;45800:P:1;45900:C:22;46000:C:844;46000:P:2;46100:C:49;46100:P:1;46200:C:25;46200:P:1;46300:C:47;46400:C:58;46500:C:114;46600:C:17;46700:C:35;46800:C:32;46900:C:16;47000:C:284;47000:P:2;47100:C:17;47200:C:4;47300:C:19;47400:C:20;47500:C:38;47600:C:29;47700:C:5;47800:C:33;47900:C:5;48000:C:208;48100:C:22;48200:C:15;48300:C:10;48400:C:38;48400:P:1;48500:C:19;48500:P:1;48600:C:12;48600:P:1;48700:C:6;48800:C:19;49000:C:273;49000:P:10;49100:C:9;49200:C:11;49300:C:25;49400:C:5;49500:C:33;49600:C:15;49600:P:1;49700:C:2;49800:C:18;49800:P:1;49900:C:40;50000:C:1018;50100:C:8;50200:C:15;50300:C:6;50400:C:14;50500:C:34;50500:P:1;50600:C:5;50700:C:9;50800:C:18;50900:C:18;51000:C:102;51000:P:1;51100:C:8;51200:C:5;51300:C:5;51400:C:3;51500:C:9;51600:C:4;51700:C:3;51800:C:5;51900:C:3;52000:C:94;52100:C:4;52200:C:7;52300:C:5;52500:C:7;52700:C:1;52800:C:6;53000:C:20;53100:C:2;53200:C:5;53500:C:8;53600:C:5;53700:C:107;53800:C:20;53900:C:19;54000:C:63;54100:C:448
- 法人部位基準：資料日期 2026-12-30；外資期貨日淨 -2,391；外資選擇權日淨 +9,124；自營商期貨日淨 +994；自營商選擇權日淨 +3,177
- 牆位基準：資料日期 2026-12-30；到期月份 202701；Call Wall 42,000；Put Wall 30,600；Max Pain 38,400
- 比例基準：資料日期 2026-12-30；成交量比例 73.16；OI 比例 45.84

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
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-12-30；估值 1254 檔；12 檔採最近有效收盤價（價格日期 20261228 至 20261230）；Blave 同 T0 交叉驗證 159.3650%；差異 0.068 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；12 檔採最近有效收盤價（價格日期 20261228 至 20261230）。Blave 同 T0 交叉驗證 159.3650%；差異 0.068 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- 註記：上櫃借券賣出由 TPEx OpenAPI tpex_margin_sbl 備援補齊 (S47 未取得)
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-30）為真相來源，已種入 futures-institutional、futures-institutional-oi、futures-price、options-day-call-put、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-30 與預期夜盤歸屬日 2026-12-31 不一致（假日前夜盤歸屬次一交易日，曆日/fetch-day 不是節次證明），視為上一節或歸屬日未公布，不採用，誠實缺失
- TAIFEX 註記：GEX 來源：Worker 快照 bundle（傍晚收集，資料日期 2026-12-30，快照優先）
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-30，快照優先）
- TAIFEX 註記：選擇權主到期 202612W5 已於 20261230 結算，換月至 202701（到期 2027-01-20），Call/Put Wall 與 Max Pain 以 chain OI 重算
- TAIFEX 註記：Gamma GEX 實際使用到期月份 202701F1（到期日 2027-01-04）與 Options Key Levels 主到期月份 202701 不同；GEX 數值應以實際使用到期月份為準；當日 Chain/Delta 無共同到期日，依最早未來共同到期日規則選用 202701F1；Key Levels 主到期月份仍獨立呈現
- TAIFEX 註記：主力到期月份已由 202612W5 換至 202701；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | -164.4 | -104,552 | -2,391 | +375 | +9,124 | -702 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 投信 | +19.6 | +100,671 | -640 | +0 | -15,420 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | +64.0 | -3,416 | +994 | +48 | +3,177 | -1,949 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
