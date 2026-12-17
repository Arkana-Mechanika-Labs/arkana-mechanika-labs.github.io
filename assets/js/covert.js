(() => {
  const find = (selector) => document.querySelector(selector);
  const all = (selector) => [...document.querySelectorAll(selector)];
  const menu = find("#menu");
  const nav = find("#nav");

  function expand(open) {
    nav.classList.toggle("open", open);
    menu.setAttribute("aria-expanded", open);
  }
  menu.addEventListener("click", () => {
    const open = !nav.classList.contains("open");
    expand(open);
    if (open) nav.querySelector("a").focus();
  });
  document.addEventListener("click", (event) => {
    if (!menu.contains(event.target)) expand(false);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && nav.classList.contains("open")) {
      expand(false);
      menu.focus();
    }
  });

  // Keep the images directly accessible without JS and when opening a new tab.
  function enhance(link, activate) {
    link.addEventListener("click", (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      activate();
    });
    if (link.getAttribute("role") === "button") {
      link.addEventListener("keydown", (event) => {
        if (event.key === " ") {
          event.preventDefault();
          activate();
        }
      });
    }
  }

  function select(links, current, image) {
    for (const link of links) link.setAttribute("aria-pressed", link === current);
    image.alt = current.dataset.alt || current.querySelector("img").alt;
    image.src = current.href;
    const full = image.closest("[data-enlarge]");
    full.href = current.href;
    full.setAttribute("aria-label", "Enlarge screenshot, " + image.alt);
  }

  const film = all(".film a");
  const pad = (n) => String(n).padStart(2, "0");
  let active = 0;
  function show(index) {
    active = (index + film.length) % film.length;
    select(film, film[active], find("#leadimg"));
    find("#screenname").textContent = film[active].dataset.name;
    find("#count").textContent = pad(active + 1) + " / " + pad(film.length);
  }
  film.forEach((link, index) => enhance(link, () => show(index)));
  find("#back").addEventListener("click", () => show(active - 1));
  find("#forward").addEventListener("click", () => show(active + 1));
  find(".exhibit").addEventListener("keydown", (event) => {
    if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
    event.preventDefault();
    show(active + (event.key === "ArrowRight" ? 1 : -1));
    if (event.target.closest(".film")) film[active].focus();
  });

  const fonts = all("[data-font]");
  for (const font of fonts) {
    enhance(font, () => select(fonts, font, find("#textsample")));
  }

  const tabs = all("[data-tab]");
  function openTab(tab) {
    select(tabs, tab, find("#launchimg"));
    for (const panel of all("[data-panel]")) {
      panel.hidden = panel.dataset.panel !== tab.dataset.tab;
    }
  }
  for (const tab of tabs) enhance(tab, () => openTab(tab));
  for (const link of all("[data-launch]")) {
    link.addEventListener("click", () => openTab(tabs.find((tab) => tab.dataset.tab === link.dataset.launch)));
  }

  const viewer = find("#viewer");
  if (!viewer.showModal) return;
  const image = find("#big");
  const scroll = find("#viewer .scroll");
  const size = find("#size");

  function zoom(full) {
    scroll.classList.toggle("full", full);
    size.textContent = full ? "Fit image" : "Actual size";
    scroll.scrollTo(0, 0);
  }
  for (const link of all("[data-enlarge]")) {
    enhance(link, () => {
      const shot = link.querySelector("img");
      image.src = link.href;
      image.alt = shot.alt;
      image.className = shot.className;
      find("#photoTitle").textContent = shot.alt;
      viewer.showModal();
      zoom(false);
    });
  }
  for (const target of [size, image]) {
    target.addEventListener("click", () => zoom(!scroll.classList.contains("full")));
  }
  find("#dismiss").addEventListener("click", () => viewer.close());
  viewer.addEventListener("click", (event) => {
    if (event.target !== viewer) return;
    const rect = viewer.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right ||
        event.clientY < rect.top || event.clientY > rect.bottom) viewer.close();
  });
})();
