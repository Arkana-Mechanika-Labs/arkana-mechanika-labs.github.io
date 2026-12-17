const wipe = document.querySelector(".wipe");
const slider = wipe.querySelector("input");
function revealHangar() {
  wipe.style.setProperty("--pos", slider.value + "%");
}
slider.addEventListener("input", revealHangar);
revealHangar();

// Keep native movie links available without JavaScript and for opening a new tab.
const cinema = document.getElementById("cinema");
const film = cinema.querySelector("video");
for (const link of document.querySelectorAll("a[data-movie]")) {
  link.addEventListener("click", (event) => {
    if (!cinema.showModal || event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
    event.preventDefault();
    document.getElementById("film-title").textContent = link.dataset.movie;
    document.getElementById("film-description").textContent = link.dataset.description;
    cinema.showModal();
    film.src = link.href;
    // The native controls stay available if the browser blocks playback.
    film.play().catch(() => {});
  });
}
cinema.addEventListener("close", () => {
  film.pause();
  film.removeAttribute("src");
  film.load();
});

// Some dock computer pages only have one screenshot.
const screenshots = document.getElementById("caption").closest("dialog");
screenshots.addEventListener("beforetoggle", (event) => {
  if (event.newState !== "open") return;
  const group = document.getElementById(screenshots.dataset.source);
  const single = group && group.querySelectorAll("a.shot").length === 1;
  document.getElementById("prev").hidden = single;
  document.getElementById("next").hidden = single;
});

for (const dialog of document.querySelectorAll("dialog")) {
  dialog.addEventListener("click", (event) => {
    if (event.target !== dialog) return;
    const { left, right, top, bottom } = dialog.getBoundingClientRect();
    if (event.clientX < left || event.clientX > right || event.clientY < top || event.clientY > bottom) {
      dialog.close();
    }
  });
}
