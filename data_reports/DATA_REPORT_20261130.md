# DATA_REPORT_20261130

- 報告日期：`2026-12-01`
- T0 交易日期：`2026-11-30`
- 首次資料產出時間：`2026-12-01 10:48:35`
- 本次更新開始時間：`2026-12-01 15:15:19`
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
| 加權指數 | 41,119.55 | 點 | twse-proxy |
| 開盤 | 39,904.07 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最高 | 41,208.27 | 點 | FinMind TaiwanStockPrice TAIEX |
| 最低 | 39,904.07 | 點 | FinMind TaiwanStockPrice TAIEX |
| 收盤 | 41,119.55 | 點 | twse-proxy |
| 漲跌點數 | 1,811.47 | 點 | twse-proxy |
| 漲跌幅 | +4.61 | % | twse-proxy |
| 成交金額 | 10,444.3 | 億元 | twse-proxy market_statistics |

### 2. 市場漲跌家數

#### 2.1 上市公司

**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 788 | twse-proxy |
| 下跌家數 | 235 | twse-proxy |
| 平盤家數 | 59 | twse-proxy |
| 漲停家數 | 84 | twse-proxy |
| 跌停家數 | 1 | twse-proxy |

#### 2.2 上櫃公司

**資料來源：** `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 693 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 下跌家數 | 138 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 平盤家數 | 45 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 漲停家數 | 85 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 跌停家數 | 0 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

### 3. 三大法人現貨買賣超

**資料來源：** `TWSE RWD BFI82U`

| 法人別 | 買賣超金額 | 單位 | 資料來源 |
|---|---|---|---|
| 外資 | +342.5 | 億元 | TWSE RWD BFI82U |
| 投信 | +124.4 | 億元 | TWSE RWD BFI82U |
| 自營商 | +69.9 | 億元 | TWSE RWD BFI82U |
| 三大法人合計 | +536.8 | 億元 | TWSE RWD BFI82U |

### 4. 融資融券

**資料來源：** 上市+上櫃 `HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)` (金額口徑)；維持率 `TWSE 上市自建估算（當日暫估；資料日期：2026-11-30；估值 1246 檔；4 檔採最近有效收盤價（價格日期 20261127 至 20261130）；Blave 同 T0 交叉驗證 168.1250%；差異 0.001 個百分點；門檻 <1.00 個百分點；PASS）`；官方無每日維持率序列

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 融資餘額 | 5,611.9 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資增減 | +10.1 | 億元 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券餘額 | 217,300 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融券增減 | 10,117 | 張 | HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整) |
| 融資維持率 | 168.13 | % | TWSE 上市自建估算（當日暫估；資料日期：2026-11-30；估值 1246 檔；4 檔採最近有效收盤價（價格日期 20261127 至 20261130）；Blave 同 T0 交叉驗證 168.1250%；差異 0.001 個百分點；門檻 <1.00 個百分點；PASS） |

### 5. 借券資料

**資料來源：** 各欄位依實際取得市場分別標示；借券賣出餘額／增減使用上市 TWSE TWT93U 與上櫃 TPEx S47，缺值市場不納入加總。

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 35,017,608 | 張 | TWSE TWT72U（SLBNLB；上市+上櫃） |

| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---|---|---|---|
| 借券賣出餘額 | 18,226,196.592 | 2,096,151.263 | 20,322,347.855 | 張 |
| 借券賣出增減 | -125,103.473 | -10,310.944 | -135,414.417 | 張 |

- 上市來源：TWSE TWT93U（上市）；增減來源：TWSE TWT93U（上市）
- 上櫃來源：TPEx S47（上櫃）；增減來源：TPEx S47（上櫃）
- 借券賣出餘額完整性：`complete`
- 借券賣出增減完整性：`complete`
- TWSE TWT93U（上市）：資料日期：`20261130`；最後預定更新：`23:30`；來源回報產製時間：`unavailable`；本次查詢時間：`2026-12-01T15:15:32+08:00`；狀態：`available_after_schedule`
- TPEx S47（上櫃）：資料日期：`20261130`；最後預定更新：`22:30`；來源回報產製時間：`unavailable`；本次查詢時間：`2026-12-01T15:15:33+08:00`；狀態：`available_after_schedule`

### 6. 市場成交結構

**資料來源：** 上市 `twse-proxy market_statistics`、上櫃 `漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`

| 項目 | 成交金額 | 單位 | 資料來源 |
|---|---|---|---|
| 上市成交金額 | 10,444.3 | 億元 | twse-proxy market_statistics |
| 上櫃成交金額 | 1,728.6 | 億元 | 漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |
| 上市櫃成交金額合計 | 12,173.0 | 億元 | twse-proxy market_statistics／漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php |

## 二、重要市場

### 1. 美股指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 7,344.73 | 47.24 | +0.65 | 2026-11-30 | 2026-12-01T07:15:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq Composite | ^IXIC | 24,479.21 | 349.71 | +1.45 | 2026-11-30 | 2026-12-01T07:15:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq 100 | ^NDX | 27,065.43 | 339.04 | +1.27 | 2026-11-30 | 2026-12-01T07:15:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Dow Jones | ^DJI | 50,823.73 | 48.79 | +0.10 | 2026-11-30 | 2026-12-01T07:15:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 費城半導體 SOX | ^SOX | 9,438.71 | 252.00 | +2.74 | 2026-11-30 | 2026-12-01T07:15:38+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| VIX | ^VIX | 21.96 | -1.85 | -7.77 | 2026-11-30 | 2026-12-01T07:15:38+00:00 | America/Chicago | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 2. 亞洲主要指數

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 日經225 | ^N225 | 60,355.85 | 285.10 | +0.47 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | Asia/Tokyo | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 韓國KOSPI | ^KS11 | 5,284.58 | 63.41 | +1.21 | 2026-12-01 | 2026-12-01T07:15:38+00:00 | Asia/Seoul | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 香港恆生 | ^HSI | 22,902.43 | 207.66 | +0.92 | 2026-11-30 | 2026-12-01T07:15:39+00:00 | Asia/Hong_Kong | Yahoo Finance Chart API daily-bar fallback（query2.finance.yahoo.com） |
| 上海綜合 | 000001.SS | 3,653.22 | -21.27 | -0.58 | 2026-12-01 | 2026-12-01T07:15:38+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 深圳成分 | 399001.SZ | 11,001.46 | -152.28 | -1.37 | 2026-12-01 | 2026-12-01T07:15:38+00:00 | Asia/Shanghai | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 3. 美股指數期貨

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P500期貨 | ES=F | 7,364.25 | 13.25 | +0.18 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Nasdaq100期貨 | NQ=F | 27,109.00 | 8.50 | +0.03 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 道瓊期貨 | YM=F | 50,921.00 | 70.00 | +0.14 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Russell2000期貨 | RTY=F | 2,759.30 | 5.90 | +0.21 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 4. 美國國債殖利率

**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)

| 項目 | API 資料欄位／識別 | 殖利率（%） | 日變化（百分點） | 資料日期 | 擷取時間（UTC） | 資料來源 |
|---|---|---|---|---|---|---|
| 美國 2 年期殖利率 | 2 Yr | 4.74 | 0.05 | 30-NOV-26 | 2026-12-01T07:16:01+00:00 | U.S. Treasury yield.xml（BC_2YEAR 備援） |
| 美國 10 年期殖利率 | 10 Yr | 4.92 | -0.01 | 2026-11-30 | 2026-12-01T07:16:01+00:00 | Yahoo Finance (備援) |
| 美國 20 年期殖利率 | 20 Yr | 5.35 | -0.01 | 30-NOV-26 | 2026-12-01T07:16:01+00:00 | U.S. Treasury yield.xml（BC_20YEAR 備援） |
| 美國 30 年期殖利率 | 30 Yr | 5.30 | -0.02 | 2026-11-30 | 2026-12-01T07:16:01+00:00 | Yahoo Finance (備援) |

### 5. 主要匯率

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)
- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。

| 項目 | Yahoo Finance 代號 | 最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| USD/TWD | TWD=X | 32.87 | 0.00 | +0.00 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| DXY美元指數 | DX-Y.NYB | 104.39 | 0.00 | +0.00 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/JPY | JPY=X | 159.91 | -0.00 | -0.00 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| USD/KRW | KRW=X | 1,326.09 | 0.00 | +0.00 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 6. 台灣相關ADR

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 台積電ADR | TSM | 365.37 | 12.03 | +3.40 | 2026-11-30 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 聯電ADR | UMC | 13.80 | 0.36 | +2.68 | 2026-11-30 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 日月光ADR | ASX | 33.27 | 1.93 | +6.16 | 2026-11-30 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 7. 原油黃金Bitcoin

**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)

| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| WTI原油期貨 | CL=F | 83.92 | 1.52 | +1.84 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| 黃金期貨 | GC=F | 3,675.80 | 10.00 | +0.27 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | America/New_York | Yahoo Finance Chart API（meta.regularMarketPrice） |
| Bitcoin | BTC-USD | 60,578.12 | 1,042.46 | +1.75 | 2026-12-01 | 2026-12-01T07:15:39+00:00 | UTC | Yahoo Finance Chart API（meta.regularMarketPrice） |

### 8. 重大經濟數據、央行事件與重大市場新聞

**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)

- 事件1：澎湖千萬發票冒領案 財政部強調平台未遭駭
  - 來源：Yahoo 台股；發布時間：2026-12-01T06:53:00Z；台北時間：2026-12-01 14:53
  - 摘要：澎湖3名男子涉嫌冒領統一發票獎金，已兌走19萬9,600元，另有2張各中1,000萬元的特別獎發票遭持往金融機構兌領，均未得逞。財政部今（1）日發布新聞稿說明，檢警透過科技偵查及資料比對，查出涉案人不當利用公開的中獎號碼及既有發票查詢功能，
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%BE%8E%E6%B9%96%E5%8D%83%E8%90%AC%E7%99%BC%E7%A5%A8%E5%86%92%E9%A0%98%E6%A1%88%E6%89%8B%E6%B3%95%E6%9B%9D%E5%85%89%EF%BC%81%E3%80%8C%E5%B9%B3%E5%8F%B0%E6%9C%AA%E9%81%AD%E9%A7%AD%E3%80%8D%E8%B2%A1%E6%94%BF%E9%83%A8%E9%82%84%E5%8E%9F%E7%9C%9F%E7%9B%B8-071248411.html
- 事件2：台股11月瀉4千點 0050強吸近3千億稱王
  - 來源：Yahoo 台股；發布時間：2026-12-01T06:04:10Z；台北時間：2026-12-01 14:04
  - 摘要：台股11月經歷劇烈震盪，單月跌幅超過9%，第四法人逢低承接力道強勁，資金湧入大型指數ETF，尤其以市值雙雄0050、00631L備受青睞，單月淨申購金額雙雙改寫歷史新高，0050更是狂吸近3000億資金，獨占市場鰲頭。
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A111%E6%9C%88%E7%8B%82%E7%80%894092%E9%BB%9E%EF%BC%810050%E9%80%86%E5%8B%A2%E5%90%B8%E9%87%91%E8%BF%913000%E5%84%84%E5%85%83-%E5%A5%AA%E8%B2%B7%E6%B0%A3%E6%9C%80%E6%97%BAetf-060410835.html
- 事件3：健康幣「滿千就能換」5通路折抵規則一次看
  - 來源：Yahoo 台股；發布時間：2026-12-01T06:48:19Z；台北時間：2026-12-01 14:48
  - 摘要：衛福部推動的「健康幣」政策在今年10月上路，年滿18歲且持有台灣健保卡的民眾，只要完成接種疫苗、癌症篩檢、成人預防保健等指定健康行為，就能累積健康幣，累積滿1000幣即可取得兌換資格，健康幣每筆自入帳日起算2年，今上午10點開放兌換，民眾可
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%81%A5%E5%BA%B7%E5%B9%A3%E9%96%8B%E6%94%BE%E5%85%8C%E6%8F%9B-%E8%BF%9130%E8%90%AC%E4%BA%BA%E9%81%94%E6%A8%99-5%E5%A4%A7%E9%80%9A%E8%B7%AF-%E5%84%AA%E6%83%A0qa-%E6%AC%A1%E7%9C%8B-064819805.html
- 事件4：4萬2大關得而復失 台股收漲420點
  - 來源：Yahoo 台股；發布時間：2026-12-01T05:51:02Z；台北時間：2026-12-01 13:51
  - 摘要：AI市場信心重振，台股今天（1日）延續反彈走勢、震盪走高，盤中最多上漲1171.65點，收復42000點大關。可惜尾盤台積電股價壓回，大盤漲幅收斂，終場集中市場指數上漲420.49點或1.02%，收在41540.04點，為連續第4個交易日收
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E8%82%A1%E6%BC%B2420%E9%BB%9E-4%E8%90%AC2%E5%A4%A7%E9%97%9C%E5%BE%97%E8%80%8C%E5%BE%A9%E5%A4%B1-%E5%8F%B0%E7%A9%8D%E9%9B%BB%E6%94%B6%E5%B9%B3%E7%9B%A4%E5%83%B92280%E5%85%83-054933973.html
- 事件5：台積電尾盤爆出172億賣單 分析師：外資逢高先落跑
  - 來源：Yahoo 台股；發布時間：2026-12-01T05:50:38Z；台北時間：2026-12-01 13:50
  - 摘要：受市場觀望輝達執行長黃仁勳赴美國國會出席聽證會影響，台積電（2330）今（1）日最後一盤更爆出7,568張賣單、成交金額約172億元急殺10元，收在2,280元平盤價，無緣站穩2,300元關卡。法人分析，受波段漲幅已近兩成及12月聽證會、聯
  - 原文連結：https://tw.stock.yahoo.com/news/%E5%8F%B0%E7%A9%8D%E9%9B%BB%E5%B0%BE%E7%9B%A4%E7%88%86172%E5%84%84%E5%85%83%E8%B3%A3%E5%96%AE%EF%BC%81%E6%80%A5%E6%AE%BA10%E5%85%83%E7%84%A1%E7%B7%A32300%E5%85%83%E9%97%9C%E5%8D%A1-%E5%88%86%E6%9E%90%E5%B8%AB%EF%BC%9A%E5%A4%96%E8%B3%87%E9%80%A2%E9%AB%98%E5%85%88%E8%90%BD%E8%B7%91-055023031.html
- 事件6：全民「普發現金2萬」卓榮泰強調須符合三項條件
  - 來源：Yahoo 台股；發布時間：2026-12-01T04:04:00Z；台北時間：2026-12-01 12:04
  - 摘要：立法院在選前三讀通過《全民共享經濟成果及穩定民生特別條例》，要求行政院執行「普發現金2萬元」。對於外界猜測可能會以「不副署」應對，行政院長卓榮泰今天（1日）受訪時表示，必須
  - 原文連結：https://tw.stock.yahoo.com/news/%E6%99%AE%E7%99%BC2%E8%90%AC-%E6%98%AF%E5%90%A6%E5%9F%B7%E8%A1%8C-%E5%8D%93%E6%A6%AE%E6%B3%B0-3%E9%A0%85%E6%A2%9D%E4%BB%B6-%E9%A0%88%E5%AF%A9%E6%85%8E%E6%AA%A2%E8%A6%96-040400150.html
- 事件7：Law firm that beat Trump's 'liberation day' tariffs weighs suit against new proposed duties
  - 來源：CNBC；發布時間：Mon, 30 Nov 2026 22:00:35 GMT；台北時間：2026-12-01 06:00
  - 摘要："We're looking seriously at a challenge" of Trump's new tariff plans, Liberty Justice Center Chairman and CEO Sara Albrecht told CNBC.
  - 原文連結：https://www.cnbc.com/2026/11/30/trump-tariffs-lawsuit-section-301.html
- 事件8：Agencies announce dollar thresholds for applicability of truth in lending and consumer leasing rules for consumer credit and lease transactions
  - 來源：Federal Reserve；發布時間：Wed, 25 Nov 2026 20:00:00 GMT；台北時間：2026-11-26 04:00
  - 摘要：Agencies announce dollar thresholds for applicability of truth in lending and consumer leasing rules for consumer credit and lease transactions
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261125b.htm
- 事件9：Agencies announce dollar thresholds for smaller loan exemption from appraisal requirements for higher-priced mortgage loans
  - 來源：Federal Reserve；發布時間：Wed, 25 Nov 2026 20:00:00 GMT；台北時間：2026-11-26 04:00
  - 摘要：Agencies announce dollar thresholds for smaller loan exemption from appraisal requirements for higher-priced mortgage loans
  - 原文連結：https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261125a.htm
- 事件10：Black Friday sales point to a strong holiday season for our favorite retail stocks
  - 來源：CNBC；發布時間：Mon, 30 Nov 2026 20:53:28 GMT；台北時間：2026-12-01 04:53
  - 摘要：Shoppers turned out in force on Friday, a promising sign for retailers heading into the year's most important sales stretch.
  - 原文連結：https://www.cnbc.com/investingclub/2026/11/30/black-friday-sales-point-to-strong-holiday-season-for-top-retail-stocks.html
- 事件11：U.S. crude oil posts biggest monthly loss since March 2020
  - 來源：CNBC；發布時間：Mon, 30 Nov 2026 20:13:09 GMT；台北時間：2026-12-01 04:13
  - 摘要：Brent and WTI are on track to fall sharply in November, ending a four-month run of monthly gains.
  - 原文連結：https://www.cnbc.com/2026/11/30/oil-prices-brent-wti-opec-iran-war.html
- 事件12：Will stocks go up in December? What history shows for the Dow, S&P 500 and Nasdaq.
  - 來源：MarketWatch；發布時間：Mon, 30 Nov 2026 22:29:00 GMT；台北時間：2026-12-01 06:29
  - 摘要：December is typically a good month for stocks, but the S&amp;P 500 has declined that last two Decembers &#x2014; it has never fallen for the month in 
  - 原文連結：https://www.marketwatch.com/story/will-stocks-go-up-in-december-what-history-shows-for-the-dow-s-p-500-and-nasdaq-2dd8622a?mod=mw_rss_topstories


## 三、期貨

**資料來源：**
1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/
2. TAIFEX Open API — https://openapi.taifex.com.tw/

近月契約月份：202612 (日盤成交量最大者)；交易日期：2026-11-30

### 1．台指期近月日盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 41,297 | 點 | TAIFEX Proxy |
| 最高價 | 42,343 | 點 | TAIFEX Proxy |
| 最低價 | 40,965 | 點 | TAIFEX Proxy |
| 收盤價 | 41,542 | 點 | TAIFEX Proxy |
| 漲跌點數 | +292 | 點 | TAIFEX Proxy |
| 漲跌幅 | +0.71 | % | TAIFEX Proxy |
| 成交量 | 65,333 | 口 | TAIFEX Proxy |
| 日盤高點及低點 | 42,343 / 40,965 | 點 | TAIFEX Proxy |

### 2．台指期近月夜盤行情

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 開盤價 | 41,305 | 點 | TAIFEX Proxy |
| 最高價 | 41,489 | 點 | TAIFEX Proxy |
| 最低價 | 40,906 | 點 | TAIFEX Proxy |
| 收盤價 | 41,130 | 點 | TAIFEX Proxy |
| 漲跌點數 | -120 | 點 | TAIFEX Proxy |
| 漲跌幅 | -0.29 | % | TAIFEX Proxy |
| 成交量 | 37,007 | 口 | TAIFEX Proxy |
| 夜盤高點及低點 | 41,489 / 40,906 | 點 | TAIFEX Proxy |

### 3．法人台指期多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資多方 OI | 8,387 | TAIFEX Proxy |
| 外資空方 OI | 118,370 | TAIFEX Proxy |
| 外資多空淨 OI | -109,983 | TAIFEX Proxy |
| 投信多方 OI | 109,232 | TAIFEX Proxy |
| 投信空方 OI | 3,072 | TAIFEX Proxy |
| 投信多空淨 OI | +106,160 | TAIFEX Proxy |
| 自營商多方 OI | 2,262 | TAIFEX Proxy |
| 自營商空方 OI | 6,209 | TAIFEX Proxy |
| 自營商多空淨 OI | -3,947 | TAIFEX Proxy |
| 三大法人合計多方 OI | 119,881 | TAIFEX Proxy |
| 三大法人合計空方 OI | 127,651 | TAIFEX Proxy |
| 三大法人合計多空淨 OI | -7,770 | TAIFEX Proxy |
| 外資多空淨 OI 變化 | -2,480 | TAIFEX Proxy |
| 投信多空淨 OI 變化 | +1,805 | TAIFEX Proxy |
| 自營商多空淨 OI 變化 | -381 | TAIFEX Proxy |

### 4．前十大交易人多空未平倉部位

**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 113,572 | TAIFEX Proxy |
| 前十大交易人空方 OI | 95,201 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +18,371 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-11-27→2026-11-30) | +4,897 | TAIFEX Proxy snapshots (2026-11-27) |
- 資料日期：2026-11-30 (TypeOfTraders=0 全部交易人；契約月份 202612)

### 5．日盤、夜盤法人交易資料

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 外資日盤多單交易量 | 68,310 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資日盤空單交易量 | 70,764 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資日盤多空淨交易量 | -2,454 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 外資夜盤多單交易量 | 20,944 | 口 | TAIFEX Proxy |
| 外資夜盤空單交易量 | 23,131 | 口 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -2,187 | 口 | TAIFEX Proxy |
| 外資日盤／夜盤交易量變化 | -267 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信日盤多空淨交易量 | +1,805 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信夜盤多空淨交易量 | +0 | 口 | TAIFEX Proxy |
| 投信日盤／夜盤交易量變化 | +1,805 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商日盤多空淨交易量 | -386 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商夜盤多空淨交易量 | +515 | 口 | TAIFEX Proxy |
| 自營商日盤／夜盤交易量變化 | -901 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人日盤多空淨交易量 | -1,035 | 口 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人夜盤多空淨交易量 | -1,672 | 口 | TAIFEX Proxy |
| 法人日盤交易金額淨額 | -87.9 | 億元 | 沿用前版（原來源：TAIFEX Proxy） |
| 法人夜盤交易金額淨額 | -137.8 | 億元 | TAIFEX Proxy |

### 6．期貨與現貨關係

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 台指期近月價格 | 41,542 | TAIFEX Proxy |
| 加權指數價格 | 41,119.55 | twse-proxy |
| 台指期與加權指數價差 | +422.45 | TAIFEX Proxy／twse-proxy |
| 價差百分比 | +1.03 | TAIFEX Proxy／twse-proxy |
| 日盤基差 | +422.45 | TAIFEX Proxy／twse-proxy |
| 夜盤價格相對日盤收盤的變化 | -412 | TAIFEX Proxy |

### 7．日盤、夜盤與籌碼變化對照

#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)

| 項目 | 日盤 | 夜盤 | 變化 (日-夜) | 資料來源 |
|---|---|---|---|---|
| 收盤價 | 41,542 | 41,130 | +412 | TAIFEX Proxy |
| 成交量 | 65,333 | 37,007 | +28,326 | TAIFEX Proxy |
- 台指期總 OI 前日變化：-1,056（來源：TAIFEX Proxy）


#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)

| 法人 | 交易量 |  |  |  |  |  |  | 未平倉量 |  |  |  | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | **日盤多單** | **日盤空單** | **日盤淨** | **夜盤多單** | **夜盤空單** | **夜盤淨** | **淨變化 (日-夜)** | **OI多方** | **OI空方** | **OI淨** | **OI前日變化** |  |
| 外資 | 68,310 | 70,764 | -2,454 | 20,944 | 23,131 | -2,187 | -267 | 8,387 | 118,370 | -109,983 | -2,480 | 沿用前版（原來源：TAIFEX Proxy） |
| 投信 | 2,280 | 475 | +1,805 | 0 | 0 | +0 | +1,805 | 109,232 | 3,072 | +106,160 | +1,805 | 沿用前版（原來源：TAIFEX Proxy） |
| 自營商 | 5,424 | 5,810 | -386 | 826 | 311 | +515 | -901 | 2,262 | 6,209 | -3,947 | -381 | 沿用前版（原來源：TAIFEX Proxy） |
| 三大法人合計 | 76,014 | 77,049 | -1,035 | 21,770 | 23,442 | -1,672 | +637 | 119,881 | 127,651 | -7,770 | -1,056 | 沿用前版（原來源：TAIFEX Proxy） |

#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 113,572 | TAIFEX Proxy |
| 前十大交易人空方 OI | 95,201 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +18,371 | TAIFEX Proxy |
| 前十大交易人多空淨 OI 變化 (2026-11-27→2026-11-30) | +4,897 | TAIFEX Proxy snapshots (2026-11-27) |

#### 7.4 夜盤劇本分類 (規則對應：夜盤漲跌 × 外資夜盤偏多空)

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 夜盤成交量占比 (夜盤量／(夜盤量＋日盤量)) | 36.16% | TAIFEX Proxy |
| 夜盤漲跌點數 | -120 | TAIFEX Proxy |
| 外資夜盤多空淨交易量 | -2,187 | TAIFEX Proxy |
| 劇本分類 | 劇本三 | 規則對應 |
| 劇本條件 | 夜盤下跌＋外資偏空 | 規則對應 |
| 劇本特徵 | 開低、續跌機率高 | 規則對應 |

## 四、選擇權

**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`

### 1．選擇權交易日期、到期日與報告產製時間

| 項目 | 數值 | 資料來源 |
|---|---|---|
| 交易日期 | 2026-11-30 | TAIFEX Proxy |
| 到期月份／到期日 | 202612W1 | TAIFEX Proxy |
| 本次報告產製時間 | 2026-12-01 15:15:19 | 本機 |
| 日盤／夜盤標記 | 日盤收盤後資料 | TAIFEX Proxy |

### 2．Call 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call 總成交量 | 110,340 | TAIFEX Proxy |
| Call 總未平倉量 OI | 56,755 | TAIFEX Proxy |
| Call OI 增減（共同合約） (2026-11-27→2026-11-30) | +26,261 | TAIFEX Proxy snapshot bundle (2026-11-27→2026-11-30) |

### 3．Put 總成交量、OI、OI 增減

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put 總成交量 | 107,961 | TAIFEX Proxy |
| Put 總未平倉量 OI | 33,925 | TAIFEX Proxy |
| Put OI 增減（共同合約） (2026-11-27→2026-11-30) | +25,203 | TAIFEX Proxy snapshot bundle (2026-11-27→2026-11-30) |

### 4．Call／Put 比例與變化

| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例 | 1.02 | 倍 | TAIFEX Proxy |
| Call／Put 未平倉量比例 | 1.67 | 倍 | TAIFEX Proxy |
| Put／Call Ratio | 0.60 | 倍 | TAIFEX Proxy |
| Call／Put 成交量比例變化 (2026-11-27→2026-11-30) | 15.49 | 百分點（pp） | TAIFEX Proxy |
| Call／Put OI 比例變化 (2026-11-27→2026-11-30) | 13.77 | 百分點（pp） | TAIFEX Proxy |
**資料來源：** 比例 `TAIFEX Proxy chain`；變化 `TAIFEX Proxy PutCallRatio`

### 5．外資 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 外資 Call日買 | 36,182 | TAIFEX Proxy |
| 外資 Call日賣 | 36,678 | TAIFEX Proxy |
| 外資 Call日淨 | -496 | TAIFEX Proxy |
| 外資 Put日買 | 52,112 | TAIFEX Proxy |
| 外資 Put日賣 | 52,686 | TAIFEX Proxy |
| 外資 Put日淨 | -574 | TAIFEX Proxy |
| 外資 Call夜買 | 10,669 | TAIFEX Proxy |
| 外資 Call夜賣 | 11,376 | TAIFEX Proxy |
| 外資 Call夜淨 | -707 | TAIFEX Proxy |
| 外資 Put夜買 | 17,507 | TAIFEX Proxy |
| 外資 Put夜賣 | 17,523 | TAIFEX Proxy |
| 外資 Put夜淨 | -16 | TAIFEX Proxy |
| 外資 日盤淨總量 | +78 | TAIFEX Proxy |
| 外資 Call日夜淨增減 (日－夜) | +211 | TAIFEX Proxy |
| 外資 Put日夜淨增減 (日－夜) | -558 | TAIFEX Proxy |

### 6．自營商 Call／Put 部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 自營商 Call日買 | 40,064 | TAIFEX Proxy |
| 自營商 Call日賣 | 42,002 | TAIFEX Proxy |
| 自營商 Call日淨 | -1,938 | TAIFEX Proxy |
| 自營商 Put日買 | 46,702 | TAIFEX Proxy |
| 自營商 Put日賣 | 53,983 | TAIFEX Proxy |
| 自營商 Put日淨 | -7,281 | TAIFEX Proxy |
| 自營商 Call夜買 | 9,396 | TAIFEX Proxy |
| 自營商 Call夜賣 | 11,908 | TAIFEX Proxy |
| 自營商 Call夜淨 | -2,512 | TAIFEX Proxy |
| 自營商 Put夜買 | 10,435 | TAIFEX Proxy |
| 自營商 Put夜賣 | 11,100 | TAIFEX Proxy |
| 自營商 Put夜淨 | -665 | TAIFEX Proxy |
| 自營商 日盤淨總量 | +5,343 | TAIFEX Proxy |
| 自營商 Call日夜淨增減 (日－夜) | +574 | TAIFEX Proxy |
| 自營商 Put日夜淨增減 (日－夜) | -6,616 | TAIFEX Proxy |

### 7．主要 Call OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Call OI 第1大履約價 | 44,300 | 13,971 | TAIFEX Proxy |
| Call OI 第2大履約價 | 38,800 | 3,620 | TAIFEX Proxy |
| Call OI 第3大履約價 | 38,700 | 3,613 | TAIFEX Proxy |
| Call OI 最大履約價 | 44,300 | 13,971 | TAIFEX Proxy |

#### Call OI 分布明細 Top10 (機器可讀，到期月份 202612W1)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| C1 | 44,300 | 13,971 | 24.62% | TAIFEX Proxy |
| C2 | 38,800 | 3,620 | 6.38% | TAIFEX Proxy |
| C3 | 38,700 | 3,613 | 6.37% | TAIFEX Proxy |
| C4 | 38,900 | 3,607 | 6.36% | TAIFEX Proxy |
| C5 | 37,700 | 3,502 | 6.17% | TAIFEX Proxy |
| C6 | 44,000 | 1,713 | 3.02% | TAIFEX Proxy |
| C7 | 43,000 | 1,701 | 3.0% | TAIFEX Proxy |
| C8 | 39,200 | 1,536 | 2.71% | TAIFEX Proxy |
| C9 | 39,100 | 1,528 | 2.69% | TAIFEX Proxy |
| C10 | 37,800 | 1,402 | 2.47% | TAIFEX Proxy |


### 8．主要 Put OI 集中區

| 項目 | 履約價 | OI | 資料來源 |
|---|---|---|---|
| Put OI 第1大履約價 | 32,400 | 2,679 | TAIFEX Proxy |
| Put OI 第2大履約價 | 38,000 | 1,834 | TAIFEX Proxy |
| Put OI 第3大履約價 | 36,000 | 1,750 | TAIFEX Proxy |
| Put OI 最大履約價 | 32,400 | 2,679 | TAIFEX Proxy |

#### Put OI 分布明細 Top10 (機器可讀，到期月份 202612W1)

| # | 履約價 | OI | 佔比 | 資料來源 |
|---|---|---|---|---|
| P1 | 32,400 | 2,679 | 7.9% | TAIFEX Proxy |
| P2 | 38,000 | 1,834 | 5.41% | TAIFEX Proxy |
| P3 | 36,000 | 1,750 | 5.16% | TAIFEX Proxy |
| P4 | 39,000 | 1,524 | 4.49% | TAIFEX Proxy |
| P5 | 38,500 | 1,411 | 4.16% | TAIFEX Proxy |
| P6 | 37,000 | 1,395 | 4.11% | TAIFEX Proxy |
| P7 | 35,000 | 1,164 | 3.43% | TAIFEX Proxy |
| P8 | 37,500 | 983 | 2.9% | TAIFEX Proxy |
| P9 | 40,000 | 810 | 2.39% | TAIFEX Proxy |
| P10 | 33,000 | 694 | 2.05% | TAIFEX Proxy |


### 9．Call OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Call OI 增加最多的履約價（共同合約） | 44,300 (+13,189) | TAIFEX Proxy snapshot bundle (2026-11-27→2026-11-30) |
| Call OI 減少最多的履約價（共同合約） | 37,950 (-9) | TAIFEX Proxy snapshot bundle (2026-11-27→2026-11-30) |

### 10．Put OI 增減集中區

| 項目 | 履約價 (增減口數) | 資料來源 |
|---|---|---|
| Put OI 增加最多的履約價（共同合約） | 38,000 (+1,438) | TAIFEX Proxy snapshot bundle (2026-11-27→2026-11-30) |
| Put OI 減少最多的履約價（共同合約） | 39,650 (-37) | TAIFEX Proxy snapshot bundle (2026-11-27→2026-11-30) |

### 11．Call Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Call Wall 價位 | 44,300 | TAIFEX Proxy |
| 對應到期月份 | 202612W1 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-11-27→2026-11-30) | +5,500 | TAIFEX Proxy snapshots (2026-11-27) |

### 12．Put Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Put Wall 價位 | 32,400 | TAIFEX Proxy |
| 對應到期月份 | 202612W1 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-11-27→2026-11-30) | +0 | TAIFEX Proxy snapshots (2026-11-27) |

### 13．Gamma Wall

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Wall 價位 | 38,900.00 | options-gamma-levels |
| Gamma Wall 來源到期月份 | 202612W1 | options-gamma-levels |
| Gamma Wall 來源到期日 | 2026-12-02 | options-gamma-levels |
| GEX 實際使用到期月份 | 202612W1 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-02 | options-gamma-levels（GEX 實際使用） |
| Options Key Levels 主到期月份 | 202612W1 | TAIFEX Proxy |
| Gamma Wall 資料日期 | 2026-11-30 | TAIFEX Proxy (options-gamma-levels) |

### 14．Gamma Flip

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位） | options-gamma-levels |
| Gamma Flip 價位 | 37,424.01 | options-gamma-levels |
| Gamma Flip 來源到期月份 | 202612W1 | options-gamma-levels |
| Gamma Flip 來源到期日 | 2026-12-02 | options-gamma-levels |
| Gamma Flip 資料日期 | 2026-11-30 | TAIFEX Proxy (options-gamma-levels) |
| GEX 實際使用到期月份 | 202612W1 | options-gamma-levels（GEX 實際使用） |
| GEX 實際到期日 | 2026-12-02 | options-gamma-levels（GEX 實際使用） |
| GEX 資料日期 | 2026-11-30 | TAIFEX Proxy (options-gamma-levels) |
| 主到期月份（Key Levels） | 202612W1 | TAIFEX Proxy |
| 原始 Call OI（選定到期日全部有效 Chain 合約） | 56,755 | options-gamma-levels（GEX 到期日） |
| 模型納入 Call OI（通過 GEX 計算條件） | 56,755 | TAIFEX Gamma model（逐履約價） |
| 原始 Put OI（選定到期日全部有效 Chain 合約） | 33,925 | options-gamma-levels（GEX 到期日） |
| 模型納入 Put OI（通過 GEX 計算條件） | 33,924 | TAIFEX Gamma model（逐履約價） |
- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。

**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**
- 搜尋標的區間：37,007.60～45,231.51
- 搜尋步長／計算次數：10.00／43
- 起點／終點 Net GEX：-330,221,261.22／2,929,840.77
- 搜尋區間最低／最高 Net GEX：-330,221,261.22／2,929,840.77
- 正負號交叉次數：1
- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。

**GEX 到期日配對診斷（原始候選清單）**
```json
{"requested_date":"2026-11-30","chain_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02"},{"contract_month":"202612F1","expiry":"2026-12-04"},{"contract_month":"202612W2","expiry":"2026-12-09"},{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02"},{"contract_month":"202612F1","expiry":"2026-12-04"},{"contract_month":"202612W2","expiry":"2026-12-09"},{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02","delta_contract_month":"202612W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F1","expiry":"2026-12-04","delta_contract_month":"202612F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W2","expiry":"2026-12-09","delta_contract_month":"202612W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02","delta_contract_month":"202612W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F1","expiry":"2026-12-04","delta_contract_month":"202612F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W2","expiry":"2026-12-09","delta_contract_month":"202612W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02","delta_contract_month":"202612W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F1","expiry":"2026-12-04","delta_contract_month":"202612F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W2","expiry":"2026-12-09","delta_contract_month":"202612W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W1","expiry":"2026-12-02","chain_rows":368,"delta_rows":368},{"contract_month":"202612F1","expiry":"2026-12-04","chain_rows":364,"delta_rows":364},{"contract_month":"202612W2","expiry":"2026-12-09","chain_rows":286,"delta_rows":286},{"contract_month":"202612F2","expiry":"2026-12-11","chain_rows":214,"delta_rows":214},{"contract_month":"202612","expiry":"2026-12-16","chain_rows":592,"delta_rows":592},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":316,"delta_rows":316},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612W1","expiry":"2026-12-02","delta_contract_month":"202612W1","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"}
```

**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**
- 搜尋標的區間：34,951.62～47,287.48
- 搜尋步長／計算次數：10.00／1235
- 起點／終點 Net GEX：-1,236,174,432.74／650,461,776.83
- 搜尋區間最低／最高 Net GEX：-1,236,174,432.74／6,682,464,420.56
- 正負號交叉次數：1
- 擴大區間診斷 Flip：37,424.01

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | 2,862,822,017.19 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| Gross GEX（標的變動 1%） | 6,170,715,069.05 NT$ | TAIFEX Gamma model；NT$／標的變動 1% |
| 模型品質 | usable | Black-Scholes Gamma using TAIFEX settlement-implied volatility |
| 部位正負號假設 | Call 正／Put 負為模型假設；Aggregate OI 不揭露 Dealer 實際淨部位，此值不可視為實際 Dealer GEX | 模型限制；非 TAIFEX 公布的 Dealer 部位 |
| 履約價資料筆數 | 184 | 資料日期：2026-11-30 |
| 正 Net GEX 最大履約價 | 38,900 | 依 Net GEX 排序 |
| 負 Net GEX 最低履約價 | 39,000 | 依 Net GEX 排序 |
- 正 Net GEX Top 5：38,900（280,945,560.07 NT$）、38,800（252,565,855.70 NT$）、44,300（247,158,424.31 NT$）、38,700（242,070,630.28 NT$）、42,000（207,217,681.76 NT$）
- 負 Net GEX Top 5：39,000（-105,317,925.34 NT$）、38,500（-72,236,226.96 NT$）、40,000（-64,381,475.48 NT$）、38,000（-59,673,278.44 NT$）、39,500（-46,439,660.42 NT$）

#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）

```json
{"date":"2026-11-30","gex_date":"2026-11-30","flip_source":"options-gamma-levels","flip_date":"2026-11-30","underlying":41119.55,"unit":"NTD per 1% underlying move","model":"Black-Scholes Gamma using TAIFEX settlement-implied volatility","quality":"usable","net_gex_1pct":2862822017.1871543,"gross_gex_1pct":6170715069.051872,"gamma_diagnostics":{"chain_rows":368,"delta_rows":368,"matched_strike_keys":368,"positive_oi_settlement_eligible":297,"invalid_oi":71,"invalid_settlement":0,"below_intrinsic":1,"iv_failed":0,"iv_out_of_range":0,"gamma_failed":0,"modeled_contracts":296},"formal_flip_diagnostics":{"search_lower_underlying":37007.595,"search_upper_underlying":45231.505000000005,"step":10,"evaluations":43,"start_net_gex_1pct":-330221261.2224251,"end_net_gex_1pct":2929840.7650146806,"min_net_gex_1pct":-330221261.2224251,"max_net_gex_1pct":2929840.7650146806,"zero_crossings":1,"found":true},"formal_wide_range_flip":{"lower_underlying":37421.6175,"upper_underlying":37431.6175,"estimated_underlying":37424.00637175285,"lower_net_gex_1pct":-1950864.3046922237,"upper_net_gex_1pct":6215602.992546993},"formal_wide_range_flip_diagnostics":{"search_lower_underlying":34951.6175,"search_upper_underlying":47287.4825,"reference_underlying":41119.55,"step":10,"evaluations":1235,"start_net_gex_1pct":-1236174432.736444,"end_net_gex_1pct":650461776.8315775,"min_net_gex_1pct":-1236174432.736444,"max_net_gex_1pct":6682464420.563285,"zero_crossings":1,"found":true,"selected_crossing_distance":3695.5436282471564},"flip_diagnostics":{"search_lower_underlying":37007.595,"search_upper_underlying":45231.505000000005,"step":10,"evaluations":43,"start_net_gex_1pct":-330221261.2224251,"end_net_gex_1pct":2929840.7650146806,"min_net_gex_1pct":-330221261.2224251,"max_net_gex_1pct":2929840.7650146806,"zero_crossings":1,"found":true},"flip_diagnostics_source":"options-gamma-levels","proxy_expiry_selection_diagnostics":null,"wall_proxy_expiry_selection_diagnostics":null,"wide_range_flip":{"lower_underlying":37421.6175,"upper_underlying":37431.6175,"estimated_underlying":37424.00637175285,"lower_net_gex_1pct":-1950864.3046922237,"upper_net_gex_1pct":6215602.992546993},"wide_range_flip_diagnostics":{"search_lower_underlying":34951.6175,"search_upper_underlying":47287.4825,"reference_underlying":41119.55,"step":10,"evaluations":1235,"start_net_gex_1pct":-1236174432.736444,"end_net_gex_1pct":650461776.8315775,"min_net_gex_1pct":-1236174432.736444,"max_net_gex_1pct":6682464420.563285,"zero_crossings":1,"found":true,"selected_crossing_distance":3695.5436282471564},"expiry_selection_diagnostics":{"requested_date":"2026-11-30","chain_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02"},{"contract_month":"202612F1","expiry":"2026-12-04"},{"contract_month":"202612W2","expiry":"2026-12-09"},{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"delta_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02"},{"contract_month":"202612F1","expiry":"2026-12-04"},{"contract_month":"202612W2","expiry":"2026-12-09"},{"contract_month":"202612F2","expiry":"2026-12-11"},{"contract_month":"202612","expiry":"2026-12-16"},{"contract_month":"202701","expiry":"2027-01-20"},{"contract_month":"202702","expiry":"2027-02-17"},{"contract_month":"202703","expiry":"2027-03-17"},{"contract_month":"202706","expiry":"2027-06-16"}],"common_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02","delta_contract_month":"202612W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F1","expiry":"2026-12-04","delta_contract_month":"202612F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W2","expiry":"2026-12-09","delta_contract_month":"202612W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"same_day_common_expiries":[],"future_common_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02","delta_contract_month":"202612W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F1","expiry":"2026-12-04","delta_contract_month":"202612F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W2","expiry":"2026-12-09","delta_contract_month":"202612W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_exact_common_expiries":[{"contract_month":"202612W1","expiry":"2026-12-02","delta_contract_month":"202612W1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F1","expiry":"2026-12-04","delta_contract_month":"202612F1","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612W2","expiry":"2026-12-09","delta_contract_month":"202612W2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612F2","expiry":"2026-12-11","delta_contract_month":"202612F2","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202612","expiry":"2026-12-16","delta_contract_month":"202612","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202701","expiry":"2027-01-20","delta_contract_month":"202701","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202702","expiry":"2027-02-17","delta_contract_month":"202702","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202703","expiry":"2027-03-17","delta_contract_month":"202703","match_type":"exact_contract_month_and_expiry"},{"contract_month":"202706","expiry":"2027-06-16","delta_contract_month":"202706","match_type":"exact_contract_month_and_expiry"}],"future_date_fallback_common_expiries":[],"per_expiry_row_counts":[{"contract_month":"202612W1","expiry":"2026-12-02","chain_rows":368,"delta_rows":368},{"contract_month":"202612F1","expiry":"2026-12-04","chain_rows":364,"delta_rows":364},{"contract_month":"202612W2","expiry":"2026-12-09","chain_rows":286,"delta_rows":286},{"contract_month":"202612F2","expiry":"2026-12-11","chain_rows":214,"delta_rows":214},{"contract_month":"202612","expiry":"2026-12-16","chain_rows":592,"delta_rows":592},{"contract_month":"202701","expiry":"2027-01-20","chain_rows":472,"delta_rows":472},{"contract_month":"202702","expiry":"2027-02-17","chain_rows":316,"delta_rows":316},{"contract_month":"202703","expiry":"2027-03-17","chain_rows":312,"delta_rows":312},{"contract_month":"202706","expiry":"2027-06-16","chain_rows":312,"delta_rows":312}],"selected":{"contract_month":"202612W1","expiry":"2026-12-02","delta_contract_month":"202612W1","match_type":"exact_contract_month_and_expiry"},"selection_reason":"earliest_future_exact_common_expiry"},"levels":[{"strike":32400.0,"call_gex_1pct":0.0,"put_gex_1pct":-796589.6557082561,"net_gex_1pct":-796589.6557082561,"gross_gex_1pct":796589.6557082561,"call_oi":0,"put_oi":2679},{"strike":32500.0,"call_gex_1pct":0.0,"put_gex_1pct":-77595.71926469124,"net_gex_1pct":-77595.71926469124,"gross_gex_1pct":77595.71926469124,"call_oi":0,"put_oi":255},{"strike":32600.0,"call_gex_1pct":0.0,"put_gex_1pct":-107149.1385090163,"net_gex_1pct":-107149.1385090163,"gross_gex_1pct":107149.1385090163,"call_oi":0,"put_oi":344},{"strike":32700.0,"call_gex_1pct":0.0,"put_gex_1pct":-48792.573196326666,"net_gex_1pct":-48792.573196326666,"gross_gex_1pct":48792.573196326666,"call_oi":0,"put_oi":153},{"strike":32800.0,"call_gex_1pct":0.0,"put_gex_1pct":-53559.9339868382,"net_gex_1pct":-53559.9339868382,"gross_gex_1pct":53559.9339868382,"call_oi":0,"put_oi":164},{"strike":32900.0,"call_gex_1pct":0.0,"put_gex_1pct":-88650.3253887256,"net_gex_1pct":-88650.3253887256,"gross_gex_1pct":88650.3253887256,"call_oi":0,"put_oi":265},{"strike":33000.0,"call_gex_1pct":0.0,"put_gex_1pct":-237869.75060443953,"net_gex_1pct":-237869.75060443953,"gross_gex_1pct":237869.75060443953,"call_oi":0,"put_oi":694},{"strike":33100.0,"call_gex_1pct":0.0,"put_gex_1pct":-170027.07699484806,"net_gex_1pct":-170027.07699484806,"gross_gex_1pct":170027.07699484806,"call_oi":0,"put_oi":359},{"strike":33200.0,"call_gex_1pct":0.0,"put_gex_1pct":-268929.26668980747,"net_gex_1pct":-268929.26668980747,"gross_gex_1pct":268929.26668980747,"call_oi":0,"put_oi":554},{"strike":33300.0,"call_gex_1pct":0.0,"put_gex_1pct":-252322.19292332602,"net_gex_1pct":-252322.19292332602,"gross_gex_1pct":252322.19292332602,"call_oi":0,"put_oi":507},{"strike":33400.0,"call_gex_1pct":0.0,"put_gex_1pct":-150293.3970324457,"net_gex_1pct":-150293.3970324457,"gross_gex_1pct":150293.3970324457,"call_oi":0,"put_oi":239},{"strike":33500.0,"call_gex_1pct":0.0,"put_gex_1pct":-399245.3557623079,"net_gex_1pct":-399245.3557623079,"gross_gex_1pct":399245.3557623079,"call_oi":0,"put_oi":619},{"strike":33600.0,"call_gex_1pct":0.0,"put_gex_1pct":-107154.07694091392,"net_gex_1pct":-107154.07694091392,"gross_gex_1pct":107154.07694091392,"call_oi":0,"put_oi":138},{"strike":33700.0,"call_gex_1pct":0.0,"put_gex_1pct":-39042.72513695933,"net_gex_1pct":-39042.72513695933,"gross_gex_1pct":39042.72513695933,"call_oi":0,"put_oi":49},{"strike":33800.0,"call_gex_1pct":0.0,"put_gex_1pct":-65430.12261670828,"net_gex_1pct":-65430.12261670828,"gross_gex_1pct":65430.12261670828,"call_oi":0,"put_oi":80},{"strike":33900.0,"call_gex_1pct":0.0,"put_gex_1pct":-67845.10791591101,"net_gex_1pct":-67845.10791591101,"gross_gex_1pct":67845.10791591101,"call_oi":0,"put_oi":71},{"strike":34000.0,"call_gex_1pct":0.0,"put_gex_1pct":-825712.3102321452,"net_gex_1pct":-825712.3102321452,"gross_gex_1pct":825712.3102321452,"call_oi":0,"put_oi":688},{"strike":34100.0,"call_gex_1pct":0.0,"put_gex_1pct":-39449.46849690283,"net_gex_1pct":-39449.46849690283,"gross_gex_1pct":39449.46849690283,"call_oi":0,"put_oi":32},{"strike":34200.0,"call_gex_1pct":0.0,"put_gex_1pct":-74203.12163898678,"net_gex_1pct":-74203.12163898678,"gross_gex_1pct":74203.12163898678,"call_oi":0,"put_oi":54},{"strike":34300.0,"call_gex_1pct":0.0,"put_gex_1pct":-98683.5906413055,"net_gex_1pct":-98683.5906413055,"gross_gex_1pct":98683.5906413055,"call_oi":0,"put_oi":65},{"strike":34400.0,"call_gex_1pct":0.0,"put_gex_1pct":-156087.49817371523,"net_gex_1pct":-156087.49817371523,"gross_gex_1pct":156087.49817371523,"call_oi":0,"put_oi":100},{"strike":34500.0,"call_gex_1pct":0.0,"put_gex_1pct":-447075.3751250081,"net_gex_1pct":-447075.3751250081,"gross_gex_1pct":447075.3751250081,"call_oi":0,"put_oi":261},{"strike":34600.0,"call_gex_1pct":0.0,"put_gex_1pct":-147938.0501611739,"net_gex_1pct":-147938.0501611739,"gross_gex_1pct":147938.0501611739,"call_oi":0,"put_oi":75},{"strike":34700.0,"call_gex_1pct":0.0,"put_gex_1pct":-68255.95160988814,"net_gex_1pct":-68255.95160988814,"gross_gex_1pct":68255.95160988814,"call_oi":0,"put_oi":32},{"strike":34800.0,"call_gex_1pct":0.0,"put_gex_1pct":-124137.2158101506,"net_gex_1pct":-124137.2158101506,"gross_gex_1pct":124137.2158101506,"call_oi":0,"put_oi":54},{"strike":34900.0,"call_gex_1pct":0.0,"put_gex_1pct":-148230.97731196551,"net_gex_1pct":-148230.97731196551,"gross_gex_1pct":148230.97731196551,"call_oi":0,"put_oi":60},{"strike":35000.0,"call_gex_1pct":11324.09330707933,"put_gex_1pct":-3200516.078604195,"net_gex_1pct":-3189191.9852971155,"gross_gex_1pct":3211840.171911274,"call_oi":1,"put_oi":1164},{"strike":35050.0,"call_gex_1pct":0.0,"put_gex_1pct":-430787.4829178448,"net_gex_1pct":-430787.4829178448,"gross_gex_1pct":430787.4829178448,"call_oi":0,"put_oi":149},{"strike":35100.0,"call_gex_1pct":0.0,"put_gex_1pct":-218477.12182480152,"net_gex_1pct":-218477.12182480152,"gross_gex_1pct":218477.12182480152,"call_oi":0,"put_oi":72},{"strike":35150.0,"call_gex_1pct":0.0,"put_gex_1pct":-67775.23880537131,"net_gex_1pct":-67775.23880537131,"gross_gex_1pct":67775.23880537131,"call_oi":0,"put_oi":22},{"strike":35200.0,"call_gex_1pct":0.0,"put_gex_1pct":-316361.04361113574,"net_gex_1pct":-316361.04361113574,"gross_gex_1pct":316361.04361113574,"call_oi":0,"put_oi":98},{"strike":35250.0,"call_gex_1pct":0.0,"put_gex_1pct":-118217.22698671817,"net_gex_1pct":-118217.22698671817,"gross_gex_1pct":118217.22698671817,"call_oi":0,"put_oi":35},{"strike":35300.0,"call_gex_1pct":0.0,"put_gex_1pct":-445923.04775999696,"net_gex_1pct":-445923.04775999696,"gross_gex_1pct":445923.04775999696,"call_oi":0,"put_oi":130},{"strike":35350.0,"call_gex_1pct":0.0,"put_gex_1pct":-53767.105808468696,"net_gex_1pct":-53767.105808468696,"gross_gex_1pct":53767.105808468696,"call_oi":0,"put_oi":15},{"strike":35400.0,"call_gex_1pct":0.0,"put_gex_1pct":-359147.83856125706,"net_gex_1pct":-359147.83856125706,"gross_gex_1pct":359147.83856125706,"call_oi":0,"put_oi":96},{"strike":35450.0,"call_gex_1pct":0.0,"put_gex_1pct":-117008.2838693042,"net_gex_1pct":-117008.2838693042,"gross_gex_1pct":117008.2838693042,"call_oi":0,"put_oi":30},{"strike":35500.0,"call_gex_1pct":39116.39239772009,"put_gex_1pct":-1393547.4834762488,"net_gex_1pct":-1354431.0910785287,"gross_gex_1pct":1432663.875873969,"call_oi":3,"put_oi":335},{"strike":35550.0,"call_gex_1pct":0.0,"put_gex_1pct":-147934.04609142206,"net_gex_1pct":-147934.04609142206,"gross_gex_1pct":147934.04609142206,"call_oi":0,"put_oi":35},{"strike":35600.0,"call_gex_1pct":0.0,"put_gex_1pct":-320779.74587777845,"net_gex_1pct":-320779.74587777845,"gross_gex_1pct":320779.74587777845,"call_oi":0,"put_oi":73},{"strike":35650.0,"call_gex_1pct":0.0,"put_gex_1pct":-82168.1951564593,"net_gex_1pct":-82168.1951564593,"gross_gex_1pct":82168.1951564593,"call_oi":0,"put_oi":18},{"strike":35700.0,"call_gex_1pct":0.0,"put_gex_1pct":-246418.07619215603,"net_gex_1pct":-246418.07619215603,"gross_gex_1pct":246418.07619215603,"call_oi":0,"put_oi":52},{"strike":35750.0,"call_gex_1pct":0.0,"put_gex_1pct":-45122.20783932204,"net_gex_1pct":-45122.20783932204,"gross_gex_1pct":45122.20783932204,"call_oi":0,"put_oi":9},{"strike":35800.0,"call_gex_1pct":0.0,"put_gex_1pct":-700110.074519881,"net_gex_1pct":-700110.074519881,"gross_gex_1pct":700110.074519881,"call_oi":0,"put_oi":130},{"strike":35850.0,"call_gex_1pct":0.0,"put_gex_1pct":-424816.685896734,"net_gex_1pct":-424816.685896734,"gross_gex_1pct":424816.685896734,"call_oi":0,"put_oi":75},{"strike":35900.0,"call_gex_1pct":0.0,"put_gex_1pct":-263409.2630869241,"net_gex_1pct":-263409.2630869241,"gross_gex_1pct":263409.2630869241,"call_oi":0,"put_oi":45},{"strike":35950.0,"call_gex_1pct":0.0,"put_gex_1pct":-214903.03123381798,"net_gex_1pct":-214903.03123381798,"gross_gex_1pct":214903.03123381798,"call_oi":0,"put_oi":35},{"strike":36000.0,"call_gex_1pct":121421.61305702597,"put_gex_1pct":-11253437.199815484,"net_gex_1pct":-11132015.586758457,"gross_gex_1pct":11374858.81287251,"call_oi":8,"put_oi":1750},{"strike":36050.0,"call_gex_1pct":0.0,"put_gex_1pct":-333598.35625088477,"net_gex_1pct":-333598.35625088477,"gross_gex_1pct":333598.35625088477,"call_oi":0,"put_oi":51},{"strike":36100.0,"call_gex_1pct":0.0,"put_gex_1pct":-718382.0883232468,"net_gex_1pct":-718382.0883232468,"gross_gex_1pct":718382.0883232468,"call_oi":0,"put_oi":105},{"strike":36150.0,"call_gex_1pct":0.0,"put_gex_1pct":-217153.18198985283,"net_gex_1pct":-217153.18198985283,"gross_gex_1pct":217153.18198985283,"call_oi":0,"put_oi":30},{"strike":36200.0,"call_gex_1pct":96942.9194491662,"put_gex_1pct":-611063.6522305172,"net_gex_1pct":-514120.732781351,"gross_gex_1pct":708006.5716796834,"call_oi":5,"put_oi":80},{"strike":36250.0,"call_gex_1pct":0.0,"put_gex_1pct":-418183.3298106177,"net_gex_1pct":-418183.3298106177,"gross_gex_1pct":418183.3298106177,"call_oi":0,"put_oi":52},{"strike":36300.0,"call_gex_1pct":0.0,"put_gex_1pct":-953353.9111070132,"net_gex_1pct":-953353.9111070132,"gross_gex_1pct":953353.9111070132,"call_oi":0,"put_oi":114},{"strike":36350.0,"call_gex_1pct":0.0,"put_gex_1pct":-278075.7213335951,"net_gex_1pct":-278075.7213335951,"gross_gex_1pct":278075.7213335951,"call_oi":0,"put_oi":32},{"strike":36400.0,"call_gex_1pct":20687.231594409306,"put_gex_1pct":-1191124.0985579558,"net_gex_1pct":-1170436.8669635465,"gross_gex_1pct":1211811.3301523651,"call_oi":1,"put_oi":132},{"strike":36450.0,"call_gex_1pct":0.0,"put_gex_1pct":-215383.63750020624,"net_gex_1pct":-215383.63750020624,"gross_gex_1pct":215383.63750020624,"call_oi":0,"put_oi":23},{"strike":36500.0,"call_gex_1pct":213873.43216833734,"put_gex_1pct":-4523854.196269196,"net_gex_1pct":-4309980.764100859,"gross_gex_1pct":4737727.628437534,"call_oi":10,"put_oi":439},{"strike":36550.0,"call_gex_1pct":43502.34777260622,"put_gex_1pct":-556248.0390789097,"net_gex_1pct":-512745.69130630343,"gross_gex_1pct":599750.3868515159,"call_oi":2,"put_oi":53},{"strike":36600.0,"call_gex_1pct":221246.37173902578,"put_gex_1pct":-1454707.5185347504,"net_gex_1pct":-1233461.1467957248,"gross_gex_1pct":1675953.8902737761,"call_oi":10,"put_oi":135},{"strike":36650.0,"call_gex_1pct":202572.81164156063,"put_gex_1pct":-328163.05771068897,"net_gex_1pct":-125590.24606912833,"gross_gex_1pct":530735.8693522497,"call_oi":9,"put_oi":29},{"strike":36700.0,"call_gex_1pct":389332.4224741799,"put_gex_1pct":-1060303.5964739644,"net_gex_1pct":-670971.1739997845,"gross_gex_1pct":1449636.0189481443,"call_oi":17,"put_oi":90},{"strike":36750.0,"call_gex_1pct":0.0,"put_gex_1pct":-465714.9882613612,"net_gex_1pct":-465714.9882613612,"gross_gex_1pct":465714.9882613612,"call_oi":0,"put_oi":38},{"strike":36800.0,"call_gex_1pct":237222.22624200073,"put_gex_1pct":-4949119.667092164,"net_gex_1pct":-4711897.440850163,"gross_gex_1pct":5186341.893334165,"call_oi":10,"put_oi":386},{"strike":36850.0,"call_gex_1pct":0.0,"put_gex_1pct":-1902337.6106888605,"net_gex_1pct":-1902337.6106888605,"gross_gex_1pct":1902337.6106888605,"call_oi":0,"put_oi":142},{"strike":36900.0,"call_gex_1pct":270478.58586000046,"put_gex_1pct":-1838222.0501795397,"net_gex_1pct":-1567743.4643195393,"gross_gex_1pct":2108700.63603954,"call_oi":11,"put_oi":130},{"strike":36950.0,"call_gex_1pct":25040.891405205257,"put_gex_1pct":-434969.0328980557,"net_gex_1pct":-409928.14149285044,"gross_gex_1pct":460009.9243032609,"call_oi":1,"put_oi":30},{"strike":37000.0,"call_gex_1pct":1504845.3870726442,"put_gex_1pct":-21615905.622240167,"net_gex_1pct":-20111060.235167522,"gross_gex_1pct":23120751.009312812,"call_oi":59,"put_oi":1395},{"strike":37050.0,"call_gex_1pct":0.0,"put_gex_1pct":-837724.9596243752,"net_gex_1pct":-837724.9596243752,"gross_gex_1pct":837724.9596243752,"call_oi":0,"put_oi":53},{"strike":37100.0,"call_gex_1pct":370678.26715727465,"put_gex_1pct":-1701211.9447074959,"net_gex_1pct":-1330533.6775502213,"gross_gex_1pct":2071890.2118647704,"call_oi":14,"put_oi":103},{"strike":37150.0,"call_gex_1pct":134921.81228578603,"put_gex_1pct":-448236.6649875939,"net_gex_1pct":-313314.85270180786,"gross_gex_1pct":583158.4772733799,"call_oi":5,"put_oi":26},{"strike":37200.0,"call_gex_1pct":605154.5502269842,"put_gex_1pct":-1833645.570663707,"net_gex_1pct":-1228491.0204367228,"gross_gex_1pct":2438800.1208906914,"call_oi":22,"put_oi":102},{"strike":37250.0,"call_gex_1pct":0.0,"put_gex_1pct":-1816693.0280075336,"net_gex_1pct":-1816693.0280075336,"gross_gex_1pct":1816693.0280075336,"call_oi":0,"put_oi":97},{"strike":37300.0,"call_gex_1pct":314610.40445619775,"put_gex_1pct":-2601786.452346636,"net_gex_1pct":-2287176.047890438,"gross_gex_1pct":2916396.8568028337,"call_oi":11,"put_oi":131},{"strike":37350.0,"call_gex_1pct":408430.6195101224,"put_gex_1pct":-846360.7943468092,"net_gex_1pct":-437930.17483668675,"gross_gex_1pct":1254791.4138569315,"call_oi":14,"put_oi":41},{"strike":37400.0,"call_gex_1pct":497875.23497735884,"put_gex_1pct":-3516689.22425871,"net_gex_1pct":-3018813.989281351,"gross_gex_1pct":4014564.459236069,"call_oi":15,"put_oi":164},{"strike":37450.0,"call_gex_1pct":67711.09495912916,"put_gex_1pct":-927068.533528038,"net_gex_1pct":-859357.4385689088,"gross_gex_1pct":994779.6284871671,"call_oi":2,"put_oi":41},{"strike":37500.0,"call_gex_1pct":2452379.1176219014,"put_gex_1pct":-23384315.5552111,"net_gex_1pct":-20931936.4375892,"gross_gex_1pct":25836694.672833003,"call_oi":71,"put_oi":983},{"strike":37550.0,"call_gex_1pct":3630507.3868121733,"put_gex_1pct":-4570329.377767219,"net_gex_1pct":-939821.9909550459,"gross_gex_1pct":8200836.764579393,"call_oi":103,"put_oi":188},{"strike":37600.0,"call_gex_1pct":47490743.54696431,"put_gex_1pct":-5335777.746177527,"net_gex_1pct":42154965.800786786,"gross_gex_1pct":52826521.293141834,"call_oi":1320,"put_oi":209},{"strike":37650.0,"call_gex_1pct":1983538.4403912597,"put_gex_1pct":-1929892.6512175018,"net_gex_1pct":53645.78917375789,"gross_gex_1pct":3913431.091608762,"call_oi":54,"put_oi":73},{"strike":37700.0,"call_gex_1pct":131366495.20058344,"put_gex_1pct":-4561409.081635061,"net_gex_1pct":126805086.11894839,"gross_gex_1pct":135927904.28221852,"call_oi":3502,"put_oi":161},{"strike":37750.0,"call_gex_1pct":114954.01486670882,"put_gex_1pct":-3911824.524182669,"net_gex_1pct":-3796870.50931596,"gross_gex_1pct":4026778.5390493777,"call_oi":3,"put_oi":135},{"strike":37800.0,"call_gex_1pct":54891016.947758354,"put_gex_1pct":-17512721.578851867,"net_gex_1pct":37378295.36890648,"gross_gex_1pct":72403738.52661023,"call_oi":1402,"put_oi":567},{"strike":37850.0,"call_gex_1pct":120045.0153045721,"put_gex_1pct":-3033906.7212244063,"net_gex_1pct":-2913861.7059198343,"gross_gex_1pct":3153951.736528978,"call_oi":3,"put_oi":96},{"strike":37900.0,"call_gex_1pct":736355.7116025563,"put_gex_1pct":-4185297.1686453014,"net_gex_1pct":-3448941.4570427453,"gross_gex_1pct":4921652.880247857,"call_oi":18,"put_oi":127},{"strike":37950.0,"call_gex_1pct":0.0,"put_gex_1pct":-2060148.9022834785,"net_gex_1pct":-2060148.9022834785,"gross_gex_1pct":2060148.9022834785,"call_oi":0,"put_oi":60},{"strike":38000.0,"call_gex_1pct":5888052.968904576,"put_gex_1pct":-65561331.40797437,"net_gex_1pct":-59673278.43906979,"gross_gex_1pct":71449384.37687895,"call_oi":128,"put_oi":1834},{"strike":38050.0,"call_gex_1pct":94092.35567284533,"put_gex_1pct":-3372736.325079654,"net_gex_1pct":-3278643.9694068087,"gross_gex_1pct":3466828.680752499,"call_oi":2,"put_oi":90},{"strike":38100.0,"call_gex_1pct":192521.9034960221,"put_gex_1pct":-9688569.91498001,"net_gex_1pct":-9496048.011483988,"gross_gex_1pct":9881091.81847603,"call_oi":4,"put_oi":247},{"strike":38150.0,"call_gex_1pct":197021.33247407575,"put_gex_1pct":-1394066.5945645806,"net_gex_1pct":-1197045.2620905049,"gross_gex_1pct":1591087.9270386563,"call_oi":4,"put_oi":34},{"strike":38200.0,"call_gex_1pct":504229.1474011248,"put_gex_1pct":-8923537.76102288,"net_gex_1pct":-8419308.613621756,"gross_gex_1pct":9427766.908424005,"call_oi":10,"put_oi":211},{"strike":38250.0,"call_gex_1pct":258177.68995418833,"put_gex_1pct":-1909269.4759927115,"net_gex_1pct":-1651091.786038523,"gross_gex_1pct":2167447.1659469,"call_oi":5,"put_oi":43},{"strike":38300.0,"call_gex_1pct":389657.811471092,"put_gex_1pct":-6017448.332576487,"net_gex_1pct":-5627790.521105396,"gross_gex_1pct":6407106.144047579,"call_oi":7,"put_oi":130},{"strike":38350.0,"call_gex_1pct":342093.46474087227,"put_gex_1pct":-2471069.3650664445,"net_gex_1pct":-2128975.900325572,"gross_gex_1pct":2813162.829807317,"call_oi":6,"put_oi":51},{"strike":38400.0,"call_gex_1pct":759452.6799008576,"put_gex_1pct":-9385228.81336821,"net_gex_1pct":-8625776.133467354,"gross_gex_1pct":10144681.493269067,"call_oi":13,"put_oi":187},{"strike":38450.0,"call_gex_1pct":3113762.2235237528,"put_gex_1pct":-4771561.130714839,"net_gex_1pct":-1657798.9071910866,"gross_gex_1pct":7885323.354238592,"call_oi":52,"put_oi":91},{"strike":38500.0,"call_gex_1pct":4973455.771912962,"put_gex_1pct":-77209682.73138963,"net_gex_1pct":-72236226.95947666,"gross_gex_1pct":82183138.50330259,"call_oi":81,"put_oi":1411},{"strike":38550.0,"call_gex_1pct":818803.9657669837,"put_gex_1pct":-3091721.858341807,"net_gex_1pct":-2272917.8925748235,"gross_gex_1pct":3910525.8241087906,"call_oi":13,"put_oi":54},{"strike":38600.0,"call_gex_1pct":1340451.4596301236,"put_gex_1pct":-17293208.0591325,"net_gex_1pct":-15952756.599502377,"gross_gex_1pct":18633659.518762626,"call_oi":20,"put_oi":291},{"strike":38650.0,"call_gex_1pct":1856882.8336361472,"put_gex_1pct":-5381735.567085343,"net_gex_1pct":-3524852.7334491964,"gross_gex_1pct":7238618.40072149,"call_oi":27,"put_oi":87},{"strike":38700.0,"call_gex_1pct":255078474.8554723,"put_gex_1pct":-13007844.573397772,"net_gex_1pct":242070630.2820745,"gross_gex_1pct":268086319.42887008,"call_oi":3613,"put_oi":201},{"strike":38750.0,"call_gex_1pct":5063815.073995588,"put_gex_1pct":-3320719.8196556247,"net_gex_1pct":1743095.2543399637,"gross_gex_1pct":8384534.8936512135,"call_oi":68,"put_oi":49},{"strike":38800.0,"call_gex_1pct":276841923.85518116,"put_gex_1pct":-24276068.15885007,"net_gex_1pct":252565855.69633108,"gross_gex_1pct":301117992.01403123,"call_oi":3620,"put_oi":345},{"strike":38850.0,"call_gex_1pct":7307379.3079093825,"put_gex_1pct":-3520525.869890588,"net_gex_1pct":3786853.4380187946,"gross_gex_1pct":10827905.17779997,"call_oi":93,"put_oi":48},{"strike":38900.0,"call_gex_1pct":291332666.9892602,"put_gex_1pct":-10387106.918810077,"net_gex_1pct":280945560.0704501,"gross_gex_1pct":301719773.90807027,"call_oi":3607,"put_oi":136},{"strike":38950.0,"call_gex_1pct":1777645.1498950976,"put_gex_1pct":-5801130.469244747,"net_gex_1pct":-4023485.31934965,"gross_gex_1pct":7578775.619139845,"call_oi":21,"put_oi":73},{"strike":39000.0,"call_gex_1pct":20980761.91141223,"put_gex_1pct":-126298687.25059678,"net_gex_1pct":-105317925.33918455,"gross_gex_1pct":147279449.162009,"call_oi":241,"put_oi":1524},{"strike":39050.0,"call_gex_1pct":4722069.8043855885,"put_gex_1pct":-12602138.138604395,"net_gex_1pct":-7880068.334218807,"gross_gex_1pct":17324207.942989983,"call_oi":52,"put_oi":146},{"strike":39100.0,"call_gex_1pct":142781471.0979617,"put_gex_1pct":-38171028.03411161,"net_gex_1pct":104610443.06385008,"gross_gex_1pct":180952499.1320733,"call_oi":1528,"put_oi":426},{"strike":39150.0,"call_gex_1pct":4136923.380236734,"put_gex_1pct":-7389082.393316423,"net_gex_1pct":-3252159.0130796884,"gross_gex_1pct":11526005.773553157,"call_oi":43,"put_oi":79},{"strike":39200.0,"call_gex_1pct":153593595.3136358,"put_gex_1pct":-34753040.18543883,"net_gex_1pct":118840555.12819697,"gross_gex_1pct":188346635.49907464,"call_oi":1536,"put_oi":359},{"strike":39250.0,"call_gex_1pct":5769170.628455539,"put_gex_1pct":-8556196.851051528,"net_gex_1pct":-2787026.222595989,"gross_gex_1pct":14325367.479507066,"call_oi":56,"put_oi":85},{"strike":39300.0,"call_gex_1pct":19113399.97851027,"put_gex_1pct":-39478182.71182383,"net_gex_1pct":-20364782.733313557,"gross_gex_1pct":58591582.6903341,"call_oi":179,"put_oi":378},{"strike":39350.0,"call_gex_1pct":12698101.822593756,"put_gex_1pct":-8356406.002189809,"net_gex_1pct":4341695.820403947,"gross_gex_1pct":21054507.824783564,"call_oi":115,"put_oi":77},{"strike":39400.0,"call_gex_1pct":8539203.17213811,"put_gex_1pct":-16557564.207719984,"net_gex_1pct":-8018361.035581874,"gross_gex_1pct":25096767.37985809,"call_oi":75,"put_oi":147},{"strike":39450.0,"call_gex_1pct":7169531.074745719,"put_gex_1pct":-7711784.278143929,"net_gex_1pct":-542253.20339821,"gross_gex_1pct":14881315.35288965,"call_oi":61,"put_oi":66},{"strike":39500.0,"call_gex_1pct":19140699.49860493,"put_gex_1pct":-65580359.922179356,"net_gex_1pct":-46439660.423574425,"gross_gex_1pct":84721059.4207843,"call_oi":158,"put_oi":542},{"strike":39550.0,"call_gex_1pct":4501580.799022209,"put_gex_1pct":-9271324.913017556,"net_gex_1pct":-4769744.113995347,"gross_gex_1pct":13772905.712039765,"call_oi":36,"put_oi":74},{"strike":39600.0,"call_gex_1pct":10686200.569248702,"put_gex_1pct":-27091735.689298574,"net_gex_1pct":-16405535.120049872,"gross_gex_1pct":37777936.258547276,"call_oi":83,"put_oi":209},{"strike":39650.0,"call_gex_1pct":5694407.817443576,"put_gex_1pct":-5759887.987359391,"net_gex_1pct":-65480.169915814884,"gross_gex_1pct":11454295.804802965,"call_oi":43,"put_oi":43},{"strike":39700.0,"call_gex_1pct":15787076.854483342,"put_gex_1pct":-36680496.96318547,"net_gex_1pct":-20893420.108702123,"gross_gex_1pct":52467573.81766881,"call_oi":116,"put_oi":265},{"strike":39750.0,"call_gex_1pct":8581917.430143531,"put_gex_1pct":-11418741.415215783,"net_gex_1pct":-2836823.9850722514,"gross_gex_1pct":20000658.845359314,"call_oi":61,"put_oi":80},{"strike":39800.0,"call_gex_1pct":17903202.88618669,"put_gex_1pct":-26513612.678119957,"net_gex_1pct":-8610409.791933268,"gross_gex_1pct":44416815.56430665,"call_oi":123,"put_oi":180},{"strike":39850.0,"call_gex_1pct":5341797.718163798,"put_gex_1pct":-10759724.63157302,"net_gex_1pct":-5417926.913409222,"gross_gex_1pct":16101522.349736817,"call_oi":36,"put_oi":71},{"strike":39900.0,"call_gex_1pct":16141288.223604348,"put_gex_1pct":-19378161.983097807,"net_gex_1pct":-3236873.759493459,"gross_gex_1pct":35519450.20670216,"call_oi":106,"put_oi":124},{"strike":39950.0,"call_gex_1pct":5879159.356065962,"put_gex_1pct":-9236845.829909226,"net_gex_1pct":-3357686.4738432635,"gross_gex_1pct":15116005.185975188,"call_oi":38,"put_oi":58},{"strike":40000.0,"call_gex_1pct":69297059.4786872,"put_gex_1pct":-133678534.95846432,"net_gex_1pct":-64381475.47977713,"gross_gex_1pct":202975594.43715152,"call_oi":437,"put_oi":810},{"strike":40050.0,"call_gex_1pct":5525147.0194117,"put_gex_1pct":-8299792.788877739,"net_gex_1pct":-2774645.769466039,"gross_gex_1pct":13824939.808289438,"call_oi":34,"put_oi":49},{"strike":40100.0,"call_gex_1pct":18316605.759896513,"put_gex_1pct":-19440690.91026625,"net_gex_1pct":-1124085.1503697373,"gross_gex_1pct":37757296.67016277,"call_oi":110,"put_oi":112},{"strike":40150.0,"call_gex_1pct":5971557.125423181,"put_gex_1pct":-18336227.272853762,"net_gex_1pct":-12364670.14743058,"gross_gex_1pct":24307784.398276944,"call_oi":35,"put_oi":104},{"strike":40200.0,"call_gex_1pct":24519613.023065995,"put_gex_1pct":-28218857.55798426,"net_gex_1pct":-3699244.5349182636,"gross_gex_1pct":52738470.581050254,"call_oi":142,"put_oi":155},{"strike":40250.0,"call_gex_1pct":9019666.449198768,"put_gex_1pct":-10223638.590878995,"net_gex_1pct":-1203972.1416802276,"gross_gex_1pct":19243305.04007776,"call_oi":51,"put_oi":55},{"strike":40300.0,"call_gex_1pct":30435005.35315643,"put_gex_1pct":-19378048.16394192,"net_gex_1pct":11056957.189214509,"gross_gex_1pct":49813053.51709835,"call_oi":168,"put_oi":102},{"strike":40350.0,"call_gex_1pct":7690341.6815669965,"put_gex_1pct":-5893185.035206359,"net_gex_1pct":1797156.6463606376,"gross_gex_1pct":13583526.716773355,"call_oi":42,"put_oi":31},{"strike":40400.0,"call_gex_1pct":97712758.03683878,"put_gex_1pct":-17525842.247003697,"net_gex_1pct":80186915.7898351,"gross_gex_1pct":115238600.28384247,"call_oi":521,"put_oi":89},{"strike":40450.0,"call_gex_1pct":16908958.975092355,"put_gex_1pct":-10397903.711656785,"net_gex_1pct":6511055.2634355705,"gross_gex_1pct":27306862.686749138,"call_oi":88,"put_oi":52},{"strike":40500.0,"call_gex_1pct":103213259.5647108,"put_gex_1pct":-70866196.79918024,"net_gex_1pct":32347062.765530556,"gross_gex_1pct":174079456.36389104,"call_oi":528,"put_oi":347},{"strike":40550.0,"call_gex_1pct":11732957.962157669,"put_gex_1pct":-7576716.801911491,"net_gex_1pct":4156241.1602461776,"gross_gex_1pct":19309674.76406916,"call_oi":59,"put_oi":37},{"strike":40600.0,"call_gex_1pct":51815677.63079711,"put_gex_1pct":-40335209.43916139,"net_gex_1pct":11480468.19163572,"gross_gex_1pct":92150887.06995851,"call_oi":260,"put_oi":192},{"strike":40650.0,"call_gex_1pct":13480463.561038306,"put_gex_1pct":-7379546.697844138,"net_gex_1pct":6100916.863194168,"gross_gex_1pct":20860010.258882444,"call_oi":66,"put_oi":35},{"strike":40700.0,"call_gex_1pct":24741962.574578095,"put_gex_1pct":-33211649.988167457,"net_gex_1pct":-8469687.413589362,"gross_gex_1pct":57953612.562745556,"call_oi":120,"put_oi":154},{"strike":40750.0,"call_gex_1pct":8532812.046322953,"put_gex_1pct":-4573320.48347859,"net_gex_1pct":3959491.562844363,"gross_gex_1pct":13106132.529801544,"call_oi":41,"put_oi":21},{"strike":40800.0,"call_gex_1pct":39071046.77860947,"put_gex_1pct":-18569214.197088227,"net_gex_1pct":20501832.581521243,"gross_gex_1pct":57640260.975697696,"call_oi":186,"put_oi":85},{"strike":40850.0,"call_gex_1pct":18016534.468526606,"put_gex_1pct":-16181784.11759894,"net_gex_1pct":1834750.3509276658,"gross_gex_1pct":34198318.586125545,"call_oi":87,"put_oi":73},{"strike":40900.0,"call_gex_1pct":44868783.64641983,"put_gex_1pct":-23948528.60608297,"net_gex_1pct":20920255.040336862,"gross_gex_1pct":68817312.2525028,"call_oi":208,"put_oi":107},{"strike":40950.0,"call_gex_1pct":14371114.225638025,"put_gex_1pct":-20045775.094425384,"net_gex_1pct":-5674660.868787359,"gross_gex_1pct":34416889.32006341,"call_oi":66,"put_oi":89},{"strike":41000.0,"call_gex_1pct":211691536.1277885,"put_gex_1pct":-46906724.445985615,"net_gex_1pct":164784811.6818029,"gross_gex_1pct":258598260.57377413,"call_oi":971,"put_oi":208},{"strike":41050.0,"call_gex_1pct":16807651.694112986,"put_gex_1pct":-3415571.082103329,"net_gex_1pct":13392080.612009658,"gross_gex_1pct":20223222.776216313,"call_oi":77,"put_oi":15},{"strike":41100.0,"call_gex_1pct":36576340.218824096,"put_gex_1pct":-11399148.16237596,"net_gex_1pct":25177192.056448136,"gross_gex_1pct":47975488.38120006,"call_oi":166,"put_oi":50},{"strike":41150.0,"call_gex_1pct":15663121.813330771,"put_gex_1pct":-9815188.113279445,"net_gex_1pct":5847933.700051326,"gross_gex_1pct":25478309.926610216,"call_oi":71,"put_oi":43},{"strike":41200.0,"call_gex_1pct":51264441.04425119,"put_gex_1pct":-5665368.389791796,"net_gex_1pct":45599072.654459395,"gross_gex_1pct":56929809.43404298,"call_oi":234,"put_oi":25},{"strike":41250.0,"call_gex_1pct":22335247.176667757,"put_gex_1pct":-5491490.393034562,"net_gex_1pct":16843756.783633195,"gross_gex_1pct":27826737.56970232,"call_oi":101,"put_oi":24},{"strike":41300.0,"call_gex_1pct":34760450.64184367,"put_gex_1pct":-7269029.172502071,"net_gex_1pct":27491421.4693416,"gross_gex_1pct":42029479.81434574,"call_oi":157,"put_oi":32},{"strike":41350.0,"call_gex_1pct":58011467.421436414,"put_gex_1pct":-5685467.625728787,"net_gex_1pct":52325999.79570763,"gross_gex_1pct":63696935.0471652,"call_oi":263,"put_oi":25},{"strike":41400.0,"call_gex_1pct":66089083.83277079,"put_gex_1pct":-4515395.178208581,"net_gex_1pct":61573688.654562205,"gross_gex_1pct":70604479.01097937,"call_oi":311,"put_oi":20},{"strike":41500.0,"call_gex_1pct":150580886.95946646,"put_gex_1pct":-41383917.06888743,"net_gex_1pct":109196969.89057903,"gross_gex_1pct":191964804.02835387,"call_oi":695,"put_oi":186},{"strike":41600.0,"call_gex_1pct":59617073.17382249,"put_gex_1pct":-1972756.077180294,"net_gex_1pct":57644317.096642196,"gross_gex_1pct":61589829.25100279,"call_oi":287,"put_oi":9},{"strike":41700.0,"call_gex_1pct":35026935.683198445,"put_gex_1pct":-12515710.250533408,"net_gex_1pct":22511225.432665035,"gross_gex_1pct":47542645.933731854,"call_oi":167,"put_oi":58},{"strike":41800.0,"call_gex_1pct":66373462.65008414,"put_gex_1pct":-1647430.0187483723,"net_gex_1pct":64726032.631335765,"gross_gex_1pct":68020892.66883251,"call_oi":323,"put_oi":8},{"strike":41900.0,"call_gex_1pct":56694318.27382091,"put_gex_1pct":-1595799.4841509606,"net_gex_1pct":55098518.789669946,"gross_gex_1pct":58290117.75797187,"call_oi":284,"put_oi":8},{"strike":42000.0,"call_gex_1pct":214165604.01503658,"put_gex_1pct":-6947922.252310851,"net_gex_1pct":207217681.76272574,"gross_gex_1pct":221113526.26734743,"call_oi":1106,"put_oi":36},{"strike":42100.0,"call_gex_1pct":44650013.77261822,"put_gex_1pct":-372723.720944221,"net_gex_1pct":44277290.051674,"gross_gex_1pct":45022737.49356244,"call_oi":240,"put_oi":2},{"strike":42200.0,"call_gex_1pct":46783855.808495924,"put_gex_1pct":-179388.58724813376,"net_gex_1pct":46604467.22124779,"gross_gex_1pct":46963244.395744056,"call_oi":262,"put_oi":1},{"strike":42300.0,"call_gex_1pct":51611973.93805649,"put_gex_1pct":-681607.4660681301,"net_gex_1pct":50930366.47198836,"gross_gex_1pct":52293581.404124625,"call_oi":303,"put_oi":4},{"strike":42400.0,"call_gex_1pct":48045966.96120159,"put_gex_1pct":-17924194.369601417,"net_gex_1pct":30121772.591600176,"gross_gex_1pct":65970161.33080301,"call_oi":298,"put_oi":111},{"strike":42500.0,"call_gex_1pct":85301857.71066496,"put_gex_1pct":-305771.18547035457,"net_gex_1pct":84996086.5251946,"gross_gex_1pct":85607628.89613532,"call_oi":560,"put_oi":2},{"strike":42600.0,"call_gex_1pct":42082240.48891755,"put_gex_1pct":-286242.12100317795,"net_gex_1pct":41795998.36791437,"gross_gex_1pct":42368482.60992073,"call_oi":294,"put_oi":2},{"strike":42700.0,"call_gex_1pct":31318033.416431624,"put_gex_1pct":0.0,"net_gex_1pct":31318033.416431624,"gross_gex_1pct":31318033.416431624,"call_oi":234,"put_oi":0},{"strike":42800.0,"call_gex_1pct":50039320.45567348,"put_gex_1pct":-977651.8000301269,"net_gex_1pct":49061668.65564335,"gross_gex_1pct":51016972.255703606,"call_oi":403,"put_oi":8},{"strike":42900.0,"call_gex_1pct":26225140.431669727,"put_gex_1pct":0.0,"net_gex_1pct":26225140.431669727,"gross_gex_1pct":26225140.431669727,"call_oi":228,"put_oi":0},{"strike":43000.0,"call_gex_1pct":179644016.83400872,"put_gex_1pct":0.0,"net_gex_1pct":179644016.83400872,"gross_gex_1pct":179644016.83400872,"call_oi":1701,"put_oi":0},{"strike":43100.0,"call_gex_1pct":38664923.545721956,"put_gex_1pct":0.0,"net_gex_1pct":38664923.545721956,"gross_gex_1pct":38664923.545721956,"call_oi":402,"put_oi":0},{"strike":43200.0,"call_gex_1pct":39428269.18985959,"put_gex_1pct":0.0,"net_gex_1pct":39428269.18985959,"gross_gex_1pct":39428269.18985959,"call_oi":451,"put_oi":0},{"strike":43300.0,"call_gex_1pct":29029343.37607098,"put_gex_1pct":0.0,"net_gex_1pct":29029343.37607098,"gross_gex_1pct":29029343.37607098,"call_oi":370,"put_oi":0},{"strike":43400.0,"call_gex_1pct":24372205.185286332,"put_gex_1pct":0.0,"net_gex_1pct":24372205.185286332,"gross_gex_1pct":24372205.185286332,"call_oi":348,"put_oi":0},{"strike":43500.0,"call_gex_1pct":49912761.15536843,"put_gex_1pct":0.0,"net_gex_1pct":49912761.15536843,"gross_gex_1pct":49912761.15536843,"call_oi":815,"put_oi":0},{"strike":43600.0,"call_gex_1pct":26958450.761819348,"put_gex_1pct":0.0,"net_gex_1pct":26958450.761819348,"gross_gex_1pct":26958450.761819348,"call_oi":502,"put_oi":0},{"strike":43700.0,"call_gex_1pct":18040493.193215854,"put_gex_1pct":0.0,"net_gex_1pct":18040493.193215854,"gross_gex_1pct":18040493.193215854,"call_oi":380,"put_oi":0},{"strike":43800.0,"call_gex_1pct":45953045.95915921,"put_gex_1pct":0.0,"net_gex_1pct":45953045.95915921,"gross_gex_1pct":45953045.95915921,"call_oi":1133,"put_oi":0},{"strike":43900.0,"call_gex_1pct":7440181.490751406,"put_gex_1pct":0.0,"net_gex_1pct":7440181.490751406,"gross_gex_1pct":7440181.490751406,"call_oi":193,"put_oi":0},{"strike":44000.0,"call_gex_1pct":58706656.83199874,"put_gex_1pct":0.0,"net_gex_1pct":58706656.83199874,"gross_gex_1pct":58706656.83199874,"call_oi":1713,"put_oi":0},{"strike":44100.0,"call_gex_1pct":8504784.386973336,"put_gex_1pct":0.0,"net_gex_1pct":8504784.386973336,"gross_gex_1pct":8504784.386973336,"call_oi":290,"put_oi":0},{"strike":44200.0,"call_gex_1pct":10122493.560823001,"put_gex_1pct":0.0,"net_gex_1pct":10122493.560823001,"gross_gex_1pct":10122493.560823001,"call_oi":416,"put_oi":0},{"strike":44300.0,"call_gex_1pct":247158424.30823252,"put_gex_1pct":0.0,"net_gex_1pct":247158424.30823252,"gross_gex_1pct":247158424.30823252,"call_oi":13971,"put_oi":0}]}
```

### 15．Max Pain

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Max Pain 價位 | 38,700 | TAIFEX Proxy |
| 對應到期月份 | 202612W1 | TAIFEX Proxy |
| 與前一交易日的變化 (2026-11-27→2026-11-30) | +1,000 | TAIFEX Proxy snapshots (2026-11-27) |

### 16．選擇權法人日盤、夜盤交易

| 法人 | 日盤多單 | 日盤空單 | 日盤淨 | 夜盤多單 | 夜盤空單 | 夜盤淨 | 淨變化 (日-夜) | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 88,868 | 88,790 | +78 | 28,192 | 28,883 | -691 | +769 | TAIFEX Proxy |
| 投信 | 2,280 | 40 | +2,240 | 0 | 0 | +0 | +2,240 | TAIFEX Proxy |
| 自營商 | 94,047 | 88,704 | +5,343 | 20,496 | 22,343 | -1,847 | +7,190 | TAIFEX Proxy |
| 三大法人合計 | 185,195 | 177,534 | +7,661 | 48,688 | 51,226 | -2,538 | +10,199 | TAIFEX Proxy |
- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空（已用 Call／Put 拆分頁交叉驗算一致）
- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空
- 速記：多＝BC＋SP、空＝SC＋BP

#### 法人多空力道表（金額・億元；上游千元／1e5）

| 法人 | 日多方力道 | 日空方力道 | 日淨多空力道 | 夜多方力道 | 夜空方力道 | 夜淨多空力道 | 日淨－夜淨 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| 外資 | 11.72 | 11.76 | -0.04 | 3.60 | 3.75 | -0.15 | +0.11 | TAIFEX Proxy |
| 投信 | 2.98 | 0.01 | +2.97 | 0.00 | 0.00 | +0 | +2.97 | TAIFEX Proxy |
| 自營商 | 12.78 | 13.91 | -1.13 | 2.94 | 2.97 | -0.03 | -1.09 | TAIFEX Proxy |
| 三大法人合計 | 27.48 | 25.67 | +1.81 | 6.54 | 6.72 | -0.18 | +1.99 | TAIFEX Proxy |

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 17,360 | 沿用前版（原來源：TAIFEX Proxy） |
| 買權空方 OI | 19,111 | 沿用前版（原來源：TAIFEX Proxy） |
| 買權多空淨 OI | -1,751 | 沿用前版（原來源：TAIFEX Proxy） |
| 買權多空淨 OI 變化 | +707 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-11-27)） |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 13,865 | 沿用前版（原來源：TAIFEX Proxy） |
| 賣權空方 OI | 15,586 | 沿用前版（原來源：TAIFEX Proxy） |
| 賣權多空淨 OI | -1,721 | 沿用前版（原來源：TAIFEX Proxy） |
| 賣權多空淨 OI 變化 | +482 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-11-27)） |
- 資料日期：買權 unavailable／賣權 unavailable (TypeOfTraders=0 全部交易人；契約月份 unavailable)

#### 大戶流向（全日；前十大無日夜拆分）

| 項目 | 淨變化 | 區間 | 資料來源 |
|---|---|---|---|
| 期貨前十大 | +4,897 | 2026-11-27→2026-11-30 | TAIFEX Proxy snapshots (2026-11-27) |
| 買權前十大 | +707 | — | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-11-27)） |
| 賣權前十大 | +482 | — | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-11-27)） |

### 18．資料來源、時間、時區與狀態

- 資料來源：TAIFEX 經 Cloudflare Worker Proxy
- 資料日期：2026-11-30；本次報告產製時間：2026-12-01 15:15:19；時區：`Asia/Taipei`
- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後
- Worker KV 快照：日期 `2026-11-30`；collection_status `unknown`；coverage.complete `unknown`
- Worker KV Bundle 覆蓋資訊：`unknown`（此快照未包含 coverage metadata；不能據此判定完整或不完整）
- 部分取得欄位 (0)：無
- 註記：--force-rewrite 明示覆蓋（人工指定）
- 註記：同 T0 保護：61 格沿用前版有值（本次抓取缺失不覆寫）
- 註記：同 T0 覆蓋：188 格以本次新抓取覆蓋（該 T0 尚無報告，無凍結對象）
- 未取得欄位 (7)：options.top10_change, options.top10_call.buy_oi, options.top10_call.sell_oi, options.top10_call.net_oi, options.top10_put.buy_oi, options.top10_put.sell_oi, options.top10_put.net_oi

## 五、資料來源、時間與完整性

- 台股現貨、TAIFEX 期貨／選擇權以 T0 為基準；海外指數、匯率、ADR、原油、黃金與 Bitcoin 採各來源最新可得報價。各表格均列示實際資料日期；時間皆為 `Asia/Taipei`。
- taiex：`twse-proxy`
- taiex_ohlc：`FinMind TaiwanStockPrice TAIEX`
- listed_breadth：`twse-proxy`
- listed_turnover：`twse-proxy market_statistics`
- otc_breadth：`TPEx 歷史市場現況 highlight_result.php`
- otc_turnover：`TPEx 歷史市場現況 highlight_result.php`
- otc：`漲跌家數：TPEx 歷史市場現況 highlight_result.php；成交金額：TPEx 歷史市場現況 highlight_result.php`
- institutional：`TWSE RWD BFI82U`
- margin：`HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)`
- margin_ratio：`TWSE 上市自建估算（當日暫估；資料日期：2026-11-30；估值 1246 檔；4 檔採最近有效收盤價（價格日期 20261127 至 20261130）；Blave 同 T0 交叉驗證 168.1250%；差異 0.001 個百分點；門檻 <1.00 個百分點；PASS）`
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
- 註記：上市市場維持率為當日暫估，以 TWSE 自建計算為主；4 檔採最近有效收盤價（價格日期 20261127 至 20261130）。Blave 同 T0 交叉驗證 168.1250%；差異 0.001 個百分點；門檻 <1.00 個百分點；PASS。Blave 不可用不影響 DATA_REPORT 產出。
- 註記：上市 MI_MARGN 無日期欄，採用最新可得
- TAIFEX 註記：無日期端點為最新盤勢快照 (判定資料日期 2026-12-01，非 T0 2026-11-30)，適用：日盤價／法人交易／夜盤／選擇權法人；T0 相符時不另標註
- TAIFEX 註記：法人交易量未提供前日變化端點；日盤、夜盤交易量及日夜淨額差仍照常列示
- TAIFEX 註記：主力到期月份已由 202611F4 換至 202612W1；僅比較前後快照中相同主力月份的共同合約，不跨月份相減
- 本報告僅整理資料，不提供交易判斷。

## 六、期現選方向對照

**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。

| 法人 | 現貨買賣超(億) | 期貨OI淨(口) | 期貨日淨 | 期貨夜淨 | 選擇權日淨 | 選擇權夜淨 | 判定 | 期選組合 | 資料來源 |
|---|---|---|---|---|---|---|---|---|---|
| 外資 | +342.5 | -109,983 | -2,454 | -2,187 | +78 | -691 | 避險／對沖 | 強避險 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 投信 | +124.4 | +106,160 | +1,805 | +0 | +2,240 | +0 | 趨勢偏多 | 趨勢偏多 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
| 自營商 | +69.9 | -3,947 | -386 | +515 | +5,343 | -1,847 | 避險／對沖 | 強避險 | 沿用前版（原來源：twse-proxy／TAIFEX Proxy） |
