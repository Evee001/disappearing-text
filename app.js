(() => {
  "use strict";

  const TICK_MS = 100;
  const WARN_AT = 0.7; // fraction of the grace period used up
  const DANGER_AT = 0.4;

  const $ = (id) => document.getElementById(id);
  const editor = $("editor");
  const statusEl = $("status");
  const barFill = $("barFill");
  const limitSel = $("limit");
  const goalSel = $("goal");

  let timer = null;
  let deadline = 0;
  let safe = false;

  const limitMs = () => Number(limitSel.value) * 1000;
  const goal = () => Number(goalSel.value);
  const wordCount = (text) => text.trim().split(/\s+/).filter(Boolean).length;

  function setState(name, message) {
    document.body.dataset.state = name;
    if (message) statusEl.textContent = message;
  }

  function stopTimer() {
    clearInterval(timer);
    timer = null;
    barFill.style.transform = "scaleX(1)";
  }

  function tick() {
    const left = Math.max(0, deadline - performance.now());
    const fraction = left / limitMs();
    barFill.style.transform = `scaleX(${fraction})`;

    if (left <= 0) return wipe();
    if (fraction < DANGER_AT) setState("danger", "Don't stop!!");
    else if (fraction < WARN_AT) setState("warn", "Keep typing…");
  }

  function wipe() {
    stopTimer();
    editor.value = "";
    updateCount();
    toggleSettings(true);
    setState("lost", "You stopped. Everything was deleted. Try again.");
  }

  // Driven by "input" (not keydown) so modifier keys don't count and mobile keyboards work.
  function onActivity() {
    if (safe) return;
    deadline = performance.now() + limitMs();
    setState("writing", "Keep going…");
    if (!timer) {
      toggleSettings(false);
      timer = setInterval(tick, TICK_MS);
    }
  }

  function updateCount() {
    const words = wordCount(editor.value);
    $("words").textContent = String(words);
    if (!safe && words >= goal()) reachGoal();
  }

  function reachGoal() {
    safe = true;
    stopTimer();
    setState("safe", "Goal reached. You can stop now.");
    $("safe").hidden = false;
  }

  function toggleSettings(enabled) {
    limitSel.disabled = !enabled;
    goalSel.disabled = !enabled;
  }

  function reset() {
    stopTimer();
    safe = false;
    editor.value = "";
    $("safe").hidden = true;
    toggleSettings(true);
    updateCount();
    setState("idle", idleMessage());
    editor.focus();
  }

  function download() {
    const blob = new Blob([editor.value], { type: "text/plain;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = Object.assign(document.createElement("a"), { href: url, download: "my-writing.txt" });
    a.click();
    URL.revokeObjectURL(url);
  }

  async function copy() {
    try {
      await navigator.clipboard.writeText(editor.value);
      $("copy").textContent = "Copied";
    } catch {
      $("copy").textContent = "Copy failed, select and copy manually";
    }
  }

  editor.addEventListener("input", () => {
    onActivity();
    updateCount();
  });
  editor.addEventListener("paste", (e) => e.preventDefault());
  const idleMessage = () => `Start typing. If you stop for ${limitSel.value} seconds, everything disappears.`;
  limitSel.addEventListener("change", () => setState("idle", idleMessage()));
  goalSel.addEventListener("change", () => ($("goalLabel").textContent = goalSel.value));
  $("download").addEventListener("click", download);
  $("copy").addEventListener("click", copy);
  $("again").addEventListener("click", reset);

  reset();
})();
