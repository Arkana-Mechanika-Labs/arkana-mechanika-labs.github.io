for (const wipe of document.querySelectorAll(".wipe")) {
  const slider = wipe.querySelector("input");
  function reveal() {
    wipe.style.setProperty("--split", slider.value + "%");
    slider.setAttribute("aria-valuetext", slider.value + "% classic");
  }
  slider.addEventListener("input", reveal);
  reveal();
}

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

for (const dialog of document.querySelectorAll("dialog")) {
  dialog.addEventListener("click", (event) => {
    if (event.target !== dialog) return;
    const { left, right, top, bottom } = dialog.getBoundingClientRect();
    if (event.clientX < left || event.clientX > right || event.clientY < top || event.clientY > bottom) {
      dialog.close();
    }
  });
}
