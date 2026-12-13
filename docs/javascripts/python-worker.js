/* Runs real Python via Pyodide away from the page's UI thread. */
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.27.6/full/";
let interpreter;

async function initialize() {
  importScripts(PYODIDE_URL + "pyodide.js");
  interpreter = await loadPyodide({indexURL: PYODIDE_URL});
  postMessage({type: "ready"});
}

const ready = initialize().catch(error => {
  postMessage({type: "error", message: "Python 环境加载失败：" + error.message});
});

self.onmessage = async event => {
  await ready;
  if (!interpreter || event.data.type !== "run") return;
  const source = event.data.source;
  if (typeof source !== "string" || source.length > 15000) {
    postMessage({type: "result", message: "代码最多 15000 个字符。"});
    return;
  }
  interpreter.globals.set("lesson_source", source);
  try {
    const output = interpreter.runPython(`
import contextlib
import io
import traceback

_stream = io.StringIO()
try:
    _compiled = compile(lesson_source, "<课程编辑器>", "exec")
    with contextlib.redirect_stdout(_stream), contextlib.redirect_stderr(_stream):
        exec(_compiled, {"__name__": "__main__"})
except Exception:
    traceback.print_exc(file=_stream)
_stream.getvalue()
`);
    postMessage({type: "result", message: output || "运行完成。请添加 print(...) 查看结果。"});
  } catch (error) {
    postMessage({type: "result", message: String(error)});
  } finally {
    interpreter.globals.delete("lesson_source");
  }
};
