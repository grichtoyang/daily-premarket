# DATA_REPORT_20261228

- 報告日期：`2026-12-29`
- T0 交易日期：`2026-12-28`
- 首次資料產出時間：`2026-12-29 08:37:30`
- 本次更新開始時間：`2026-12-29 08:37:30`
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
| 加權指數 | 37,870.34 | 點 | twse-proxy |
| 開盤 | 37,965.71 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 38,220.84 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 37,208.29 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 37,870.34 | 點 | twse-proxy |
| 漲跌點數 | -169.68 | 點 | twse-proxy |
| 漲跌幅 | -0.45 | % | twse-proxy |
| 成交金額 | 5,467.2 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 260 | twse-proxy |
| 下跌家數 | 735 | twse-proxy |
| 平盤家數 | 77 | twse-proxy |
| 漲停家數 | 16 | twse-proxy |
| 跌停家數 | 7 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 275 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 523 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 76 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 21 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 20 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `twse-proxy /institutional`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +17.1 | 億元 | twse-proxy /institutional |
| 投信 | +23.4 | 億元 | twse-proxy /institutional |
| 自營商 | -6.3 | 億元 | twse-proxy /institutional |
| 三大法人合計 | +34.2 | 億元 | twse-proxy /institutional |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `Blave 上市市場融資維持率估算（當日暫估；資料日期：2026-12-28；自建計算備援）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,490.0 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | -33.0 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 244,961 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | -23,939 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 152.83 | % | Blave 上市市場融資維持率估算（當日暫估；資料日期：2026-12-28；自建計算備援） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用 TWSE TWT93U（上市）與 TPEx S47（上櫃），缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 33,115,631 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 17,163,792.93 | 1,954,362.81 | 19,118,155.74 | 張 |
| 借券賣出增減 | +23,650.864 | +10,901.174 | +34,552.038 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261228`；最後預定更新：`23:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-29T08:37:52+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261228`；最後預定更新：`22:30`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`2026-12-29T08:37:52+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 5,467.2 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,191.2 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 6,658.4 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,418.97 | -11.96 | -0.16 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 25,090.63 | -96.52 | -0.38 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,924.63 | -78.87 | -0.28 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 50,481.92 | -57.23 | -0.11 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,825.07 | 81.82 | +0.84 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 15.43 | 0.61 | +4.12 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 59,947.27 | -297.77 | -0.49 | 2026-12-28 | 2026-12-29T00:37:38+00:00 | Asia/Tokyo | StockQ 備援（指數明細頁） |
| 韓國KOSPI | ^KS11 | 5,139.09 | -107.34 | -2.05 | 2026-12-28 | 2026-12-29T00:37:38+00:00 | Asia/Seoul | StockQ 備援（指數明細頁） |
| 香港恆生 | ^HSI | 22,383.55 | -313.86 | -1.38 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 上海綜合 | 000001.SS | 3,553.67 | -4.07 | -0.11 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 10,274.88 | -35.17 | -0.34 | 2026-12-28 | 2026-12-29T00:37:35+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,475.25 | -19.00 | -0.25 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 28,182.25 | -90.25 | -0.32 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,818.00 | -62.00 | -0.12 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,710.10 | -9.40 | -0.35 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.85 | 0.00 | 28-DEC-26 | 2026-12-29T00:37:39+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 5.04 | 0.01 | 2026-12-28 | 2026-12-29T00:37:39+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.47 | 0.01 | 28-DEC-26 | 2026-12-29T00:37:39+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.44 | 0.01 | 2026-12-28 | 2026-12-29T00:37:39+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 33.09 | 0.10 | +0.30 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 106.42 | 0.36 | +0.34 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 162.58 | 0.67 | +0.41 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,336.44 | 3.19 | +0.24 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 348.03 | -0.08 | -0.02 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 12.63 | 0.11 | +0.88 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 31.09 | 0.20 | +0.65 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 80.08 | -0.85 | -1.05 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,616.80 | -29.90 | -0.82 | 2026-12-28 | 2026-12-29T00:37:37+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 48,973.45 | -263.54 | -0.54 | 2026-12-29 | 2026-12-29T00:37:37+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：供不應求 台積先進製程傳明年再漲價5～10%
  - 來源：Yahoo 台股；發布時間：2026-12-28T22:45:09Z；台北時間：2026-12-29 06:45
  - 摘要：台積電先進製程供不應求，傳出明年將再度漲價，依客戶採用製程與下單量不同，漲幅約5%至10%，隨著客戶一路追單，業界看好台積電未來四年「價格不是問題」，持續催動營運熱轉。
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E7%A9%8D%E9%9B%BB%E5%85%88%E9%80%B2%E8%A3%BD%E7%A8%8B%E6%98%8E%E5%B9%B4%E5%86%8D%E6%BC%B2-%E6%A5%AD%E7%95%8C%E7%9C%8B%E5%A5%BD%E6%9C%AA%E4%BE%86%E5%9B%9B%E5%B9%B4-%E5%83%B9%E6%A0%BC%E4%B8%8D%E6%98%AF%E5%95%8F%E9%A1%8C-224509729.html
- 事件2：佳大90天飆255%、華經當沖成交占比86% 全列注意股
  - 來源：Yahoo 台股；發布時間：2026-12-29T00:15:00Z；台北時間：2026-12-29 08:15
  - 摘要：[FTNN新聞網]記者陳宣穎／綜合報導台股加權指數昨（28日）終場收37,870.34點，下跌169.68點或0.45%，成交金額僅5,290.62億元，證交所公布26檔注意股，鋼鐵股...
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%9C%80%E7%8B%82%E4%B8%8D%E6%98%AF%E6%89%80%E7%BE%85%E9%96%80-%E9%80%99%E6%AA%94-%E7%88%86%E8%A1%9D255-%E9%81%AD%E5%88%9726%E6%AA%94%E6%B3%A8%E6%84%8F%E8%82%A1-%E6%99%AF%E7%A2%A9%E7%95%B6%E6%B2%96%E6%AF%94%E7%8E%87%E9%A3%86%E7%A0%B47%E6%88%90%E4%B9%9F%E8%A2%AB%E7%9B%AF%E4%B8%8A-001500987.html
- 事件3：金管會祭銀行4大禁令　信用卡等6大業務納管
  - 來源：Yahoo 台股；發布時間：2026-12-28T20:56:44Z；台北時間：2026-12-29 04:56
  - 摘要：金管會研擬信用卡、理財、授信、存匯等業務禁止行為以保護消費者(圖/pexels)
  - 原文連結：https://tw.stock.yahoo.com/news/%E9%87%91%E7%AE%A1%E6%9C%83%E7%A5%AD%E9%8A%80%E8%A1%8C4%E5%A4%A7%E7%A6%81%E4%BB%A4-%E4%BF%A1%E7%94%A8%E5%8D%A1%E7%AD%896%E5%A4%A7%E6%A5%AD%E5%8B%99%E7%B4%8D%E7%AE%A1-205644322.html
- 事件4：資產沒50萬將收帳管費掀議 渣打銀行改口
  - 來源：Yahoo 台股；發布時間：2026-12-28T21:54:50Z；台北時間：2026-12-29 05:54
  - 摘要：根據渣打銀行公布的《開戶總約定書修改對照表》，明（2027）年1月1日起，優逸理財貴賓的資產門檻將由原先的80萬元下修至50萬元，另於2月15日生效的新版約定書中，則新增帳戶管理費項目，依照不同客群及往來資產餘額訂定收費標準。各類帳戶管理費
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%B8%A3%E6%89%93%E9%8A%80%E8%A1%8C%E8%A6%81%E6%94%B6%E5%B8%B3%E7%AE%A1%E8%B2%BB-%E6%B2%9250%E8%90%AC%E6%AF%8F%E6%9C%88%E7%B9%B3100-%E6%83%B9%E6%80%92%E5%AD%98%E6%88%B6-%E5%AE%98%E6%96%B9%E5%8F%88%E6%94%B9%E5%8F%A3-215450644.html
- 事件5：AI晶片管制法案+美軍空襲古巴 美股主指費半獨漲
  - 來源：Yahoo 台股；發布時間：2026-12-28T21:55:04Z；台北時間：2026-12-29 05:55
  - 摘要：川普稱對中AI晶片出口管制法案不否決，將於1月2日自動成法，美中貿易摩擦升溫拖累美股收黑。 美軍空襲古巴加劇地緣風險，避險升溫；道瓊跌57點、那指跌0.38%，VIX升5.87%。
  - 原文連結：https://tw.stock.yahoo.com/news/%E7%BE%8E%E8%82%A1%E7%9B%A4%E5%BE%8C-%E5%B7%9D%E6%99%AE%E6%94%BE%E8%A1%8C%E6%99%B6%E7%89%87%E7%AE%A1%E5%88%B6%E6%B3%95%E6%A1%88-%E7%BE%8E%E8%BB%8D%E7%A9%BA%E8%A5%B2%E5%8F%A4%E5%B7%B4-%E9%82%A3%E6%8C%87%E8%B7%8C%E8%BF%910-4-215504371.html
- 事件6：台達電砸131億加碼泰國 啟動AI產能關鍵布局
  - 來源：Yahoo 台股；發布時間：2026-12-28T22:45:09Z；台北時間：2026-12-29 06:45
  - 摘要：台達電集團泰國大投資。路透報導，泰國投資委員會（BOI）昨（28）日批准台達電旗下泰達電在當地新增投資136億泰銖（約3.9965億美元、新台幣131.91億元），藉此擴大其製造業務。外界分析，此投資案應為台達電集團擴大全球AI產能布局關鍵
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E9%81%94%E9%9B%BB%E7%A0%B8131%E5%84%84%E5%8A%A0%E7%A2%BC%E6%B3%B0%E5%9C%8B-%E5%95%9F%E5%8B%95ai%E7%94%A2%E8%83%BD%E9%97%9C%E9%8D%B5%E5%B8%83%E5%B1%80-224509926.html
- 事件7：The Federal Reserve is the 'most dangerous enemy' of the U.S., Trump says, calling for lower rates
  - 來源：CNBC；發布時間：Mon, 28 Dec 2026 14:33:25 GMT；台北時間：2026-12-28 22:33
  - 摘要："The Federal Reserve, not China, Russia, or anyone else, is our Country's biggest and most dangerous enemy": Trump
  - 原文連結：https://www.cnbc.com/2026/12/28/trump-fed-rates-inflation-warsh.html
- 事件8：Trump could hike tariffs on Canadian vehicles and auto parts to 50% on Jan. 1
  - 來源：CNBC；發布時間：Mon, 28 Dec 2026 13:00:41 GMT；台北時間：2026-12-28 21:00
  - 摘要：President Donald Trump announced the Jan. 1 deadline in a Truth Social post in August amid a lack of progress in trade talks between the countries.
  - 原文連結：https://www.cnbc.com/2026/12/28/trump-canada-auto-tariffs-jan-1.html
- 事件9：Trump calls the Fed America's biggest enemy. Here's why &#x2014; and why he can't stop rate hikes.
  - 來源：MarketWatch；發布時間：Mon, 28 Dec 2026 20:59:00 GMT；台北時間：2026-12-29 04:59
  - 摘要：President Donald Trump says the biggest danger to the U.S. is the Federal Reserve. But is anyone listening? Wall Street has tuned out the president&#x
  - 原文連結：https://www.marketwatch.com/story/trump-calls-the-fed-americas-biggest-enemy-heres-why-and-why-he-cant-stop-rate-hikes-4ae8f598?mod=mw_rss_topstories
- 事件10：The Iran war tested crypto. Here's how Dubai and bitcoin fared
  - 來源：CNBC；發布時間：Tue, 29 Dec 2026 00:21:14 GMT；台北時間：2026-12-29 08:21
  - 摘要：The Iran war disrupted Dubai's crypto industry, but exchange flows recovered within weeks. Oil prices and U.S. sanctions could shape what happens in 2
  - 原文連結：https://www.cnbc.com/2026/12/29/dubai-crypto-iran-war-bitcoin.html
- 事件11：Nvidia may be a coiled spring. Here's how Mike Khouw is trading it
  - 來源：CNBC；發布時間：Mon, 28 Dec 2026 16:59:21 GMT；台北時間：2026-12-29 00:59
  - 摘要：Nvidia could be the surprise 'contrarian' pick of 2027
  - 原文連結：https://www.cnbc.com/2026/12/28/nvidia-may-be-a-coiled-spring-heres-how-mike-khouw-is-trading-it.html
- 事件12：From AI bets to oil shocks: Turbulent 2026 in six charts
  - 來源：CNBC；發布時間：Mon, 28 Dec 2026 17:31:11 GMT；台北時間：2026-12-29 01:31
  - 摘要：A record-breaking stock rally, tumultuous AI trade, oil disruptions and a reversal in monetary policy shaped a year that tested investor risk appetite
  - 原文連結：https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202701 (日盤成交量最大者)；交易日期：2026-12-28

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 37,966 | 點 | TAIFEX Proxy |
| 最高價 | 38,500 | 點 | TAIFEX Proxy |
| 最低價 | 37,309 | 點 | TAIFEX Proxy |
| 收盤價 | 37,980 | 點 | TAIFEX Proxy |
| 漲跌點數 | -307 | 點 | TAIFEX Proxy |
| 漲跌幅 | -0.80 | % | TAIFEX Proxy |
| 成交量 | 58,185 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 38,500 / 37,309 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 38,038 | 點 | TAIFEX Proxy |
| 最高價 | 38,675 | 點 | TAIFEX Proxy |
| 最低價 | 37,490 | 點 | TAIFEX Proxy |
| 收盤價 | 38,627 | 點 | TAIFEX Proxy |
| 漲跌點數 | +644 | 點 | TAIFEX Proxy |
| 漲跌幅 | +1.70 | % | TAIFEX Proxy |
| 成交量 | 30,195 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 38,675 / 37,490 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 6,590 | TAIFEX Proxy |
| 外資空方 OI | 105,222 | TAIFEX Proxy |
| 外資多空淨 OI | -98,632 | TAIFEX Proxy |
| 投信多方 OI | 102,145 | TAIFEX Proxy |
| 投信空方 OI | 3,828 | TAIFEX Proxy |
| 投信多空淨 OI | +98,317 | TAIFEX Proxy |
| 自營商多方 OI | 1,675 | TAIFEX Proxy |
| 自營商空方 OI | 5,015 | TAIFEX Proxy |
| 自營商多空淨 OI | -3,340 | TAIFEX Proxy |
| 三大法人合計多方 OI | 110,410 | TAIFEX Proxy |
| 三大法人合計空方 OI | 114,065 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -3,655 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | +852 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | -300 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -669 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 102,921 | TAIFEX Proxy |
| 前十大交易人空方 OI | 86,899 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +16,022 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-24→2026-12-28) | +1,140 | TAIFEX Proxy snapshots (2026-12-24) |
- 資料日期：2026-12-28 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 所有契約前十大基準：資料日期 2026-12-28；多方 OI 102,982；空方 OI 87,558；淨 OI +15,424

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 46,839 | 口 | TAIFEX Proxy |
| 外資日盤空單交易量 | 46,123 | 口 | TAIFEX Proxy |
| 外資日盤多空淨交易量 | +716 | 口 | TAIFEX Proxy |
| 外資夜盤多單交易量 | 17,192 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 18,399 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -1,207 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | +1,923 | 口 | TAIFEX Proxy |
| 投信日盤多空淨交易量 | -300 | 口 | TAIFEX Proxy |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | -300 | 口 | TAIFEX Proxy |
| 自營商日盤多空淨交易量 | -667 | 口 | TAIFEX Proxy |
| 自營商夜盤多空淨交易量 | +129 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -796 | 口 | TAIFEX Proxy |
| 三大法人日盤多空淨交易量 | -251 | 口 | TAIFEX Proxy |
| 三大法人夜盤多空淨交易量 | -1,078 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -19.8 | 億元 | TAIFEX Proxy |
| 法人夜盤交易金額淨額 | -82.5 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 37,980 | TAIFEX Proxy |
| 加權指數價格 | 37,870.34 | twse-proxy |
| 台指期與加權指數價差 | +109.66 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +0.29 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +109.66 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | +647 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 37,980 | 38,627 | -647 | TAIFEX Proxy |
| 成交量 | 58,185 | 30,195 | +27,990 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-117（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 46,839 | 46,123 | +716 | 17,192 | 18,399 | -1,207 | +1,923 | 6,590 | 105,222 | -98,632 | +852 | TAIFEX Proxy |
| 投信 | 379 | 679 | -300 | 0 | 0 | +0 | -300 | 102,145 | 3,828 | +98,317 | -300 | TAIFEX Proxy |
| 自營商 | 2,678 | 3,345 | -667 | 348 | 219 | +129 | -796 | 1,675 | 5,015 | -3,340 | -669 | TAIFEX Proxy |
| 三大法人合計 | 49,896 | 50,147 | -251 | 17,540 | 18,618 | -1,078 | +827 | 110,410 | 114,065 | -3,655 | -117 | TAIFEX Proxy |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 102,921 | TAIFEX Proxy |
| 前十大交易人空方 OI | 86,899 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +16,022 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-12-24→2026-12-28) | +1,140 | TAIFEX Proxy snapshots (2026-12-24) |

#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 34.16% | TAIFEX Proxy |
| 夜盤漲跌點數 | +644 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -1,207 | TAIFEX Proxy |
| 流量分類 | 劇本二 | 規則對應 |
| 分類條件 | 夜盤上漲＋外資偏空 | 規則對應 |
| 分類說明 | 分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-12-28 | TAIFEX Proxy |
| 到期月份／到期日 | 202701 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-29 08:37:30 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 4,053 | TAIFEX Proxy |
| Call 總未平倉量 OI | 19,914 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-12-24→2026-12-28) | +428 | TAIFEX Proxy snapshot bundle (2026-12-24→2026-12-28) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 2,738 | TAIFEX Proxy |
| Put 總未平倉量 OI | 12,388 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-12-24→2026-12-28) | +565 | TAIFEX Proxy snapshot bundle (2026-12-24→2026-12-28) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.48 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.61 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.62 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-12-24→2026-12-28) | -43.05 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-12-24→2026-12-28) | -15.75 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 99,629 | TAIFEX Proxy |
| 外資 Call日賣 | 92,426 | TAIFEX Proxy |
| 外資 Call日淨 | +7,203 | TAIFEX Proxy |
| 外資 Put日買 | 79,675 | TAIFEX Proxy |
| 外資 Put日賣 | 80,573 | TAIFEX Proxy |
| 外資 Put日淨 | -898 | TAIFEX Proxy |
| 外資 Call夜買 | 18,233 | TAIFEX Proxy |
| 外資 Call夜賣 | 17,973 | TAIFEX Proxy |
| 外資 Call夜淨 | +260 | TAIFEX Proxy |
| 外資 Put夜買 | 20,853 | TAIFEX Proxy |
| 外資 Put夜賣 | 21,252 | TAIFEX Proxy |
| 外資 Put夜淨 | -399 | TAIFEX Proxy |
| 外資 日盤淨總量 | +8,101 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +6,943 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | -499 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 65,449 | TAIFEX Proxy |
| 自營商 Call日賣 | 71,981 | TAIFEX Proxy |
| 自營商 Call日淨 | -6,532 | TAIFEX Proxy |
| 自營商 Put日買 | 54,086 | TAIFEX Proxy |
| 自營商 Put日賣 | 64,477 | TAIFEX Proxy |
| 自營商 Put日淨 | -10,391 | TAIFEX Proxy |
| 自營商 Call夜買 | 5,220 | TAIFEX Proxy |
| 自營商 Call夜賣 | 5,517 | TAIFEX Proxy |
| 自營商 Call夜淨 | -297 | TAIFEX Proxy |
| 自營商 Put夜買 | 5,158 | TAIFEX Proxy |
| 自營商 Put夜賣 | 6,802 | TAIFEX Proxy |
| 自營商 Put夜淨 | -1,644 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +3,859 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | -6,235 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -8,747 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 42,000 | 1,633 | TAIFEX Proxy |
| Call OI 第2大履約價 | 43,000 | 1,096 | TAIFEX Proxy |
| Call OI 第3大履約價 | 44,000 | 1,030 | TAIFEX Proxy |
| Call OI 最大履約價 | 42,000 | 1,633 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 42,000 | 1,633 | 8.2% | TAIFEX Proxy |
| C2 | 43,000 | 1,096 | 5.5% | TAIFEX Proxy |
| C3 | 44,000 | 1,030 | 5.17% | TAIFEX Proxy |
| C4 | 40,000 | 1,010 | 5.07% | TAIFEX Proxy |
| C5 | 50,000 | 956 | 4.8% | TAIFEX Proxy |
| C6 | 38,100 | 913 | 4.58% | TAIFEX Proxy |
| C7 | 46,000 | 905 | 4.54% | TAIFEX Proxy |
| C8 | 38,000 | 720 | 3.62% | TAIFEX Proxy |
| C9 | 45,000 | 650 | 3.26% | TAIFEX Proxy |
| C10 | 41,000 | 646 | 3.24% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 30,600 | 1,113 | TAIFEX Proxy |
| Put OI 第2大履約價 | 37,000 | 837 | TAIFEX Proxy |
| Put OI 第3大履約價 | 35,000 | 785 | TAIFEX Proxy |
| Put OI 最大履約價 | 30,600 | 1,113 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202701)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 30,600 | 1,113 | 8.98% | TAIFEX Proxy |
| P2 | 37,000 | 837 | 6.76% | TAIFEX Proxy |
| P3 | 35,000 | 785 | 6.34% | TAIFEX Proxy |
| P4 | 36,000 | 705 | 5.69% | TAIFEX Proxy |
| P5 | 40,000 | 606 | 4.89% | TAIFEX Proxy |
| P6 | 38,000 | 462 | 3.73% | TAIFEX Proxy |
| P7 | 39,000 | 452 | 3.65% | TAIFEX Proxy |
| P8 | 35,500 | 426 | 3.44% | TAIFEX Proxy |
| P9 | 31,000 | 409 | 3.3% | TAIFEX Proxy |
| P10 | 32,000 | 384 | 3.1% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 40,000 (+185) | TAIFEX Proxy snapshot bundle (2026-12-24→2026-12-28) |
| Call OI 減少最多的履約價（共同合約） | 48,000 (-47) | TAIFEX Proxy snapshot bundle (2026-12-24→2026-12-28) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 30,600 (+95) | TAIFEX Proxy snapshot bundle (2026-12-24→2026-12-28) |
| Put OI 減少最多的履約價（共同合約） | 40,000 (-38) | TAIFEX Proxy snapshot bundle (2026-12-24→2026-12-28) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 42,000 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-24→2026-12-28) | +0 | TAIFEX Proxy snapshots (2026-12-24) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 30,600 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-24→2026-12-28) | +0 | TAIFEX Proxy snapshots (2026-12-24) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 37,200.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612W5 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-30 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612W5 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-30 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202701 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-12-28 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 35,398.56 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612W5 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-30 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-12-28 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612W5 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-30 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-12-28 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202701 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 30,112 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 30,112 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 11,184 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 11,184 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：34,083.31～41,657.37
- 搜尋步長／計算次數：10.00／133
- 起點／終點 Net GEX：-463,182,436.25／4,939,217.20
- 搜尋區間最低／最高 Net GEX：-474,570,327.34／4,939,217.20
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-12-28","chain_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":338,"delta_rows":0},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":292,"delta_rows":292},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":256,"delta_rows":256},{"contract_month":"202701F2","expiry":"2027-01-08","chain_rows":202,"delta_rows":202},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：32,189.79～43,550.89
- 搜尋步長／計算次數：10.00／1137
- 起點／終點 Net GEX：-206,945,961.20／887,252,906.68
- 搜尋區間最低／最高 Net GEX：-474,570,746.22／2,824,241,661.76
- 正負號交叉次數：1
- 擴大區間診斷 Flip：35,398.57

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 2,821,917,289.83 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 5,534,332,404.49 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 169 | 資料日期：2026-12-28 |
| 正 Net GEX 最大履約價 | 37,200 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 37,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：37,200（727,482,217.15 NT$）、36,900（557,198,423.12 NT$）、36,800（511,272,448.77 NT$）、37,500（339,338,654.52 NT$）、37,300（243,116,218.30 NT$）
- 負 Net GEX Top 5：37,000（-152,053,423.05 NT$）、36,000（-82,371,820.49 NT$）、37,800（-72,838,223.20 NT$）、36,500（-47,135,027.68 NT$）、35,000（-28,448,898.87 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-12-28","gex_date":"2026-12-28","flip_source":"options-gamma-levels","flip_date":"2026-12-28","underlying":37870.34,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":2821917289.831436,"gross_gex_1pct":5534332404.492756,"gamma_diagnostics":{"chain_rows":338,"delta_rows":338,"matched_strike_keys":338,"positive_oi_settlement_eligible":234,"invalid_oi":104,"invalid_settlement":0,"below_intrinsic":0,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":234},"formal_flip_diagnostics":{"search_lower_underlying":34083.306,"search_upper_underlying":41657.373999999996,"step":10,"evaluations":133,"start_net_gex_1pct":-463182436.2549214,"end_net_gex_1pct":4939217.200718862,"min_net_gex_1pct":-474570327.3420471,"max_net_gex_1pct":4939217.200718862,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":35389.789,"upper_underlying":35399.789,"estimated_underlying":35398.571893698536,"lower_net_gex_1pct":-9106800.970079843,"upper_net_gex_1pct":1261992.3714497904},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":32189.788999999997,"search_upper_underlying":43550.890999999996,"reference_underlying":37870.34,"step":10,"evaluations":1137,"start_net_gex_1pct":-206945961.2001119,"end_net_gex_1pct":887252906.6767086,"min_net_gex_1pct":-474570746.218706,"max_net_gex_1pct":2824241661.764381,"zero_crossings":1,"found":true,"selected_crossing_distance":2471.7681063014606},"flip_diagnostics":{"search_lower_underlying":34083.306,"search_upper_underlying":41657.373999999996,"step":10,"evaluations":133,"start_net_gex_1pct":-463182436.2549214,"end_net_gex_1pct":4939217.200718862,"min_net_gex_1pct":-474570327.3420471,"max_net_gex_1pct":4939217.200718862,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":35389.789,"upper_underlying":35399.789,"estimated_underlying":35398.571893698536,"lower_net_gex_1pct":-9106800.970079843,"upper_net_gex_1pct":1261992.3714497904},"wide_range_flip_diagnostics":{"search_lower_underlying":32189.788999999997,"search_upper_underlying":43550.890999999996,"reference_underlying":37870.34,"step":10,"evaluations":1137,"start_net_gex_1pct":-206945961.2001119,"end_net_gex_1pct":887252906.6767086,"min_net_gex_1pct":-474570746.218706,"max_net_gex_1pct":2824241661.764381,"zero_crossings":1,"found":true,"selected_crossing_distance":2471.7681063014606},"expiry_selection_diagnostics":{"requested_date":"2026-12-28","chain_expiries":[{"contract_month":"202612F4","expiry":"2026-12-28"},{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"delta_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30"},{"contract_month":"202701F1","expiry":"2027-01-04"},{"contract_month":"202701W1","expiry":"2027-01-06"},{"contract_month":"202701F2","expiry":"2027-01-08"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"},{"contract_month":"202709","expiry":"2027-09-16"}],"common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F1","expiry":"2027-01-04","chain_expiry":"2027-01-04","delta_expiry":"2027-01-04","delta_contract_month":"202701F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701W1","expiry":"2027-01-06","chain_expiry":"2027-01-06","delta_expiry":"2027-01-06","delta_contract_month":"202701W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701F2","expiry":"2027-01-08","chain_expiry":"2027-01-08","delta_expiry":"2027-01-08","delta_contract_month":"202701F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","chain_expiry":"2027-01-20","delta_expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","chain_expiry":"2027-02-17","delta_expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","chain_expiry":"2027-03-17","delta_expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","chain_expiry":"2027-06-16","delta_expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202709","expiry":"2027-09-16","chain_expiry":"2027-09-16","delta_expiry":"2027-09-16","delta_contract_month":"202709","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612F4","expiry":"2026-12-28","chain_rows":338,"delta_rows":0},{"contract_month":"202612W5","expiry":"2026-12-30","chain_rows":338,"delta_rows":338},{"contract_month":"202701F1","expiry":"2027-01-04","chain_rows":292,"delta_rows":292},{"contract_month":"202701W1","expiry":"2027-01-06","chain_rows":256,"delta_rows":256},{"contract_month":"202701F2","expiry":"2027-01-08","chain_rows":202,"delta_rows":202},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":358,"delta_rows":358},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":456,"delta_rows":456},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312},{"contract_month":"202709","expiry":"2027-09-16","chain_rows":184,"delta_rows":184}],"selected":{"contract_month":"202612W5","expiry":"2026-12-30","chain_expiry":"2026-12-30","delta_expiry":"2026-12-30","delta_contract_month":"202612W5","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-2122611.0614564847,"net_gex_1pct":-2122611.0614564847,"gross_gex_1pct":2122611.0614564847,"call_oi":0,"put_oi":703},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-136527.72383125089,"net_gex_1pct":-136527.72383125089,"gross_gex_1pct":136527.72383125089,"call_oi":0,"put_oi":40},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-97922.03852276257,"net_gex_1pct":-97922.03852276257,"gross_gex_1pct":97922.03852276257,"call_oi":0,"put_oi":27},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-80276.93011132104,"net_gex_1pct":-80276.93011132104,"gross_gex_1pct":80276.93011132104,"call_oi":0,"put_oi":19},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-71046.71114042243,"net_gex_1pct":-71046.71114042243,"gross_gex_1pct":71046.71114042243,"call_oi":0,"put_oi":15},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-147169.5192016684,"net_gex_1pct":-147169.5192016684,"gross_gex_1pct":147169.5192016684,"call_oi":0,"put_oi":30},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-1008154.296724216,"net_gex_1pct":-1008154.296724216,"gross_gex_1pct":1008154.296724216,"call_oi":0,"put_oi":185},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-209069.53312921617,"net_gex_1pct":-209069.53312921617,"gross_gex_1pct":209069.53312921617,"call_oi":0,"put_oi":37},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-177063.8903198954,"net_gex_1pct":-177063.8903198954,"gross_gex_1pct":177063.8903198954,"call_oi":0,"put_oi":28},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-201216.39583792278,"net_gex_1pct":-201216.39583792278,"gross_gex_1pct":201216.39583792278,"call_oi":0,"put_oi":28},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-221048.4625324629,"net_gex_1pct":-221048.4625324629,"gross_gex_1pct":221048.4625324629,"call_oi":0,"put_oi":28},{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-673055.7326523167,"net_gex_1pct":-673055.7326523167,"gross_gex_1pct":673055.7326523167,"call_oi":0,"put_oi":78},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-267560.45268510445,"net_gex_1pct":-267560.45268510445,"gross_gex_1pct":267560.45268510445,"call_oi":0,"put_oi":28},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-302545.0239913462,"net_gex_1pct":-302545.0239913462,"gross_gex_1pct":302545.0239913462,"call_oi":0,"put_oi":29},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-269484.09635800746,"net_gex_1pct":-269484.09635800746,"gross_gex_1pct":269484.09635800746,"call_oi":0,"put_oi":22},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-339457.5519110937,"net_gex_1pct":-339457.5519110937,"gross_gex_1pct":339457.5519110937,"call_oi":0,"put_oi":26},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-2811409.52781706,"net_gex_1pct":-2811409.52781706,"gross_gex_1pct":2811409.52781706,"call_oi":0,"put_oi":200},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-598437.3542570674,"net_gex_1pct":-598437.3542570674,"gross_gex_1pct":598437.3542570674,"call_oi":0,"put_oi":38},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-411110.048478482,"net_gex_1pct":-411110.048478482,"gross_gex_1pct":411110.048478482,"call_oi":0,"put_oi":25},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-693784.029281322,"net_gex_1pct":-693784.029281322,"gross_gex_1pct":693784.029281322,"call_oi":0,"put_oi":38},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-712472.6096530539,"net_gex_1pct":-712472.6096530539,"gross_gex_1pct":712472.6096530539,"call_oi":0,"put_oi":36},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-3221383.365912606,"net_gex_1pct":-3221383.365912606,"gross_gex_1pct":3221383.365912606,"call_oi":0,"put_oi":144},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-1011018.2506325666,"net_gex_1pct":-1011018.2506325666,"gross_gex_1pct":1011018.2506325666,"call_oi":0,"put_oi":42},{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-418919.85629418516,"net_gex_1pct":-418919.85629418516,"gross_gex_1pct":418919.85629418516,"call_oi":0,"put_oi":16},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-1377347.0745278574,"net_gex_1pct":-1377347.0745278574,"gross_gex_1pct":1377347.0745278574,"call_oi":0,"put_oi":48},{"strike":34900.0,"call_gex_1pct":0.0,"put_gex_1pct":-784214.9330452522,"net_gex_1pct":-784214.9330452522,"gross_gex_1pct":784214.9330452522,"call_oi":0,"put_oi":26},{"strike":35000.0,"call_gex_1pct":0.0,"put_gex_1pct":-28448898.8678281,"net_gex_1pct":-28448898.8678281,"gross_gex_1pct":28448898.8678281,"call_oi":0,"put_oi":879},{"strike":35050.0,"call_gex_1pct":0.0,"put_gex_1pct":-1150062.444375022,"net_gex_1pct":-1150062.444375022,"gross_gex_1pct":1150062.444375022,"call_oi":0,"put_oi":34},{"strike":35100.0,"call_gex_1pct":23571.08505443188,"put_gex_1pct":-600516.8390058862,"net_gex_1pct":-576945.7539514543,"gross_gex_1pct":624087.9240603182,"call_oi":1,"put_oi":17},{"strike":35150.0,"call_gex_1pct":0.0,"put_gex_1pct":-110596.99126770884,"net_gex_1pct":-110596.99126770884,"gross_gex_1pct":110596.99126770884,"call_oi":0,"put_oi":3},{"strike":35200.0,"call_gex_1pct":0.0,"put_gex_1pct":-1922602.329166101,"net_gex_1pct":-1922602.329166101,"gross_gex_1pct":1922602.329166101,"call_oi":0,"put_oi":50},{"strike":35250.0,"call_gex_1pct":0.0,"put_gex_1pct":-365679.0429269699,"net_gex_1pct":-365679.0429269699,"gross_gex_1pct":365679.0429269699,"call_oi":0,"put_oi":9},{"strike":35300.0,"call_gex_1pct":0.0,"put_gex_1pct":-1788015.0508900934,"net_gex_1pct":-1788015.0508900934,"gross_gex_1pct":1788015.0508900934,"call_oi":0,"put_oi":42},{"strike":35350.0,"call_gex_1pct":0.0,"put_gex_1pct":-1063300.5132983634,"net_gex_1pct":-1063300.5132983634,"gross_gex_1pct":1063300.5132983634,"call_oi":0,"put_oi":24},{"strike":35400.0,"call_gex_1pct":0.0,"put_gex_1pct":-2154599.1054851464,"net_gex_1pct":-2154599.1054851464,"gross_gex_1pct":2154599.1054851464,"call_oi":0,"put_oi":47},{"strike":35450.0,"call_gex_1pct":0.0,"put_gex_1pct":-613441.4102492047,"net_gex_1pct":-613441.4102492047,"gross_gex_1pct":613441.4102492047,"call_oi":0,"put_oi":13},{"strike":35500.0,"call_gex_1pct":0.0,"put_gex_1pct":-14764716.442756748,"net_gex_1pct":-14764716.442756748,"gross_gex_1pct":14764716.442756748,"call_oi":0,"put_oi":296},{"strike":35550.0,"call_gex_1pct":0.0,"put_gex_1pct":-154907.4715015867,"net_gex_1pct":-154907.4715015867,"gross_gex_1pct":154907.4715015867,"call_oi":0,"put_oi":3},{"strike":35600.0,"call_gex_1pct":0.0,"put_gex_1pct":-2104446.872492135,"net_gex_1pct":-2104446.872492135,"gross_gex_1pct":2104446.872492135,"call_oi":0,"put_oi":39},{"strike":35650.0,"call_gex_1pct":0.0,"put_gex_1pct":-1188416.9119725788,"net_gex_1pct":-1188416.9119725788,"gross_gex_1pct":1188416.9119725788,"call_oi":0,"put_oi":21},{"strike":35700.0,"call_gex_1pct":54174.064586237364,"put_gex_1pct":-2380248.902038924,"net_gex_1pct":-2326074.8374526864,"gross_gex_1pct":2434422.9666251615,"call_oi":1,"put_oi":40},{"strike":35750.0,"call_gex_1pct":0.0,"put_gex_1pct":-2005632.537496429,"net_gex_1pct":-2005632.537496429,"gross_gex_1pct":2005632.537496429,"call_oi":0,"put_oi":32},{"strike":35800.0,"call_gex_1pct":289242.7375798481,"put_gex_1pct":-2278761.445354911,"net_gex_1pct":-1989518.7077750629,"gross_gex_1pct":2568004.182934759,"call_oi":5,"put_oi":35},{"strike":35850.0,"call_gex_1pct":0.0,"put_gex_1pct":-2041139.5093906599,"net_gex_1pct":-2041139.5093906599,"gross_gex_1pct":2041139.5093906599,"call_oi":0,"put_oi":30},{"strike":35900.0,"call_gex_1pct":123886.80734753993,"put_gex_1pct":-3419901.585785397,"net_gex_1pct":-3296014.778437857,"gross_gex_1pct":3543788.3931329367,"call_oi":2,"put_oi":48},{"strike":35950.0,"call_gex_1pct":0.0,"put_gex_1pct":-2161848.5636337018,"net_gex_1pct":-2161848.5636337018,"gross_gex_1pct":2161848.5636337018,"call_oi":0,"put_oi":29},{"strike":36000.0,"call_gex_1pct":0.0,"put_gex_1pct":-82371820.48513573,"net_gex_1pct":-82371820.48513573,"gross_gex_1pct":82371820.48513573,"call_oi":0,"put_oi":1059},{"strike":36050.0,"call_gex_1pct":0.0,"put_gex_1pct":-10143183.2638512,"net_gex_1pct":-10143183.2638512,"gross_gex_1pct":10143183.2638512,"call_oi":0,"put_oi":125},{"strike":36100.0,"call_gex_1pct":0.0,"put_gex_1pct":-6817483.823462197,"net_gex_1pct":-6817483.823462197,"gross_gex_1pct":6817483.823462197,"call_oi":0,"put_oi":80},{"strike":36150.0,"call_gex_1pct":85263.3322848447,"put_gex_1pct":-4454917.888199694,"net_gex_1pct":-4369654.55591485,"gross_gex_1pct":4540181.220484539,"call_oi":1,"put_oi":50},{"strike":36200.0,"call_gex_1pct":442490.4700075744,"put_gex_1pct":-13337421.54541781,"net_gex_1pct":-12894931.075410236,"gross_gex_1pct":13779912.015425384,"call_oi":5,"put_oi":144},{"strike":36250.0,"call_gex_1pct":0.0,"put_gex_1pct":-5336747.183293561,"net_gex_1pct":-5336747.183293561,"gross_gex_1pct":5336747.183293561,"call_oi":0,"put_oi":55},{"strike":36300.0,"call_gex_1pct":0.0,"put_gex_1pct":-12744892.619429808,"net_gex_1pct":-12744892.619429808,"gross_gex_1pct":12744892.619429808,"call_oi":0,"put_oi":126},{"strike":36350.0,"call_gex_1pct":0.0,"put_gex_1pct":-6389826.870509,"net_gex_1pct":-6389826.870509,"gross_gex_1pct":6389826.870509,"call_oi":0,"put_oi":60},{"strike":36400.0,"call_gex_1pct":0.0,"put_gex_1pct":-9738626.233426513,"net_gex_1pct":-9738626.233426513,"gross_gex_1pct":9738626.233426513,"call_oi":0,"put_oi":88},{"strike":36450.0,"call_gex_1pct":113891.87371945928,"put_gex_1pct":-5678257.193721849,"net_gex_1pct":-5564365.320002389,"gross_gex_1pct":5792149.067441308,"call_oi":1,"put_oi":49},{"strike":36500.0,"call_gex_1pct":841578.6298676627,"put_gex_1pct":-47976606.31265538,"net_gex_1pct":-47135027.68278772,"gross_gex_1pct":48818184.94252305,"call_oi":7,"put_oi":396},{"strike":36550.0,"call_gex_1pct":125309.82041652163,"put_gex_1pct":-5427853.110621326,"net_gex_1pct":-5302543.290204804,"gross_gex_1pct":5553162.931037847,"call_oi":1,"put_oi":43},{"strike":36600.0,"call_gex_1pct":131571.64871502278,"put_gex_1pct":-22963194.674180795,"net_gex_1pct":-22831623.02546577,"gross_gex_1pct":23094766.322895817,"call_oi":1,"put_oi":174},{"strike":36650.0,"call_gex_1pct":3158747.5694664125,"put_gex_1pct":-6465898.879725838,"net_gex_1pct":-3307151.3102594255,"gross_gex_1pct":9624646.44919225,"call_oi":23,"put_oi":47},{"strike":36700.0,"call_gex_1pct":143656.30478268422,"put_gex_1pct":-20633457.49531914,"net_gex_1pct":-20489801.190536454,"gross_gex_1pct":20777113.800101824,"call_oi":1,"put_oi":144},{"strike":36750.0,"call_gex_1pct":7510204.419458639,"put_gex_1pct":-10454848.693606421,"net_gex_1pct":-2944644.2741477825,"gross_gex_1pct":17965053.11306506,"call_oi":50,"put_oi":70},{"strike":36800.0,"call_gex_1pct":567112404.9025782,"put_gex_1pct":-55839956.13367441,"net_gex_1pct":511272448.76890385,"gross_gex_1pct":622952361.0362526,"call_oi":3619,"put_oi":359},{"strike":36850.0,"call_gex_1pct":8155844.427785468,"put_gex_1pct":-9040287.89098831,"net_gex_1pct":-884443.4632028425,"gross_gex_1pct":17196132.31877378,"call_oi":50,"put_oi":56},{"strike":36900.0,"call_gex_1pct":613927212.6772581,"put_gex_1pct":-56728789.56126377,"net_gex_1pct":557198423.1159943,"gross_gex_1pct":670656002.2385219,"call_oi":3622,"put_oi":338},{"strike":36950.0,"call_gex_1pct":1407208.5531960165,"put_gex_1pct":-11289267.971888823,"net_gex_1pct":-9882059.418692807,"gross_gex_1pct":12696476.52508484,"call_oi":8,"put_oi":65},{"strike":37000.0,"call_gex_1pct":7659336.57871865,"put_gex_1pct":-159712759.6323375,"net_gex_1pct":-152053423.05361885,"gross_gex_1pct":167372096.21105617,"call_oi":42,"put_oi":893},{"strike":37050.0,"call_gex_1pct":1141402.1575102727,"put_gex_1pct":-17654168.22453068,"net_gex_1pct":-16512766.067020405,"gross_gex_1pct":18795570.38204095,"call_oi":6,"put_oi":96},{"strike":37100.0,"call_gex_1pct":7884467.161580089,"put_gex_1pct":-25803431.541402306,"net_gex_1pct":-17918964.379822217,"gross_gex_1pct":33687898.702982396,"call_oi":40,"put_oi":136},{"strike":37150.0,"call_gex_1pct":5063130.460342435,"put_gex_1pct":-5104216.130129595,"net_gex_1pct":-41085.66978716012,"gross_gex_1pct":10167346.590472031,"call_oi":25,"put_oi":26},{"strike":37200.0,"call_gex_1pct":772256060.4126762,"put_gex_1pct":-44773843.26314197,"net_gex_1pct":727482217.1495342,"gross_gex_1pct":817029903.6758182,"call_oi":3621,"put_oi":223},{"strike":37250.0,"call_gex_1pct":5524571.58838604,"put_gex_1pct":-6209728.788155717,"net_gex_1pct":-685157.1997696767,"gross_gex_1pct":11734300.376541756,"call_oi":25,"put_oi":30},{"strike":37300.0,"call_gex_1pct":291185938.1756137,"put_gex_1pct":-48069719.872557126,"net_gex_1pct":243116218.30305657,"gross_gex_1pct":339255658.0481708,"call_oi":1247,"put_oi":224},{"strike":37350.0,"call_gex_1pct":9732344.671167605,"put_gex_1pct":-6174111.49399037,"net_gex_1pct":3558233.1771772346,"gross_gex_1pct":15906456.165157974,"call_oi":41,"put_oi":28},{"strike":37400.0,"call_gex_1pct":14019899.229619069,"put_gex_1pct":-21298484.79501634,"net_gex_1pct":-7278585.565397272,"gross_gex_1pct":35318384.02463541,"call_oi":60,"put_oi":94},{"strike":37450.0,"call_gex_1pct":10402077.123057514,"put_gex_1pct":-5509698.104551173,"net_gex_1pct":4892379.018506342,"gross_gex_1pct":15911775.227608688,"call_oi":43,"put_oi":24},{"strike":37500.0,"call_gex_1pct":452574169.7607263,"put_gex_1pct":-113235515.23817852,"net_gex_1pct":339338654.5225477,"gross_gex_1pct":565809684.9989048,"call_oi":1786,"put_oi":495},{"strike":37550.0,"call_gex_1pct":10923232.168958766,"put_gex_1pct":-2622177.7384941983,"net_gex_1pct":8301054.430464568,"gross_gex_1pct":13545409.907452965,"call_oi":43,"put_oi":11},{"strike":37600.0,"call_gex_1pct":28508033.67984462,"put_gex_1pct":-18395341.975758474,"net_gex_1pct":10112691.704086147,"gross_gex_1pct":46903375.655603096,"call_oi":112,"put_oi":78},{"strike":37650.0,"call_gex_1pct":16886746.59510607,"put_gex_1pct":-22626362.714925062,"net_gex_1pct":-5739616.119818993,"gross_gex_1pct":39513109.31003113,"call_oi":64,"put_oi":92},{"strike":37700.0,"call_gex_1pct":59623129.22194723,"put_gex_1pct":-24313862.922995128,"net_gex_1pct":35309266.2989521,"gross_gex_1pct":83936992.14494236,"call_oi":223,"put_oi":100},{"strike":37750.0,"call_gex_1pct":25168064.89877999,"put_gex_1pct":-5785732.635263549,"net_gex_1pct":19382332.26351644,"gross_gex_1pct":30953797.534043536,"call_oi":94,"put_oi":23},{"strike":37800.0,"call_gex_1pct":37271665.691911876,"put_gex_1pct":-110109888.89633997,"net_gex_1pct":-72838223.20442809,"gross_gex_1pct":147381554.58825183,"call_oi":140,"put_oi":441},{"strike":37850.0,"call_gex_1pct":8693157.195936374,"put_gex_1pct":-3271704.4683387512,"net_gex_1pct":5421452.727597623,"gross_gex_1pct":11964861.664275125,"call_oi":32,"put_oi":13},{"strike":37900.0,"call_gex_1pct":43602428.59186967,"put_gex_1pct":-32365356.617410116,"net_gex_1pct":11237071.974459551,"gross_gex_1pct":75967785.20927978,"call_oi":158,"put_oi":129},{"strike":37950.0,"call_gex_1pct":8151874.807356863,"put_gex_1pct":-3478904.9797127508,"net_gex_1pct":4672969.8276441125,"gross_gex_1pct":11630779.787069615,"call_oi":30,"put_oi":14},{"strike":38000.0,"call_gex_1pct":176750577.7479989,"put_gex_1pct":-72857418.40622103,"net_gex_1pct":103893159.34177786,"gross_gex_1pct":249607996.15421993,"call_oi":645,"put_oi":296},{"strike":38050.0,"call_gex_1pct":9131702.417388126,"put_gex_1pct":-3901217.912515893,"net_gex_1pct":5230484.504872233,"gross_gex_1pct":13032920.32990402,"call_oi":34,"put_oi":16},{"strike":38100.0,"call_gex_1pct":28226459.48802517,"put_gex_1pct":-8230477.207481983,"net_gex_1pct":19995982.280543186,"gross_gex_1pct":36456936.695507154,"call_oi":104,"put_oi":33},{"strike":38150.0,"call_gex_1pct":8188831.113914309,"put_gex_1pct":-2443502.4908569343,"net_gex_1pct":5745328.623057375,"gross_gex_1pct":10632333.604771243,"call_oi":31,"put_oi":10},{"strike":38200.0,"call_gex_1pct":47092054.28548172,"put_gex_1pct":-42384231.39236614,"net_gex_1pct":4707822.89311558,"gross_gex_1pct":89476285.67784786,"call_oi":179,"put_oi":177},{"strike":38250.0,"call_gex_1pct":6160449.743641073,"put_gex_1pct":-1659777.0392718504,"net_gex_1pct":4500672.704369223,"gross_gex_1pct":7820226.782912923,"call_oi":24,"put_oi":7},{"strike":38300.0,"call_gex_1pct":22941270.328556962,"put_gex_1pct":-7203652.207203378,"net_gex_1pct":15737618.121353585,"gross_gex_1pct":30144922.53576034,"call_oi":91,"put_oi":31},{"strike":38350.0,"call_gex_1pct":4207676.598201303,"put_gex_1pct":-1658401.8291378776,"net_gex_1pct":2549274.7690634253,"gross_gex_1pct":5866078.42733918,"call_oi":17,"put_oi":7},{"strike":38400.0,"call_gex_1pct":21044106.753164344,"put_gex_1pct":-2956812.67937817,"net_gex_1pct":18087294.073786173,"gross_gex_1pct":24000919.432542514,"call_oi":87,"put_oi":13},{"strike":38450.0,"call_gex_1pct":5929644.395117716,"put_gex_1pct":-882603.02788561,"net_gex_1pct":5047041.367232106,"gross_gex_1pct":6812247.423003326,"call_oi":25,"put_oi":4},{"strike":38500.0,"call_gex_1pct":164358235.01578227,"put_gex_1pct":-10461177.915606007,"net_gex_1pct":153897057.10017627,"gross_gex_1pct":174819412.93138826,"call_oi":714,"put_oi":48},{"strike":38550.0,"call_gex_1pct":8784216.144115148,"put_gex_1pct":-650407.5817208338,"net_gex_1pct":8133808.562394314,"gross_gex_1pct":9434623.725835983,"call_oi":39,"put_oi":3},{"strike":38600.0,"call_gex_1pct":29677781.69943292,"put_gex_1pct":-2751235.001634416,"net_gex_1pct":26926546.697798505,"gross_gex_1pct":32429016.701067336,"call_oi":136,"put_oi":13},{"strike":38650.0,"call_gex_1pct":8991462.01274724,"put_gex_1pct":-609858.9075970803,"net_gex_1pct":8381603.105150159,"gross_gex_1pct":9601320.92034432,"call_oi":43,"put_oi":3},{"strike":38700.0,"call_gex_1pct":17603358.854017932,"put_gex_1pct":-194100.17790644194,"net_gex_1pct":17409258.67611149,"gross_gex_1pct":17797459.031924374,"call_oi":87,"put_oi":1},{"strike":38750.0,"call_gex_1pct":10152803.213904614,"put_gex_1pct":0.0,"net_gex_1pct":10152803.213904614,"gross_gex_1pct":10152803.213904614,"call_oi":52,"put_oi":0},{"strike":38800.0,"call_gex_1pct":34846868.02504748,"put_gex_1pct":-924585.4224549122,"net_gex_1pct":33922282.60259257,"gross_gex_1pct":35771453.44750239,"call_oi":185,"put_oi":5},{"strike":38850.0,"call_gex_1pct":14054574.148917744,"put_gex_1pct":-356727.59708075435,"net_gex_1pct":13697846.55183699,"gross_gex_1pct":14411301.745998498,"call_oi":78,"put_oi":2},{"strike":38900.0,"call_gex_1pct":34423814.80456823,"put_gex_1pct":-171760.39518581462,"net_gex_1pct":34252054.40938242,"gross_gex_1pct":34595575.199754044,"call_oi":199,"put_oi":1},{"strike":38950.0,"call_gex_1pct":14695340.066050494,"put_gex_1pct":0.0,"net_gex_1pct":14695340.066050494,"gross_gex_1pct":14695340.066050494,"call_oi":89,"put_oi":0},{"strike":39000.0,"call_gex_1pct":164095959.85888278,"put_gex_1pct":-23562398.499500908,"net_gex_1pct":140533561.35938188,"gross_gex_1pct":187658358.3583837,"call_oi":1043,"put_oi":149},{"strike":39050.0,"call_gex_1pct":11536338.762017999,"put_gex_1pct":0.0,"net_gex_1pct":11536338.762017999,"gross_gex_1pct":11536338.762017999,"call_oi":77,"put_oi":0},{"strike":39100.0,"call_gex_1pct":15119761.059080398,"put_gex_1pct":-434047.5024990899,"net_gex_1pct":14685713.556581307,"gross_gex_1pct":15553808.561579488,"call_oi":107,"put_oi":3},{"strike":39150.0,"call_gex_1pct":13546850.959423974,"put_gex_1pct":0.0,"net_gex_1pct":13546850.959423974,"gross_gex_1pct":13546850.959423974,"call_oi":101,"put_oi":0},{"strike":39200.0,"call_gex_1pct":17562894.369063925,"put_gex_1pct":-263853.9951631055,"net_gex_1pct":17299040.37390082,"gross_gex_1pct":17826748.36422703,"call_oi":139,"put_oi":2},{"strike":39250.0,"call_gex_1pct":4390130.913197833,"put_gex_1pct":0.0,"net_gex_1pct":4390130.913197833,"gross_gex_1pct":4390130.913197833,"call_oi":37,"put_oi":0},{"strike":39300.0,"call_gex_1pct":15906233.538017256,"put_gex_1pct":0.0,"net_gex_1pct":15906233.538017256,"gross_gex_1pct":15906233.538017256,"call_oi":144,"put_oi":0},{"strike":39350.0,"call_gex_1pct":4294027.457869877,"put_gex_1pct":0.0,"net_gex_1pct":4294027.457869877,"gross_gex_1pct":4294027.457869877,"call_oi":41,"put_oi":0},{"strike":39400.0,"call_gex_1pct":6816018.689795809,"put_gex_1pct":-107381.33124268014,"net_gex_1pct":6708637.358553128,"gross_gex_1pct":6923400.021038489,"call_oi":70,"put_oi":1},{"strike":39450.0,"call_gex_1pct":3827512.6345691653,"put_gex_1pct":0.0,"net_gex_1pct":3827512.6345691653,"gross_gex_1pct":3827512.6345691653,"call_oi":42,"put_oi":0},{"strike":39500.0,"call_gex_1pct":62401964.49561541,"put_gex_1pct":-1044020.4229927835,"net_gex_1pct":61357944.07262263,"gross_gex_1pct":63445984.91860819,"call_oi":748,"put_oi":11},{"strike":39550.0,"call_gex_1pct":1284293.3856500678,"put_gex_1pct":0.0,"net_gex_1pct":1284293.3856500678,"gross_gex_1pct":1284293.3856500678,"call_oi":16,"put_oi":0},{"strike":39600.0,"call_gex_1pct":24035792.28332307,"put_gex_1pct":0.0,"net_gex_1pct":24035792.28332307,"gross_gex_1pct":24035792.28332307,"call_oi":332,"put_oi":0},{"strike":39650.0,"call_gex_1pct":1813393.3947950567,"put_gex_1pct":0.0,"net_gex_1pct":1813393.3947950567,"gross_gex_1pct":1813393.3947950567,"call_oi":26,"put_oi":0},{"strike":39700.0,"call_gex_1pct":6678398.763973812,"put_gex_1pct":-76046.78289677383,"net_gex_1pct":6602351.981077038,"gross_gex_1pct":6754445.5468705855,"call_oi":110,"put_oi":1},{"strike":39750.0,"call_gex_1pct":1560858.0140021963,"put_gex_1pct":0.0,"net_gex_1pct":1560858.0140021963,"gross_gex_1pct":1560858.0140021963,"call_oi":27,"put_oi":0},{"strike":39800.0,"call_gex_1pct":9501702.39845155,"put_gex_1pct":0.0,"net_gex_1pct":9501702.39845155,"gross_gex_1pct":9501702.39845155,"call_oi":175,"put_oi":0},{"strike":39850.0,"call_gex_1pct":1048685.2222390308,"put_gex_1pct":0.0,"net_gex_1pct":1048685.2222390308,"gross_gex_1pct":1048685.2222390308,"call_oi":20,"put_oi":0},{"strike":39900.0,"call_gex_1pct":10324486.187498333,"put_gex_1pct":0.0,"net_gex_1pct":10324486.187498333,"gross_gex_1pct":10324486.187498333,"call_oi":217,"put_oi":0},{"strike":39950.0,"call_gex_1pct":1241628.258859338,"put_gex_1pct":0.0,"net_gex_1pct":1241628.258859338,"gross_gex_1pct":1241628.258859338,"call_oi":28,"put_oi":0},{"strike":40000.0,"call_gex_1pct":55739048.6423381,"put_gex_1pct":-652612.975309778,"net_gex_1pct":55086435.66702832,"gross_gex_1pct":56391661.61764787,"call_oi":1411,"put_oi":12},{"strike":40050.0,"call_gex_1pct":1627687.1159906972,"put_gex_1pct":0.0,"net_gex_1pct":1627687.1159906972,"gross_gex_1pct":1627687.1159906972,"call_oi":43,"put_oi":0},{"strike":40100.0,"call_gex_1pct":4462155.569156264,"put_gex_1pct":0.0,"net_gex_1pct":4462155.569156264,"gross_gex_1pct":4462155.569156264,"call_oi":127,"put_oi":0},{"strike":40150.0,"call_gex_1pct":2050059.8256498347,"put_gex_1pct":0.0,"net_gex_1pct":2050059.8256498347,"gross_gex_1pct":2050059.8256498347,"call_oi":62,"put_oi":0},{"strike":40200.0,"call_gex_1pct":5529030.819012921,"put_gex_1pct":0.0,"net_gex_1pct":5529030.819012921,"gross_gex_1pct":5529030.819012921,"call_oi":178,"put_oi":0},{"strike":40250.0,"call_gex_1pct":573994.0586442758,"put_gex_1pct":0.0,"net_gex_1pct":573994.0586442758,"gross_gex_1pct":573994.0586442758,"call_oi":20,"put_oi":0},{"strike":40300.0,"call_gex_1pct":1929391.2710618037,"put_gex_1pct":0.0,"net_gex_1pct":1929391.2710618037,"gross_gex_1pct":1929391.2710618037,"call_oi":72,"put_oi":0},{"strike":40350.0,"call_gex_1pct":352202.62380126043,"put_gex_1pct":0.0,"net_gex_1pct":352202.62380126043,"gross_gex_1pct":352202.62380126043,"call_oi":14,"put_oi":0},{"strike":40400.0,"call_gex_1pct":600085.8124238425,"put_gex_1pct":0.0,"net_gex_1pct":600085.8124238425,"gross_gex_1pct":600085.8124238425,"call_oi":25,"put_oi":0},{"strike":40450.0,"call_gex_1pct":400215.21703927027,"put_gex_1pct":0.0,"net_gex_1pct":400215.21703927027,"gross_gex_1pct":400215.21703927027,"call_oi":18,"put_oi":0},{"strike":40500.0,"call_gex_1pct":3400995.795289787,"put_gex_1pct":0.0,"net_gex_1pct":3400995.795289787,"gross_gex_1pct":3400995.795289787,"call_oi":166,"put_oi":0},{"strike":40550.0,"call_gex_1pct":275759.82665608724,"put_gex_1pct":0.0,"net_gex_1pct":275759.82665608724,"gross_gex_1pct":275759.82665608724,"call_oi":14,"put_oi":0},{"strike":40600.0,"call_gex_1pct":4754598.908713468,"put_gex_1pct":-39022.209696249956,"net_gex_1pct":4715576.699017218,"gross_gex_1pct":4793621.118409718,"call_oi":264,"put_oi":1},{"strike":40650.0,"call_gex_1pct":163227.22375646248,"put_gex_1pct":0.0,"net_gex_1pct":163227.22375646248,"gross_gex_1pct":163227.22375646248,"call_oi":10,"put_oi":0},{"strike":40700.0,"call_gex_1pct":469394.19854244986,"put_gex_1pct":0.0,"net_gex_1pct":469394.19854244986,"gross_gex_1pct":469394.19854244986,"call_oi":30,"put_oi":0},{"strike":40800.0,"call_gex_1pct":1139892.657888963,"put_gex_1pct":-283828.3500599755,"net_gex_1pct":856064.3078289874,"gross_gex_1pct":1423721.0079489383,"call_oi":78,"put_oi":8},{"strike":40900.0,"call_gex_1pct":241360.93228338548,"put_gex_1pct":0.0,"net_gex_1pct":241360.93228338548,"gross_gex_1pct":241360.93228338548,"call_oi":19,"put_oi":0},{"strike":41000.0,"call_gex_1pct":9881031.036532039,"put_gex_1pct":0.0,"net_gex_1pct":9881031.036532039,"gross_gex_1pct":9881031.036532039,"call_oi":851,"put_oi":0},{"strike":41100.0,"call_gex_1pct":180043.26776307882,"put_gex_1pct":0.0,"net_gex_1pct":180043.26776307882,"gross_gex_1pct":180043.26776307882,"call_oi":17,"put_oi":0},{"strike":41200.0,"call_gex_1pct":2628857.99008695,"put_gex_1pct":0.0,"net_gex_1pct":2628857.99008695,"gross_gex_1pct":2628857.99008695,"call_oi":260,"put_oi":0},{"strike":41300.0,"call_gex_1pct":197404.79836397618,"put_gex_1pct":0.0,"net_gex_1pct":197404.79836397618,"gross_gex_1pct":197404.79836397618,"call_oi":22,"put_oi":0},{"strike":41400.0,"call_gex_1pct":77290.0509296771,"put_gex_1pct":0.0,"net_gex_1pct":77290.0509296771,"gross_gex_1pct":77290.0509296771,"call_oi":9,"put_oi":0},{"strike":41500.0,"call_gex_1pct":4169944.784992101,"put_gex_1pct":0.0,"net_gex_1pct":4169944.784992101,"gross_gex_1pct":4169944.784992101,"call_oi":590,"put_oi":0},{"strike":41600.0,"call_gex_1pct":529602.9827520391,"put_gex_1pct":0.0,"net_gex_1pct":529602.9827520391,"gross_gex_1pct":529602.9827520391,"call_oi":81,"put_oi":0},{"strike":41700.0,"call_gex_1pct":200867.10500810426,"put_gex_1pct":0.0,"net_gex_1pct":200867.10500810426,"gross_gex_1pct":200867.10500810426,"call_oi":32,"put_oi":0},{"strike":41800.0,"call_gex_1pct":522406.4587276385,"put_gex_1pct":0.0,"net_gex_1pct":522406.4587276385,"gross_gex_1pct":522406.4587276385,"call_oi":90,"put_oi":0},{"strike":41900.0,"call_gex_1pct":67006.38930149484,"put_gex_1pct":0.0,"net_gex_1pct":67006.38930149484,"gross_gex_1pct":67006.38930149484,"call_oi":12,"put_oi":0},{"strike":42000.0,"call_gex_1pct":3678094.44361807,"put_gex_1pct":-16010.898971317785,"net_gex_1pct":3662083.544646752,"gross_gex_1pct":3694105.3425893877,"call_oi":713,"put_oi":1},{"strike":42100.0,"call_gex_1pct":108747.44240160055,"put_gex_1pct":0.0,"net_gex_1pct":108747.44240160055,"gross_gex_1pct":108747.44240160055,"call_oi":24,"put_oi":0},{"strike":42200.0,"call_gex_1pct":29028.47997728089,"put_gex_1pct":0.0,"net_gex_1pct":29028.47997728089,"gross_gex_1pct":29028.47997728089,"call_oi":7,"put_oi":0},{"strike":42300.0,"call_gex_1pct":400253.8782088913,"put_gex_1pct":0.0,"net_gex_1pct":400253.8782088913,"gross_gex_1pct":400253.8782088913,"call_oi":100,"put_oi":0},{"strike":42400.0,"call_gex_1pct":11599.004644855397,"put_gex_1pct":0.0,"net_gex_1pct":11599.004644855397,"gross_gex_1pct":11599.004644855397,"call_oi":3,"put_oi":0},{"strike":42500.0,"call_gex_1pct":6683155.642451145,"put_gex_1pct":0.0,"net_gex_1pct":6683155.642451145,"gross_gex_1pct":6683155.642451145,"call_oi":1894,"put_oi":0},{"strike":42600.0,"call_gex_1pct":112643.83069449823,"put_gex_1pct":0.0,"net_gex_1pct":112643.83069449823,"gross_gex_1pct":112643.83069449823,"call_oi":33,"put_oi":0},{"strike":42700.0,"call_gex_1pct":46262.155475440166,"put_gex_1pct":0.0,"net_gex_1pct":46262.155475440166,"gross_gex_1pct":46262.155475440166,"call_oi":14,"put_oi":0},{"strike":42800.0,"call_gex_1pct":21024.787152205397,"put_gex_1pct":0.0,"net_gex_1pct":21024.787152205397,"gross_gex_1pct":21024.787152205397,"call_oi":7,"put_oi":0},{"strike":42900.0,"call_gex_1pct":32547.22475355736,"put_gex_1pct":0.0,"net_gex_1pct":32547.22475355736,"gross_gex_1pct":32547.22475355736,"call_oi":13,"put_oi":0},{"strike":43000.0,"call_gex_1pct":99714.80773328392,"put_gex_1pct":0.0,"net_gex_1pct":99714.80773328392,"gross_gex_1pct":99714.80773328392,"call_oi":45,"put_oi":0},{"strike":43100.0,"call_gex_1pct":11596.953831682747,"put_gex_1pct":0.0,"net_gex_1pct":11596.953831682747,"gross_gex_1pct":11596.953831682747,"call_oi":6,"put_oi":0},{"strike":43200.0,"call_gex_1pct":3304.238458835654,"put_gex_1pct":0.0,"net_gex_1pct":3304.238458835654,"gross_gex_1pct":3304.238458835654,"call_oi":2,"put_oi":0},{"strike":43300.0,"call_gex_1pct":15077.81096046316,"put_gex_1pct":0.0,"net_gex_1pct":15077.81096046316,"gross_gex_1pct":15077.81096046316,"call_oi":11,"put_oi":0},{"strike":43400.0,"call_gex_1pct":16262.105055424678,"put_gex_1pct":0.0,"net_gex_1pct":16262.105055424678,"gross_gex_1pct":16262.105055424678,"call_oi":15,"put_oi":0},{"strike":43500.0,"call_gex_1pct":525831.9963580254,"put_gex_1pct":0.0,"net_gex_1pct":525831.9963580254,"gross_gex_1pct":525831.9963580254,"call_oi":1121,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 38,400 | TAIFEX Proxy |
| 對應到期月份 | 202701 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-12-24→2026-12-28) | -100 | TAIFEX Proxy snapshots (2026-12-24) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 180,202 | 172,101 | +8,101 | 39,485 | 38,826 | +659 | +7,442 | TAIFEX Proxy |
| 投信 | 240 | 13,587 | -13,347 | 0 | 0 | +0 | -13,347 | TAIFEX Proxy |
| 自營商 | 129,926 | 126,067 | +3,859 | 12,022 | 10,675 | +1,347 | +2,512 | TAIFEX Proxy |
| 三大法人合計 | 310,368 | 311,755 | -1,387 | 51,507 | 49,501 | +2,006 | -3,393 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 13.25 | 9.94 | +3.31 | 4.11 | 4.04 | +0.07 | +3.24 | TAIFEX Proxy |
| 投信 | 0.00 | 5.57 | -5.56 | 0.00 | 0.00 | +0 | -5.56 | TAIFEX Proxy |
| 自營商 | 9.75 | 7.16 | +2.60 | 1.67 | 1.37 | +0.30 | +2.30 | TAIFEX Proxy |
| 三大法人合計 | 23.01 | 22.66 | +0.34 | 5.77 | 5.41 | +0.37 | -0.02 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 10,112 | TAIFEX Proxy |
| 買權空方 OI | 11,632 | TAIFEX Proxy |
| 買權多空淨 OI | -1,520 | TAIFEX Proxy |
| 買權多空淨 OI 變化 (2026-12-24→2026-12-28) | +134 | TAIFEX Proxy snapshots (2026-12-24) |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 7,895 | TAIFEX Proxy |
| 賣權空方 OI | 7,364 | TAIFEX Proxy |
| 賣權多空淨 OI | +531 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 (2026-12-24→2026-12-28) | +55 | TAIFEX Proxy snapshots (2026-12-24) |
- 資料日期：買權 2026-12-28／賣權 2026-12-28 (TypeOfTraders=0 全部交易人；契約月份 202701)
- 買權所有契約前十大基準：資料日期 2026-12-28；多方 OI 43,275；空方 OI 52,907；淨 OI -9,632
- 賣權所有契約前十大基準：資料日期 2026-12-28；多方 OI 19,979；空方 OI 16,262；淨 OI +3,717

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +1,140 | 2026-12-24→2026-12-28 | TAIFEX Proxy snapshots (2026-12-24) |
| 買權前十大 | +134 | 2026-12-24→2026-12-28 | TAIFEX Proxy snapshots (2026-12-24) |
| 賣權前十大 | +55 | 2026-12-24→2026-12-28 | TAIFEX Proxy snapshots (2026-12-24) |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-12-28；本次報告產製時間：2026-12-29 08:37:30；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-12-28`；collection_status `complete`；coverage.complete `true`
- Worker KV Bundle：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- Worker KV 選擇權前十大診斷：source `openapi`；found `True`；date `2026-12-24`；rows `2`；call/put `1/1`
- Worker KV 前日快照（T-1 2026-12-24）：日期 `2026-12-24`；collection_status `complete`；coverage.complete `true`
- Worker KV 前日快照：available `top10fut, top10opt, chain, fut_trade_day, fut_trade_night, opt_pos_day, walls, gex`；missing `無`
- 部分取得欄位 (0)：無
- 真實缺失：0 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）
- 未取得欄位 (0)：無（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）
- 主力選擇權 chain 基準：資料日期 2026-12-28；到期月份 202701；到期日 20270120；合約 30600:P:1113;30700:P:55;30800:P:28;30900:P:11;31000:C:1;31000:P:409;31100:P:28;31200:P:23;31300:P:22;31400:P:5;31500:P:255;31600:P:31;31700:P:19;31800:C:7;31800:P:15;31900:P:6;32000:P:384;32100:P:6;32200:P:43;32300:P:19;32400:P:17;32500:P:33;32600:P:28;32700:C:1;32700:P:16;32800:P:24;32900:P:15;33000:C:1;33000:P:297;33100:P:79;33200:P:18;33300:P:30;33400:P:56;33500:P:148;33600:C:1;33600:P:27;33700:P:44;33800:C:5;33800:P:42;33900:P:24;34000:P:274;34100:C:1;34100:P:9;34200:P:7;34300:P:58;34400:P:51;34500:C:6;34500:P:230;34600:P:27;34700:P:11;34800:P:13;34900:P:109;35000:C:9;35000:P:785;35100:C:2;35100:P:6;35200:C:2;35200:P:40;35300:P:18;35400:P:55;35500:C:5;35500:P:426;35600:C:1;35600:P:157;35700:C:3;35700:P:65;35800:C:3;35800:P:39;35900:C:4;35900:P:39;36000:C:56;36000:P:705;36100:C:1;36100:P:90;36200:C:9;36200:P:48;36300:C:5;36300:P:33;36400:C:7;36400:P:63;36500:C:13;36500:P:366;36600:C:1;36600:P:58;36700:C:2;36700:P:55;36800:C:40;36800:P:74;36900:C:5;36900:P:54;37000:C:112;37000:P:837;37100:C:23;37100:P:101;37200:C:26;37200:P:87;37300:C:29;37300:P:119;37400:C:21;37400:P:32;37500:C:49;37500:P:147;37600:C:57;37600:P:73;37700:C:52;37700:P:33;37800:C:32;37800:P:59;37900:C:9;37900:P:27;38000:C:720;38000:P:462;38100:C:913;38100:P:56;38200:C:521;38200:P:65;38300:C:122;38300:P:52;38400:C:136;38400:P:22;38500:C:128;38500:P:56;38600:C:90;38600:P:32;38700:C:116;38700:P:24;38800:C:116;38800:P:30;38900:C:55;38900:P:111;39000:C:529;39000:P:452;39100:C:37;39100:P:19;39200:C:133;39200:P:14;39300:C:67;39300:P:21;39400:C:43;39400:P:24;39500:C:608;39500:P:309;39600:C:58;39600:P:34;39700:C:27;39700:P:24;39800:C:78;39800:P:21;39900:C:106;39900:P:12;40000:C:1010;40000:P:606;40100:C:138;40100:P:12;40200:C:185;40200:P:13;40300:C:208;40300:P:15;40400:C:72;40400:P:18;40500:C:164;40500:P:23;40600:C:14;40600:P:15;40700:C:41;40700:P:28;40800:C:67;40800:P:36;40900:C:131;40900:P:12;41000:C:646;41000:P:106;41100:C:60;41100:P:8;41200:C:23;41200:P:16;41300:C:129;41300:P:75;41400:C:30;41400:P:12;41500:C:117;41500:P:5;41600:C:90;41600:P:5;41700:C:20;41700:P:2;41800:C:33;41800:P:3;41900:C:36;41900:P:90;42000:C:1633;42000:P:166;42100:C:105;42200:C:58;42200:P:5;42300:C:54;42300:P:5;42400:C:36;42400:P:1;42500:C:253;42500:P:12;42600:C:51;42700:C:32;42700:P:1;42800:C:10;42900:C:32;42900:P:14;43000:C:1096;43000:P:207;43100:C:78;43100:P:5;43200:C:71;43200:P:6;43300:C:61;43400:C:65;43500:C:151;43600:C:87;43600:P:1;43700:C:60;43800:C:74;43900:C:82;44000:C:1030;44000:P:63;44100:C:29;44200:C:21;44300:C:36;44400:C:37;44500:C:140;44600:C:43;44700:C:69;44800:C:87;44900:C:134;45000:C:650;45000:P:25;45100:C:125;45100:P:40;45200:C:121;45200:P:24;45300:C:33;45400:C:35;45500:C:197;45600:C:25;45700:C:16;45800:C:29;45800:P:1;45900:C:21;46000:C:905;46000:P:2;46100:C:60;46100:P:1;46200:C:25;46200:P:1;46300:C:47;46400:C:13;46500:C:111;46600:C:17;46700:C:37;46800:C:29;46900:C:17;47000:C:284;47000:P:2;47100:C:17;47200:C:4;47300:C:19;47400:C:20;47500:C:36;47600:C:29;47700:C:5;47800:C:33;47900:C:4;48000:C:191;48100:C:18;48200:C:17;48300:C:8;48400:C:38;48400:P:1;48500:C:21;48600:C:18;48600:P:1;48700:C:6;48800:C:19;49000:C:252;49000:P:10;49100:C:9;49200:C:12;49300:C:23;49400:C:5;49500:C:33;49600:C:15;49600:P:1;49700:C:2;49800:C:17;49800:P:1;49900:C:40;50000:C:956;50100:C:8;50200:C:15;50300:C:6;50400:C:14;50500:C:41;50500:P:1;50600:C:5;50700:C:9;50800:C:18;50900:C:41;51000:C:92;51000:P:1;51100:C:8;51200:C:5;51300:C:5;51400:C:3;51500:C:9;51600:C:3;51700:C:3;51800:C:5;51900:C:3;52000:C:93;52100:C:4;52200:C:7;52300:C:5;52500:C:7;52700:C:1;52800:C:6;53000:C:20;53100:C:2;53200:C:5;53500:C:8;53600:C:5;53700:C:107;53800:C:20;53900:C:22;54000:C:62;54100:C:450
- 法人部位基準：資料日期 2026-12-28；外資期貨日淨 +716；外資選擇權日淨 +8,101；自營商期貨日淨 -667；自營商選擇權日淨 +3,859
- 牆位基準：資料日期 2026-12-28；到期月份 202701；Call Wall 42,000；Put Wall 30,600；Max Pain 38,400
- 比例基準：資料日期 2026-12-28；成交量比例 82.19；OI 比例 44.2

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
- margin_ratio：`Blave 上市市場融資維持率估算（當日暫估；資料日期：2026-12-28；自建計算備援）`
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
- 註記：上市市場維持率為當日暫估；TWSE 自建計算未成功（ReadTimeout: HTTPSConnectionPool(host='www.twse.com.tw', port=443): Read timed out. (read timeout=3.0)）；改用 Blave 同 T0 數值（2026-12-28）。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：快照優先：Worker bundle（資料日期 2026-12-28）為真相來源，已種入 futures-institutional、futures-institutional-oi、futures-price、options-day-call-put、options-institutional、options-key-levels，即時端點只補缺
- TAIFEX 註記：futures-price-after-hours 回傳資料日期 2026-12-28 與預期夜盤歸屬日 2026-12-29 不一致（假日前夜盤歸屬次一交易日，曆日/fetch-day 不是節次證明），視為上一節或歸屬日未公布，不採用，誠實缺失
- TAIFEX 註記：GEX 來源：Worker 快照 bundle（傍晚收集，資料日期 2026-12-28，快照優先）
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：選擇權 chain 來源：Worker 快照 bundle（資料日期 2026-12-28，快照優先）
- TAIFEX 註記：選擇權主到期 202612F4 已於 20261228 結算，換月至 202701（到期 2027-01-20），Call/Put Wall 與 Max Pain 以 chain OI 重算
- TAIFEX 註記：Gamma GEX 實際使用到期月份 202612W5（到期日 2026-12-30）與 Options Key Levels 主到期月份 202701 不同；GEX 數值應以實際使用到期月份為準；當日 Chain/Delta 無共同到期日，依最早未來共同到期日規則選用 202612W5；Key Levels 主到期月份仍獨立呈現
- TAIFEX 註記：主力到期月份已由 202612F4 換至 202701；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +17.1 | -98,632 | +716 | -1,207 | +8,101 | +659 | 避險／對沖 | 強避險 | twse-proxy／TAIFEX Proxy |
| 投信 | +23.4 | +98,317 | -300 | +0 | -13,347 | +0 | 避險／對沖 | 分歧 | twse-proxy／TAIFEX Proxy |
| 自營商 | -6.3 | -3,340 | -667 | +129 | +3,859 | +1,347 | 避險／對沖 | 趨勢偏空 | twse-proxy／TAIFEX Proxy |
