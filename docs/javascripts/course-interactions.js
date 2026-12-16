(function () {
  "use strict";
  const $ = (root, selector) => root.querySelector(selector);
  const $$ = (root, selector) => Array.from(root.querySelectorAll(selector));

  function initAmbiguity(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const title = $(root, "[data-cl-meaning-title]");
    const detail = $(root, "[data-cl-meaning-detail]");
    const tokens = $(root, "[data-cl-token-row]");
    const choices = $$(root, "[data-cl-meaning]");
    const content = {
      product: {
        title: "乒乓球拍已经售罄",
        detail: "“乒乓球拍 / 卖完了”：将“乒乓球拍”整体分析为名词短语。",
        tokens: ["乒乓球拍", "卖完了"]
      },
      auction: {
        title: "乒乓球的拍卖活动结束了",
        detail: "“乒乓球 / 拍卖 / 完了”：将“拍卖”分析为动词，描述拍卖事件结束。",
        tokens: ["乒乓球", "拍卖", "完了"]
      }
    };
    choices.forEach(button => button.addEventListener("click", () => {
      const item = content[button.dataset.clMeaning];
      if (!item) return;
      choices.forEach(b => {
        b.classList.toggle("is-active", b === button);
        b.setAttribute("aria-pressed", b === button ? "true" : "false");
      });
      title.textContent = item.title;
      detail.textContent = item.detail;
      tokens.replaceChildren(...item.tokens.map(t => {
        const span = document.createElement("span");
        span.textContent = t;
        return span;
      }));
    }));
  }

  function initQuiz(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const questions = $$(root, ".cl-question");
    const feedback = $(root, "[data-cl-feedback]");
    root.addEventListener("click", event => {
      const option = event.target.closest("[data-option]");
      if (option && root.contains(option)) {
        const question = option.closest(".cl-question");
        if (question.dataset.clSubmitted === "1") return;
        $$(question, "[data-option]").forEach(b => {
          b.classList.toggle("is-selected", b === option);
          b.setAttribute("aria-pressed", b === option ? "true" : "false");
        });
        question.dataset.selected = option.dataset.option;
        const count = questions.filter(q => q.dataset.selected).length;
        feedback.textContent = "已答题目：" + count + " / " + questions.length;
      }
      if (event.target.closest("[data-cl-check]")) {
        const unanswered = questions.filter(q => !q.dataset.selected);
        if (unanswered.length) {
          feedback.textContent = "还有 " + unanswered.length + " 道题未作答，请完成后再检查。";
          return;
        }
        let score = 0;
        questions.forEach(q => {
          const correct = q.dataset.selected === q.dataset.correct;
          if (correct) score += 1;
          q.dataset.clSubmitted = "1";
          q.classList.toggle("is-correct", correct);
          q.classList.toggle("is-wrong", !correct);
          const explanation = $(q, ".cl-explanation");
          if (explanation) explanation.hidden = false;
          const result = $(q, "[data-cl-question-result]");
          if (result) {
            result.textContent = (correct ? "答对了。" : "答错了。") +
              "你的选择：" + q.dataset.selected + "；正确答案：" + q.dataset.correct + "。";
            result.hidden = false;
          }
          $$(q, "[data-option]").forEach(b => {
            b.disabled = true;
            if (b.dataset.option === q.dataset.correct) b.classList.add("is-answer");
          });
        });
        feedback.textContent = "本次得分：" + score + " / " + questions.length + "。请阅读每题解析，尤其关注错误选项对应的概念边界。";
        root.classList.add("is-submitted");
      }
      if (event.target.closest("[data-cl-reset]")) {
        questions.forEach(q => {
          delete q.dataset.selected;
          delete q.dataset.clSubmitted;
          q.classList.remove("is-correct", "is-wrong");
          const explanation = $(q, ".cl-explanation");
          if (explanation) explanation.hidden = true;
          const result = $(q, "[data-cl-question-result]");
          if (result) {
            result.textContent = "";
            result.hidden = true;
          }
          $$(q, "[data-option]").forEach(b => {
            b.disabled = false;
            b.classList.remove("is-selected", "is-answer");
            b.setAttribute("aria-pressed", "false");
          });
        });
        root.classList.remove("is-submitted");
        feedback.textContent = "已答题目：0 / " + questions.length;
      }
    });
  }

  function initFsa(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const input = $(root, "[data-cl-fsa-input]");
    const output = $(root, "[data-cl-fsa-feedback]");
    const states = $$(root, "[data-cl-state]");
    let stage = 0;
    let remainder = "";
    let rootWord = "";
    let rejected = false;

    function paint(message, current) {
      states.forEach(s => s.classList.toggle("is-current", s.dataset.clState === current));
      output.textContent = message;
    }
    function reset() {
      stage = 0; remainder = ""; rootWord = ""; rejected = false;
      paint("当前状态：q₀。等待读取词干。", "q0");
    }
    $(root, "[data-cl-fsa-step]").addEventListener("click", () => {
      if (rejected || stage >= 2) return;
      if (stage === 0) {
        const value = input.value.trim().toLowerCase();
        rootWord = ["cat", "dog", "book"].find(w => value.startsWith(w)) || "";
        if (!rootWord) {
          rejected = true;
          paint("拒绝：输入不以词表中的 cat、dog 或 book 开始。", "");
          return;
        }
        remainder = value.slice(rootWord.length);
        stage = 1;
        paint("读取词干 “" + rootWord + "”，进入 q₁。该状态为接受状态，后缀 s 仍可选。", "q1");
      } else if (stage === 1) {
        if (remainder === "") {
          stage = 2;
          paint("输入结束：在 q₁ 接受。识别为单数词干 “" + rootWord + "”。", "q1");
        } else if (remainder === "s") {
          stage = 2;
          paint("读取后缀 s，进入 q₂ 并接受。识别为复数形式 “" + input.value.trim() + "”。", "q2");
        } else {
          rejected = true;
          paint("拒绝：词干之后存在未被文法许可的剩余字符 “" + remainder + "”。", "");
        }
      }
    });
    $(root, "[data-cl-fsa-reset]").addEventListener("click", reset);
    input.addEventListener("input", reset);
    reset();
  }

  function initCfg(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const grammar = {
      S: [["NP", "VP"]],
      NP: [["N"], ["ADJ", "N"]],
      VP: [["V", "NP"]],
      N: [["学生"], ["老师"], ["论文"], ["书籍"]],
      V: [["阅读"], ["研究"]],
      ADJ: [["优秀的"], ["年轻的"]]
    };
    function expand(symbol) {
      if (!grammar[symbol]) return symbol;
      const choices = grammar[symbol];
      const rule = choices[Math.floor(Math.random() * choices.length)];
      return rule.map(expand).join("");
    }
    const output = $(root, "[data-cl-cfg-output]");
    $(root, "[data-cl-cfg-generate]").addEventListener("click", () => {
      output.replaceChildren(...Array.from({ length: 5 }, () => {
        const li = document.createElement("li");
        li.textContent = expand("S");
        return li;
      }));
    });
    $(root, "[data-cl-cfg-clear]").addEventListener("click", () => {
      const li = document.createElement("li");
      li.textContent = "点击“生成句子”开始实验。";
      output.replaceChildren(li);
    });
  }


  function initDay3Sampling(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const modes = {convenience:[12,0,0], proportional:[6,3,3], balanced:[4,4,4]};
    const names = ["新闻", "学术", "社交"];
    const colors = ["#2563eb","#0f766e","#d97706"];
    const select = root.querySelector("[data-cl-sample-choice]");
    const bars = root.querySelector("[data-cl-sample-bars]");
    const feedback = root.querySelector("[data-cl-sample-result]");
    function draw() {
      const counts = modes[select.value] || modes.convenience;
      const parts = counts.map((n,i) => {
        const wrap = document.createElement("div");
        wrap.className = "cl-sampling-item";
        const title = document.createElement("span");
        title.textContent = names[i] + " · " + n + " 篇";
        const rail = document.createElement("div");
        rail.className = "cl-sampling-rail";
        const fill = document.createElement("div");
        fill.className = "cl-sampling-fill";
        fill.style.backgroundColor = colors[i];
        fill.style.width = (n/12*100)+"%";
        rail.appendChild(fill);
        wrap.append(title,rail);
        return wrap;
      });
      bars.replaceChildren(...parts);
      feedback.textContent = "样本：新闻 " + counts[0] + "，学术 " +
        counts[1] + "，社交 " + counts[2] + "；合计 12 篇。";
    }
    select.addEventListener("change", draw);
    draw();
  }

  function initDay3Agreement(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const examples = [
      "今天的分享会很有收获", "新版本运行非常流畅",
      "论文的数据质量有待改善", "讲座的内容很扎实",
      "系统仍有不少问题", "终于完成课程作业",
      "结果令人担忧", "更新后的体验明显改善"
    ];
    const originalA = ["POS","POS","NEG","POS","NEG","POS","NEG","POS"];
    const originalB = ["POS","POS","NEG","POS","NEG","POS","POS","NEG"];
    let a = originalA.slice(), b = originalB.slice();
    const grid = root.querySelector("[data-cl-agreement-table]");
    const poLabel = root.querySelector("[data-cl-po]");
    const peLabel = root.querySelector("[data-cl-pe]");
    const kLabel = root.querySelector("[data-cl-kappa]");
    const hint = root.querySelector("[data-cl-agreement-notice]");
    function recompute() {
      const n = a.length;
      const consistent = a.filter((x,i) => x === b[i]).length;
      const po = consistent / n;
      const pa = a.filter(x=>x==="POS").length/n;
      const pb = b.filter(x=>x==="POS").length/n;
      const pe = pa*pb + (1-pa)*(1-pb);
      poLabel.textContent = po.toFixed(3);
      peLabel.textContent = pe.toFixed(3);
      kLabel.textContent = pe===1 ? "未定义" : ((po-pe)/(1-pe)).toFixed(3);
      hint.textContent = "一致 " + consistent + " / " + n +
        " 条。" + (pe===1 ? "两位标注者只使用同一个类别，分母为零。" : "试着改变标签分布，观察 κ 的变化。");
    }
    function render() {
      const table = document.createElement("table");
      table.className = "cl-label-table";
      const head = document.createElement("thead");
      const tr = document.createElement("tr");
      ["教学样例","标注者 A","标注者 B"].forEach(text=>{
        const th=document.createElement("th"); th.textContent=text; tr.appendChild(th);
      });
      head.appendChild(tr);
      const tbody=document.createElement("tbody");
      examples.forEach((sentence,i)=>{
        const row=document.createElement("tr");
        const textCell=document.createElement("td");
        textCell.textContent=sentence; row.appendChild(textCell);
        [a,b].forEach((list,j)=>{
          const td=document.createElement("td");
          const btn=document.createElement("button");
          btn.type="button"; btn.className="cl-button";
          function updateButtonState() {
            const label = list[i];
            const nextLabel = label === "POS" ? "NEG" : "POS";
            btn.textContent = label;
            // POS is the pressed state of this two-state toggle button.
            btn.setAttribute("aria-pressed", label === "POS" ? "true" : "false");
            btn.setAttribute(
              "aria-label",
              "第" + (i+1) + "条，标注者 " + (j===0?"A":"B") +
              "，当前标签 " + label + "；点击切换为 " + nextLabel
            );
          }
          updateButtonState();
          btn.addEventListener("click",()=>{
            list[i]=list[i]==="POS"?"NEG":"POS";
            updateButtonState();
            recompute();
          });
          td.appendChild(btn); row.appendChild(td);
        });
        tbody.appendChild(row);
      });
      table.append(head,tbody);
      grid.replaceChildren(table);
      recompute();
    }
    root.querySelector("[data-cl-agreement-reset]").addEventListener("click",()=>{
      a=originalA.slice(); b=originalB.slice(); render();
    });
    render();
  }


  function initDay1Design(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const scenarios = {
      unmatched: {museum_a: [2, 8], museum_b: [8, 2]},
      matched: {museum_a: [5, 5], museum_b: [5, 5]}
    };
    const means = {museum_a: [24, 12], museum_b: [26, 14]};
    const buttons = $$(root, "[data-cl-design]");
    const counts = $(root, "[data-cl-design-counts]");
    const museumAOutput = $(root, "[data-cl-design-museum-a]");
    const museumBOutput = $(root, "[data-cl-design-museum-b]");
    const diffOutput = $(root, "[data-cl-design-diff]");
    const explanation = $(root, "[data-cl-design-explain]");
    function weighted(group, weights) {
      return weights.reduce((sum, count, index) =>
        sum + count * means[group][index], 0) /
        weights.reduce((sum, count) => sum + count, 0);
    }
    function render(mode) {
      const scenario = scenarios[mode];
      if (!scenario) return;
      buttons.forEach(b => {
        const selected = b.dataset.clDesign === mode;
        b.classList.toggle("is-active", selected);
        b.setAttribute("aria-pressed", selected ? "true" : "false");
      });
      const museumAMean = weighted("museum_a", scenario.museum_a);
      const museumBMean = weighted("museum_b", scenario.museum_b);
      counts.textContent = "甲馆：" + scenario.museum_a[0] + " 篇展览介绍 + " +
        scenario.museum_a[1] + " 篇参观须知。乙馆：" + scenario.museum_b[0] +
        " 篇展览介绍 + " + scenario.museum_b[1] + " 篇参观须知。";
      museumAOutput.textContent = museumAMean.toFixed(1);
      museumBOutput.textContent = museumBMean.toFixed(1);
      diffOutput.textContent = "+" + (museumBMean - museumAMean).toFixed(1);
      explanation.textContent = mode === "unmatched" ?
        "两馆样本的体裁比例不同，合并后的差值扩大到了 9.2 字。" :
        "匹配体裁比例之后，合并差值等于各体裁内部的 +2 字。仍需考虑其他混杂因素。";
    }
    buttons.forEach(b => b.addEventListener("click", () => render(b.dataset.clDesign)));
    render("unmatched");
  }

  function initDay2Recursion(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const allWords = ["老师", "学生", "论文", "书籍", "观点"];
    const count = $(root, "[data-cl-recursion-count]");
    const association = $(root, "[data-cl-recursion-branch]");
    const surface = $(root, "[data-cl-recursion-surface]");
    const bracket = $(root, "[data-cl-recursion-group]");
    const detail = $(root, "[data-cl-recursion-steps]");
    function render() {
      const n = Number(count.value);
      if (!Number.isInteger(n) || n < 2 || n > 5) return;
      const words = allWords.slice(0, n);
      let result;
      if (association.value === "left") {
        result = words.slice(1).reduce((current, word) =>
          "[" + current + " 的 " + word + "]", words[0]);
      } else {
        result = words.slice(0, -1).reverse().reduce((current, word) =>
          "[" + word + " 的 " + current + "]", words[n-1]);
      }
      surface.textContent = words.join("的");
      bracket.textContent = result;
      detail.textContent = "使用 " + (n-1) +
        " 次 NP → NP 的 NP，" + n + " 次 NP → N，以及 " +
        n + " 次 N → 具体名词。";
    }
    count.addEventListener("change", render);
    association.addEventListener("change", render);
    render();
  }

  function initDay3Draw(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const corpus = {
      "新闻": ["N01", "N02", "N03", "N04"],
      "学术": ["A01", "A02", "A03", "A04"],
      "社交": ["S01", "S02", "S03", "S04"]
    };
    const countInput = $(root, "[data-cl-draw-count]");
    const seedInput = $(root, "[data-cl-draw-seed]");
    const result = $(root, "[data-cl-draw-results]");
    function seededRandom(seed) {
      let state = seed >>> 0;
      return function () {
        state = (state + 0x6D2B79F5) | 0;
        let t = state;
        t = Math.imul(t ^ (t >>> 15), t | 1);
        t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
      };
    }
    function render() {
      const raw = seedInput.value.trim();
      const n = Number(countInput.value);
      const validSeed = /^\d+$/.test(raw) && Number(raw) <= 999999;
      const validCount = Number.isInteger(n) && n >= 1 && n <= 4;
      seedInput.setAttribute("aria-invalid", validSeed ? "false" : "true");
      countInput.setAttribute("aria-invalid", validCount ? "false" : "true");
      if (!validSeed || !validCount) {
        result.textContent = "请输入 0–999999 之间的整数随机种子，并选择 1–4 篇。";
        return;
      }
      const rng = seededRandom(Number(raw));
      const fragments = [];
      Object.entries(corpus).forEach(([genre, ids]) => {
        const sample = ids.slice();
        for (let i = sample.length - 1; i > 0; i--) {
          const j = Math.floor(rng() * (i+1));
          [sample[i], sample[j]] = [sample[j], sample[i]];
        }
        const item = document.createElement("p");
        const title = document.createElement("strong");
        title.textContent = genre + "（" + n + " 篇）：";
        item.append(title, document.createTextNode(sample.slice(0,n).join(" · ")));
        fragments.push(item);
      });
      const summary = document.createElement("p");
      summary.className = "cl-muted";
      summary.textContent = "已抽取 " + (n*3) +
        " / 12 篇。相同参数在本浏览器脚本中产生相同结果。";
      result.replaceChildren(...fragments, summary);
    }
    $(root, "[data-cl-draw-run]").addEventListener("click", render);
    // Keep both inputs consistent: changing either parameter refreshes the sample.
    countInput.addEventListener("change", render);
    seedInput.addEventListener("change", render);
    render();
  }

  const scriptUrl = document.currentScript && document.currentScript.src;

  function initTextLab(root) {
    if (root.dataset.clReady) return;
    root.dataset.clReady = "1";
    const editor = $(root, "[data-text-code]");
    const output = $(root, "[data-text-output]");
    const runButton = $(root, "[data-text-run]");
    let worker = null;
    let loadingTimer = null;
    let executionTimer = null;
    let ready = false;
    let pendingRun = false;

    function stopWorker() {
      clearTimeout(loadingTimer);
      clearTimeout(executionTimer);
      if (worker) worker.terminate();
      worker = null;
      ready = false;
      pendingRun = false;
      runButton.disabled = false;
    }

    function startWorker() {
      worker = new Worker(new URL("python-worker.js", scriptUrl).href);
      loadingTimer = setTimeout(() => {
        stopWorker();
        output.textContent = "Python 环境加载超时。请检查网络并重试。";
      }, 60000);
      worker.onerror = () => {
        stopWorker();
        output.textContent = "Python 环境加载失败。请检查网络并重试。";
      };
      worker.onmessage = event => {
        const data = event.data;
        if (data.type === "ready") {
          clearTimeout(loadingTimer);
          ready = true;
          runButton.disabled = false;
          output.textContent = "Python 已就绪。";
          if (pendingRun) { pendingRun = false; runCode(); }
        } else if (data.type === "error") {
          stopWorker();
          output.textContent = data.message;
        } else if (data.type === "result") {
          clearTimeout(executionTimer);
          runButton.disabled = false;
          output.textContent = data.message;
        }
      };
    }

    $$(root, "[data-text-preset]").forEach(button => button.addEventListener("click", () => {
      editor.value = window.Day4Examples[button.dataset.textPreset];
      output.textContent = "代码已载入。点击“运行 Python”。";
    }));
    function runCode() {
      if (!window.Worker) {
        output.textContent = "当前浏览器不支持 Web Worker，请使用本地 Python 或 Notebook。";
        return;
      }
      if (editor.value.length > 15000) {
        output.textContent = "代码最多 15000 个字符。";
        return;
      }
      if (!worker) startWorker();
      if (!ready) {
        output.textContent = "首次正在加载 Python 环境，加载后会自动运行…";
        pendingRun = true;
        runButton.disabled = true;
        return;
      }
      runButton.disabled = true;
      output.textContent = "正在编译并运行 Python…";
      worker.postMessage({type: "run", source: editor.value});
      executionTimer = setTimeout(() => {
        stopWorker();
        output.textContent = "代码运行超过 10 秒，已停止。检查是否存在无限循环。";
      }, 10000);
    }
    runButton.addEventListener("click", runCode);
    if (!editor.defaultValue.trim()) editor.value = window.Day4Examples.segment;
  }

  // Material wraps tables after rendering. Only add a tab stop when the
  // wrapper (or a scrollable MathML span) actually has content off-screen.
  const scrollRegions = "article .md-typeset__scrollwrap, article .arithmatex";
  function updateScrollableReadingRegions() {
    document.querySelectorAll(scrollRegions).forEach(region => {
      const scrollable = region.scrollWidth > region.clientWidth + 1 &&
        /^(auto|scroll)$/.test(window.getComputedStyle(region).overflowX);
      if (scrollable && !region.hasAttribute("tabindex")) {
        const isTable = region.classList.contains("md-typeset__scrollwrap");
        const caption = region.querySelector("caption")?.textContent.trim();
        region.setAttribute("tabindex", "0");
        region.setAttribute("role", "region");
        region.setAttribute("aria-label", caption || (isTable ? "可横向滚动的表格" : "可横向滚动的公式"));
        region.dataset.clScrollableReading = "1";
      } else if (!scrollable && region.dataset.clScrollableReading) {
        ["tabindex", "role", "aria-label", "data-cl-scrollable-reading"].forEach(
          attr => region.removeAttribute(attr)
        );
      }
    });
  }

  let scrollCheckQueued = false;
  function scheduleScrollableReadingCheck() {
    if (scrollCheckQueued || typeof window.requestAnimationFrame !== "function") return;
    scrollCheckQueued = true;
    window.requestAnimationFrame(() => {
      scrollCheckQueued = false;
      updateScrollableReadingRegions();
    });
  }

  if (typeof window.addEventListener === "function") {
    window.addEventListener("resize", scheduleScrollableReadingCheck, { passive: true });
    window.addEventListener("load", scheduleScrollableReadingCheck, { once: true });
    if (document.fonts) document.fonts.ready.then(scheduleScrollableReadingCheck);
  }

  function init() {
    scheduleScrollableReadingCheck();
    document.querySelectorAll('[data-cl-widget="ambiguity"]').forEach(initAmbiguity);
    document.querySelectorAll('[data-cl-widget="fsa"]').forEach(initFsa);
    document.querySelectorAll('[data-cl-widget="cfg"]').forEach(initCfg);
    document.querySelectorAll("[data-cl-quiz]").forEach(initQuiz);
    document.querySelectorAll('[data-cl-widget="day3-sampling"]').forEach(initDay3Sampling);
    document.querySelectorAll('[data-cl-widget="day3-agreement"]').forEach(initDay3Agreement);
    document.querySelectorAll('[data-cl-widget="day1-design"]').forEach(initDay1Design);
    document.querySelectorAll('[data-cl-widget="day2-recursion"]').forEach(initDay2Recursion);
    document.querySelectorAll('[data-cl-widget="day3-draw"]').forEach(initDay3Draw);
    document.querySelectorAll('[data-cl-widget="text-lab"]').forEach(initTextLab);
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(init);
  } else {
    document.addEventListener("DOMContentLoaded", init);
    init();
  }
})();
