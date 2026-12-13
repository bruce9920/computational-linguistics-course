/* A small, bounded compiler for the lesson's Python-like expression subset. */
(function (scope) {
  "use strict";
  const functions = new Set(["normalize", "extract", "segment", "count", "length"]);
  const identifier = /^[A-Za-z_][A-Za-z_0-9]*$/;

  function expression(source, line) {
    let index = 0;
    const tokens = [];
    while (index < source.length) {
      if (/\s/.test(source[index])) { index++; continue; }
      const tail = source.slice(index);
      const match = /^(?:"(?:[^"\\]|\\["\\n])*"|'(?:[^'\\]|\\['\\n])*'|[A-Za-z_][A-Za-z_0-9]*|[(),\[\]])/.exec(tail);
      if (!match) throw Error("第 " + line + " 行：无法识别 " + tail.slice(0, 12));
      tokens.push(match[0]);
      index += match[0].length;
    }
    let position = 0;
    function parse() {
      const token = tokens[position++];
      if (!token) throw Error("第 " + line + " 行：表达式不完整");
      if (token === "[") {
        const items = [];
        if (tokens[position] !== "]") {
          do {
            items.push(parse());
            if (tokens[position] !== ",") break;
            position++;
          } while (tokens[position] !== "]");
        }
        if (tokens[position++] !== "]") throw Error("第 " + line + " 行：列表缺少 ]");
        return {kind:"list", items};
      }
      if (token[0] === '"' || token[0] === "'") {
        const value = token.slice(1, -1).replace(/\\n/g, "\n").replace(/\\(["'\\])/g, "$1");
        return {kind:"string", value};
      }
      if (!identifier.test(token)) throw Error("第 " + line + " 行：这里需要变量或字符串");
      if (tokens[position] !== "(") return {kind:"variable", name:token};
      if (!functions.has(token)) throw Error("第 " + line + " 行：不支持函数 " + token);
      position++;
      const args = [];
      if (tokens[position] !== ")") {
        do {
          args.push(parse());
          if (tokens[position] !== ",") break;
          position++;
        } while (tokens[position] !== ")");
      }
      if (tokens[position++] !== ")") throw Error("第 " + line + " 行：函数缺少 )");
      return {kind:"call", name:token, args};
    }
    const ast = parse();
    if (position !== tokens.length) throw Error("第 " + line + " 行：表达式末尾有多余内容");
    return ast;
  }

  function compile(source) {
    if (source.length > 2000) throw Error("代码最多 2000 个字符");
    const lines = source.split("\n");
    if (lines.length > 30) throw Error("代码最多 30 行");
    return lines.flatMap((raw, index) => {
      const line = index + 1;
      const code = raw.trim();
      if (!code || code.startsWith("#")) return [];
      if (code.startsWith("print(") && code.endsWith(")")) {
        return [{kind:"print", value:expression(code.slice(6, -1), line), line}];
      }
      const assignment = /^([A-Za-z_][A-Za-z_0-9]*)\s*=\s*(.+)$/.exec(code);
      if (!assignment) throw Error("第 " + line + " 行：请写成 变量 = 表达式 或 print(表达式)");
      if (functions.has(assignment[1])) throw Error("第 " + line + " 行：函数名不能作变量");
      return [{kind:"assign", name:assignment[1], value:expression(assignment[2], line), line}];
    });
  }

  function execute(program) {
    const variables = new Map();
    const output = [];
    const format = value => Array.isArray(value) ? "[" + value.map(format).join(", ") + "]" :
      typeof value === "string" ? JSON.stringify(value) : String(value);
    function evaluate(node) {
      if (node.kind === "string") return node.value;
      if (node.kind === "list") return node.items.map(evaluate);
      if (node.kind === "variable") {
        if (!variables.has(node.name)) throw Error("变量 " + node.name + " 尚未赋值");
        return variables.get(node.name);
      }
      const args = node.args.map(evaluate);
      const check = (n, types) => {
        if (args.length !== n || args.some((arg, i) => types[i] === "list" ?
          !Array.isArray(arg) : typeof arg !== types[i])) {
          throw Error(node.name + " 需要 " + types.join("、") + " 参数");
        }
      };
      if (node.name === "normalize") { check(1, ["string"]); return args[0].normalize("NFKC"); }
      if (node.name === "extract") {
        check(1, ["string"]);
        return args[0].match(/[A-Za-z]+|[0-9]+|[\u4e00-\u9fff]+/g) || [];
      }
      if (node.name === "segment") {
        check(2, ["list", "list"]);
        if (args[0].some(x => typeof x !== "string") ||
            args[1].some(x => typeof x !== "string" || !x || x.length > 30)) {
          throw Error("segment 的两个列表都应包含字符串，词典不能有空词");
        }
        const words = [...new Set(args[1])].sort((a,b) => b.length-a.length);
        const tokens = [];
        for (const chunk of args[0]) {
          if (/^[A-Za-z0-9]/.test(chunk)) { tokens.push(chunk); continue; }
          for (let i = 0; i < chunk.length;) {
            const word = words.find(w => chunk.startsWith(w,i)) || chunk[i];
            tokens.push(word);
            i += word.length;
          }
        }
        return tokens;
      }
      if (node.name === "count") {
        check(2, ["list", "string"]);
        return args[0].filter(x => x === args[1]).length;
      }
      check(1, ["list"]);
      return args[0].length;
    }
    for (const instruction of program) {
      try {
        const value = evaluate(instruction.value);
        if (instruction.kind === "assign") variables.set(instruction.name, value);
        else output.push(format(value));
      } catch (error) {
        throw Error("第 " + instruction.line + " 行：" + error.message);
      }
    }
    return {output, variables};
  }
  scope.TextMiniCompiler = {compile, execute, run:source => execute(compile(source))};
})(typeof window === "undefined" ? globalThis : window);
