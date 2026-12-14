/* Material Search listens to keyup; an IME can commit without a key event. */
(function () {
  "use strict";
  const query = document.querySelector('[data-md-component="search-query"]');
  if (!query) return;

  let queued = false;
  function notify() {
    if (queued) return;
    queued = true;
    queueMicrotask(() => {
      queued = false;
      // Do not bubble to page-wide shortcuts. Material deduplicates unchanged values.
      query.dispatchEvent(new Event("keyup"));
    });
  }

  query.addEventListener("input", event => {
    if (!event.isComposing) notify();
  });
  query.addEventListener("compositionend", notify);
})();
