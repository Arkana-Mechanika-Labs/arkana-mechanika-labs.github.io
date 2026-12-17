// Each group controls its own set of panels, including nested comparisons.
for (const group of document.querySelectorAll("[data-switch]")) {
  const buttons = group.querySelectorAll("button");
  const panels = document.querySelectorAll(`[data-panel="${group.dataset.switch}"]`);
  for (const button of buttons) {
    button.addEventListener("click", () => {
      for (const choice of buttons) choice.setAttribute("aria-pressed", choice === button);
      for (const panel of panels) panel.hidden = panel.dataset.value !== button.value;
    });
  }
}

const menu = document.getElementById("menu");
const nav = document.getElementById("nav");
function setMenu(open) {
  nav.classList.toggle("shown", open);
  menu.setAttribute("aria-expanded", open);
}
menu.addEventListener("click", () => setMenu(!nav.classList.contains("shown")));
document.addEventListener("click", (event) => {
  if (!menu.contains(event.target)) setMenu(false);
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && nav.classList.contains("shown")) {
    setMenu(false);
    menu.focus();
  }
});

const viewer = document.querySelector("dialog");
const viewport = viewer.querySelector(".scroll");
const photo = viewport.querySelector("img");
const caption = document.getElementById("caption");
const size = document.getElementById("zoom");
let shots;
let index;

function zoom(on) {
  viewport.classList.toggle("zoom", on);
  size.textContent = on ? "Fit image" : "Actual size";
  viewport.scrollTo(0, 0);
}

function show(step) {
  index = (index + step + shots.length) % shots.length;
  const shot = shots[index];
  photo.src = shot.href;
  photo.alt = shot.querySelector("img").alt;
  caption.textContent = photo.alt;
  zoom(false);
}

// Keep the ordinary full-size image links usable without dialog support.
document.addEventListener("click", (event) => {
  const shot = event.target.closest("a.shot");
  if (!shot || !viewer.showModal || event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
  event.preventDefault();
  const gallery = shot.closest("[data-gallery]");
  viewer.dataset.source = gallery.id;
  shots = Array.from(gallery.querySelectorAll("a.shot"));
  index = shots.indexOf(shot);
  show(0);
  viewer.showModal();
});

document.getElementById("prev").addEventListener("click", () => show(-1));
document.getElementById("next").addEventListener("click", () => show(1));
document.getElementById("close").addEventListener("click", () => viewer.close());
viewer.addEventListener("keydown", (event) => {
  if (event.key === "ArrowRight") show(1);
  if (event.key === "ArrowLeft") show(-1);
});
function toggleZoom() {
  zoom(!viewport.classList.contains("zoom"));
}
size.addEventListener("click", toggleZoom);
photo.addEventListener("click", toggleZoom);

let start;
photo.addEventListener("touchstart", (event) => {
  start = event.touches.length === 1 ? event.touches[0] : null;
});
photo.addEventListener("touchend", (event) => {
  if (!start || viewport.classList.contains("zoom")) return;
  const end = event.changedTouches[0];
  const dx = end.clientX - start.clientX;
  if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(end.clientY - start.clientY)) show(dx < 0 ? 1 : -1);
});
