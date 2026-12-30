# Cloudflare Workers 部署與驗收說明

> **版本狀態（2026-12-01）：** 依使用者最新確認，TAIFEX Worker **V1.8 已是正式部署版本**。V1.7 為前一版，不得再描述為目前正式版本。此文件描述的是 V1.8 現行基準及後續維護程序；任何後續程式變更仍須經使用者確認並由使用者手動部署。

## 1. Worker 與版本

| Worker | 正式版本 | 本次維護狀態 | 用途 |
|---|---|---|---|
| `taifex` | **V1.8** | 現行正式部署基準；後續維護變更待審核與手動部署 | TAIFEX / TXO 資料代理 |
| `twse-proxy` | `workers/twse-proxy_V1.2.js` | 本次無變更 | TWSE 資料代理 |

正式網址：`https://taifex.grichtoyang.workers.dev`

> **維護基準（2026-12-01 使用者明確指定）：** 後續 Worker 修改以 `phase2-p0-ui-fixes` 分支的 `workers/taifex-proxy_V1.8.js` 為唯一 Repo 基準，不再等待或混用 Library 中的 Cloudflare 程式碼副本。Cloudflare 線上環境仍是使用者確認的 V1.8，Repo commit 不會自動部署；本文件描述 Repo 部署候選內容，尚未部署前不得宣稱線上已具備這些修正。正式部署仍須使用者手動批准及操作。

## 1.1 2026-12-01 維護差異（尚未部署）

本輪依 2026-11-30 T0 / 2026-12-01 daily-data 報告與程式靜態審查，已在 Repo 建立下列維護修改：

- `/futures-institutional`：加入指定日期查詢及回傳日期一致性驗證。
- `/options-day-call-put`：加入指定日期查詢；資料日期不符或 Call/Put 不完整時回傳 unavailable。
- `/futures-institutional-oi-history`：保留舊版預設 6 日相容性，新增 `days=2`；Python builder 僅要求 T0 與 T-1，且驗證每筆實際日期。
- Python builder 優先重用 history 的 T0 OI，避免再獨立抓一次相同 T0 資料；history 缺少已驗證 T0 時才回退單日端點。
- Worker 一般 TAIFEX GET 與 OpenAPI GET 加入明確 timeout。
- OI History 的 T0 查詢若失敗、拋出例外或日期不符，立即回傳 502，不允許將 T-1 資料錯標為 T0。
- Snapshot Chain 僅在通過最低資料完整性條件後才可寫入 bundle；新增當日 pending marker 與半小時 Cron 補抓流程。
- `/snapshots/write-now` 改為 fail-closed：Secret 缺失回傳 503，錯誤 key 回傳 403。
- Python 官方選擇權前十大端點新增 CSV／BOM／UTF-8、Big5 解析及日期正規化。

**上述 Repo 修改仍未完成測試及 Cloudflare 部署。** 使用者已指定 Repo Worker 作為維護基準，因此不再以 Library 副本差異阻擋 Repo 修改；但 Repo 候選仍須完成程式審查、測試，並由使用者手動部署。Python 與 Worker 必須作為相容的一組版本驗收，不可只部署其中一側。

V1.8 現行功能基準：
- Compact endpoint 設定 75 秒共用 deadline。
- TXO Chain 仍保留 V1.6 的 25 秒內部 deadline。
- Delta 與 TAIEX 指數請求在 Chain 完成後平行執行，並共用 compact deadline。
- 兩項平行工作使用 `Promise.allSettled`，保留各自成功結果；單項意外失敗會留下明確的 unavailable reason / diagnostics。
- 增加 compact stage timing / outcome diagnostics。
- `/health` 版本字串仍為 `V1.8 — Repo baseline with same-day snapshot recovery`；V1.7 direct historical Delta CSV 功能完整保留。

Repo Worker 快照與 Cron 候選行為（尚未部署）：
- 每日快照 Cron 使用既有排程 `30 8 * * 2-6`（UTC，台北時間 16:30）；首次收集每個資料集，Chain 在該次 invocation 只抓取 1 次，單次 Chain deadline 25 秒。
- Chain 寫入快照前需通過完整性檢查：至少 100 筆、Call 與 Put 各至少 30 筆、合約 key 不重複、每個到期月份的 Call／Put 履約價集合一致、OI 欄位完整度至少 95%。未通過視為 Chain unavailable。
- 若當日 Chain 或衍生 walls 缺失，先保存可用的 partial bundle，再於同一個 `SNAPSHOTS` KV Namespace 建立 `snapshot-pending:YYYY-MM-DD` marker。其他資料集缺失但 Chain／walls 齊全時，不會無意義地重抓 Chain。
- 另外設定 `*/30 * * * *` Cron Trigger。程式以 `event.cron` 區分：這個 Trigger **只檢查當日 pending**，到期後最多執行一次 Chain 補抓，不會重新收集 top10、法人部位或整份 bundle。
- 當日最多 4 次額外 Chain 補抓；排程間隔為初次失敗後 30 分鐘，再依序 30／60／60 分鐘。成功且可產生 walls 後，更新原日期 bundle 並清除 pending；四次額外補抓仍失敗則標記 exhausted，不再重試。
- Pending 僅處理當日，不包含 45 日歷史 pending 掃描。KV marker 損壞或快照本體遺失時不會用即時資料重建歷史 bundle。
- 新快照若不完整，不會覆蓋同日已存在的 complete bundle，也不會覆蓋已有 Chain 與 walls 的 bundle；避免暫時性上游失敗破壞先前有效資料。
- `/snapshots/bundle` 是唯讀端點，不發出上游 Chain 請求、不重試、不寫入 KV。若指定日期不存在，現行程式可能回傳不晚於請求日期的最近快照，回應會同時列出 `date` 與 `requested_date`；呼叫端必須核對兩者。
- `/snapshots/write-now` 僅供受控手動操作；`SNAPSHOT_KEY` 未設定時回傳 503，key 不符回傳 403。若新結果會覆蓋既有 complete bundle 或既有 Chain／walls，則跳過寫入並回傳 409。此手動端點不建立 pending marker；一般唯讀驗收不得呼叫此端點。
- 每次 Cron invocation 只執行一個 Chain 請求，降低 Free plan 每次 invocation 的 CPU 工作量；Cloudflare Workers Free Cron CPU limit 為 10 ms，網路等待不計入 CPU time，但 HTML／JSON 解析及資料處理仍計入。實際 CPU 使用量須在 Cloudflare 部署後觀察，靜態檢查不能代替量測。
本次不更改資料來源、GEX 計算公式、expiry selection、其他資料端點或 daily-data workflow。

## 2. 部署前必要檢查（唯讀）

本 Repo 沒有 `wrangler.toml` 或其他 Wrangler 設定檔；本文件所述流程是 Cloudflare Dashboard 手動部署。不得因 Repo 缺少設定檔而建立新 Worker、KV Namespace 或 Secret。

在 Cloudflare Dashboard → Workers & Pages → 既有 `taifex` Worker，先記錄：

1. Worker 名稱與正式網址，確認目標是既有 `taifex`，不是新建 Worker。
2. 現行 Deployment / Version ID、部署時間及可回滾版本。
3. Settings / Bindings：KV binding 名稱必須仍是 `SNAPSHOTS`，並確認 Namespace ID 與目前正式環境相同。不要新建 Namespace 或更換 ID。
4. Triggers / Cron Triggers：確認既有每日快照排程並記錄 cron expression。過往 Dashboard 紀錄為週一至週五 08:30 UTC（`30 8 * * 2-6`，台北時間 16:30），但部署當下必須以 Dashboard 現況為準。保留該每日排程，另外增加 `*/30 * * * *`（每 30 分鐘）作為 Chain 同日恢復 Trigger；不得以新排程取代原每日快照排程。
5. Variables and Secrets：必須確認 `SNAPSHOT_KEY` 存在且保留原值；只確認存在狀態，不讀取、不複製、不洩露 Secret 值。**若 `SNAPSHOT_KEY` 不存在，部署前仍標記 BLOCKED**：Worker 已改為 fail-closed；Secret 缺失或空值時，`/snapshots/write-now` 一律回傳 503，只有 Secret 存在且 query key 完全相符才會執行寫入。此時不會因缺少 Secret 而允許未授權寫入，但手動快照端點將無法使用。部署前仍須確認 Secret 存在並保留原值；不得移除或清空此 Secret。
6. 記錄正式環境目前的 V1.8 Deployment / Version ID，並確認 Cloudflare Deployments / Versions 可回滾至該版本。

任一項無法確認，標記 **BLOCKED**，停止部署。

## 3. 部署步驟（僅在使用者明確批准後）

本次只更新既有 `taifex` Worker，不部署 `twse-proxy`，不建立資源。

1. 在 Cloudflare Dashboard 開啟既有 `taifex` Worker。
2. 再次確認並記錄目前正式 V1.8 Deployment / Version ID。
3. 開啟 Edit code，將分支 `phase2-p0-ui-fixes` 中 `workers/taifex-proxy_V1.8.js` 的完整內容貼入。
4. 確認程式碼沒有截斷，且既有 `SNAPSHOTS` binding、Cron、Secret 均保留。
5. 只有在上述檢查完成且使用者已明確批准時，才執行 Save and deploy。
6. 不要在本次部署流程中呼叫 `/snapshots/write-now`、手動寫 KV、觸發 GitHub `daily-data` 或修改其他 Worker。

## 4. 部署後驗收（唯讀 GET）

所有驗收只使用 GET。先查 Health，再測端點；保留 HTTP status、完整 JSON、時間戳及 Cloudflare Deployment Version。

### 4.1 Health / 版本

```bash
curl -i https://taifex.grichtoyang.workers.dev/health
```

預期：
- HTTP 200
- `ok: true`
- `service: "taifex-proxy"`
- `version` 應回報 `V1.8 — Repo baseline with same-day snapshot recovery`。

若 `version` 未回報 V1.8，表示尚未部署正確版本；停止後續驗收並評估回滾。

### 4.2 Compact endpoint（核心驗收）

以已知可查詢的交易日替換日期：

```bash
curl -i "https://taifex.grichtoyang.workers.dev/options-market-structure-compact?date=YYYY-MM-DD"
```

驗收：
- HTTP 200 時，確認回應日期與請求日期一致。
- 確認 Chain、Delta、TAIEX 的 found / reason / diagnostics 狀態能分辨成功與失敗。
- 確認有 compact stage timing 診斷，能分辨 `chain_fetch` 與 `delta_taiex_parallel`。
- 單一 Delta 或 TAIEX 失敗時，另一項成功結果仍應保留；不可因單項例外而丟棄另一項成功結果。
- 若 Chain 不可用，應回傳明確錯誤，不得偽裝成成功或以 0 代替缺值。
- 上游暫時性錯誤可造成明確 unavailable / 非 2xx；須區分上游故障與 Worker runtime exception，不可只因一次上游故障判定程式部署失敗。
- 75 秒是 endpoint deadline，不代表每次都會耗滿 75 秒，也不保證整體 daily-data 一定低於 3 分鐘。

### 4.3 既有端點抽查

```bash
curl -i "https://taifex.grichtoyang.workers.dev/options-key-levels?date=YYYY-MM-DD"
curl -i "https://taifex.grichtoyang.workers.dev/futures-options-chain?date=YYYY-MM-DD"
curl -i "https://taifex.grichtoyang.workers.dev/options-gamma-levels?date=YYYY-MM-DD"
```

確認 HTTP 狀態、日期、欄位及既有錯誤診斷語意沒有回歸。若上游不可用，記錄其明確錯誤，不得把缺值當成 0。

### 4.4 Snapshot KV（唯讀）

只有確認原有 `SNAPSHOTS` binding 仍存在且 Namespace ID 相同後才執行：

```bash
curl -i "https://taifex.grichtoyang.workers.dev/snapshots/bundle?date=YYYY-MM-DD"
```

確認既有快照可讀、日期與內容符合預期；若該日期 Chain 曾缺失，觀察 Cron 自動補抓後 `chain_status` 是否變成 `complete`。本驗收絕不呼叫 `/snapshots/write-now`，避免手動新增或覆寫 KV 資料。

### 4.5 上線判定

- **PASS**：Health 回報 V1.8；既有端點抽查無回歸；KV bundle 可讀；缺失 Chain 能由後續 Cron 自動補回並通過驗證；Cron / binding / Secret 保留。
- **FAIL**：版本錯誤、Worker runtime exception、既有端點回歸、KV binding 遺失或資料 schema 被破壞。
- **BLOCKED**：Cloudflare 設定或 rollback target 無法確認。
- **NOT TESTED**：尚未執行的上游情境、單項失敗保留測試或未能觸發的市場資料情境。不得以靜態測試取代真實環境驗收。

正式上線驗收 PASS 前，不得宣稱 V1.8 已完成部署驗證。部署 Worker 與觸發 `daily-data` 是兩個不同操作；後者仍須使用者自行手動觸發。

## 5. 回滾

若 Health、Worker Runtime、compact endpoint 或既有端點出現部署引入的異常：

1. 停止後續驗收與其他變更。
2. 在 Cloudflare Dashboard → Deployments / Versions，選擇本次維護部署前記錄的正式 V1.8 Deployment / Version 執行 Rollback。
3. 若需手動貼回程式碼，使用部署前記錄的 Cloudflare Deployment / Version 回滾；不要把 Repo 最新檔案當成線上回滾副本。
4. 回滾後重新查詢 `/health`，確認回報回滾目標版本及其版本字串。
5. 記錄錯誤時間、HTTP status、回應內容、Deployment Version 與回滾結果。

## 6. 相關版本

- `workers/taifex-proxy_V1.8.js`：使用者指定的 Repo 維護基準；最新 commit 仍須手動部署，不能等同 Cloudflare 線上版本。
- `workers/taifex-proxy_V1.7.js`：前一版歷史程式碼，僅供差異比對或回溯，不代表目前正式部署版本。
- 正式環境目前版本依使用者 2026-12-01 確認為 V1.8。Repository 後續 commit 不會自動改變 Cloudflare 部署；若程式碼有新修改，仍須手動部署並以 `/health` 與 Deployment Version 驗收。
- `workers/taifex-proxy_V1.6.js`：歷史版本程式碼基準。
- `workers/taifex-proxy_V1.5.js`、`V1.4.js`：歷史版本。
- `workers/twse-proxy_V1.2.js`：本次不變更。

Python 使用既有 `TAIFEX_PROXY_BASE_URL`；Worker 版本文件更新不代表變更 Python URL、資料 schema、其他資料來源或 daily-data workflow。


## 2026-12-01 maintenance patch — Repo V1.8 (not yet approved for deployment)

The following changes are now present on `phase2-p0-ui-fixes`; they are repository changes only and do not alter the deployed Cloudflare Worker.

- Python `src/sources/taifex_official.py`: normalize official large-trader CSV Chinese headers (date, contract, call/put side, trader type, settlement month, Top-10 buy/sell); decode UTF-8-SIG / Big5 and strip a real BOM.
- Python proxy consumer: reject Worker Top-10 responses whose actual date or contract month differs from the requested date/month.
- Worker Top-10 endpoints: reject futures date/month mismatch; require options Call and Put data to share the selected actual date and requested month.
- Worker institutional parsers: require exactly one Foreign, Investment Trust and Dealer row; reject duplicate institutions and missing/non-numeric required values while preserving numeric zero.
- Snapshot coverage: Top-10 futures is scoped to one actual source date; Chain must pass the existing `validateSnapshotChain` contract; Walls must contain Call Wall, Put Wall, Max Pain and primary expiry fields. Empty objects no longer count as complete.
- Snapshot writes: scheduled/manual writes and pending Chain recovery re-read the latest KV bundle and preserve valid existing Chain/Walls or refuse a complete-to-partial regression.

**KV concurrency limitation:** Cloudflare KV does not provide compare-and-swap here. The final re-read/merge narrows stale-bundle overwrites but cannot serialize concurrent invocations; a write can still occur between the final read and put. This patch does not claim to provide an atomic lock. A strict no-race guarantee would require an atomic coordinator/storage primitive (for example, a Durable Object), which is outside this patch and would require explicit infrastructure approval.

### Validation boundary

- Worker JavaScript syntax compilation: PASS (V8 `new Function` syntax-only compilation of the fetched Repo source).
- Worker parser/coverage logic harness: PASS for complete institutional rows, rejection of missing numeric values, valid Chain/Walls fixture and complete coverage fixture.
- Python regression tests: NOT TESTED (no Python test runner was invoked).
- Full Worker HTTP/TAIFEX integration tests: NOT TESTED.
- Cloudflare KV concurrency under real simultaneous Cron/manual invocations: NOT TESTED; KV atomicity remains a known limitation.
- Cloudflare deployment and post-deployment GET checks: NOT DONE.

Do not deploy this Repo candidate until the Python regression suite and Worker endpoint/contract tests have been run and reviewed. No Cloudflare settings, Cron expressions, bindings, secrets, deployments or daily-data workflows were changed by this patch.

## twse-proxy V2.0 晚間快照（2026-12-25 使用者核准，待手動部署）

白話：每晚 23:45（台北）自動把融資融券、大盤開高低收、借券存一份備份；
隔天早上上游掛掉時，報告自動用備份補缺格（日期嚴格核對，不拿舊值充數）。

部署步驟（Cloudflare Dashboard）：
1. Workers & Pages → 既有 `twse-proxy` Worker（不要新建）。
2. Settings → Bindings → 新增 KV Namespace binding，名稱必須是
   `TWSE_SNAPSHOTS`（可新建一個 Namespace 給它，或與 taifex 共用同一個；
   key 前綴 `twse-snapshot:` 不會撞 taifex 的 key）。
3. Settings → Triggers → Cron Triggers 新增 `45 15 * * 1-5`
   （UTC；= 台北 23:45 週一至週五，在借券 22:30/23:30 發布之後）。
4. Edit code 貼入 `workers/twse-proxy_V2.0.js` 全文 → Save and deploy。
5. 驗收（唯讀）：`curl https://twse-proxy.grichtoyang.workers.dev/health`
   應回 V2.0；次一交易日晚 23:45 後查
   `/snapshots/bundle?date=YYYY-MM-DD` 應 complete=true、三資料集齊全。
   首晚若某資料集 missing，屬上游發布時間待實測，隔天早上仍誠實缺失、不存錯值。
6. 回滾：Deployments 選前一版（V1.2）即可；KV 與 Cron 可留著不影響舊版。

注意：部署前 Python 種子消費已上線但讀不到 bundle，會誠實維持原缺失行為；
部署後下一個交易日晚間才開始有備份，不回溯補存過去日期。

## twse-proxy V2.1 借券錯值修正（2026-12-29 候選，未部署）

白話：V2.0 首晚收集把上市借券賣出增減存成約 700 倍的錯值
（TWT93U 有兩個「前日餘額」欄，抓到融券段那個）。V2.1 改抓
借券賣出段的正確配對，並加滾動恆等式檢查：不平就拒存該欄、
誠實缺失，不存錯值；每個子來源另寫 diagnostics，缺項時能分辨
上游未發布還是抓取/解析失敗。今日報告主來源正常時不受影響，
這是修備援層的洞。

部署步驟（Cloudflare Dashboard）：
1. Workers & Pages → 既有 `twse-proxy` Worker（不要新建）。
2. KV 綁定 `TWSE_SNAPSHOTS` 與 Cron `45 15 * * 1-5` 都不改。
3. Edit code 貼入 `workers/twse-proxy_V2.1.js` 全文 → Save and deploy。
   趕在當晚 23:45（台北）收集前部署，該晚備援即存對值並留 diagnostics。
4. 驗收（唯讀）：`curl https://twse-proxy.grichtoyang.workers.dev/health`
   應回 V2.1；次一交易日晚 23:45 後查
   `/snapshots/bundle?date=YYYY-MM-DD`，確認 diagnostics 各子來源狀態、
   借券增減為合理量級。已存的舊 bundle 錯值不回溯修正。
5. 回滾：Deployments 選前一版（V2.0）即可；KV 與 Cron 不需動。

測試：`tests/test_twse_worker_v21.py`（node 實跑 Worker JS＋mock
fetch/KV，含 2026-12-28 實證數字、恆等式拒存、diagnostics 分類）。
