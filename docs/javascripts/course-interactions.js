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

  function init() {
    document.querySelectorAll('[data-cl-widget="ambiguity"]').forEach(initAmbiguity);
    document.querySelectorAll('[data-cl-widget="fsa"]').forEach(initFsa);
    document.querySelectorAll('[data-cl-widget="cfg"]').forEach(initCfg);
    document.querySelectorAll("[data-cl-quiz]").forEach(initQuiz);
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(init);
  } else {
    document.addEventListener("DOMContentLoaded", init);
    init();
  }
})();
