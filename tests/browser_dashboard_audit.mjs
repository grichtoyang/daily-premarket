import { chromium } from "playwright";
import fs from "node:fs";
import path from "node:path";
import { makeWarner, auditStatus, applyVisualWarningsToLamp, reinjectDashboardData } from "./audit_tiers.mjs";

// Severity tiers (2026-12-23 user-approved A): data/content defects
// throw and block publish; pure visual defects (label overlap,
// overflow, layout) warn() and publish proceeds with the warning
// recorded in report.json, the Actions log and the lamp note.
const auditStartedAt = Date.now();
const warnings = [];
const warn = makeWarner(warnings);

const htmlPath = process.env.DASHBOARD_HTML || "dashboards/v9-pro-20261030.html";
const outDir = process.env.AUDIT_OUT || "artifacts/dashboard-browser-audit";
if (!fs.existsSync(htmlPath)) throw new Error(`Dashboard HTML not found: ${htmlPath}`);
fs.mkdirSync(outDir, { recursive: true });

const tabs = [
  { label: "總覽", key: "overview" },
  { label: "現貨", key: "spot" },
  { label: "重要市場", key: "markets" },
  { label: "期貨", key: "futures" },
  { label: "選擇權", key: "options" },
  { label: "綜合分析", key: "synthesis" }
];
const errors = [];
const results = [];
let fatal = null;
const browser = await chromium.launch({ headless: true });
try {
  for (const viewport of [{ name: "desktop", width: 1440, height: 1000 }, { name: "tablet", width: 1024, height: 900 }, { name: "mobile", width: 390, height: 844 }]) {
    const page = await browser.newPage({ viewport: { width: viewport.width, height: viewport.height }, deviceScaleFactor: 1 });
    page.on("pageerror", error => errors.push(`${viewport.name}: ${error.message}`));
    page.on("console", message => {
      if (message.type() === "error") errors.push(`${viewport.name} console: ${message.text()}`);
    });
    // Record every canvas fillText so the audit can fail on chart labels
    // overprinting each other (2026-12-16 user report: overlapping numbers
    // on options charts). Coordinates are CSS px (charts scale by DPR).
    await page.addInitScript(() => {
      window.__chartTexts = [];
      const ids = new WeakMap();
      let seq = 0;
      const orig = CanvasRenderingContext2D.prototype.fillText;
      CanvasRenderingContext2D.prototype.fillText = function (text, x, y, ...rest) {
        try {
          if (!ids.has(this.canvas)) ids.set(this.canvas, ++seq);
          const fs = parseFloat((this.font.match(/([\d.]+)px/) || [])[1] || 10);
          window.__chartTexts.push({
            c: ids.get(this.canvas), t: String(text), x, y,
            w: this.measureText(String(text)).width, fs,
            align: this.textAlign, base: this.textBaseline
          });
        } catch (e) { /* recording must never break rendering */ }
        return orig.call(this, text, x, y, ...rest);
      };
    });
    // The dashboard is a self-contained file:// page except the Google
    // Fonts @import in the template <style>. domcontentloaded waits on
    // that stylesheet, so a slow CI egress path to fonts.googleapis.com
    // timed out page.goto at 30s in V9 #849 even though the page itself
    // was fine (#848 passed with the same template head). The audit does
    // not need webfonts: fulfill external requests with an empty 200 so
    // layout/text checks stay deterministic and offline.
    await page.route(/^https?:\/\//, route =>
      route.fulfill({ status: 200, contentType: "text/css", body: "" }));
    try {
      await page.goto("file://" + path.resolve(htmlPath), { waitUntil: "domcontentloaded" });
    } catch (error) {
      // One retry: a genuine render hang fails both attempts and the
      // waitForSelector/waitForFunction below; a transient stall does not.
      await page.goto("file://" + path.resolve(htmlPath), { waitUntil: "domcontentloaded" });
    }
    await page.waitForSelector("#root", { state: "attached" });
    await page.waitForFunction(() => document.querySelector("#main-content")?.innerText?.trim().length > 0, null, { timeout: 30000 });

    for (let index = 0; index < tabs.length; index++) {
      const tab = tabs[index];
      const button = page.locator(`button[data-tab="${tab.key}"]`);
      await button.waitFor({ state: "visible", timeout: 15000 });
      const beforePulse = await page.locator("#main-content").getAttribute("data-pulse");
      await page.evaluate(() => { window.__chartTexts = []; });
      await button.click();
      try {
        await page.waitForFunction(({ key, beforePulse }) => {
          const nav = document.querySelector(`button[data-tab="${key}"]`);
          const main = document.querySelector("#main-content");
          const pulse = main?.getAttribute("data-pulse");
          const text = main?.innerText?.trim() || "";
          const canvases = [...(main?.querySelectorAll("canvas") || [])]
            .filter(c => c.getBoundingClientRect().width > 0 && c.getBoundingClientRect().height > 0).length;
          return nav?.getAttribute("data-active") === "1" &&
            pulse !== beforePulse && text.length >= 100 && canvases >= 1;
        }, { key: tab.key, beforePulse }, { timeout: 10000 });
      } catch (error) {
      const state = await page.evaluate(() => ({
          activeTab: [...document.querySelectorAll("button[data-tab]")].find(b => b.getAttribute("data-active") === "1")?.getAttribute("data-tab") || null,
          pulse: document.querySelector("#main-content")?.getAttribute("data-pulse") || null,
          mainTextLength: document.querySelector("#main-content")?.innerText?.trim().length ?? 0,
          canvases: document.querySelectorAll("#main-content canvas").length,
          visibleText: document.querySelector("#main-content")?.innerText?.slice(0, 240) ?? ""
        }));
        throw new Error(`${viewport.name} / ${tab.label}: tab content did not become ready; state=${JSON.stringify(state)}; pageErrors=${errors.join(" | ")}; cause=${error.message}`);
      }
      if (tab.key === "overview") {
        // Volume-profile overlay must self-label VAH/VAL/POC when the
        // profile is available (2026-12-19: VA was invisible, labels
        // merged into neighbouring ladder levels).
        const vaCheck = await page.evaluate(() => {
          const prof = window.DASHBOARD_DATA?.analysis?.volume_profile;
          if (!prof || prof.status !== "ok" || !prof.chart_buckets?.length)
            return null;
          const svgTexts = [...document.querySelectorAll("#main-content svg text")]
            .map(e => e.textContent || "");
          const bodyText = document.querySelector("#main-content")?.innerText || "";
          return {
            labels: ["VAH ", "VAL ", "POC "].filter(t =>
              svgTexts.some(x => x.startsWith(t))),
            bucketNote: bodyText.includes(prof.chart_bucket_pts + "點桶"),
            vaNote: bodyText.includes("價值區VA"),
            nightNote: !prof.night_profile?.chart_buckets?.length
              || bodyText.includes("前一夜盤量價分布")
          };
        });
        if (vaCheck && (vaCheck.labels.length !== 3 || !vaCheck.bucketNote
            || !vaCheck.vaNote || !vaCheck.nightNote)) {
          throw new Error(`${viewport.name} / 總覽: volume profile VA labels missing: ${JSON.stringify(vaCheck)}`);
        }
        // Glossary (2026-12-22): collapsed 名詞說明 under key-band
        // chart must exist, start closed, define P樞紐/Max Pain etc.
        const glossCheck = await page.evaluate(() => {
          const det = [...document.querySelectorAll("#main-content details")]
            .find(d => (d.querySelector("summary")?.textContent || "").includes("名詞說明"));
          if (!det) return { exists: false };
          const t = det.textContent || "";
          return { exists: true, closed: !det.open,
            terms: ["P 樞紐","Max Pain","Gamma Flip","VWAP","Bias","主進 / 主停 / 主目"].filter(x => t.includes(x)),
            overflow: det.scrollWidth > det.clientWidth + 1 };
        });
        if (!glossCheck.exists || glossCheck.terms.length !== 6) {
          throw new Error(`${viewport.name} / 總覽: glossary missing/incomplete: ${JSON.stringify(glossCheck)}`);
        }
        if (!glossCheck.closed || glossCheck.overflow) {
          warn(`${viewport.name} / 總覽: glossary layout (closed=${glossCheck.closed}, overflow=${glossCheck.overflow})`);
        }
        // Night overlay toggle (default OFF) + VWAP labels (2026-12-19:
        // chart looked messy with night always on; VWAP was text-only).
        const vwapCheck = await page.evaluate(() => {
          const prof = window.DASHBOARD_DATA?.analysis?.volume_profile;
          if (!prof || prof.status !== "ok" || !prof.chart_buckets?.length)
            return null;
          const svgTexts = [...document.querySelectorAll("#main-content svg text")]
            .map(e => e.textContent || "");
          const bodyText = document.querySelector("#main-content")?.innerText || "";
          const toggle = [...document.querySelectorAll('#main-content button[role="switch"]')]
            .find(b => (b.textContent || "").includes("夜盤量價疊加"));
          return {
            hasNight: !!prof.night_profile?.chart_buckets?.length,
            toggle: !!toggle,
            toggleOff: toggle?.getAttribute("aria-checked") === "false",
            // Single full-day VWAP (day-only label if night missing).
            vwapLabel: prof.vwap_day == null
              || svgTexts.some(x => x.startsWith("全日VWAP ")
                || x.startsWith("日盤VWAP "))
              || bodyText.includes("超出圖面範圍未入圖"),
            vwapNote: prof.vwap_day == null
              || bodyText.includes("全日VWAP")
              || bodyText.includes("日盤VWAP"),
            noSplitVwap: !svgTexts.some(x => x.startsWith("夜VWAP ")
              || x.startsWith("日VWAP ")),
          };
        });
        if (vwapCheck && ((vwapCheck.hasNight && (!vwapCheck.toggle || !vwapCheck.toggleOff))
            || !vwapCheck.vwapLabel || !vwapCheck.vwapNote
            || !vwapCheck.noSplitVwap)) {
          throw new Error(`${viewport.name} / 總覽: night toggle/VWAP check failed: ${JSON.stringify(vwapCheck)}`);
        }
        // Chip visibility (2026-12-19): Max Pain/walls merged into
        // bands or far levels must still label themselves on chart.
        const chipCheck = await page.evaluate(() => {
          const lad = window.DASHBOARD_DATA?.analysis?.level_ladder;
          if (!lad?.levels?.length) return null;
          const kinds = {call_wall:"Call Wall",put_wall:"Put Wall",
            gamma_wall:"Gamma Wall",flip:"Gamma Flip",max_pain:"Max Pain"};
          const found = new Set();
          [...(lad.levels||[]),...(lad.far_levels||[])].forEach(en =>
            (en.sources||[]).forEach(src => { if (kinds[src.kind]) found.add(kinds[src.kind]); }));
          const svgTexts = [...document.querySelectorAll("#main-content svg text")]
            .map(e => e.textContent || "");
          const bodyText = document.querySelector("#main-content")?.innerText || "";
          return {
            expected: [...found],
            labelled: [...found].filter(label =>
              svgTexts.some(x => x.includes(label + " "))),
            note: bodyText.includes("邊緣箭頭"),
          };
        });
        // Parallel measured variants (2026-12-19): if present in
        // payload, cards must show 量測中未證實 badge/title.
        const variantCheck = await page.evaluate(() => {
          const scen = window.DASHBOARD_DATA?.analysis?.trade_plan?.scenarios || [];
          const measuring = scen.filter(x => x.measuring);
          const bodyText = document.querySelector("#main-content")?.innerText || "";
          return { n: measuring.length,
            titles: measuring.map(x => x.title),
            shown: measuring.every(x => bodyText.includes(x.title)),
            badge: !measuring.length || bodyText.includes("量測中未證實") };
        });
        if (!variantCheck.shown || !variantCheck.badge) {
          throw new Error(`${viewport.name} / 總覽: measuring variant cards not labelled: ${JSON.stringify(variantCheck)}`);
        }
        // Ladder label guardrails (2026-12-24): capped displacement,
        // leader line when displaced, label-line association intact.
        // A label detached from its price line misleads trading, so
        // violations BLOCK (content), unlike pure overlap warnings.
        const ladderLabelCheck = await page.evaluate(() => {
          const labels = [...document.querySelectorAll(
            "#main-content svg text[data-label-id]")];
          const leaders = new Set([...document.querySelectorAll(
            "#main-content svg line[data-leader-for]")]
            .map(e => e.getAttribute("data-leader-for")));
          const violations = [];
          for (const e of labels) {
            const id = e.getAttribute("data-label-id");
            const disp = Number(e.getAttribute("data-displacement"));
            const cap = Number(e.getAttribute("data-label-cap"));
            const anchorY = Number(e.getAttribute("data-anchor-y"));
            const labelY = Number(e.getAttribute("data-label-y"));
            if (!Number.isFinite(disp) || disp > cap + 0.01)
              violations.push(`${id}: displacement ${disp} > cap ${cap}`);
            if (Math.abs(Math.abs(labelY - anchorY) - disp) > 4.5
                && !id.startsWith("chip-far") && !id.startsWith("mtf-"))
              violations.push(`${id}: label/anchor mismatch`);
            const fs = Number(e.getAttribute("data-font-size"));
            if (!Number.isFinite(fs) || fs < 8.5)
              violations.push(`${id}: font ${fs}px below readability floor 8.5px`);
            if (disp > 6 && !leaders.has(id))
              violations.push(`${id}: displaced ${disp}px without leader line`);
          }
          return { n: labels.length, violations };
        });
        if (ladderLabelCheck.violations.length) {
          throw new Error(`${viewport.name} / 總覽: ladder label guardrail violations: ${ladderLabelCheck.violations.join(" | ")}`);
        }
        if (chipCheck && chipCheck.expected.length
            && (chipCheck.labelled.length !== chipCheck.expected.length
                || !chipCheck.note)) {
          throw new Error(`${viewport.name} / 總覽: chip labels missing on ladder chart: ${JSON.stringify(chipCheck)}`);
        }
        if (vwapCheck?.hasNight) {
          await page.evaluate(() => {
            const toggle = [...document.querySelectorAll('#main-content button[role="switch"]')]
              .find(b => (b.textContent || "").includes("夜盤量價疊加"));
            toggle?.click();
          });
          const nightOn = await page.evaluate(() => {
            const prof = window.DASHBOARD_DATA?.analysis?.volume_profile;
            const svgTexts = [...document.querySelectorAll("#main-content svg text")]
              .map(e => e.textContent || "");
            const toggle = [...document.querySelectorAll('#main-content button[role="switch"]')]
              .find(b => (b.textContent || "").includes("夜盤量價疊加"));
            return {
              on: toggle?.getAttribute("aria-checked") === "true",
              persisted: (() => { try {
                return localStorage.getItem("v9-ladder-night-overlay") === "1";
              } catch { return false; } })(),
              nightVwap: !svgTexts.some(x => x.startsWith("夜VWAP ")),
            };
          });
          if (!nightOn.on || !nightOn.persisted || !nightOn.nightVwap) {
            throw new Error(`${viewport.name} / 總覽: night overlay toggle-on failed: ${JSON.stringify(nightOn)}`);
          }
          // Restore default OFF so later checks see the clean chart.
          await page.evaluate(() => {
            const toggle = [...document.querySelectorAll('#main-content button[role="switch"]')]
              .find(b => (b.textContent || "").includes("夜盤量價疊加"));
            toggle?.click();
          });
        }
      }
      if (tab.key === "markets") {
        const marketText = await page.locator("#main-content").innerText();
        const requiredMarketChecks = ["VIX水準", "2Y–10Y", "重大新聞", "DATA_REPORT 第8節"];
        const missingMarketChecks = requiredMarketChecks.filter(item => !marketText.includes(item));
        if (missingMarketChecks.length) {
          throw new Error(`${viewport.name} / 重要市場: missing market-risk interpretation or DATA_REPORT linkage: ${missingMarketChecks.join(", ")}`);
        }
        if (!["正斜率", "倒掛", "近乎平坦", "斜率缺值"].some(state => marketText.includes(state))) {
          throw new Error(`${viewport.name} / 重要市場: missing dynamic 2Y–10Y curve classification`);
        }
        for (const selector of [".v9-market-commodity-card", ".v9-market-news-card"]) {
          const node = page.locator("#main-content " + selector);
          if (await node.count() !== 1) throw new Error(`${viewport.name} / 重要市場: expected exactly one full-width card ${selector}`);
          const dimensions = await node.evaluate(el => ({
            width: el.getBoundingClientRect().width,
            parentWidth: el.parentElement.getBoundingClientRect().width,
            gridColumn: getComputedStyle(el).gridColumn
          }));
          if (dimensions.width < dimensions.parentWidth * 0.9) {
            warn(`${viewport.name} / 重要市場: card is not full width: ${selector} ${JSON.stringify(dimensions)}`);
          }
        }
        const reportNews = await page.evaluate(() => window.DASHBOARD_DATA?.news || []);
        if (!reportNews.length) {
          // Honest-empty only when upstream genuinely had no news.
          // Budget-degraded empty news is a scheduling defect (#862)
          // and must still fail the audit.
          const newsStatus = await page.evaluate(() => window.DASHBOARD_DATA?.news_status || "");
          if (newsStatus !== "upstream_none" || !marketText.includes("上游無符合條件新聞")) {
            throw new Error(`${viewport.name} / 重要市場: DATA_REPORT news payload is empty (news_status=${newsStatus || "missing"})`);
          }
        }
        // Browsers collapse whitespace runs in innerText; compare with
        // whitespace normalized on both sides so titles containing
        // double/full-width spaces are not false failures. The full
        // title wording must still appear.
        const normalizeWs = s => String(s || "").replace(/\s+/g, " ").trim();
        const normalizedMarketText = normalizeWs(marketText);
        const missingTitles = reportNews.filter(item => item.t && !normalizedMarketText.includes(normalizeWs(item.t))).map(item => item.t);
        if (missingTitles.length) throw new Error(`${viewport.name} / 重要市場: news cards do not display every DATA_REPORT title: ${missingTitles.join(" | ")}`);
      }
      if (tab.key === "futures") {
        const futuresText = await page.locator("#main-content").innerText();
        const requiredExplanations = [
          "開＝開盤、H＝最高、L＝最低、C＝收盤",
          "淨未平倉部位（淨 OI）",
          "屬於持倉存量",
          "日夜盤淨交易流量另行呈現",
          "往正方向移動",
          "往負方向移動",
          "交易流量",
          "持倉存量",
          "期貨高於現貨為正價差",
          "第一步｜觸發",
          "第二步｜確認",
          "第三步｜失效"
        ];
        const missingExplanations = requiredExplanations.filter(item => !futuresText.includes(item));
        if (missingExplanations.length) {
          throw new Error(`${viewport.name} / 期貨: missing plain-language explanations or decision steps: ${missingExplanations.join(", ")}`);
        }
        const flowDecisionStates = [
          "夜盤 K 棒開收方向與外資夜盤淨流量同向",
          "夜盤 K 棒開收方向與外資夜盤淨流量背離",
          "夜盤外資淨交易為零",
          "外資日盤或夜盤淨交易資料缺值",
          "期貨日盤漲跌或夜盤開收價資料不足"
        ];
        if (!flowDecisionStates.some(item => futuresText.includes(item))) {
          throw new Error(`${viewport.name} / 期貨: flow guidance is not linked to the actual same-session price-flow state`);
        }
        if (!futuresText.includes("目前 Dashboard 只有當期 OI 存量")) {
          throw new Error(`${viewport.name} / 期貨: OI text must disclose that historical comparable inventory is unavailable`);
        }
        if (!futuresText.includes("日盤流量：") || !futuresText.includes("夜盤流量：")) {
          throw new Error(`${viewport.name} / 期貨: night scenario must summarize both futures session flows`);
        }
        const futuresGrid = page.locator("#main-content .v9-futures-grid");
        if (await futuresGrid.count() !== 1) {
          throw new Error(`${viewport.name} / 期貨: expected exactly one preserved futures grid`);
        }
        const futuresColumns = await futuresGrid.evaluate(el => getComputedStyle(el).gridTemplateColumns.trim().split(" ").length);
        const expectedColumns = viewport.width >= 768 ? 2 : 1;
        if (futuresColumns !== expectedColumns) {
          warn(`${viewport.name} / 期貨: expected ${expectedColumns} column(s) at ${viewport.width}px, got ${futuresColumns}`);
        }
      }
      if (tab.key === "options") {
        const optionsText = await page.locator("#main-content").innerText();
        const requiredOptions = [
          "選擇權整體判讀",
          "成交與 PCR 結構",
          "OI 集中與關鍵價位",
          "法人與大額交易人",
          "GEX 曝險分布",
          "PCR／成交量結構",
          "主要 OI 集中",
          "Call OI 分布 Top10",
          "Put OI 分布 Top10",
          "選擇權法人交易",
          "前十大選擇權",
          "履約價 GEX 分布",
          "分析",
          "判斷",
          "觀察"
        ];
        const missingOptions = requiredOptions.filter(section => !optionsText.includes(section));
        if (missingOptions.length) throw new Error(`${viewport.name} / 選擇權: missing sections: ${missingOptions.join(", ")}`);
        const optionSections = page.locator("#main-content .v9-option-section");
        const sectionCount = await optionSections.count();
        if (sectionCount !== 4) throw new Error(`${viewport.name} / 選擇權: expected 4 analysis sections, got ${sectionCount}`);
        const oiCompareChart = page.locator('#main-content canvas[data-chart="oi-call-put-comparison"]');
        if (await oiCompareChart.count() !== 1) throw new Error(`${viewport.name} / 選擇權: missing dedicated Call／Put OI comparison chart`);
        const oiSingleSideCharts = page.locator('#main-content canvas[data-chart="oi-single-side-distribution"]');
        if (await oiSingleSideCharts.count() !== 2) throw new Error(`${viewport.name} / 選擇權: expected separate Call／Put OI Top10 charts, got ${await oiSingleSideCharts.count()}`);
        const optionChartWidths = await page.locator("#main-content .v9-option-section canvas").evaluateAll((nodes, maxWidth) => nodes.map(node => ({ width: Math.round(node.getBoundingClientRect().width), maxWidth })), viewport.width);
        if (optionChartWidths.some(item => item.width < 1)) throw new Error(`${viewport.name} / 選擇權: invisible chart canvas: ${JSON.stringify(optionChartWidths)}`);
        if (optionChartWidths.some(item => item.width > item.maxWidth)) warn(`${viewport.name} / 選擇權: chart wider than viewport: ${JSON.stringify(optionChartWidths)}`);
        const oiChartColors = await oiCompareChart.evaluate(canvas => {
          const ctx = canvas.getContext("2d");
          if (!ctx || !canvas.width || !canvas.height) return { red: 0, green: 0 };
          const pixels = ctx.getImageData(0, 0, canvas.width, canvas.height).data;
          let red = 0, green = 0;
          for (let i = 0; i < pixels.length; i += 4) {
            const [r, g, b, a] = pixels.slice(i, i + 4);
            if (a > 0 && r > 150 && g < 150 && b < 170) red++;
            if (a > 0 && g > 120 && r < 150 && b < 190) green++;
          }
          return { red, green };
        });
        const oiState = await oiCompareChart.getAttribute("data-oi-state");
        if (oiState === "unavailable") {
          // Honest-unavailable is acceptable only when the page says so in
          // visible text (chain endpoint down); a silent empty chart fails.
          if (!optionsText.includes("OI 分布 unavailable")) {
            throw new Error(`${viewport.name} / 選擇權: OI chart unavailable state without visible unavailable text`);
          }
        } else if (oiChartColors.red < 3 || oiChartColors.green < 3) {
          throw new Error(`${viewport.name} / 選擇權: OI comparison chart must visibly render both Call(red) and Put(green) series; pixels=${JSON.stringify(oiChartColors)}`);
        }
        const volumeShareChart = page.locator('#main-content canvas[data-chart="option-volume-share"]');
        if (await volumeShareChart.count() !== 1) throw new Error(`${viewport.name} / 選擇權: missing PCR／成交量占比 chart`);
        const volumeShareColors = await volumeShareChart.evaluate(canvas => {
          const ctx = canvas.getContext("2d");
          if (!ctx || !canvas.width || !canvas.height) return { blue: 0, yellow: 0 };
          const pixels = ctx.getImageData(0, 0, canvas.width, canvas.height).data;
          let blue = 0, yellow = 0;
          for (let i = 0; i < pixels.length; i += 4) {
            const [r, g, b, a] = pixels.slice(i, i + 4);
            if (a > 0 && r >= 65 && r <= 155 && g > 135 && b > 195) blue++;
            if (a > 0 && r > 220 && g > 165 && g < 240 && b < 130) yellow++;
          }
          return { blue, yellow };
        });
        const volumeState = await volumeShareChart.getAttribute("data-volume-state");
        if (volumeState === "unavailable") {
          // Honest-unavailable only with visible DOM wording (canvas text
          // is not innerText); a silent empty chart still fails.
          if (!optionsText.includes("成交量占比 unavailable")) {
            throw new Error(`${viewport.name} / 選擇權: volume-share unavailable state without visible unavailable text`);
          }
        } else if (volumeShareColors.blue < 20 || volumeShareColors.yellow < 20) {
          throw new Error(`${viewport.name} / 選擇權: PCR／成交量占比 chart must visibly render both Call(blue) and Put(yellow) bars; pixels=${JSON.stringify(volumeShareColors)}`);
        }
        const optionCards = page.locator("#main-content .v9-option-section .group.relative");
        const optionCardCount = await optionCards.count();
        if (optionCardCount !== 8) throw new Error(`${viewport.name} / 選擇權: expected 8 existing analysis cards, got ${optionCardCount}`);
        const optionLinks = page.locator("#main-content .v9-decision-chain a");
        const optionLinkCount = await optionLinks.count();
        if (optionLinkCount !== 4) throw new Error(`${viewport.name} / 選擇權: expected 4 analysis navigation cards, got ${optionLinkCount}`);
        const invalidOptionLinks = await optionLinks.evaluateAll(nodes => nodes.filter(node => {
          const href = node.getAttribute("href");
          return !href?.startsWith("#v9-option-step-") || !document.querySelector(href) || node.innerText.trim().length < 30;
        }).map(node => ({ href: node.getAttribute("href"), text: node.innerText.trim() })));
        if (invalidOptionLinks.length) throw new Error(`${viewport.name} / 選擇權: invalid analysis navigation targets: ${JSON.stringify(invalidOptionLinks)}`);
        const optionsSummary = page.locator("#main-content .group.relative").first();
        const summaryText = await optionsSummary.innerText();
        const requiredCrossChecks = [
          "成交量反映當日交易活躍度",
          "OI PCR 與履約價分布反映未平倉存量",
          "最大正曝險",
          "最大負曝險",
          "OI／GEX 履約價",
          "只有價格確認、法人日夜盤流量未持續背離"
        ];
        // GEX synthesis may be honest-unavailable when the options chain
        // endpoint is down, but only with explicit visible wording; a
        // silently empty synthesis still fails. When data is present the
        // three exposure checks above remain required.
        const gexUnavailable = summaryText.includes("GEX 綜合判讀 unavailable");
        const effectiveCrossChecks = gexUnavailable
          ? requiredCrossChecks.filter(item => !["最大正曝險", "最大負曝險", "OI／GEX 履約價"].includes(item))
            .concat(["最大正曝險", "最大負曝險", "OI／GEX 履約價", "不推估"])
          : requiredCrossChecks;
        const missingCrossChecks = effectiveCrossChecks.filter(item => !summaryText.includes(item));
        const dealerFlowOutcomes = [
          "日夜盤法人合計方向相反",
          "日夜盤法人合計同為淨買方",
          "日夜盤法人合計同為淨賣方",
          "日夜盤合計雖有數值，但法人分項不完整",
          "日夜盤至少一個時段合計為零",
          // Honest no-comparison variants: totals missing, or holiday-eve
          // no night session at all (2026-12-24, V9 #882 blocked publish
          // because this branch had no accepted wording).
          "日夜盤法人流量資料不完整",
          "無夜盤節次，僅有日盤法人合計",
          "無夜盤節次且日盤法人合計缺值"
        ];
        if (!dealerFlowOutcomes.some(item => summaryText.includes(item))) {
          missingCrossChecks.push("日夜盤法人流量判讀（相反／同向／資料不足）");
        }
        if (missingCrossChecks.length) throw new Error(`${viewport.name} / 選擇權: missing integrated synthesis checks: ${missingCrossChecks.join(", ")}`);
        for (const sectionIndex of [0, 3]) {
          const sectionGrid = optionSections.nth(sectionIndex).locator(":scope > div").nth(1);
          const columns = await sectionGrid.evaluate(el => getComputedStyle(el).gridTemplateColumns.trim().split(/\s+/).length);
          if (columns !== 1) warn(`${viewport.name} / 選擇權: single-card section ${sectionIndex + 1} should use one full-width column, got ${columns}`);
        }
      }
      if (tab.key === "synthesis") {
        const synthesisText = await page.locator("#main-content").innerText();
        const requiredSections = [
          "區塊A 多空籌碼結構",
          "區塊B 選擇權法人多空力道",
          "三市場交叉判讀",
          "區塊C 日夜盤劇本",
          "三劇本路徑",
          "多空因子方向貢獻",
          "相關性熱圖",
          "操作計畫摘要",
          "三市場狀態",
          "計畫摘要",
          "主情境",
          "次情境",
          "流量確認門檻",
          "因子交叉檢查",
          "日夜盤確認",
          "失效情境",
          "風險控制",
          "分析步驟",
          "外資同一法人群跨市場",
          "全體法人背景"
        ];
        const missingSections = requiredSections.filter(section => !synthesisText.includes(section));
        if (missingSections.length) {
          throw new Error(`${viewport.name} / 綜合分析: missing sections: ${missingSections.join(", ")}`);
        }
        const nightScenarioStatus = synthesisText.match(/目前分類：夜(?:漲|跌)＋外資期貨淨交易偏(?:多|空)|至少一項訊號中性，未高亮劇本|資料不足，未分類/);
        if (!nightScenarioStatus) throw new Error(`${viewport.name} / 綜合分析: missing explicit dynamic night-scenario classification status`);
        const activeScenarioBadges = await page.locator("#main-content canvas").count();
        if (activeScenarioBadges < 1) throw new Error(`${viewport.name} / 綜合分析: missing night-scenario chart canvas`);
        const activeScenarioCount = (synthesisText.match(/目前分類/g) || []).length;
        const hasDirectionalScenario = nightScenarioStatus[0].startsWith("目前分類：");
        if (activeScenarioCount !== (hasDirectionalScenario ? 1 : 0)) {
          throw new Error(`${viewport.name} / 綜合分析: expected exactly one highlighted scenario only when both directions are valid; status=${nightScenarioStatus[0]}, active labels=${activeScenarioCount}`);
        }
        const staleTradeRules = ["重新站回則取消偏空候選", "跌回其下則取消偏多候選"];
        const staleTradeText = staleTradeRules.filter(rule => synthesisText.includes(rule));
        if (staleTradeText.length) throw new Error(`${viewport.name} / 綜合分析: stale non-scenario-specific trade rules: ${staleTradeText.join(", ")}`);
        const decisionCards = page.locator(".v9-decision-chain a");
        const decisionCount = await decisionCards.count();
        if (decisionCount !== 4) throw new Error(viewport.name + " / 綜合分析: expected 4 decision navigation cards, got " + decisionCount);
        const decisionLinks = await decisionCards.evaluateAll(nodes => nodes.map(node => ({
          href: node.getAttribute("href"),
          summary: node.innerText.trim(),
          targetExists: !!document.querySelector(node.getAttribute("href"))
        })));
        const invalidDecisionLinks = decisionLinks.filter(item => !item.href?.startsWith("#v9-step-") || !item.targetExists || item.summary.length < 30);
        if (invalidDecisionLinks.length) throw new Error(viewport.name + " / 綜合分析: decision cards must have live summaries and valid in-page targets: " + JSON.stringify(invalidDecisionLinks));
        if (viewport.name === "tablet") {
          const columns = await page.locator(".v9-market-ab-grid").evaluate(el => getComputedStyle(el).gridTemplateColumns.trim().split(/\s+/).length);
          if (columns !== 1) warn(`tablet / 綜合分析: expected one-column synthesis layout, got ${columns}`);
        }
      }
      const state = await page.evaluate(() => {
        const iw = window.innerWidth;
        // overflow-x-clip on the app shell masks document/body scrollWidth,
        // so also measure #main-content and any element extending past the
        // viewport that is not inside a horizontally scrollable container
        // (wide tables may scroll within their card, never crop off-screen).
        const uncontained = [];
        for (const el of document.querySelectorAll("body *")) {
          const rect = el.getBoundingClientRect();
          if (!rect.width || !rect.height) continue;
          const cs = getComputedStyle(el);
          if (cs.display === "none" || cs.visibility === "hidden") continue;
          if (rect.right <= iw + 1 && rect.left >= -1) continue;
          let cur = el.parentElement, contained = false;
          while (cur && cur !== document.body) {
            const ccs = getComputedStyle(cur);
            const cr = cur.getBoundingClientRect();
            if ((ccs.overflowX === "auto" || ccs.overflowX === "scroll") && cr.right <= iw + 1 && cr.left >= -1) { contained = true; break; }
            cur = cur.parentElement;
          }
          if (!contained) uncontained.push(`${el.tagName.toLowerCase()}.${(el.className || "").toString().slice(0, 60)} right=${Math.round(rect.right)}`);
        }
        return {
          width: iw,
          documentWidth: document.documentElement.scrollWidth,
          bodyWidth: document.body.scrollWidth,
          mainWidth: document.querySelector("#main-content")?.scrollWidth ?? 0,
          uncontainedOverflow: uncontained.slice(0, 5),
          rootTextLength: document.querySelector("#main-content")?.innerText?.trim().length ?? 0,
          canvases: [...document.querySelectorAll("#main-content canvas")].filter(c => c.getBoundingClientRect().width > 0 && c.getBoundingClientRect().height > 0).length,
          visibleText: document.querySelector("#main-content")?.innerText?.slice(0, 240) ?? ""
        };
      });
      await page.waitForTimeout(350); // let ResizeObserver chart draws land
      const textOverlaps = await page.evaluate(() => {
        const seen = new Set(), items = [];
        for (const it of window.__chartTexts || []) {
          const k = JSON.stringify(it);
          if (seen.has(k)) continue;
          seen.add(k); items.push(it);
        }
        const box = it => {
          let x0 = it.x;
          if (it.align === "center") x0 -= it.w / 2;
          else if (it.align === "right" || it.align === "end") x0 -= it.w;
          let y0 = it.y - it.fs;
          if (it.base === "middle") y0 = it.y - it.fs / 2;
          else if (it.base === "top" || it.base === "hanging") y0 = it.y;
          return { x0, x1: x0 + it.w, y0, y1: y0 + it.fs };
        };
        const out = [];
        for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
          const a = items[i], b = items[j];
          if (a.c !== b.c) continue;
          const A = box(a), B = box(b);
          const ox = Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0);
          const oy = Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0);
          if (ox > 4 && oy > 3) out.push(`canvas#${a.c} "${a.t}" x "${b.t}" (${Math.round(ox)}x${Math.round(oy)}px)`);
        }
        const svgTexts = [...document.querySelectorAll("#main-content svg text")]
          .filter(e => e.getBoundingClientRect().width > 0);
        for (let i = 0; i < svgTexts.length; i++) for (let j = i + 1; j < svgTexts.length; j++) {
          if (svgTexts[i].ownerSVGElement !== svgTexts[j].ownerSVGElement) continue;
          const A = svgTexts[i].getBoundingClientRect(), B = svgTexts[j].getBoundingClientRect();
          const ox = Math.min(A.right, B.right) - Math.max(A.left, B.left);
          const oy = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
          if (ox > 4 && oy > 2) out.push(`svg "${svgTexts[i].textContent}" x "${svgTexts[j].textContent}" (${Math.round(ox)}x${Math.round(oy)}px)`);
        }
        return out.slice(0, 8);
      });
      if (textOverlaps.length) {
        warn(`${viewport.name} / ${tab.label}: chart text overlap: ${textOverlaps.join(" | ")}`);
      }
      if (state.documentWidth > viewport.width + 1 || state.bodyWidth > viewport.width + 1 || state.mainWidth > viewport.width + 1 || state.uncontainedOverflow.length) {
        warn(`${viewport.name} / ${tab.label}: horizontal overflow document=${state.documentWidth}, body=${state.bodyWidth}, main=${state.mainWidth}, viewport=${viewport.width}, uncontained=${state.uncontainedOverflow.join(" | ")}`);
      }
      if (state.canvases < 1) throw new Error(`${viewport.name} / ${tab.label}: no visible chart canvas`);
      await page.screenshot({ path: path.join(outDir, `${viewport.name}-${index + 1}.png`), fullPage: true });
      results.push({ viewport: viewport.name, tab: tab.label, ...state, status: "PASS" });
    }
    await page.close();
  }
} catch (error) {
  fatal = error;
} finally {
  await browser.close();
}
// WARN tier: record visual warnings in the published dashboard's
// freshness-lamp note (data level/label/count unchanged) so the
// defect is visible where the user reads, not only in CI artifacts.
// Patching must never block publish: failures here only log.
if (!fatal && !errors.length && warnings.length) {
  try {
    const m = path.basename(htmlPath).match(/^v9-pro-(\d{8})\.html$/);
    if (m) {
      const dir = path.dirname(htmlPath);
      const dataPath = path.join(dir, `data-${m[1]}.json`);
      const dataObj = applyVisualWarningsToLamp(
        JSON.parse(fs.readFileSync(dataPath, "utf-8")), warnings);
      for (const name of [`data-${m[1]}.json`, "data-latest.json"]) {
        const f = path.join(dir, name);
        if (fs.existsSync(f)) fs.writeFileSync(f, JSON.stringify(dataObj, null, 2));
      }
      for (const name of [`v9-pro-${m[1]}.html`, "v9-pro-latest.html", "index.html"]) {
        const f = path.join(dir, name);
        if (!fs.existsSync(f)) continue;
        const patched = reinjectDashboardData(fs.readFileSync(f, "utf-8"), dataObj);
        if (patched) fs.writeFileSync(f, patched);
      }
      console.log(`[AUDIT] ${warnings.length} visual warning(s) recorded in lamp note; publish proceeds`);
    }
  } catch (e) {
    console.log(`::warning::AUDIT lamp-note patch failed (publish proceeds): ${e.message}`);
  }
}
const auditSeconds = ((Date.now() - auditStartedAt) / 1000).toFixed(1);
console.log(`[AUDIT-TIMING] six-tab audit ${auditSeconds}s warnings=${warnings.length}`);
const report = { html: htmlPath, tabs: tabs.map(t => t.label), results, pageErrors: errors, warnings, auditSeconds: Number(auditSeconds), failure: fatal?.message || null, status: auditStatus({ fatal, pageErrors: errors, warnings }) };
fs.writeFileSync(path.join(outDir, "report.json"), JSON.stringify(report, null, 2));
if (fatal) throw fatal;
if (errors.length) throw new Error("Browser page or console errors: " + errors.join("; "));
console.log(JSON.stringify(report, null, 2));
