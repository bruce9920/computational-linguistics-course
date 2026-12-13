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
      choices.forEach(b => b.classList.toggle("is-active", b === button));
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
          btn.textContent=list[i];
          btn.setAttribute("aria-label","切换第"+(i+1)+"条标注者"+(j===0?"A":"B")+"的标签");
          btn.addEventListener("click",()=>{
            list[i]=list[i]==="POS"?"NEG":"POS";
            btn.textContent=list[i]; recompute();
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

  function init() {
    document.querySelectorAll('[data-cl-widget="ambiguity"]').forEach(initAmbiguity);
    document.querySelectorAll('[data-cl-widget="fsa"]').forEach(initFsa);
    document.querySelectorAll('[data-cl-widget="cfg"]').forEach(initCfg);
    document.querySelectorAll("[data-cl-quiz]").forEach(initQuiz);
    document.querySelectorAll('[data-cl-widget="day3-sampling"]').forEach(initDay3Sampling);
    document.querySelectorAll('[data-cl-widget="day3-agreement"]').forEach(initDay3Agreement);
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(init);
  } else {
    document.addEventListener("DOMContentLoaded", init);
    init();
  }
})();
