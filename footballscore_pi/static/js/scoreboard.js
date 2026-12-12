// Keep the score on the page in sync with the server over Socket.IO.
(function () {
  "use strict";

  const socket = io();

  socket.on("connect", () => console.info("Socket.IO connected"));

  // Payload: { "<team>": <goals>, ... }
  socket.on("score", (score) => {
    for (const [team, goals] of Object.entries(score)) {
      const el = document.querySelector(`.goals[data-team="${team}"]`);
      if (el) {
        el.textContent = goals;
      }
    }
  });
})();
