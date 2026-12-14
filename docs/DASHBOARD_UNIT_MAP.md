# V9 Pro Dashboard 42 區塊單位對照表

版本：1.3（2026-11-03；修正借券資料來源與區塊 12 驗收語義）  
依使用者指定計數：KPI 整組計 1 區塊；六頁共 42 區塊。

## 總覽（7 區塊）

| # | 區塊 | 欄位／資料 | 單位與規則 |
|---:|---|---|---|
| 1 | KPI 指標群（整組計 1） | 加權收盤、外資現貨、台指日／夜盤、外資期貨、PCR、Call Wall、Bias | 點、億元、點、口、倍、點、分；各 KPI 必須各自標示 |
| 2 | 加權 5 日走勢與關鍵水位 | 指數價格、日漲跌、漲跌幅 | 點、點、% |
| 3 | 三大法人快照 | 外資／投信／自營／合計現貨買賣超 | 億元 |
| 4 | 期選結構快照 | 期貨 OI、選擇權 PCR、GEX | 口、倍；GEX 為 NT$／標的價格變動 1%，屬模型估值 |
| 5 | 美股連動 | 指數漲跌幅、SOX 等指數價格 | %；價格依指數點數 |
| 6 | 重大新聞 | 新聞標題、摘要、時間 | 時間須含來源時區；非數值單位 |
| 7 | Bias／因子狀態摘要 | Bias、有效因子數、權重 | 分、項、相對權重點數／正規化權重%（依欄位定義） |

## 現貨（6 區塊）

| # | 區塊 | 欄位／資料 | 單位與規則 |
|---:|---|---|---|
| 8 | 大盤行情 | 加權 OHLC、漲跌點數、漲跌幅、成交金額 | 點、點、%、億元 |
| 9 | 漲跌家數 | 上市／上櫃上漲、下跌、平盤、漲跌停 | 家 |
| 10 | 三大法人現貨 | 外資、投信、自營、合計 | 億元 |
| 11 | 融資融券 | 融資餘額／增減、融券餘額、維持率 | 億元、張、% |
| 12 | 借券／券 | 借券餘額、借券賣出、賣出增減、融券 | 張；圖表縮放須標明萬張／千張 |
| 13 | 成交結構 | 上市、上櫃、合計成交金額 | 億元 |

## 重要市場（8 區塊）

| # | 區塊 | 欄位／資料 | 單位與規則 |
|---:|---|---|---|
| 14 | 美股指數 | 指數收盤、漲跌幅 | 指數點、% |
| 15 | 亞洲指數 | 指數收盤、漲跌幅 | 指數點、% |
| 16 | 美股期貨 | 合約報價、漲跌幅 | 合約點數、% |
| 17 | 美國公債殖利率 | 殖利率水準、日變化 | %、百分點（pp） |
| 18 | 主要匯率 | 貨幣對報價、漲跌幅 | 明確貨幣對報價單位、% |
| 19 | 台灣 ADR | ADR 報價、漲跌幅 | USD/股、% |
| 20 | 原油／黃金／Bitcoin | 商品／加密資產價格、漲跌幅 | 依來源合約定義；BTC 為 USD/BTC；漲跌幅 % |
| 21 | 重大新聞 | 標題、摘要、時間 | 時間須保留來源時區 |

## 期貨（6 區塊）

| # | 區塊 | 欄位／資料 | 單位與規則 |
|---:|---|---|---|
| 22 | 台指期日盤 | OHLC、漲跌、漲跌幅、成交量、基差 | 點、點、%、口、點 |
| 23 | 台指期夜盤 | OHLC、漲跌、漲跌幅、成交量、夜盤變化 | 點、點、%、口、點 |
| 24 | 期現貨價差 | 基差、正逆價差比例、夜盤變化 | 點、%、點；圖表縮放必須標示除數與還原方式 |
| 25 | 法人 OI | 外資、投信、自營、三大合計、前十大 | 口 |
| 26 | 日夜法人交易 | 外資日／夜淨交易及法人 OI | 口；OI 與交易流量分開說明 |
| 27 | 夜盤劇本 | 日夜收盤、成交量、量能占比、外資夜盤淨交易 | 點、口、%、口 |

## 選擇權（8 區塊）

| # | 區塊 | 欄位／資料 | 單位與規則 |
|---:|---|---|---|
| 28 | PCR／成交量結構 | Call／Put 成交量、OI、PCR、成交量占比 | 口、口、倍（Put OI ÷ Call OI）、% |
| 29 | 主要 OI 集中 | 履約價、OI、現價、Call／Put Wall | 點、口、點 |
| 30 | Call OI 分布 Top10 | 履約價、OI、佔比 | 點、口、% |
| 31 | Put OI 分布 Top10 | 履約價、OI、佔比 | 點、口、% |
| 32 | Call Wall／Put Wall／Gamma／Flip／Max Pain | 各關鍵價位 | 點 |
| 33 | 選擇權法人交易 | `options.instOpt` 日／夜盤多空淨交易；`options.instOptForce` 法人多空力道表 | 交易口數：口；力道金額：億元。前者依 DATA_REPORT 第 17 節，後者依「法人多空力道表」；兩組數值不可混用 |
| 34 | 前十大選擇權 | Call／Put OI 與快照變化 | 口 |
| 35 | 履約價 GEX 分布 | Net／Gross GEX、逐履約價曝險 | NT$／標的價格變動 1%；履約價為點。依 Worker 公式量綱推導，非 TAIFEX 官方欄位 |

## 綜合分析（7 區塊）

| # | 區塊 | 欄位／資料 | 單位與規則 |
|---:|---|---|---|
| 36 | 多空籌碼結構－三市場法人 | 現貨法人買賣超、期貨 OI／日夜淨交易、選擇權法人 | 億元、口；選擇權依來源分口數／金額 |
| 37 | 多空買賣力道 | 法人日／夜多空力道 | 來源表若為金額則億元；若為口數則口，圖表逐數列標示 |
| 38 | 日夜盤劇本 | 日夜收盤、變化、成交量、量能占比、外資 OI | 點、點、口、%、口 |
| 39 | 三劇本路徑 | 現價、Gamma Wall、Call Wall、Put Wall、Flip | 點 |
| 40 | 多空條件檢查表 | Bias、因子分數、有效因子數 | 分、分、項 |
| 41 | 相關性熱圖 | 相關係數 | 無量綱，-1 至 +1 |
| 42 | 交易計畫 | Bias、關鍵價位、進出場／風險界線 | 分、點；價格路徑只標示條件，不虛構勝率 |

## 核對範圍、結果與限制

- 本表已逐區塊列出 1–42 的主要 Dashboard JSON path、DATA_REPORT 章節、單位及資料缺失規則；最新 2026-10-30 Builder JSON 的主要頂層路徑與欄位結構已實際比對。
- 原始資料解析集中於 \`parse_data_report()\`；標準化欄位輸出由 \`build_final_json()\` 組裝；分析衍生卡片由 \`build_41_cards()\` 產生。React 六頁元件再將 JSON path 對應到各顯示區塊。這三層不可混稱為同一個 parser。
- 現貨／期貨／選擇權主要欄位及重要市場陣列結構已由最新 JSON 驗證；重要市場的報價單位依 DATA_REPORT 欄位定義及來源報價方向，並非每一原始列均有獨立 unit 欄。
- 匯率方向：USD/TWD、USD/JPY、USD/KRW 均為每 1 USD 兌本幣；DXY 為指數點。WTI 為 USD／桶、黃金為 USD／金衡盎司、Bitcoin 為 USD／BTC。殖利率水準為 %，日變化為百分點（pp）。
- GEX 單位已由 Worker 生產公式與 DATA_REPORT 14A 明列單位確認為 NT$／標的價格變動 1%；屬 Black-Scholes 模型估值，非 TAIFEX 官方欄位。
- 缺值策略需以實際欄位為準：Builder 保留 \`None\`／\`null\` 的欄位，React 依區塊顯示 unavailable；相關性樣本不足時顯示說明文字，不建立假矩陣。
- 42 區塊表格的結構完整性由 \`test_42_block_registry_and_chart_notes_are_complete\` 驗證；欄位級對照仍需以新資料來源或 schema 變更時重新複核。
- Desktop／Mobile 六頁技術渲染已在本次最新完整建置 HTML 檢查：無 JS page error、無水平溢位；版面人工視覺檢查仍以實際頁面截圖為準。

## 42 區塊資料路徑／來源對照（依目前 React Template 與 DATA_REPORT）

> 路徑以 Dashboard JSON 的 camelCase 欄位為準；Builder 內部解析變數可能使用 snake_case，最終由資料組裝層映射。來源章節以 DATA_REPORT 的實際章節為準。缺值一律顯示 unavailable，不得以 0 代替；若目前 Builder 對特定欄位採預設值，該欄位仍列為待修正風險。

| # | Dashboard JSON path（主要欄位） | DATA_REPORT 來源 | 缺值／單位備註 |
|---:|---|---|---|
| 1 | spot.close/diff/pct; institutional.foreign/all; tx.day/night.c/diff/pct; futures.foreign_oi; options.pcr/callWall; analysis.bias | 一.1、一.3、三.1–3、四.4／11、分析層 | KPI 各欄分別標點／億元／口／倍／分 |
| 2 | spot.spot5, spot.spot5Dates, analysis.level_ladder（單一關鍵位階梯，夜盤收錨點；analysis.levels 為其衍生相容檢視） | 一.1；分析層衍生關鍵水位 | 價格點；強度為 OI/GEX 佔比與來源重合之定性分級；缺歷史序列時不可補造 |
| 3 | institutional.foreign/trust/dealer/all | 一.3 | 億元；正負代表買賣超方向 |
| 4 | futures.*; options.pcr; options.netGex1pct/grossGex1pct/gexLevels | 三.3–5、四.4、四.14A | OI 口、PCR 倍、GEX NT$／標的變動 1%；模型品質須獨立顯示 |
| 5 | markets.us, marketPct.usPct | 二.1 | 指數點與漲跌幅 % 分開 |
| 6 | news[] | 一.8／二.8（依頁面新聞來源） | 保留來源、時間、時區；無來源時間不得偽造 |
| 7 | analysis.bias/bias_score/factor_details/factor_quality/weights | 分析層計算 | Bias 分、因子數項、權重依模型定義 |
| 8 | spot.open/high/low/close/diff/pct/vol | 一.1 | 點／%／億元；OHLC 缺值顯示 unavailable |
| 9 | spot.up/down/flat/limit_up/limit_down；spot.otc.up/down/flat/limit_up/limit_down | 一.2.1–2.2 | 家；上市與上櫃分開；上櫃欄位巢狀於 spot.otc |
| 10 | institutional.foreign/trust/dealer/all | 一.3 | 億元 |
| 11 | margin.finance/finance_diff/short/ratio/ratio_status/ratio_source/ratio_source_date | 一.4 | 億元／張／%；維持率須帶來源與日期 |
| 12 | margin.sbl/borrowedSell/borrowedSellDiff/borrowedSellDiffScope/short | 一.5、一.4 | 張；圖表縮放為萬張／千張，表格保留原始張數 |
| 13 | turnover.listed/otc/total | 一.6 | 億元；上市＋上櫃與合計交叉檢查 |
| 14 | markets.us, marketPct.usPct | 二.1 | 收盤指數點、漲跌幅 % |
| 15 | markets.asia, marketPct.asiaPct | 二.2 | 收盤指數點、漲跌幅 % |
| 16 | markets.usFut, marketPct.futPct | 二.3 | 期貨合約報價點、漲跌幅 % |
| 17 | markets.yields, marketPct.yieldPct | 二.4 | 殖利率水準 %；日變化 pp |
| 18 | markets.fx, marketPct.fxPct | 二.5 | USD/TWD、USD/JPY、USD/KRW 以每美元兌本幣；DXY 為指數點 |
| 19 | markets.adr, marketPct.adrPct | 二.6 | USD／股、漲跌幅 % |
| 20 | markets.commodities, marketPct.commPct | 二.7 | WTI USD／桶、黃金 USD／金衡盎司、BTC USD／BTC；依來源合約 |
| 21 | news[] | 二.8 | 時間保留來源時區；文字欄無數值單位 |
| 22 | tx.day.o/h/l/c/diff/pct/vol/basis | 三.1、三.6 | 點／%／口；基差點 |
| 23 | tx.night.o/h/l/c/diff/pct/vol/change | 三.2、三.6 | 點／%／口 |
| 24 | tx.day.basis/prem, tx.night.change | 三.6 | 基差點、價差比例 %、夜盤變化點 |
| 25 | futures.foreign_oi/trust_oi/dealer_oi/top10 | 三.3–4 | 口；淨 OI 不等於當日交易流量 |
| 26 | futures.foreign_day/foreign_night 及法人日夜淨交易欄 | 三.5、三.7 | 口；交易流量與 OI 分開 |
| 27 | tx.day.c/vol, tx.night.c/vol/change, futures.foreign_night | 三.1–2、三.5、三.7 | 價格點、量口、占比 %；圖表混合序列逐項標示 |
| 28 | options.callVol/callOi/putVol/putOi/pcr | 四.2–4 | 口／倍；成交量占比 % 不可當 PCR |
| 29 | options.callOiDist/putOiDist, spot.close, options.callWall/putWall | 四.7–8、四.11–12 | 履約價點、OI 口 |
| 30 | options.callOiDist | 四.7 Top10 | 履約價點、OI 口、占比 % |
| 31 | options.putOiDist | 四.8 Top10 | 履約價點、OI 口、占比 % |
| 32 | options.callWall/putWall/gammaWall/flip/maxPain | 四.11–14 | 全部為點 |
| 33 | options.instOpt, options.instOptForce | 四.17、四.18「法人多空力道表」 | instOpt 交易淨口數＝口；instOptForce 金額力道＝億元，兩者分列 |
| 34 | options.top10Call/top10Put | 四.18 選擇權前十大 | OI 口；快照變化亦為口 |
| 35 | options.netGex1pct/grossGex1pct/gexLevels/gexDate/gexStatus | 四.14A GEX_LEVELS_JSON | GEX NT$／標的變動 1%；履約價點；保留模型品質／日期 |
| 36 | institutional.*; futures.*; options.instOpt／instOptForce | 一.3、三.3–5、四.17–18 | 現貨億元；期貨 OI／淨交易與選擇權 instOpt 為口；instOptForce 為億元 |
| 37 | options.instOptForce | 四.18「法人多空力道表」 | 本區塊各法人日／夜多空力道均為億元；不得混入 options.instOpt 交易口數 |
| 38 | tx.day/night.*; futures.foreign_oi/foreign_day/foreign_night | 三.1–5、三.7 | 價格點、量口、占比 % |
| 39 | spot.close; analysis.levels; options.callWall/putWall/gammaWall/flip/maxPain | 一.1、四.11–14、分析層 | 全部價格水位點 |
| 40 | analysis.bias/bias_score/factor_details/factor_quality | 分析層計算 | 分／項；有效因子數不得把缺失因子當 0 分 |
| 41 | analysis.correlation.labels/matrix | 分析層歷史樣本計算 | 無量綱 [-1,+1]；不足樣本時不可假造矩陣 |
| 42 | analysis.cards 交易計畫欄、analysis.bias、analysis.levels、options.*Wall/flip/maxPain | 分析層計算、四.11–14 | Bias 分、價位點；情境為條件路徑，不代表機率 |

### 本次實際核對邊界

- 已以 DATA_REPORT_20261030 與 dashboards/data-20261030.json 核對現貨、重要市場、期貨、選擇權及 GEX 的實際欄位。
- options.instOpt 是日／夜盤交易淨口數（口）；options.instOptForce 是法人多空力道金額（億元），不可共用同一單位。
- 既有 DATA_REPORT_20261030 的借券賣出餘額 36,178 張、增減 -1,273 張沿用舊來源註記，未由本輪新 parser 重建；其市場範圍無法從舊註記可靠判斷，Builder 正確輸出「範圍未註明」，不得推論為上櫃或上市櫃合計。新 parser 已由 live workflow 驗證 TWT72U／TWT93U／TPEx S47 目標日資料及欄位遞推公式；舊 DATA_REPORT 的數值真實性仍待重建後驗收。
- 重要市場原始 DATA_REPORT 的表格欄位未逐列印出「單位」欄；單位依 DATA_REPORT_TEMPLATE 的章節 schema 與 Yahoo／Treasury 報價慣例解讀，不能宣稱每筆原始列都已由 parser 驗證單位後綴。

## 2026-11-02 完整欄位語義稽核

### 稽核規則
- **來源欄位**：確認 DATA_REPORT／API 的欄位意義、日期、口徑與原始單位。
- **Builder**：確認解析欄位、公式、正負號、單位換算、缺值及時間邊界。
- **JSON／Dashboard**：確認欄位名稱、資料型別、顯示單位與卡片敘述不改變原意。
- PASS 代表對應層級的契約與證據已通過；必須區分 UI PASS、source parser PASS、DATA_REPORT T0 數值 PASS，不得跨層沿用 PASS。
- NOT TESTED 代表需外部來源／多日樣本才能完成的統計或供應商層驗證；不可將其視為 PASS。

### 42 區塊逐項稽核矩陣

| # | 欄位語義核對重點 | 結果 | 稽核結論 |
|---:|---|---|---|
| 1 | KPI 收盤、外資、期貨、PCR、Wall、Bias 的各自單位 | PASS | 價格點、金額億元、口數、PCR 倍、Bias 分分開標示；缺值不以 0 代替 |
| 2 | 五日價格序列與 T0 日期 | PASS | Yahoo／FinMind／SQLite 技術序列統一依 Asia/Taipei 日期截斷至 DATA_REPORT T0；未來日期不進 RSI／MACD／KD／MA 或 spot5 |
| 3 | 三大法人現貨買賣超 | PASS | 正值買超、負值賣超；單位億元；合計與三法人分項執行容差交叉檢查 |
| 4 | 期貨 OI、PCR、GEX | PASS | OI 是部位存量；PCR 固定 Put OI ÷ Call OI；GEX 是模型估值且不作方向性 Bias 因子 |
| 5 | 美股連動 | PASS | SOX 缺值顯示 unavailable；VIX 波動率不納入股票指數廣度；DXY 分開呈現 |
| 6 | 重大新聞 | PASS | 修正第一則事件被跳過；保留 12 則樣本、發布時間及原文連結欄位 |
| 7 | Bias／因子摘要 | PASS | 有效因子數、方向數與正規化權重依實際 active factors；GEX 有值仍因非方向指標而不納入 Bias；factor_quality.disabled_factors 與 missing_factors 分開 |
| 8 | 加權 OHLC、漲跌與成交金額 | PASS | OHLC 價格與漲跌點數分離；close 由 twse-proxy、O/H/L 由 FinMind，皆依 T0；來源分別保留 |
| 9 | 上市／上櫃漲跌家數 | PASS | 上市與上櫃欄位路徑分開；上漲、下跌、平盤、漲跌停單位均為家 |
| 10 | 三大法人現貨 | PASS | 外資、投信、自營商及合計均以億元顯示；不把不同市場口數混入 |
| 11 | 融資融券與維持率 | PASS | 融資金額億元、融券張、維持率%；維持率保留來源、日期、上市估算範圍與 T0 狀態 |
| 12 | 借券／借券賣出 | UI PASS；新來源 parser PASS；舊 DATA_REPORT 數值 NOT VERIFIED | 單位為張；TWT72U 借券餘額、TWT93U 上市借券賣出、TPEx S47 上櫃借券賣出分開驗證。舊報告來源範圍不明時顯示「範圍未註明」，不可推論全市場 |
| 13 | 上市／上櫃成交結構 | PASS | 上市、上櫃、合計均為億元；合計與分項執行交叉檢查 |
| 14 | 美股指數 | PASS | 收盤點數與漲跌幅分開；VIX 不當作股票指數 |
| 15 | 亞洲指數 | PASS | 報價點數與漲跌幅分開；不以單日同步漲跌聲稱相關性 |
| 16 | 美股期貨 | PASS | 合約報價與漲跌幅分開；缺值不補零 |
| 17 | 美國公債殖利率 | PASS | 殖利率水準為 %；日變化為百分點 pp，不加錯百分號 |
| 18 | 主要匯率 | PASS | USD/TWD、USD/JPY、USD/KRW 明確標示每美元兌本幣；DXY 為指數點／漲跌幅 |
| 19 | 台灣 ADR | PASS | 報價 USD／股、漲跌幅%；ADR 漲跌幅代理不宣稱為 ADR 溢價 |
| 20 | 原油／黃金／Bitcoin | PASS | WTI USD／桶、黃金 USD／金衡盎司、BTC USD／BTC；不混用現貨與期貨合約名稱 |
| 21 | 重大新聞 | PASS | 與總覽新聞使用同一解析契約；時間與來源連結保留 |
| 22 | 台指期日盤 | PASS | OHLC／基差／漲跌點數為點；成交量及 OI 為口；漲跌幅為 % |
| 23 | 台指期夜盤 | PASS | 夜盤 OHLC、漲跌點數、成交量、相對日盤變化分欄；缺值不補 0 |
| 24 | 期現貨價差 | PASS | 基差點與基差比例%分開；比例缺值維持 null |
| 25 | 法人 OI | PASS | 外資、投信、自營與前十大淨 OI 均為口；屬存量，不與日淨交易直接相減 |
| 26 | 日夜法人交易 | PASS | 日盤／夜盤淨交易為流量口數；與 OI 存量分開命名及顯示 |
| 27 | 夜盤劇本 | PASS | 收盤／高低／變化為點，成交量與法人淨交易為口；價位稱觀察價，不保證支撐 |
| 28 | Call／Put 成交量、OI、PCR | PASS | 成交量與 OI 都是口；PCR 僅為 Put OI／Call OI；成交量占比另為 % |
| 29 | 主要 OI 集中 | PASS | 履約價及現價為點、OI 為口；最大 OI 不自動等同 Wall |
| 30 | Call OI Top10 | PASS | 履約價、OI、占比分別為點、口、%；表頭列不當成資料列 |
| 31 | Put OI Top10 | PASS | 履約價、OI、占比分別為點、口、%；表頭列不當成資料列 |
| 32 | Call／Put／Gamma／Flip／Max Pain | PASS | 各價位均為點；缺值不補硬編碼價位 |
| 33 | 選擇權法人交易與力道 | PASS | options.instOpt 是日夜淨交易口數；options.instOptForce 是多空力道金額億元，兩者不可混用 |
| 34 | 選擇權前十大 | PASS | Call／Put OI 與快照變化均為口；存量與變化欄分開 |
| 35 | 履約價 GEX | PASS | Net／Gross 與逐履約價加總核對；單位 NT$／標的價格變動 1%；模型曝險估值，不是 TAIFEX 官方 GEX，也不是已知造市商真實持倉 |
| 36 | 三市場法人結構 | PASS | 現貨金額億元、期貨／選擇權交易口數分開；一致性只比較方向，不比較不同量綱絕對值 |
| 37 | 多空買賣力道 | PASS | 金額欄億元、交易口數欄口；不將力道金額誤當交易口數 |
| 38 | 日夜盤劇本 | PASS | 價格點、成交量口、占比%及 OI 口分開；存量／流量分開 |
| 39 | 三劇本路徑 | PASS | 價格路徑以點表示；只做條件推演，不虛構機率或勝率 |
| 40 | 多空條件檢查表 | PASS | 因子分數為分、數量為項、權重為%；GEX 不因有數值而自動成為方向因子 |
| 41 | 相關性熱圖 | PASS | Pearson 係數無量綱、範圍 -1 至 +1；完整有效樣本未達 5 筆不產生假矩陣；查詢依 T0 截斷 |
| 42 | 交易計畫 | PASS | Bias 分、價位點；歷史相似樣本只報隔日平均變動與上／下跌比例，不再把下跌比例誤稱為勝率 |

### 本輪已修正的語義缺陷

1. **T0 look-ahead leakage**：原技術資料抓取以 runner 當下日期為終點，歷史 DATA_REPORT 可能混入 T0 之後的行情；Yahoo、FinMind、SQLite 現均以 T0 截斷，歷史學習與相關性亦加 as-of 日期限制。
2. **GEX 方向性誤讀**：原分析器讀取不存在的 options.gex；改讀 options.netGex1pct 保留原始數值，但因 GEX 正負不等同市場多空方向，暫不納入 Bias。
3. **VIX 混入股票廣度**：股票指數廣度排除 VIX；SOX 缺值不再默認為 0；DXY 獨立呈現。
4. **Regime 敘述錯置**：原規則只看單日漲跌幅、外資現貨及 OI PCR，文字卻宣稱跌破／站上月線；已改為如實列出實際門檻。
5. **存量與流量相減**：前十大淨 OI（存量）與外資日盤淨交易（流量）原先直接相減並稱對作口數；已取消不具統計意義的差額。
6. **固定方向敘述**：外資選擇權、現貨法人、三市場一致性與現貨三法人矩陣改依當日實際正負值生成。
7. **歷史相似「勝率」誤稱**：原值實際計算的是隔日負報酬比例，已改為分別顯示隔日上漲比例與下跌比例，不再稱勝率。
8. **新聞首則遺漏**：修正事件解析起點及「原文連結」標籤解析。
9. **技術水位標籤**：原將當日最高／最低直接標成 R3／S1，已改為「當日高點／當日低點」；P 樞紐點仍依 (H+L+C)/3。
10. **缺值與來源描述**：基差比例、夜盤變化缺值改保留 null；技術資料來源改輸出實際 Yahoo／FinMind／SQLite provider，不再固定寫成全部來源。

### 必須保留的模型限制／未測項

- **方向規則屬啟發式，不是統計定律**：PCR 低值、RSI 區間、外資 OI 等 Bias 分數門檻是目前既定模型規則；本輪核對其欄位、量綱與程式實作，不代表已用獨立樣本證明預測力。
- **GEX 是 OI-based Black-Scholes 模型估值**：其正負號取決於模型的 Call／Put 符號假設；缺少實際交易對手持倉方向時，不可聲稱是造市商實際 Net Gamma。
- **上游供應商資料正確性**：程式可驗證日期、格式、欄位、算術關係與跨欄位一致性；無法僅靠單一 DATA_REPORT 證明上游每一筆原始資料無誤。
- **多日預測效能**：因子分數與歷史相似度的策略有效性仍需累積無前視偏誤的樣本及 walk-forward 回測；本次不把語義 PASS 宣稱為策略績效 PASS。
- **最終使用者視覺驗收**：程式與瀏覽器技術測試通過後，仍保留使用者對 42 區塊內容呈現的最後確認。

## 2026-12-10 亞洲指數新鮮度錨定 T0（第 2 階段）

- **錨定**：亞洲指數預期日期改以 T0 為基準，取各交易所「T0 當日或之前最近已收盤交易日」（例：T0 2026-11-23 為 JPX 假日，^N225 預期日期為 2026-11-20）。報告跑得晚不再改變判定標準；ADR 仍以查詢牆鐘錨定（未在本輪更動）。
- **落後降級**：Yahoo 僅提供上一交易日收盤時，保留該收盤價並標示「落後 1 日」與實際資料日期，不再整格 unavailable；數值為上一交易日收盤，不代表 T0 當日走勢。落後超過一個交易日仍標示 unavailable。
- **2026-12-11 撤銷落後降級**：依使用者規則「寧可缺失數據也不要沿用過時的數據」，落後降級已撤銷；上一交易日收盤不再保留，見下一節。
- **過時的定義（2026-12-11）**：某值比權威來源已發布的最新值還舊，才是過時；經確認是該來源已發布的最新值，即使日期不是 T0，也可以用，但必須標明資料日期。Top10 T-1 不算過時（TAIFEX 官方 Top10 約晚一日公布，T-1 就是已發布的最新值）；亞洲指數上一交易日收盤算過時（交易所當天就公布了，沒拿到是 fetch 缺口）。詳見下一節。
- **前視排除**：資料日期晚於預期日期（T0 之後行情）一律排除，永不接受。
- **11-26 look-ahead 異常已解釋**：20261126 報告 ^N225／^KS11 顯示 2026-11-27 盤中價，經查該份報告的 stale 來源文案為舊版「資料日期早於或無法核對 T0，已排除」（11-23 報告亦然；11-20 報告為更舊的「資料日期早於 T0，已排除」），證明當時跑的是舊版單向規則（只排除早於 T0 的日期，晚於 T0 的放行）；且該份報告首次與本次產出時間相同，非同 T0 合併凍結所致。現行精確比對規則與本輪 T0 錨定均拒絕晚於預期的日期，此類洩漏不再發生。舊程式碼本身不在 repo 內（depth-1 clone），規則語義由報告文案推斷。
- **同 T0 重跑限制**：首次產出若為落後值，同 T0 重跑會依既有凍結語義沿用首次值；要取得其後的新鮮值需 --force-rewrite。
- **版本**：`pandas-market-calendars` 由 `>=4.4` 釘為 `==5.7.1`（venv 實測版，CI Python 3.11 相容，Requires-Python >=3.10）。


## 2026-12-10 前日 Chain 抓取端備援 Fallback A

- **備援**：前日（T-1）快照存在但 chain 為空／缺失時，改以 Worker `futures-options-chain?date=<T-1>` 直接取得前日 chain（與本日 chain 同一條 `_fetch` 路徑），用於 OI 變化與 Walls 前日比較，並標明實際日期與備援來源；來源標示為「TAIFEX Proxy futures-options-chain 備援（T-1→T0；快照 chain 缺失）」。
- **fail-closed**：端點失敗、回傳日期不是 T-1、或回傳空 chain 時，一律維持 unavailable，reason 仍為 `primary_expiry_chain_empty`；絕不編造變化。本日 chain 實際日期不是 T0 時不啟用備援（先以 `current_chain_date_mismatch` 拒絕比較）。
- **監控**：`taifex.build` 以 `[INFO] taifex T-1 snapshot ...` 記錄 T-1 快照的 collection_status、chain 列數與 walls 有無；報告 §18 以相同口徑呈現 T-1 快照的 collection_status／coverage.complete／available／missing；備援啟用時另有註記行。
- **限制**：備援只救「快照漏存但上游正常」的日子；上游同時逾時（如 2026-11-20 的 `TXO_CHAIN_BOTH_SOURCES_TIMEOUT`）時備援同樣失敗。快照 chain 齊全時不呼叫備援端點。

## 2026-12-11 亞洲指數：寧可缺失、不沿用過時數據；StockQ 備援

- **規則**：寧可缺失數據也不要沿用過時的數據。過時的定義：某值比權威來源已發布的最新值還舊，才是過時；若某值經確認是該來源已發布的最新值，即使日期不是 T0，也可以用，但必須標明資料日期。
- **Top10 T-1 不算過時**：TAIFEX 官方 Top10 資料本身約晚一日公布，T-1 就是該來源已發布的最新值，所以可以用；age-gate 的 Top10 T-1 允許保留不動。
- **亞洲指數上一交易日收盤算過時**：該交易日的收盤價交易所當天就公布了，我們的來源沒拿到是 fetch 缺口，不是公布延遲；所以上一交易日收盤比已發布的最新值舊，算過時，不能用。只有預期日期（各交易所 T0 當日或之前最近已收盤交易日）的收盤價能保留。
- **落後降級撤銷**：`_apply_asia_freshness` 的 lagged 分支已移除；`_asia_stale_note` 的落後句子已移除。stale 句子「亞洲主要指數資料日期落後 T0 …」原文保留（`merge_same_t0` 保護邏輯依賴此句，見 `src/fetch_data.py`）。
- **StockQ 備援**：Yahoo 仍為主來源；亞洲指數 Yahoo 報價非預期日期新鮮時（Yahoo chart-meta 備援亦無預期日收盤），改以 StockQ 手機版指數明細頁（免 key，`https://m.stockq.org/index/<代號>.php`）補預期日收盤。代號對照：^N225→NKY、^KS11→KOSPI、^HSI→HSI、000001.SS→SHCOMP、399001.SZ→SICOM；五檔皆有備援。
- **日期選擇**：只取歷史表 Date 恰等於預期日的列，絕不取最新列（最新列是盤中快照）；漲跌值／漲跌幅以前一列（較舊一交易日）收盤計算；來源標示「StockQ 備援（指數明細頁）」；備援啟用時印 `[INFO] stockq fallback accepted …`。
- **數字經過混淆**：Price／Change% 以 inline script 的 5 片段＋seed 寫入頁面，程式以站方自己的 Lehmer PRNG 解碼邏輯還原（見 `_stockq_decode_value`）；這是抓取而非官方 API，版面或混淆方式一改就可能失效。
- **fail-closed**：Yahoo 與 StockQ 都無預期日收盤時維持 unavailable；絕不用上一交易日收盤頂替；StockQ 抓取失敗、頁面空白或無法解析時亦同。`_validate_market_quote_completeness` 不放寬。
- **順序**：Yahoo chart API → Yahoo chart-meta 備援 → StockQ 備援 → unavailable。
- **驗證**：2026-12-11 實測，StockQ 有 Yahoo 缺的 12/10 收盤（NKY 59814.04、KOSPI 5351.09、HSI 22424.43、SHCOMP 3652.71、SICOM 10795.10），12/07–12/09 已完成交易日收盤與 Yahoo 完全一致。
- **請求標頭與診斷 log**：StockQ 請求送桌面瀏覽器 User-Agent（共用的 `daily-premarket/1.0` 只用於 Yahoo，不動）；回應無法使用時（無預期日列、頁面空白、收盤缺值）印一行 `[WARN] stockq fallback unusable …`，含 HTTP 狀態、Content-Type、body 位元組長度與前 300 字內容片段（換行壓平）。URL、代號對照、按日期選列、絕不沿用過時數據等規則不變。
- **Stooq 已移除**：run #230 證明 Stooq 即使送瀏覽器 User-Agent，仍回 JavaScript 驗證頁（HTTP 200，body_len 796），在 Actions 跑不起來；程式與測試已移除 Stooq 備援，改以 StockQ 備援。

## 2026-12-10 同 T0 沿用年齡門檻（正確優先於零缺失）

- **原則**：數據必須正確且沒過期。沿用舊值只是為了不缺失而掩蓋 fetch 問題時，等於掩耳盜鈴；誠實印出 unavailable，才能真正看見問題、進而解決。零缺失指零缺失「正確」的數據，不是不惜代價零空白；unavailable 暫時增加是可接受的過渡。
- **門檻**：同 T0 重跑沿用舊值之前，須先證明其資料日期是 T0；文件化落後來源另允 T0 之前最近一個台股交易日。日期過期或無法判定時一律不沿用，維持 unavailable（fail-closed）。T-1 以交易日計（`src/t0.py`，TWSE 休市日曆；日曆不可用時 fail-closed，只允 T0）：例如 T0=11/30（週一）時 11/27（週五）是前一交易日，允許沿用；T0=11/30、舊值 11/26（再往前一個交易日）則過期，不沿用。前一交易日的舊值只允許補缺值，不允許凍結本次新值（本次有 T0 新值時新值勝出）。唯一允許 T-1 的是前十大區段（期貨 §三-4、選擇權 §17）：其底層 TAIFEX 前十大資料集文件化落後約一日（最新 = T-1，見 `src/sources/taifex_official.py` 開頭註解與 `snap_top10_change` 契約）。
- **日期來源（優先順序）**：列內資料日期欄（重要市場等表，日期即在列中）→ 前十大區段日期行（§三-4、§17，選擇權分買權／賣權邊）→ 同表資料日期列（Gamma Wall／Flip、GEX 等表內的「…資料日期」列）→ 來源格「資料日期：」標示（融資維持率、履約價資料筆數等）→ 報告 T0（管線契約：未標示日期的列皆為 T0 資料；T0 本身取不到時不沿用）。
- **標籤隨值**：被沿用的前十大值，其日期／月份標籤一起帶回（新日期為 unavailable、舊日期通過門檻、且該邊表格確有沿用值時才帶）；日期行按舊行原樣帶回，不加修飾。
- **註記與 log**：擋下的格數與涉及列記入註記行「同 T0 年齡門檻：N 格因資料日期過期未沿用（維持 unavailable）」與 `[INFO] 同 T0 年齡門檻：擋下 N 格過期沿用…` log 行。
- **不變**：既有排除規則保留（借券餘額絕不沿用、OI 變化列絕不凍結、融資維持率缺值時不沿用、亞洲指數整批過期不還原、ADR 過期標記等）；同 T0 正常路徑（19:00 日盤 → 隔晨全日）保留——其舊值日期本來就是 T0，門檻通過。`--force-rewrite` 仍只取消「新舊皆有值沿用舊值」，缺值填空仍受門檻約束。
- **已知限制**：未標示日期的列以報告 T0 為預設日期（依管線契約推定，未獨立驗證）；門檻的嚴格檢查落在日期明確的區段（前十大、重要市場日期欄、Gamma／GEX 日期列）。T-1 已於 2026-12-10 改為交易日計（週一 T0 允許週五資料，連假後第一個交易日允許放假前最後一個交易日資料；前一交易日舊值只補缺值、不凍結本次新值）。
- **官方 Top10 CSV**：官方 `/OpenInterestOfLargeTradersOptions` 有時回 CSV（`application/octet-stream`）而非 JSON；11/30 run 當時程式只會 parse JSON 而失敗，CSV 解析修正於該 run 之後 40 分鐘落地（commit f72bc858 起）。現行程式 JSON／CSV 兩種格式都吃，行為由 `tests/test_taifex_official_top10_csv.py` 鎖住（TXO 202612 買權 30152／33956、賣權 21009／21659）。

## 2026-12-11 P0 寫死方向敘述（分析層審查第 1 步）

- **範圍**：接續「固定方向敘述」第 6 條，把其餘寫死的判斷／操作句改為依當日實際值條件生成；缺值時寫「方向未明／資料缺值」，不預設方向。
- **P 樞紐**（template 總覽 Bias 操作、五日趨勢判斷／操作、美股連動操作、選擇權關鍵價位判斷／操作）：現價高於樞紐才寫「在上方，尚未確認失守」與未來式「偏空觸發：跌破…」；現價低於樞紐寫「已跌破 P 樞紐」與過去式「偏空觸發已成立」；樞紐缺值寫「未能確認樞紐位置」。選擇權卡的 P 樞紐低於現價時才列為「下方觀察層次」，已跌破時標「已跌破，不再是下方支撐觀察位」。
- **美股連動**（template）：SOX／Nasdaq 100 同向決定「偏強／偏弱／漲跌分歧」；VIX 漲跌幅符號決定「回落／上升／持平」；亞洲多數方向決定「同步收跌／多數收跌／漲跌分歧／多數收漲／同步收漲」；台股當日漲跌幅符號決定「重挫／上漲／持平」；ADR 或 SOX 任一上漲才寫「不因 ADR 或 SOX 單日上漲追價」，否則寫「不因 ADR 或 SOX 單日跌幅恐慌追空」。低於樞紐時操作寫「能否收復 P 樞紐」，高於才寫「能否守住」。
- **三大法人**（template）：日／夜淨交易同負才寫「皆為負」，同正寫「皆為正」，一正一負分開列出口數；結論由現貨外資與期貨淨 OI 符號決定「偏空／偏多／方向分歧」；操作「賣超是否收斂」亦依現貨外資符號改寫。
- **主力三市透視**（builder `build_41_cards`）：結論與警示句依 `foreign_day` 符號條件生成（`classify_three_market` 判定一致／分歧／資料不完整）；負值寫「期貨流量偏空」「不因期貨單日淨賣超恐慌追空」，正值寫「偏多／淨買超追多」，缺值寫「期貨流量未見方向」。偏多／偏空確認條件的動詞（轉正／延續／轉負／持續偏空）亦隨現貨、選擇權、期貨三者符號改寫。兄弟卡「三市一致性」本已條件化，不動。
- **夜盤雙基準**（template＋builder）：概覽 KPI 與期貨分頁的夜盤漲跌（-1,273 點、-3.27%）標「相對前結算」，期貨夜盤表另有「夜盤相對日盤收盤 -1,235 點」一列，兩者基準不同、數字不同，不再以同一標籤「夜盤」並列而不解釋。
- **亞洲最佳表現**（template）：最佳報酬為正寫「領漲」，全數為負時最不負者才寫「相對抗跌」；最差報酬為正寫「漲幅最小」，為負寫「跌幅最大」；操作句「不將區域指數跌幅直接套用到台股」依漲跌家數多數改為「漲幅／跌幅／漲跌」。
- **測試**：builder 自測新增三市透視四組對照（20261210 分歧形、一致偏多、一致偏空、期貨流量缺值）與夜盤基準標籤；`tests/test_template_narratives.py` 以靜態防護＋Node 實際執行 template 字串，驗證 20261210 形與符號翻轉形兩邊的句子。

## 2026-12-11 分析層第 2 步：夜盤基差句、殖利率因子、歷史相似種子標籤

- **夜盤基差句**（template 期貨分頁基差卡）：原句「本例 -1,235 點：夜盤收盤較日盤高；負值則較低」把方向寫死，20261210 跨盤變化為負（夜盤收 37,695 − 日盤收 38,930 = -1,235）卻寫「較日盤高」。現依 `futuresNarrative.nightDelta` 符號條件生成：正寫「較日盤高」，負寫「較日盤低」，零寫「持平」，缺值寫「缺值」。同卡其餘句子為一般定義（正價差／逆價差說明、「夜盤收高也不保證次日日盤開高」），不綁定當日數值，不動。
- **美債 10Y 殖利率因子**（builder `V9Analyzer`）：原 lookup 以 `'10Y' in label.upper() or '10年' in label` 比對，但報告標籤為「美國 10 年期殖利率」（10 與 年期之間有空格），永遠比對不到，因子恆為 disabled。現以 `_is_10y_yield_label` 比對（去空白後含 `10Y` 或 `10年`）：「美國 10 年期殖利率」「US 10Y」「美國 10Y 殖利率」皆命中；「2 年期」「20 年期」「30 年期」不命中。20261210 日變化 -0.01pp，修復後因子為 active、raw -0.01、score 0.0（低於 ±0.05pp 門檻，故貢獻 0.0，當日不動 Bias——因子活了，分數規則本身未改）。
- **歷史相似種子標籤**（builder `seed_correlation_history_for_dashboard`）：原 seed 只把各報告存入 DB（`next_day_pct` 全為 NULL），主流程的 `update_next_day_pct` 每 build 只標最新一筆 prior row，故 `filled` 恆為 1，相似分析（需 ≥3 筆）永遠未啟用。現 seed 結束後以 `label_seeded_next_day_returns` 按連續報告收盤價標籤：除最後一筆（T0 當日，次日尚未發生）外，每筆 `next_day_pct = (次一報告收盤 − 本報告收盤) / 本報告收盤 × 100`。報告集有缺口時，標籤取「次一可用報告」收盤，與 `update_next_day_pct` 既有定義（最新 prior row 對當日收盤）一致。20261210 的 46 筆種子預期 filled 45（46−T0 當日）。（**2026-12-12 已修正此定義**：缺口標籤跨多個交易日屬錯誤標籤，現僅相鄰交易日才標，見文末 2026-12-12 條目。）`get_factor_win_rates_from_db` 讀同一批標籤列，勝率優化器亦隨之啟用（每因子需 ≥8 筆樣本才產出勝率）。
- **歷史相似日顯示區塊**（template 綜覽分頁 `d2`，Fix C 的 UI 收尾）：builder 早已算出 `historical`（`find_historical_similarity` 回傳 `{'avg_next_pct','positive_rate','negative_rate','top_days','count'}`，`top_days` 元組為 `(相似度, 日期, 當日 Bias, 隔日漲跌%)`，寫入 data JSON 的 `analysis.historical`），但 template 完全沒有 `historical`／`top_days` 引用，20261210 實測 live 頁六個分頁皆無「相似」／「隔日」字樣。現於綜覽分頁右欄第三張卡（`三大法人快照`之後、`Fl` 元件）補上「歷史相似日」卡：副標「樣本 N 天 · 隔日平均 ±x.x%」；表格列日期／相似度／當日 Bias／隔日漲跌（台股紅漲綠跌，`+`／`−` 顯式符號）；look 句列三天日期、相似度與隔日平均及漲跌比；compass 標小樣本描述性統計、僅作背景參考、不能直接推定明日方向；target 寫不單憑相似日交易，需與 Bias、法人籌碼與關鍵水位同步確認。`historical` 為 null 或 `count < 3` 時不畫表，副標寫「未啟用」，look 依 `db_status` 誠實寫原因（DB 不可用／有效樣本 filled/3 不足／本次未取得結果）。20261210 實測渲染：樣本 30 天 · 隔日平均 +1.3%；2026-10-16 相似度 93.4、Bias 33、隔日 -0.61%；2026-11-23 相似度 93.1、Bias 28、隔日 +8.99%；2026-11-18 相似度 91.8、Bias 36、隔日 -4.40%；隔日上漲 33%、下跌 67%。相似度計算、種子標籤與 Bias 數學皆未動，builder 未改。
- **測試**：builder 自測新增殖利率標籤六組對照（命中／不命中）、真實標籤形因子 active 驗證（raw -0.01、score 0.0）、僅 2Y 列時 disabled、正負大變化分數 ±0.5；`label_seeded_next_day_returns` 四筆合成收盤驗證（標 3 筆、值正確、最新一筆 NULL）；真實報告集 lookback=4 防護（tech fetch stub，rows 4、filled ≥3）。`tests/test_template_narratives.py` 新增夜盤基差句 Node 實際執行驗證（20261210 負值寫「較日盤低」、翻正寫「較日盤高」、缺值不判方向），舊句加入靜態防護清單；新增歷史相似日區塊三項測試——20261210 真實 payload Node 實際執行渲染（三角日期、相似度、隔日漲跌與摘要皆出現）、`historical=null` 且 filled 2／DB 不可用時誠實顯示未啟用且不畫表、template 靜態防護（卡片標題、`hist.top_days.map`、表頭、未啟用字樣皆存在）。

## 2026-12-11 分析層第 3 步：顯示問題（雙負號、因子條顏色、融券單位、GEX Flip、標籤截斷、主力意圖解碼）

- **雙負號**（template 橫條圖 `Hn`）：`formatValue` 在 decimals=0（全部 8 個 call sites 皆為預設值）時以 `g(x)` 取量級——`g` 保留負號——再於前方補一個 "-"，故 -100,001 畫成 "--100,001"、-83 畫成 "--83"。已改為量級取 `g(Math.abs(x))`（decimals>0 的 `toLocaleString` 分支本就用 `Math.abs`，未動）。其餘格式化器皆乾淨：`B`／`g`／`fmt` 單一負號、`signed`／`he`／`Ol` 標籤以條件 `+` 前綴、`v9SpotAbsoluteBars`、`gf` 皆用 `Math.abs`。20261210 驗證：外資期貨未平倉 -100,001 口、投信 +99,181 口、自營 -2,287 口、前十大 +16,146 口、外資現貨 -83 億元、投信 +18.4 億元，皆單一負號。
- **因子條顏色**（template `a2`、`Hn`、`Ol`、KPI、甜甜圈、甜甜圈外圈、`gf`）：**結論——台股慣例（紅漲綠跌）是有意設計，不改全站配色**。`a2` 因子條（正貢獻紅 `#ff6b6b`、點在中線右；負貢獻綠 `#3dd68c`、點在中線左）、KPI 磁磚、`gf` 漲跌（`tw` 旗標）、`u2` 甜甜圈、`i2` 融券儀表皆一致為台股慣例；棒棒糖圖說明亦寫「紅＝淨多；綠＝淨空」。唯一真正的不一致是 `Ol` 與 `Hn` 的**預設**顏色對調（正→綠、負→紅）：`Ol` 預設被日盤基差（+49.88 畫成綠，應為紅）與夜盤相對日盤變化（-1,235 畫成紅，應為綠，且同一數值在 KPI 磁磚為綠）兩個 call sites 採用；`Hn` 預設未被任何 call site 採用（8 處皆傳顯式台股顏色），仍一併修正為保險。`Ol` 預設現為 `(w?"#ff6b6b":"#3dd68c")`，`Hn` 預設同。未切換美股慣例（需使用者決策）。
- **融券／借券單位**（template 借券／融券圖）：三系列原混用單位——借券餘額 `sbl/1e4` 萬張（3,334.12 萬張）、借券賣出 `borrowedSell/1000` 千張（19,583.59 千張）、融券 `shortShares/1e4` 萬張（22.47 萬張）——同比例長條下，借券賣出實際較借券餘額小卻畫得約 5.9 倍長。已統一為**萬張**（`borrowedSell/1e4` = 1,958.36 萬張），圖註改為「單位：萬張；缺值不以 0 補圖。」（template 內「千張」已清零）。下方表格本就三列皆以「張」顯示，未動。
- **GEX extended／reference Flip 缺值**（builder、20261210）：**未接線，誠實缺值維持原樣**。`referenceFlip` 僅在當日 Flip 過期（日期 ≠ T0）時才作為 stale 代理填入；20261210 的 Flip（37,559.28、flipDate 2026-12-10、flipStatus current_day）是當日值，故 None 是設計如此，不是缺資料。`extendedFlip` 需 formal Flip 缺值＋gex_date==T0＋寬區間診斷 `found`；寬區間估計值（37,559.2845、`formal_wide_range_flip`、`found:true`）確實在 payload 內，但與 formal Flip（37,559.28）數值相同，接線只會重複顯示同一數值。T-1 快照 chain 不在 builder 可及範圍（本 build 只解析當日報告；2026-12-09 快照 chain 亦因 Fallback A 而缺失）。若日後要顯示「昨日 Flip」，需 builder 讀取前一日報告／快照，而非本步範圍。
- **標籤截斷**（template `a2`）：因子條名稱欄 `w-[80px]` 在 10px 字下截斷最長名稱「美債10Y殖利率變化」（約 98px：8 個中文字約 10px＋"10Y" 約 18px）。已放寬為 `w-[110px]`。其餘候選皆排除：`Nt` 牆圖有標籤去碰撞邏輯（最小 16px 間距、上移／回退）、`l2` 梯子標籤為單一詞元、`gf` 名稱設計上截 16 字且下方表格有全名、`Ol` 標籤以 "…" 截斷且桌面寬度足夠、KPI 磁磚數值桌面寬度足夠。本地無 Playwright，僅以程式碼量測驗證，未做截圖驗證；窄視窗行為未改。
- **主力意圖解碼**（builder `classify_three_market`／`three_market_text`，第 1 步殘留）：原 compass 無條件寫「外資在現貨、期貨流量、選擇權流量之間呈現方向分歧」（20261210 正確，三流同向時錯誤）。現依既有三市分類條件生成：一致偏多→「呈現方向一致，同向偏多」／「流量同向、意圖未明」；一致偏空→「呈現方向一致，同向偏空」／「流量同向、意圖未明」；方向分歧→原句／「流量分歧／意圖未明」；資料不完整→「方向未能完整確認（部分流量缺值）」／「方向未明」。20261210（外資現貨 -83 億、日盤期貨流量 -2,540 口、選擇權外資 +385 口）仍為方向分歧，敘述不變。
- **測試**：`tests/test_template_narratives.py` 新增 canvas 錄製 stub（`te` 立即執行 draw callback 並以假 ctx 記錄 `fillText` 文字與當時 `fillStyle`）與五項測試——`Hn` 20261210 未平倉／現貨億元值單一負號與預設顏色（-100,001 綠、+99,181 紅）、decimals=2 路徑、 `Ol` 基差 +49.9 紅／夜盤變化 -1,235.0 綠且無雙負號、借券三系列萬張換算（3,334.12／1,958.36／22.47）與「千張」靜態防護、`a2` 名稱欄 110px 靜態防護。builder 自測新增三市意圖四組對照（分歧／一致偏多／一致偏空／缺值）。

## 2026-12-11 分析層第 4 步：方法論（VIX 權重、外資評分、現貨死區、MACD、量能、GEX、新聞排序）

計分規則改動會直接移動 Bias——這是預期的。20261210：Bias 31 → **33**（仍偏空），有效因子 15/17 → **17/17**，貢獻總和 -19.22 → -16.83。逐項如下；細節與探針值由 `tests/test_step4_methodology.py`（38 項）鎖住。

- **VIX 權重上限**（builder `calculate_weights`）：VIX>25 檔曾把 us_sox 自適應權重 12→20（有效權重 19.4%，20261210 貢獻 -4.85，約佔 Bias 總移動的四分之一）。現行規則：**單一因子自適應權重上限 16 點**（基礎權重最高 13 點＋3 點緩衝），在 VIX 檔位與基差調整之後、勝率優化器之前套用。20261210：us_sox 20→16（有效權重 14.68%，貢獻 -3.67）；VIX<15 檔的現貨趨勢 13→18 亦同樣封頂為 16。勝率優化器仍可在封頂值上 ±2（自測：VIX 14 時現貨趨勢 16，勝率 0.7 時升至 18）。其他交易日隔離效果（僅封頂、不動其他分數）：20261120（VIX 35.89、SOX -1.0）Bias 13.86→14.43；20261106（VIX 25.64、SOX +0.6）Bias 38.78→37.02——封頂只削弱 SOX 單因子的推力，不改變其方向。
- **外資現貨連續評分**（builder `_interp_score`）：原分段 0 至 -200 億為同一檔（-10 億與 -83 億同為 -0.2）。現以錨點線性內插：(-800,-1.0)、(-500,-0.8)、(-350,-0.7)、(-200,-0.5)、(-100,-0.35)、(-50,-0.2)、(0,0)、(50,0.2)、(100,0.35)、(200,0.6)，區間外夾住。20261210：-83 億 → **-0.299**（原 -0.2）；探針：-10 億 → -0.04、-190 億 → -0.485。正向維持 +0.6 上限（外資買超的上限低於賣超，是既有不對稱設計，未動）。
- **現貨趨勢連續評分**（同 `_interp_score`）：原 ±1% 死區使 +0.64% 得 0.0。現錨點 (-3,-1.0)、(-2,-0.8)、(-1,-0.6)、(0,0)、(1,0.6)，區間外夾住；舊分段邊界值不變。20261210：+0.64% → **+0.384**（原 0.0）；探針：+0.5% → +0.30、-0.5% → -0.30、+1.5% → +0.6。舊規則「小跌給 -0.25、小漲給 0」的不對稱隨之取消，小漲跌改為按比例計分。
- **MACD 水位＋histogram**（builder）：原只看 histogram：20261210 MACD 水位 -1051.45（佔收盤 -2.70%）但 hist +114.21，卻得 +0.5（把「跌勢減速」讀成「動能轉正」）。現以**水位為主**（水位／收盤 ×100% 再以錨點 (-2,-1.0)、(-1,-0.6)、(-0.5,-0.3)、(0,0)、(0.5,0.3)、(1,0.6)、(2,1.0) 內插）、hist 為動能修正：hist 與水位**同向**時維持水位分數，**反向**時分數減半、永不翻轉；水位接近 0 時 hist 只給 ±0.3；水位缺值時退回舊 histogram 規則。20261210：**+0.5 → -0.5**（貢獻 +0.73 → -0.69）。raw_value 仍顯示 hist（114.21），reason 寫明水位與 hist 兩個數字。
- **量能因子接線**（builder）：量能（基礎權重 3）過去永遠 disabled，因為 `volume_ratio` 從未被填入——報告只有單日成交額，沒有均量比。現從技術指標三層來源（Yahoo `^TWII` quote volume、FinMind `Trading_Volume`）取成交量序列，以 `_calc_volume_ratio` 計算 **T0 量／前 20 日均量**（需 ≥15 筆、T0 量為正、前 20 筆至少 14 筆為正；T0 量為 0／缺值視為缺資料，不當成 0）；DB 備援層無成交量，該日因子仍 disabled。評分規則本身未改（≥1.2 倍且與漲跌同向才 ±0.5，否則 0）。20261210：Yahoo 實測 T0 量 2,870,900、前 20 日均量 4,229,795 → **ratio 0.6787，active、score 0.0**（低量不作方向推定）；20261120：ratio 1.1382（<1.2，score 0.0）。data JSON 的 `technical` 新增 `volumes`（近 30 筆）與 `volume_ratio`。
- **GEX 方向化規則**（builder）：GEX（基礎權重 7）過去因無方向化規則而 disabled。現行規則：**淨 GEX／總 GEX 比率 × 0.8**，線性計分、上限 ±0.8——正值表示造市商偏多 gamma（逢低買進／逢高賣出，下跌有支撐，偏多）；負值表示偏空 gamma（追弱賣出，偏空）。比率衡量 gamma 的單邊程度（-1 至 +1），0.8 上限避免模型估計值主導 Bias。需 gross 值才能定比率；gross 缺值或 ≤0 時仍 disabled（reason 保留「不等同市場多空方向」字樣，舊測試不動）。20261210：淨 44.54 億／總 107.82 億，比率 0.413 → **score +0.3305，貢獻 +1.06**。歷史比率分布（供校準）：20261116 -0.109、20261030 +0.205、20261210 +0.413、20261127 +0.733。
- **新聞相關性排序**（builder `rank_news_events`＋template `marketRelevant`）：報告新聞原按 feed 順序，首則是退休宅生活文（2026-12-09）。現 builder 在 parse 後以關鍵字相關性排序（相關性高者先，其次較新者先；每則加 `rel` 欄位供稽核）：台股／台積電／半導體／營收／期貨／外資／崩跌等市場詞每詞 +1（上限 6 分），退休宅／換屋／旅遊／美食等生活詞每詞 -3 分；短英文詞用字邊界比對（`AI` 用 `\bAI\b`，否則會誤中 "said"；`Fed` 用 `\bfed` 前綴以含 "Federal"）。20261210：首則改為「台股崩跌逾2000點 16檔千金股臉綠台達電跌破千元」（rel 6），退休宅文墊底（rel -9）；`analyze_news` 的首則句與 template 新聞列表皆隨之改為最相關者。template 的 `marketRelevant` 正則同步放寬（原只含總經／政策詞，現含台股／台積電／半導體／營收／期貨／外資／崩跌／重挫／千金股／ETF／0050／黃仁勳等），使 compass 的「具直接市場關聯」計數與排序一致；T0 前後／未核實時間的分流邏輯未動。
- **20261120 交叉驗證**（完整流程重跑，非僅改權重）：Bias 14 → **21**，有效因子 14/17 → 17/17。分解：us_sox 封頂＋重新正規化（-9.90 → -7.14）、GEX 新上線（+1.79）、量能新上線（0.00）、外資現貨細分（-1.49 → -2.25），另有 +1.12 來自**第 2 步的殖利率標籤修正**（舊 20261120 JSON 建於修正前，當時 yield 因子 disabled；重跑後 active、score +0.5）——該項不屬於第 4 步。
- **測試**：新增 `tests/test_step4_methodology.py`（38 項）：內插錨點／夾住／中點、外資與現貨趨勢探針值、MACD 六種情境（減速下跌、順向、減速上漲、水位近零、水位缺值、兩者皆缺）、VIX 封頂兩檔＋優化器仍可疊加、GEX 三種情境＋gross 缺值／為零、量能比率（兩日真實 Yahoo 區間、T0 量為零、歷史不足、高量正負向、低量為零）、新聞相關性（退休宅負分、崩跌高分、`AI` 字邊界、20261210 真實列表首尾、template 正則 Node 實測）、20261210 全表回歸（Bias 33、17/17、各分數與貢獻）與 20261120 全流程回歸（Bias 21、17/17）。另更新 `tests/test_builder_option_tables.py` 一項：新聞 parser 測試原釘住「首則＝feed 順序事件 1」，改為釘住「12 則皆保留、連結完整、`rel` 遞減、首則 rel 最高」。

## 2026-12-12 歷史標籤修正：相鄰交易日 gate、非交易日入庫 guard、死表移除

Bias 校準分析發現歷史 DB 標籤兩處錯誤，相似度與勝率優化器都在吃錯標籤：

- **`next_day_pct` 定義修正**（builder `update_next_day_pct`＋`label_seeded_next_day_returns`）：原定義「次一可用報告收盤」在報告缺口時跨 2/5/8 個交易日（2026-11-30 標籤 -5.45% 跨 8 日，真隔日 +1.02%）。現以 `src/t0.py` TWSE 交易日曆做相鄰 gate：僅當標籤日是該列的**下一個交易日**（`prev_trading_day(標籤日) == 該列日期`）才寫入，否則留 NULL 並 log 日期與跨距。日曆抓不到時同樣不標（誠實缺值優於錯誤標籤）；日曆失敗在 builder 內 memoize 且 timeout 5 秒，不逐列重試、不擋 build。現有 46 筆種子（至 20261210）中 3 筆跨缺口標籤（11-02→11-04、11-06→11-13、11-30→12-10）改為 NULL，filled 45→42；消費者皆以 `next_day_pct IS NOT NULL` 過濾，自動繼承正確性。
- **非交易日入庫 guard**（builder `seed_correlation_history_for_dashboard`＋`save_today_to_db`）：日期經日曆確認非 TWSE 交易日的報告不入庫（log 跳過），過濾在 lookback 切片之前，窗口以交易日報告計。日曆未知時照舊入庫並警告一次，不靜默丟資料。注意：2026-10-23 複本報告在 TWSE 公布日曆上是交易日（已核對官方 2026 休市表，10 月僅 10/09、10/10、10/25、10/26 休市；靜態備援日曆無誤），guard 本身擋不住它——該日屬未排程無交易日（Yahoo/FinMind 皆無 10/23 K 線），改以複本偵測處理，見下條。
- **`factor_performance` 死表移除**（builder `init_db`）：該表只被 CREATE、從未寫入（optimizer 即時從 `v9_pro_history` 現算）。現不再建立，舊 DB 初始化時一併 DROP；optimizer 邏輯未動。
- **測試**：新增 `tests/test_builder_history_label_gate.py`（11 項，mock 日曆）：相鄰/跨週末標籤、跨缺口留 NULL（兩條路徑）、跨假日相鄰、seeding 跳過非交易日報告、`save_today_to_db` 拒絕非交易日、日曆不可用不標籤但入庫照常、死表不存在且舊表被 DROP。builder 自測改以離線日曆 override 釘住（fixture 日期改 Tue–Fri 相鄰交易日；guard lookback 4→6，因 11-30→12-10 缺口對留 NULL，filled 4/6）。

## 2026-12-12 複本報告偵測（未排程無交易日）

- **背景**：2026-10-23 經 TWSE 官方 2026 休市表核對為交易日（10 月休市僅 10/09、10/10、10/25、10/26；`src/t0.py` 靜態備援日曆與官方一致），但 Yahoo ^TWII 與 FinMind 皆無 10/23 日 K（10/23 bar 收盤為 None，下一收盤 10/27），屬未排程無交易日（如天候休市，年度日曆不會列）。`DATA_REPORT_20261023` 帶著 10/22 收盤 46,041.43 原值（TWSE OpenAPI 備援來源）、開高低 unavailable，入庫後把 10/22 標籤歸零。日曆 guard 擋不住此類問題，偵測層改放在資料本身。
- **偵測規則**（builder `seed_correlation_history_for_dashboard`＋`_suspect_duplicate_spot`）：與前一筆保留報告比對，**收盤完全相同**且（開盤 unavailable，或開/高/低全 unavailable，或開/高/低與前一筆全完全相同）即視為可疑複本，跳過入庫並 log 證據（兩日日期、收盤、兩邊 O/H/L）。收盤相同本身不夠：合法平盤日開盤存在且不同，照常保留。偵測在非交易日 guard 同一預過濾階段、lookback 切片之前，窗口以真實報告計；比對對象為前一筆保留報告，連續複本亦擋得住。
- **接受的後果**：10/23 跳過後，10/22 的下一筆種子列是 10/27，相鄰 gate 因日曆上 `prev_trading_day(10/27)=10/23` 使 10/22 標籤留 NULL，即使真次一交易日報酬為 +0.12%。誠實缺值優於缺口標籤，不放寬 gate。現有報告集（至 20261211 共 47 份）僅 10/23 一筆被跳過，種子列 47→46、filled 43→41（至 20261210 則 46→45 列、filled 42→40）。
- **未修（記錄）**：daily-data 本身為無交易日產出了帶舊收盤的報告，屬資料層問題，本次僅在 builder 入庫層擋下。
- **測試**：`tests/test_builder_history_label_gate.py` 新增 6 項（複本開盤缺失跳過且 10/22 標籤 NULL、合法平盤保留並標 0.0、全 OHLC 相同跳過、收盤不同開盤缺失保留、首筆永不判複本、規則邊界開盤相同高點不同保留）；原 stub fixture 改為逐日不同收盤/開盤（原全同收盤無開盤會被新偵測正確判為複本）。
