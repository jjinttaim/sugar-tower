/* Try a tower: the mini game on the home page.

   Each drink in the hand is a <button data-cubes="..."> inside the section marked
   data-demo. Tapping a drink turns its card over and adds its sugar cubes to the
   tower. Go over LIMIT and the tower falls; play GOAL drinks without a crash to win. */
(function () {
  "use strict";

  var LIMIT = 20;
  var GOAL = 5;

  var demo = document.querySelector("[data-demo]");
  if (!demo) return;

  var cards = Array.prototype.slice.call(demo.querySelectorAll("[data-cubes]"));
  var totalEl = demo.querySelector("[data-total]");
  var meterEl = demo.querySelector("[data-meter]");
  var resetButton = demo.querySelector("[data-reset]");
  var messages = Array.prototype.slice.call(demo.querySelectorAll("[data-message]"));

  var played = []; // the cards on the tower, in the order they were played

  function cubesOf(card) {
    return Number(card.getAttribute("data-cubes"));
  }

  function render() {
    var total = played.reduce(function (sum, card) {
      return sum + cubesOf(card);
    }, 0);
    var crashed = total > LIMIT;
    var won = !crashed && played.length >= GOAL;
    var over = crashed || won;
    var state = crashed ? "crash" : won ? "win" : played.length ? "going" : "start";

    totalEl.textContent = total;
    meterEl.style.width = Math.min(100, (total / LIMIT) * 100) + "%";
    demo.classList.toggle("is-crashed", crashed);

    cards.forEach(function (card) {
      var isPlayed = played.indexOf(card) !== -1;
      var name = card.getAttribute("data-name");
      var cubes = cubesOf(card);
      card.classList.toggle("is-played", isPlayed);
      // a played card, or any card once the game is over, can't be played
      card.setAttribute("aria-disabled", String(isPlayed || over));
      card.setAttribute(
        "aria-label",
        isPlayed ? name + ": " + cubes + (cubes === 1 ? " sugar cube" : " sugar cubes") : "Play " + name
      );
    });

    messages.forEach(function (message) {
      message.hidden = message.getAttribute("data-message") !== state;
    });
  }

  cards.forEach(function (card) {
    card.addEventListener("click", function () {
      if (card.getAttribute("aria-disabled") === "true") return;
      played.push(card);
      render();
    });
  });

  resetButton.addEventListener("click", function () {
    played = [];
    render();
  });

  render();
})();
