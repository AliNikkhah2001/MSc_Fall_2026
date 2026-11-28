(async function () {
  const root = document.getElementById("courses");
  if (!root) return;
  try {
    const res = await fetch("data/catalog.json", { cache: "no-store" });
    if (!res.ok) throw new Error("catalog " + res.status);
    const data = await res.json();
    root.replaceChildren();
    for (const course of data.courses || []) {
      const article = document.createElement("article");
      const h2 = document.createElement("h2");
      h2.textContent = course.title;
      const p = document.createElement("p");
      p.textContent = course.summary || "";
      const links = document.createElement("p");
      links.style.margin = "0";
      const home = document.createElement("a");
      home.href = course.pages;
      home.textContent = "Open course site";
      links.appendChild(home);
      if (course.sections && course.sections.length) {
        for (const s of course.sections) {
          links.appendChild(document.createTextNode(" · "));
          const a = document.createElement("a");
          a.href = s.href;
          a.textContent = s.label;
          links.appendChild(a);
        }
      }
      article.append(h2, p, links);
      root.appendChild(article);
    }
  } catch (err) {
    root.innerHTML = "";
    const p = document.createElement("p");
    p.className = "note";
    p.textContent = "Could not load the course catalog.";
    root.appendChild(p);
    console.error(err);
  }
})();
