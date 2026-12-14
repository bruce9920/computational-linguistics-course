/* One supervised step, then a separate hand-set sentence CNN. No model downloads. */
(function () {
  "use strict";

  const sigmoid = a => 1 / (1 + Math.exp(-a));
  const initial = [1, -1, 0, 2, -1]; // w1, w2, b, v, c

  function forward(params, x) {
    const [w1, w2, b, v, c] = params;
    const z = w1 * x[0] + w2 * x[1] + b;
    const h = sigmoid(z);
    const s = v * h + c;
    const p = sigmoid(s);
    // Correct-class negative log probabilities for labels 0 and 1.
    const tail = Math.log1p(Math.exp(-Math.abs(s)));
    return {z, h, s, p, losses: [Math.max(s, 0) + tail, Math.max(-s, 0) + tail]};
  }

  function oneStep(y, eta, params = initial, x = [1, 1]) {
    const before = forward(params, x);
    const ds = before.p - y;
    const dz = ds * params[3] * before.h * (1 - before.h);
    const grad = [dz * x[0], dz * x[1], dz, ds * before.h, ds];
    const next = params.map((w, i) => w - eta * grad[i]);
    return {before, ds, dz, grad, next, after: forward(next, x)};
  }

  function scan(vectors, kernel, bias) {
    const scores = [], activations = [];
    for (let i = 0; i + kernel.length <= vectors.length; i++) {
      let score = bias;
      kernel.forEach((row, j) => {
        row.forEach((weight, k) => { score += vectors[i + j][k] * weight; });
      });
      scores.push(score);
      activations.push(Math.max(0, score));
    }
    return {scores, activations, pool: Math.max(...activations)};
  }

  function classify(tokens) {
    if (tokens.length < 2) throw new Error("宽 2 窗口至少需要两个词元");
    const vectors = tokens.map(t => [Number(t === "不"), Number(t === "暂停")]);
    const one = scan(vectors, [[0, 1]], 0);
    const two = scan(vectors, [[1, 0], [0, 1]], -1);
    const score = 4 * one.pool - 4 * two.pool - 2;
    return {vectors, one, two, score, p: sigmoid(score)};
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = {forward, oneStep, classify, scan};
    return;
  }

  const f = x => x.toFixed(6);
  const list = row => "[" + row.join(", ") + "]";
  const number = x => String(Number(x.toFixed(6))).replace("-", "−");
  const put = (root, key, value) => { root.querySelector("[data-mv=" + key + "]").textContent = value; };
  function wire(root, action) {
    root.querySelectorAll("button").forEach(b => b.addEventListener("click", () => {
      if (b.getAttribute("aria-disabled") !== "true") action(b.dataset.action);
    }));
    root.querySelectorAll("[data-controls]").forEach(el => { el.hidden = false; });
    root.dataset.ready = "true";
  }

  function mlp(root) {
    const sentence = root.querySelector("#mv-sentence");
    const rate = root.querySelector("#mv-rate");
    const show = (k, value) => put(root, k, value);
    function render(stage) {
      const y = Number(sentence.value), eta = Number(rate.value);
      const {before, ds, dz, grad, next, after} = oneStep(y, eta);
      const back = stage === "back", changed = stage === "update";
      root.dataset.stage = stage;
      root.querySelectorAll("[data-stage-choice]").forEach(b =>
        b.setAttribute("aria-pressed", String(b.dataset.action === stage)));
      const [w1, w2, b, v, c] = changed ? next : initial;
      const {z, h, s, p, losses} = changed ? after : before;
      const names = ["w₁", "w₂", "b", "v", "c"];
      ["w1", "w2", "b", "v", "c"].forEach((key, i) => {
        const name = back ? "g(" + names[i] + ")" : names[i];
        show(key, name + "=" + number((back ? grad : changed ? next : initial)[i]));
      });
      show("hidden", f(h));
      show("prob", f(p));
      show("loss", "y=" + y + "   L=" + f(losses[y]));
      show("title", back ? "② 沿箭头回传梯度" : changed ? "③ 更新后重新预测" : "① 正向计算");
      show("hiddenCalc", "z = 1×(" + number(w1) + ") + 1×(" + number(w2) + ") + (" + number(b) +
        ") = " + number(z) + "；h = σ(z) ≈ " + f(h));
      show("outputCalc", "s = " + number(v) + "×" + f(h) + " + (" + number(c) + ") ≈ " +
        f(s) + "；p = σ(s) ≈ " + f(p));
      const message = back
        ? "先算 p − y = " + number(ds) +
          "，再乘旧 v 和 h(1 − h)，传到 z 得 " + number(dz) + "。五个梯度按 w₁, w₂, b, v, c 排列：" + list(grad) + "。参数还没变。"
        : changed
          ? "以 w₁ 为例：1 − " + eta + "×(" + number(grad[0]) + ") = " + number(w1) +
            "。" + (eta === 0 ? "步长为 0，梯度仍在，参数不变。" : "五个参数同步更新。两句的中止概率仍相同。")
          : "两条输入都为 (1, 1)。标签 y = " + y + " 只参与计算损失，不送进隐藏层。";
      show("note", message);
      show("status", "中止概率 " + f(p) + "。中止句损失 " + f(losses[1]) +
        "，照常句损失 " + f(losses[0]) + "。" + (back ? " 已显示梯度。" : ""));
    }
    sentence.addEventListener("change", () => render("forward"));
    rate.addEventListener("change", () => render(root.dataset.stage));
    render("forward");
    wire(root, action => {
      if (action === "reset") {
        sentence.value = "1";
        rate.value = "0.2";
        action = "forward";
      }
      render(action);
    });
  }

  function cnn(root) {
    const preset = root.querySelector("#mv-example");
    const show = (k, value) => put(root, k, value);
    let at = 0;
    function row(key, items, spans, label) {
      const target = root.querySelector("[data-mv=" + key + "]");
      target.replaceChildren(...items.map((item, i) => {
        const el = document.createElement("span");
        el.textContent = item;
        el.classList.toggle("mv-selected", spans.includes(i));
        el.classList.toggle("mv-positive", item === 1);
        el.setAttribute("aria-label", label + (i + 1) + "：" + item);
        return el;
      }));
    }
    function render() {
      const tokens = preset.value.split(" ");
      const {vectors, one, two, score, p} = classify(tokens);
      const i = at + 1, n = tokens.length - 1;
      root.querySelector('[data-action="prev"]').setAttribute("aria-disabled", String(at === 0));
      root.querySelector('[data-action="next"]').setAttribute("aria-disabled", String(i === n));
      row("tokens", tokens, [at, i], "词元");
      row("single", one.activations, [], "位置");
      row("pair", two.activations, [at], "窗口");
      show("window", "第 " + i + " / " + n + " 窗：" + tokens[at] + " · " + tokens[i]);
      show("calc", "(" + vectors[at] + ")·(1,0) + (" + vectors[i] + ")·(0,1) − 1 = " +
        vectors[at][0] + " + " + vectors[i][1] + " − 1 = " + number(two.scores[at]) +
        "；ReLU 后为 " + two.activations[at] + "。");
      show("raw", "所有宽 2 原始分数：" + list(two.scores));
      show("pooled", "最大值（宽 1、宽 2）→ (" + one.pool + ", " + two.pool + ")");
      const gold = Number(preset.selectedOptions[0].dataset.gold);
      show("prediction", "s = 4×" + one.pool + " − 4×" + two.pool + " − 2 = " + number(score) +
        "。中止概率 " + p.toFixed(4) + "，预测" + (p >= .5 ? "中止" : "照常") +
        "；人工标签 " + gold + (Number(p >= .5) === gold ? "，一致。" : "，误判。"));
    }
    preset.addEventListener("change", () => { at = 0; render(); });
    render();
    wire(root, action => {
      if (action === "reset") { preset.selectedIndex = 0; at = 0; }
      else at += action === "prev" ? -1 : 1;
      render();
    });
  }

  function init() {
    document.querySelectorAll("[data-mv-lab]:not([data-ready])").forEach(root => {
      if (root.dataset.mvLab === "mlp") mlp(root);
      if (root.dataset.mvLab === "cnn") cnn(root);
    });
  }
  if (window.document$ && typeof window.document$.subscribe === "function") window.document$.subscribe(init);
  else init();
})();
