/* Minimal Pyodide playground for course slides. Load after a slide mounts. */
(function () {
  let pyodidePromise = null;

  function loadPyodideOnce() {
    if (pyodidePromise) return pyodidePromise;
    if (typeof loadPyodide !== "function") {
      pyodidePromise = new Promise((resolve, reject) => {
        const s = document.createElement("script");
        s.src = "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js";
        s.onload = () =>
          loadPyodide({
            indexURL: "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/",
          }).then(resolve, reject);
        s.onerror = reject;
        document.head.appendChild(s);
      });
    } else {
      pyodidePromise = loadPyodide({
        indexURL: "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/",
      });
    }
    return pyodidePromise;
  }

  function enhance(root) {
    root.querySelectorAll("pre.playground, .playground").forEach((el) => {
      if (el.dataset.enhanced) return;
      el.dataset.enhanced = "1";
      const code = el.textContent;
      const wrap = document.createElement("div");
      wrap.className = "playground-widget";
      const ta = document.createElement("textarea");
      ta.className = "playground-code";
      ta.value = code.trim();
      ta.rows = Math.min(18, Math.max(6, ta.value.split("\n").length + 1));
      const run = document.createElement("button");
      run.type = "button";
      run.className = "playground-run";
      run.textContent = "Run Python";
      const out = document.createElement("pre");
      out.className = "playground-out";
      out.textContent = "Output will appear here.";
      run.addEventListener("click", async () => {
        out.textContent = "Running…";
        try {
          const py = await loadPyodideOnce();
          py.setStdout({ batched: (s) => { out.textContent += s; } });
          out.textContent = "";
          await py.runPythonAsync(ta.value);
          if (!out.textContent) out.textContent = "(ok, no stdout)";
        } catch (err) {
          out.textContent = String(err);
        }
      });
      wrap.appendChild(ta);
      wrap.appendChild(run);
      wrap.appendChild(out);
      el.replaceWith(wrap);
    });
  }

  function enhanceQuizzes(root) {
    root.querySelectorAll("[data-quiz]").forEach((host) => {
      if (host.dataset.enhanced) return;
      host.dataset.enhanced = "1";
      let items = [];
      try {
        items = JSON.parse(host.getAttribute("data-quiz") || "[]");
      } catch (_) {
        return;
      }
      items.forEach((item, idx) => {
        const box = document.createElement("aside");
        box.className = "box quiz";
        box.innerHTML = `<p class="box-title">Micro-quiz ${idx + 1}</p><p>${item.q || ""}</p>`;
        if (item.choices && item.choices.length) {
          const ul = document.createElement("ul");
          item.choices.forEach((c) => {
            const li = document.createElement("li");
            const b = document.createElement("button");
            b.type = "button";
            b.textContent = c;
            b.addEventListener("click", () => {
              const ok = String(c) === String(item.answer);
              note.textContent = ok
                ? `Correct. ${item.why || ""}`
                : `Not quite. ${item.why || ""}`;
            });
            li.appendChild(b);
            ul.appendChild(li);
          });
          box.appendChild(ul);
        }
        const note = document.createElement("p");
        note.className = "quiz-feedback";
        box.appendChild(note);
        host.appendChild(box);
      });
    });
  }

  window.CoursePlayground = { enhance, enhanceQuizzes };
})();
