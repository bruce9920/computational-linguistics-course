/* Three query positions, one head. The lab changes masks or a single K coordinate, not tokens. */
(function () {
  "use strict";
  const words = ["起点", "图书馆", "周六"];
  const targets = ["图书馆", "周六", "开放"];
  const Q = [[0, 0, 2, 0], [2, 0, 0, 0], [0, 2, 0, 0]];
  const dot = (a, b) => a.reduce((sum, x, j) => sum + x * b[j], 0);

  function softmax(scores, visible) {
    if (scores.length !== visible.length || !visible.some(Boolean)) {
      throw new Error("每行至少需要一个可见位置，每个分数都要有可见标记。");
    }
    const max = Math.max(...scores.filter((_, j) => visible[j]));
    const terms = scores.map((s, j) => visible[j] ? Math.exp(s - max) : 0);
    const sum = terms.reduce((a, b) => a + b, 0);
    return terms.map(x => x / sum);
  }

  function inspect(mode, stronger) {
    if (!["causal", "open", "zero", "local"].includes(mode)) throw new Error("未知的读取方式");
    const K = [[1, 0, 0, 0], [-1, 0, 0, 0], [stronger ? 2 : 0, 1, 0, 0]];
    const V = [[1, 0], [0, 0], [0, mode === "zero" ? 0 : 2]];
    return Q.map((q, i) => {
      const visible = K.map((_, j) => mode === "causal" ? j <= i :
        mode === "local" ? j <= i && i - j < 2 : true);
      const scores = K.map(k => dot(q, k) / Math.sqrt(q.length));
      const weights = softmax(scores, visible);
      // Expose the ordinary denominator for these small numbers; softmax itself is shifted.
      const exps = scores.map((s, j) => visible[j] ? Math.exp(s) : 0);
      const denominator = exps.reduce((a, b) => a + b, 0);
      const contributions = V.map((v, j) => v.map(x => x * weights[j]));
      const output = V[0].map((_, d) => contributions.reduce((sum, v) => sum + v[d], 0));
      return {q, K, V, visible, scores, weights, exps, denominator, contributions, output};
    });
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = {inspect, softmax};
    return;
  }

  const f = x => x.toFixed(4);
  const vector = row => "(" + row.join(", ") + ")";
  const pair = row => vector(row.map(f));
  const sign = x => String(x).replace("-", "−");

  function mount(root) {
    const mode = root.querySelector("[data-av-mode]");
    const stronger = root.querySelector("[data-av-key]");
    const buttons = Array.from(root.querySelectorAll("[data-av-query]"));
    const rows = root.querySelectorAll("[data-av-weights]");
    const steps = root.querySelectorAll("[data-av-step]");
    const show = (key, text) => { root.querySelector("[data-av=" + key + "]").textContent = text; };
    let active = 1;
    function render() {
      const result = inspect(mode.value, stronger.checked);
      const row = result[active];
      result.forEach((r, i) => {
        const selected = i === active;
        buttons[i].setAttribute("aria-pressed", String(selected));
        rows[i].classList.toggle("av-selected", selected);
        rows[i].querySelectorAll("td").forEach((cell, j) => {
          cell.classList.toggle("av-masked", !r.visible[j]);
          cell.style.setProperty("--av-weight", Math.round(r.weights[j] * 100) + "%");
          cell.querySelector("span").textContent = r.visible[j] ? sign(r.scores[j]) : "−∞";
          cell.querySelector("strong").textContent = r.visible[j] ? f(r.weights[j]) : "遮 0";
        });
      });
      const heading = "第 " + (active + 1) + " 行：" + words[active] + " → 参考目标“" + targets[active] + "”";
      show("heading", "第 " + (active + 1) + " 行的分数与贡献");
      show("query", "Q = " + vector(row.q) + "。三个点积都除以 √4 = 2，遮挡前为 " +
        vector(row.scores.map(sign)) + "。");
      show("denominator", "分母 D ≈ " +
        row.exps.map((term, j) => row.visible[j] ? f(term) : "0（遮挡）").join(" + ") +
        " ≈ " + f(row.denominator));
      steps.forEach((step, j) => {
        step.querySelector("[data-key]").textContent = "K = " + vector(row.K[j].map(sign));
        step.querySelector("[data-weight]").textContent = row.visible[j]
          ? "exp(" + sign(row.scores[j]) + ") ÷ D ≈ " + f(row.weights[j]) : "遮挡，不进分母";
        step.querySelector("[data-value]").textContent = f(row.weights[j]) + " × " +
          vector(row.V[j]) + " ≈ " + pair(row.contributions[j]);
      });
      const base = inspect(stronger.checked ? mode.value : "causal", false)[active];
      const note = !stronger.checked ? "当前是原始键。" :
        !row.visible[2] ? "第 3 列被遮住，改键不影响这一行。" :
        row.q[0] === 0 ? "能看第 3 列，但查询的第一个坐标是 0，改键后点积不变。" :
        mode.value === "zero" ? "第三个值虽为零，键仍改变分母，前两列的权重也变了。" :
        "第 3 列进入分母，分到了更大的权重。";
      show("output", heading + "。读出 ≈ " + pair(row.output) + "。");
      show("compare", stronger.checked
        ? "同一模式、原始键的读出 ≈ " + pair(base.output) + "。" + note
        : mode.value === "causal" ? note + "记下这个读出，再切换读取方式。"
        : "对照：同一行在普通因果模式下读出 ≈ " + pair(base.output) + "。");
    }
    buttons.forEach((button, index) => button.addEventListener("click", () => {
      active = index;
      render();
    }));
    mode.addEventListener("change", render);
    stronger.addEventListener("change", render);
    root.querySelector("[data-av-reset]").addEventListener("click", () => {
      active = 1;
      mode.value = "causal";
      stronger.checked = false;
      render();
    });
    render();
    root.querySelectorAll("[data-av-controls]").forEach(el => { el.hidden = false; });
    root.dataset.avReady = "true";
  }

  function init() {
    document.querySelectorAll("[data-av-lab]:not([data-av-ready])").forEach(mount);
  }
  if (window.document$ && typeof window.document$.subscribe === "function") window.document$.subscribe(init);
  else init();
})();
