/* No autoplay, no analytics, no service worker, and only one active playback. */
for (const v of document.querySelectorAll("video")) {
  v.addEventListener("play", () => { for (const other of document.querySelectorAll("video")) if (other !== v) other.pause(); });
  v.addEventListener("error", () => {
    const note = v.parentElement.querySelector(".video-error");
    if (note) note.hidden = false;
  });
}
