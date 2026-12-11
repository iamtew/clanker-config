(function () {
  // One entry per docs/md/<id>.md. Add credits only when a license requires a public credit.
  var pages = [
    { id: "overview", title: "Overview", group: "Start" },
  ];

  var nav = document.getElementById("nav");
  var article = document.getElementById("doc");
  var product = document.body.dataset.product || "Manual";
  var lastGroup = "";

  pages.forEach(function (page) {
    if (page.group && page.group !== lastGroup) {
      lastGroup = page.group;
      var heading = document.createElement("p");
      heading.className = "nav-group";
      heading.textContent = page.group;
      nav.appendChild(heading);
    }
    var link = document.createElement("a");
    link.href = "#" + page.id;
    link.textContent = page.title;
    link.dataset.id = page.id;
    nav.appendChild(link);
  });

  function known(id) {
    return pages.some(function (page) {
      return page.id === id;
    });
  }

  function currentId() {
    var id = (location.hash || "#" + pages[0].id).replace(/^#/, "");
    return known(id) ? id : pages[0].id;
  }

  function rewrite(root) {
    root.querySelectorAll("a[href]").forEach(function (link) {
      var href = link.getAttribute("href") || "";
      var match = href.match(/^(?:\.\/|md\/)?([a-z0-9-]+)\.md/);
      if (match && known(match[1])) link.setAttribute("href", "#" + match[1]);
    });
    root.querySelectorAll("img[src], video[src], audio[src], source[src]").forEach(function (el) {
      var src = el.getAttribute("src") || "";
      if (src.indexOf("../") === 0) el.setAttribute("src", src.slice(3));
    });
  }

  function show() {
    var id = currentId();
    if ((location.hash || "").replace(/^#/, "") !== id) {
      history.replaceState(null, "", "#" + id);
    }
    nav.querySelectorAll("a").forEach(function (link) {
      if (link.dataset.id === id) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    });
    var page = pages.filter(function (item) {
      return item.id === id;
    })[0];
    document.title = page.title + " — " + product;
    window.scrollTo(0, 0);
    article.innerHTML = '<p class="muted">Loading…</p>';
    fetch("md/" + id + ".md", { cache: "no-store" })
      .then(function (res) {
        if (!res.ok) throw new Error(String(res.status));
        return res.text();
      })
      .then(function (md) {
        article.innerHTML = marked.parse(md);
        rewrite(article);
      })
      .catch(function () {
        article.innerHTML = "<p>Could not load this page. From the repo root run <code>just docs</code> and open <a href=\"http://localhost:8000/manual.html\">localhost:8000</a>. file:// cannot fetch the markdown.</p>";
      });
  }

  window.addEventListener("hashchange", show);
  show();
})();
