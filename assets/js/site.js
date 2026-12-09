// Small progressive enhancements. The site works without this file:
// the reel link opens YouTube and every project stays visible.

(function () {
  // Play the reel in place. Nothing is requested from YouTube until this click.
  var card = document.querySelector("[data-reel]");
  if (card) {
    card.addEventListener("click", function (event) {
      if (event.metaKey || event.ctrlKey || event.shiftKey) return;
      event.preventDefault();
      var frame = document.createElement("iframe");
      frame.src = "https://www.youtube-nocookie.com/embed/" + card.dataset.reel + "?autoplay=1&rel=0";
      frame.title = "Noah Jensen demo reel";
      frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      frame.allowFullscreen = true;
      card.parentNode.replaceChild(frame, card);
      frame.focus();
    });
  }

  // Filter the work grid by discipline.
  var filters = document.querySelector("[data-filters]");
  if (filters) {
    filters.hidden = false;
    var buttons = filters.querySelectorAll("button");
    var tiles = document.querySelectorAll("[data-kind]");
    filters.addEventListener("click", function (event) {
      var button = event.target.closest("button");
      if (!button) return;
      var kind = button.dataset.filter;
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b === button)); });
      tiles.forEach(function (tile) { tile.hidden = kind !== "all" && tile.dataset.kind !== kind; });
    });
  }
})();
