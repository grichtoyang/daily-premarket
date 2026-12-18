# DATA_REPORT_20261217

- 報告日期：`2026-12-18`
- T0 交易日期：`2026-12-17`
- 首次資料產出時間：`2026-12-18 08:29:16`
- 本次更新開始時間：`2026-12-18 08:59:29`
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
- TWSE TWT93U（上市）：資料日期：`20261217`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-18T08:59:50+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261217`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-18T09:00:03+08:00`；狀態：`available_after_schedule`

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
| S&P 500 | ^GSPC | 7,196.60 | 222.52 | +3.19 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 24,420.18 | 971.68 | +4.14 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,406.29 | 1,153.62 | +4.39 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 48,973.79 | 1,057.37 | +2.21 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 10,180.03 | 810.10 | +8.65 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 20.38 | -3.39 | -14.26 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 59,765.96 | 1,732.85 | +2.99 | 2026-12-17 | 2026-12-18T01:00:09+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,153.66 | 113.97 | +2.26 | 2026-12-17 | 2026-12-18T01:00:09+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 21,872.67 | -84.14 | -0.38 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,616.04 | -6.10 | -0.17 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,813.23 | 7.04 | +0.07 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,240.00 | 267.75 | +3.84 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 27,493.75 | 1,244.75 | +4.74 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 49,394.00 | 1,458.00 | +3.04 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,688.00 | 81.00 | +3.11 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.81 | 0.10 | 17-DEC-26 | 2026-12-18T01:00:10+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.97 | 0.08 | 2026-12-17 | 2026-12-18T01:00:10+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.41 | 0.08 | 17-DEC-26 | 2026-12-18T01:00:10+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.36 | 0.07 | 2026-12-17 | 2026-12-18T01:00:10+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.08 | 0.01 | +0.04 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.04 | -0.58 | -0.54 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 161.33 | -0.82 | -0.50 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,338.58 | -14.62 | -1.08 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 357.07 | 23.67 | +7.10 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 13.68 | 0.93 | +7.29 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 33.84 | 2.72 | +8.74 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 80.62 | 2.28 | +2.91 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,710.50 | 71.70 | +1.97 | 2026-12-17 | 2026-12-18T01:00:08+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 45,189.61 | 1,201.07 | +2.73 | 2026-12-18 | 2026-12-18T01:00:08+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：鴻海子公司出事！輝達晶片遭竊至少10人涉案
  - 來源：Yahoo 台股；發布時間：2026-12-17T16:05:39Z；台北時間：2026-12-18 00:05
  - 摘要：輝達（NVIDIA）近期深陷晶片走私、轉運風暴，台灣也傳出相關爭議。據《TVBS新聞網》報導，鴻海集團旗下鴻佰科技新竹湖口廠有近百片輝達晶片失竊，初步了解涉案嫌犯至少10人，包含主管與員工，失竊晶片疑似被銷往香港及中國大陸。鴻海17日回應，
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%B4%BB%E4%BD%B0%E7%88%86%E5%85%A7%E9%AC%BC-%E8%BF%91%E7%99%BE%E7%89%87%E8%BC%9D%E9%81%94%E6%99%B6%E7%89%87%E9%81%AD%E5%81%B7%E9%81%8B-%E7%96%91%E9%8A%B7%E5%BE%80%E4%B8%AD%E6%B8%AF-%E9%80%BE10%E5%90%8D%E4%B8%BB%E7%AE%A1%E5%93%A1%E5%B7%A5%E6%B6%89%E6%A1%88-%E9%B4%BB%E6%B5%B7-160539214.html
- 事件2：杜金龍曝「W底成形」點名補漲與作帳行情等指標股
  - 來源：Yahoo 台股；發布時間：2026-12-17T19:05:00Z；台北時間：2026-12-18 03:05
  - 摘要：台股歷經萬點修正後強勢反彈，資深分析師杜金龍認為W底打底訊號浮現，點名台積電、創意、世芯-KY及記憶體、面板股，並分享年底作帳行情與零股五等份操作策略。（記者唐家興）
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E6%9A%B4%E8%B7%8C%E5%BE%8C%E5%BC%B7%E5%BD%88-%E6%9D%9C%E9%87%91%E9%BE%8D%E6%9B%9D-w%E5%BA%95%E6%88%90%E5%BD%A2-%E9%BB%9E%E5%90%8D%E9%80%99%E5%B9%BE%E6%AA%94%E5%B9%B4%E5%BA%95%E4%BD%9C%E5%B8%B3%E9%A3%86%E8%82%A1-190500685.html
- 事件3：「利率緊、房市鬆」法人評估三大類股有望受惠
  - 來源：Yahoo 台股；發布時間：2026-12-17T23:07:22Z；台北時間：2026-12-18 07:07
  - 摘要：央行昨（17）日決議升息半碼，並鬆綁選擇性信用管制，形成「利率緊、房市鬆」的政策組合。法人評估，目前政策利率實質水準較低，升息不會抽走市場資金，對台股整體影響不大，但營建、資產、金融股等三大族群有望受惠。
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%B3%95%E4%BA%BA%E7%9C%8B%E5%8D%87%E6%81%AF%E5%8D%8A%E7%A2%BC-%E4%B8%89%E5%A4%A7%E9%A1%9E%E8%82%A1%E5%B0%87%E5%8F%97%E6%83%A0-230722026.html
- 事件4：道瓊漲逾千點、費半暴漲8.6% 輝達反彈超過11%
  - 來源：Yahoo 台股；發布時間：2026-12-17T21:35:33Z；台北時間：2026-12-18 05:35
  - 摘要：美股週四大反彈，道瓊漲2.21%、那指漲4.14%，費半暴漲8.65%，科技與半導體股領漲。 輝達大漲11.9%，帶動晶片股走揚；市場亦關注其國安與美國晶片出口管制審查。 美國初領失業金降至18.1萬，VIX跌至一週低點，但對AI交易與Fe
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-%E8%BC%9D%E9%81%94%E9%A3%86%E8%BF%9112-%E8%B2%BB%E5%8D%8A%E5%A4%A7%E6%BC%B28-%E9%82%A3%E6%8C%87%E5%BC%B7%E5%BD%884-%E7%A7%91%E6%8A%80%E8%82%A1%E9%A0%98%E8%BB%8D%E5%8F%8D%E5%BD%88-213533428.html
- 事件5：金管會：壽險賣股票「一次性獲利」不見得能配股息
  - 來源：Yahoo 台股；發布時間：2026-12-17T10:50:18Z；台北時間：2026-12-17 18:50
  - 摘要：600萬金控存股族大失望！針對壽險業賣股票大賺錢能否配息？金管會今（17）日最新回應表示，處分股票、債券這類「一次性獲利」，不見得能上繳金控配發股利，最重要的是還要看配息後的財務體質，公司要確保至少「一年比一年強壯」，而且不能影響之後要長期
  - 原文連結：https://tw.stock.yahoo.com/news/600%E8%90%AC%E9%87%91%E6%8E%A7%E5%AD%98%E8%82%A1%E6%97%8F%E5%A4%A7%E5%A4%B1%E6%9C%9B%EF%BC%81%E9%87%91%E7%AE%A1%E6%9C%83%EF%BC%9A%E5%A3%BD%E9%9A%AA%E8%B3%A3%E8%82%A1%E7%A5%A8%E3%80%8C%E4%B8%80%E6%AC%A1%E6%80%A7%E7%8D%B2%E5%88%A9%E3%80%8D%E4%B8%8D%E8%A6%8B%E5%BE%97%E8%83%BD%E9%85%8D%E8%82%A1%E6%81%AF-105018292.html
- 事件6：路透稱SpaceX攜博通自研晶片 馬斯克回覆打臉
  - 來源：Yahoo 台股；發布時間：2026-12-17T21:20:03Z；台北時間：2026-12-18 05:20
  - 摘要：馬斯克在X僅回覆「Not true」否認SpaceX與博通合作開發AI晶片的報導，未說明細節。 路透稱SpaceX正與博通合作開發AI推論晶片，盼降低對輝達依賴，最快2028年年中量產、台積電代工。 SpaceX先前同意5年內租用輝達硬體達
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%A6%AC%E6%96%AF%E5%85%8B%E5%85%A9%E5%AD%97%E6%89%93%E8%87%89%E8%B7%AF%E9%80%8F-%E5%90%A6%E8%AA%8Dspacex%E6%94%9C%E5%8D%9A%E9%80%9A%E8%87%AA%E7%A0%94%E6%99%B6%E7%89%87-%E5%8F%B0%E7%A9%8D%E9%9B%BB%E4%BB%A3%E5%B7%A5%E8%AA%AA%E6%B3%95%E6%88%90%E7%96%91-212003534.html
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

近月契約月份：unavailable (日盤成交量最大者)；交易日期：2026-12-17

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,089 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 最高價 | 38,575 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 最低價 | 37,651 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 收盤價 | 38,529 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 漲跌點數 | +1,615 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 漲跌幅 | +4.38 | % | 沿用前版（原來源：TAIFEX Proxy） |
| 成交量 | 60,438 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 日盤高點及低點 | unavailable / unavailable | 點 | 沿用前版（原來源：TAIFEX Proxy） |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,535 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 最高價 | 40,111 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 最低價 | 38,533 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 收盤價 | 40,075 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 漲跌點數 | +1,538 | 點 | 沿用前版（原來源：TAIFEX Proxy） |
| 漲跌幅 | +3.99 | % | 沿用前版（原來源：TAIFEX Proxy） |
| 成交量 | 39,465 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 夜盤高點及低點 | unavailable / unavailable | 點 | 沿用前版（原來源：TAIFEX Proxy） |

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
| 前十大交易人多方 OI | 104,488 | TAIFEX OpenAPI |
| 前十大交易人空方 OI | 89,358 | TAIFEX OpenAPI |
| 前十大交易人多空淨 OI | +15,130 | TAIFEX OpenAPI |
| 多空淨 OI 變化 (2026-12-16→2026-12-17) | +2,796 | TAIFEX Proxy snapshots (2026-12-16) |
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
| 台指期近月價格 | 38,529 | 沿用前版（原來源：TAIFEX Proxy） |
| 加權指數價格 | 38,267.23 | twse-proxy |
| 台指期與加權指數價差 | +261.77 | 沿用前版（原來源：TAIFEX Proxy／twse-proxy） |
| 價差百分比 | +0.68 | 沿用前版（原來源：TAIFEX Proxy／twse-proxy） |
| 日盤基差 | +261.77 | 沿用前版（原來源：TAIFEX Proxy／twse-proxy） |
| 夜盤價格相對日盤收盤的變化 | +1,546 | 沿用前版（原來源：TAIFEX Proxy） |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 38,529 | 40,075 | -1,546 | 沿用前版（原來源：TAIFEX Proxy） |
| 成交量 | 60,438 | 39,465 | +20,973 | 沿用前版（原來源：TAIFEX Proxy） |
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
| 前十大交易人多方 OI | 104,488 | TAIFEX OpenAPI |
| 前十大交易人空方 OI | 89,358 | TAIFEX OpenAPI |
| 前十大交易人多空淨 OI | +15,130 | TAIFEX OpenAPI |
| 前十大交易人多空淨 OI 變化 (2026-12-16→2026-12-17) | +2,796 | TAIFEX Proxy snapshots (2026-12-16) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 39.50% | 沿用前版（原來源：TAIFEX Proxy） |
| 夜盤漲跌點數 | +1,538 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資夜盤多空淨交易量 | -862 | TAIFEX Proxy |
| 流量分類 | 劇本二 | 沿用前版（原來源：規則對應） |
| 分類條件 | 夜盤上漲＋外資偏空 | 沿用前版（原來源：規則對應） |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 沿用前版（原來源：規則對應） |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-17 | TAIFEX Proxy |
| 到期月份／到期日 | 202701 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-18 08:59:29 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 6,745 | TAIFEX Proxy |
| Call 總未平倉量 OI | 15,181 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-16→2026-12-17) | +1,660 | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 3,040 | TAIFEX Proxy |
| Put 總未平倉量 OI | 7,520 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-16→2026-12-17) | +1,108 | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 2.22 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 2.02 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.50 | 倍 | TAIFEX Proxy |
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
| 外資 日盤淨總量 | +1,999 | 沿用前版（原來源：TAIFEX Proxy） |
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
| Call OI 第1大履約價 | 42,000 | 1,119 | TAIFEX Proxy |
| Call OI 第2大履約價 | 38,100 | 908 | TAIFEX Proxy |
| Call OI 第3大履約價 | 40,000 | 885 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,000 | 1,119 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,000 | 1,119 | 7.37% | TAIFEX Proxy |
| C2 | 38,100 | 908 | 5.98% | TAIFEX Proxy |
| C3 | 40,000 | 885 | 5.83% | TAIFEX Proxy |
| C4 | 50,000 | 882 | 5.81% | TAIFEX Proxy |
| C5 | 44,000 | 831 | 5.47% | TAIFEX Proxy |
| C6 | 43,000 | 776 | 5.11% | TAIFEX Proxy |
| C7 | 46,000 | 702 | 4.62% | TAIFEX Proxy |
| C8 | 38,000 | 505 | 3.33% | TAIFEX Proxy |
| C9 | 45,000 | 491 | 3.23% | TAIFEX Proxy |
| C10 | 38,200 | 445 | 2.93% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 40,000 | 625 | TAIFEX Proxy |
| Put OI 第2大履約價 | 30,600 | 510 | TAIFEX Proxy |
| Put OI 第3大履約價 | 36,000 | 394 | TAIFEX Proxy |
| Put OI 最大履約價 | 40,000 | 625 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 40,000 | 625 | 8.31% | TAIFEX Proxy |
| P2 | 30,600 | 510 | 6.78% | TAIFEX Proxy |
| P3 | 36,000 | 394 | 5.24% | TAIFEX Proxy |
| P4 | 36,500 | 361 | 4.8% | TAIFEX Proxy |
| P5 | 37,000 | 358 | 4.76% | TAIFEX Proxy |
| P6 | 35,500 | 339 | 4.51% | TAIFEX Proxy |
| P7 | 39,000 | 326 | 4.34% | TAIFEX Proxy |
| P8 | 35,000 | 302 | 4.02% | TAIFEX Proxy |
| P9 | 32,000 | 269 | 3.58% | TAIFEX Proxy |
| P10 | 31,500 | 230 | 3.06% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 38,100 (+481) | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |
| Call OI 減少最多的履約價（共同合約） | 41,700 (-416) | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 32,000 (+164) | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |
| Put OI 減少最多的履約價（共同合約） | 32,500 (-5) | TAIFEX Proxy futures-options-chain 備援（2026-12-16→2026-12-17；快照 chain 缺失） |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 | unavailable | 本日 Key Levels 日期不符（實際 2026-12-16／應為 2026-12-17） |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 40,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 | unavailable | 本日 Key Levels 日期不符（實際 2026-12-16／應為 2026-12-17） |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 39,000.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612F3 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-18 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612F3 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-18 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202701 | TAIFEX Proxy |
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
| 主到期月份（Key Levels） | 202701 | TAIFEX Proxy |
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

**TAIFEX Delta 原始資料與 Parser 階段診斷**
```json
{"requested_date":"2026-12-16","source":"taifex_csv","fallback_used":false,"csv_duration_ms":658,"attempts":[{"source":"taifex_csv","duration_ms":658,"http_status":200,"bytes":331057,"parser":{"requested_date":"2026-12-16","source_date":"2026-12-16","published_at":"2026/12/16 04:35:14 PM","input_lines":6688,"txo_rows":2718,"parsed_rows":2718,"invalid_rows":0,"call_rows":1359,"put_rows":1359},"accepted_txo_rows":2718}],"parser":{"requested_date":"2026-12-16","source_date":"2026-12-16","published_at":"2026/12/16 04:35:14 PM","input_lines":6688,"txo_rows":2718,"parsed_rows":2718,"invalid_rows":0,"call_rows":1359,"put_rows":1359},"final_rows":2718}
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
| Max Pain 價位 | 38,300 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 | unavailable | 本日 Key Levels 日期不符（實際 2026-12-16／應為 2026-12-17） |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 92,310 | 90,311 | +1,999 | 85,762 | 83,876 | +1,886 | +113 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信 | 536 | 3,171 | -2,635 | 0 | 0 | +0 | -2,635 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 | 75,549 | 68,687 | +6,862 | 47,830 | 39,274 | +8,556 | -1,694 | TAIFEX Proxy |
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
| 買權多方 OI | 7,830 | TAIFEX OpenAPI |
| 買權空方 OI | 9,813 | TAIFEX OpenAPI |
| 買權多空淨 OI | -1,983 | TAIFEX OpenAPI |
| 買權多空淨 OI 變化 (2026-12-16→2026-12-17) | +584 | TAIFEX Proxy snapshots (2026-12-16) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 5,368 | TAIFEX OpenAPI |
| 賣權空方 OI | 5,299 | TAIFEX OpenAPI |
| 賣權多空淨 OI | +69 | TAIFEX OpenAPI |
| 賣權多空淨 OI 變化 (2026-12-16→2026-12-17) | +15 | TAIFEX Proxy snapshots (2026-12-16) |
- 資料日期：買權 2026-12-17／賣權 2026-12-17 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-17；多方 OI 54,962；空方 OI 71,881；淨 OI -16,919
- 賣權所有契約前十大基準：資料日期 2026-12-17；多方 OI 28,924；空方 OI 22,942；淨 OI +5,982

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +2,796 | 2026-12-16→2026-12-17 | TAIFEX Proxy snapshots (2026-12-16) |
| 買權前十大 | +584 | 2026-12-16→2026-12-17 | TAIFEX Proxy snapshots (2026-12-16) |
| 賣權前十大 | +15 | 2026-12-16→2026-12-17 | TAIFEX Proxy snapshots (2026-12-16) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-17；本次報告產製時間：2026-12-18 08:59:29；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-17`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-16`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-16）：日期 `2026-12-16`；collection_status `partial`；coverage.complete `false`
- Worker KV 前日快照：available `top10opt, fut_trade_night`；missing `top10fut, chain, fut_trade_day, opt_pos_day, walls`
- 選擇權 OI 前日 Chain 來源：Worker 端點備援（快照 chain 缺失），資料日期 `2026-12-16`
- 部分取得欄位 (0)：無
- 註記：--force-rewrite 明示覆蓋（人工指定）
- 註記：同 T0 保護：71 格沿用前版有值（本次抓取缺失不覆寫）
- 註記：同 T0 覆蓋：126 格以本次新抓取覆蓋（該 T0 尚無報告，無凍結對象）
- 未取得欄位 (10)：futures.futures.night.open, futures.futures.night.high, futures.futures.night.low, futures.futures.night.close, futures.futures.night.change, futures.futures.night.pct, futures.futures.night.vol, futures.opt_trade, options.pos_change, options.wall_change
- 主力選擇權 chain 基準：資料日期 2026-12-17；到期月份 202701；到期日 20270120；合約 30600:P:510;30700:P:45;30800:P:16;30900:P:15;31000:C:1;31000:P:228;31100:P:27;31200:P:23;31300:P:23;31400:P:3;31500:P:230;31600:P:17;31700:P:5;31800:P:15;31900:P:6;32000:P:269;32100:P:1;32200:P:7;32300:P:10;32400:P:9;32500:P:23;32600:P:17;32700:P:13;32800:P:9;32900:P:6;33000:C:1;33000:P:144;33100:P:30;33200:P:9;33300:P:5;33400:P:6;33500:P:17;33600:C:1;33600:P:23;33700:P:35;33800:P:32;33900:P:7;34000:C:4;34000:P:171;34100:C:1;34100:P:9;34200:P:1;34300:P:34;34400:P:15;34500:C:6;34500:P:215;34600:P:17;34700:P:13;34800:P:12;34900:P:2;35000:C:10;35000:P:302;35100:C:2;35100:P:4;35200:C:6;35200:P:14;35300:P:17;35400:P:57;35500:C:3;35500:P:339;35600:C:1;35600:P:13;35700:C:3;35700:P:45;35800:C:1;35800:P:14;35900:C:4;35900:P:42;36000:C:55;36000:P:394;36100:C:6;36100:P:42;36200:C:11;36200:P:41;36300:C:10;36300:P:15;36400:C:10;36400:P:43;36500:C:19;36500:P:361;36600:C:6;36600:P:40;36700:C:5;36700:P:54;36800:C:47;36800:P:48;36900:C:6;36900:P:41;37000:C:154;37000:P:358;37100:C:26;37100:P:37;37200:C:34;37200:P:78;37300:C:30;37300:P:26;37400:C:19;37400:P:18;37500:C:72;37500:P:30;37600:C:42;37600:P:27;37700:C:37;37700:P:9;37800:C:13;37800:P:15;37900:C:4;37900:P:20;38000:C:505;38000:P:84;38100:C:908;38100:P:37;38200:C:445;38200:P:14;38300:C:37;38300:P:21;38400:C:18;38400:P:16;38500:C:33;38500:P:15;38600:C:8;38600:P:17;38700:C:9;38700:P:3;38800:C:58;38800:P:27;38900:C:22;38900:P:112;39000:C:237;39000:P:326;39100:C:8;39100:P:9;39200:C:107;39200:P:20;39300:C:442;39300:P:15;39400:C:34;39400:P:15;39500:C:66;39500:P:206;39600:C:38;39600:P:12;39700:C:21;39700:P:22;39800:C:75;39800:P:10;39900:C:76;39900:P:5;40000:C:885;40000:P:625;40100:C:120;40100:P:11;40200:C:147;40200:P:12;40300:C:90;40300:P:14;40400:C:59;40400:P:13;40500:C:74;40500:P:25;40600:C:8;40600:P:15;40700:C:10;40700:P:28;40800:C:41;40800:P:37;40900:C:10;40900:P:12;41000:C:251;41000:P:97;41100:C:56;41100:P:8;41200:C:33;41200:P:11;41300:C:115;41300:P:75;41400:C:23;41400:P:12;41500:C:96;41500:P:8;41600:C:57;41600:P:5;41700:C:21;41700:P:2;41800:C:25;41800:P:3;41900:C:30;41900:P:90;42000:C:1119;42000:P:165;42100:C:91;42200:C:125;42200:P:5;42300:C:24;42300:P:5;42400:C:37;42500:C:112;42500:P:13;42600:C:58;42700:C:12;42700:P:1;42800:C:7;42900:C:25;43000:C:776;43000:P:208;43100:C:73;43100:P:5;43200:C:71;43200:P:6;43300:C:56;43400:C:63;43500:C:104;43600:C:72;43600:P:1;43700:C:59;43800:C:75;43900:C:59;44000:C:831;44000:P:42;44100:C:29;44200:C:20;44300:C:34;44400:C:25;44500:C:106;44600:C:35;44700:C:36;44800:C:78;44900:C:133;45000:C:491;45000:P:25;45100:C:120;45100:P:40;45200:C:112;45200:P:24;45300:C:13;45400:C:42;45500:C:149;45600:C:16;45700:C:16;45800:C:27;45800:P:1;45900:C:10;46000:C:702;46000:P:2;46100:C:48;46100:P:1;46200:C:58;46200:P:1;46300:C:73;46400:C:11;46500:C:35;46600:C:21;46700:C:33;46800:C:18;46900:C:17;47000:C:292;47000:P:2;47100:C:10;47200:C:4;47300:C:9;47400:C:5;47500:C:23;47600:C:28;47700:C:3;47800:C:32;47900:C:13;48000:C:185;48100:C:5;48200:C:14;48300:C:1;48400:C:37;48400:P:1;48500:C:17;48600:C:21;48600:P:1;48700:C:7;48800:C:11;49000:C:140;49000:P:10;49100:C:6;49200:C:5;49300:C:8;49400:C:5;49500:C:32;49600:C:14;49600:P:1;49700:C:1;49800:C:14;49800:P:1;49900:C:14;50000:C:882;50100:C:6;50200:C:14;50300:C:7;50400:C:14;50500:C:62;50500:P:1;50600:C:6;50700:C:9;50800:C:24;50900:C:41;51000:C:99;51000:P:1;51100:C:8;51200:C:5;51300:C:4;51400:C:3;51500:C:18;51600:C:3;51700:C:3;51800:C:5;51900:C:9;52000:C:87;52100:C:1;52200:C:7;52300:C:5;52500:C:7;52700:C:1;52800:C:5;53000:C:19;53100:C:1;53200:C:4;53500:C:8;53600:C:2;53700:C:107;53800:C:20;53900:C:19;54000:C:43;54100:C:362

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
- TAIFEX 註記：Call/Put Wall 與 Max Pain 資料日期 2026-12-16 (T0 2026-12-17 端點不穩，採最新可得)
- TAIFEX 註記：夜盤開高低收未取得 (proxy 與官方皆無)，僅有夜盤成交量
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-17，快照優先）
- TAIFEX 註記：選擇權主到期由 chain 推導：202701（key-levels unavailable，Call/Put Wall 與 Max Pain 以 chain OI 重算）
- TAIFEX 註記：選擇權法人部位未取得
- TAIFEX 註記：選擇權法人日夜盤交易未取得
- TAIFEX 註記：Gamma GEX 實際使用到期月份 202612F3（到期日 2026-12-18）與 Options Key Levels 主到期月份 202701 不同；GEX 數值應以實際使用到期月份為準；當日 Chain/Delta 無共同到期日，依最早未來共同到期日規則選用 202612F3；Key Levels 主到期月份仍獨立呈現
- TAIFEX 註記：選擇權 OI 前日比較採 Worker 端點備援：T-1 快照 chain 缺失，改以 futures-options-chain?date=2026-12-16 取得前日 chain（資料日期 2026-12-16）
- TAIFEX 註記：前日快照主力月份無法確認（快照值：缺失）；選擇權比較仍僅按當日主力月份及共同合約判定
- TAIFEX 註記：選擇權 Call Wall／Put Wall／Max Pain 前日變化 unavailable：reason=current_key_levels_date_mismatch; detail=n/a
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | -96.2 | -101,935 | -2,409 | -862 | +1,999 | +1,886 | 資料不足 | 分歧 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 投信 | +195.1 | +99,776 | +4,950 | +0 | -2,635 | +0 | 資料不足 | 分歧 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 自營商 | +56.9 | -1,155 | -1,243 | -51 | +6,862 | +8,556 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
