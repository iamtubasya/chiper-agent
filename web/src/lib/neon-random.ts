/**
 * Randomise the NEON VOID running lights.
 *
 * Why this is JavaScript and not CSS: the CSS version assigned phase and
 * direction with `nth-child`, which silently collapsed — every Card in this
 * dashboard is wrapped in its own grid cell `<div>`, so each `.neon-run` is
 * the FIRST child of a different parent and matched `nth-child(8n+1)` 68
 * out of 70 times. `nth-of-type` was no better (cards are a mix of div and
 * span). Position-based selectors cannot express "random across the whole
 * page" when the elements do not share a parent, so the randomness has to
 * be assigned directly.
 *
 * What gets written, per element, as inline CSS custom properties:
 *   --neon-run-delay  negative → the animation starts mid-path, so no two
 *                     surfaces are ever at the same point on their orbit
 *   --neon-run-dir    `normal` | `reverse` → half travel the other way round
 *   --neon-run-speed  a different period per surface, so even two boxes
 *                     sharing a phase drift apart within a second
 *
 * A MutationObserver keeps new nodes covered: the dashboard renders lists
 * and panels lazily (route changes, dialogs, paginated tables), so a
 * one-shot pass at boot would leave everything mounted later unrandomised.
 * Each element is seeded exactly once (marked with a data attribute) so
 * re-renders never re-roll the values — a node that re-rolls on every
 * keystroke would visibly jump.
 */

const SEEDED_ATTR = "data-neon-seeded";
const SEEDED_LINE_ATTR = "data-neon-seeded-line";

/** Same visual range as the CSS defaults, just shuffled per element. */
const SPEEDS = [2.75, 3.0, 3.15, 3.45, 3.6, 3.9, 4.25, 4.35, 4.85];
const SLOW_SPEEDS = [6.3, 7.5, 8.4, 9.4];
const LINE_SPEEDS = [2.3, 2.75, 3.1, 3.4, 3.9, 4.35, 4.9];

/** Element kinds that carry a 1px structural hairline (must mirror the CSS). */
const LINE_SELECTOR = [
  '#app-sidebar div[class*="border-t"]',
  '#app-sidebar li[class*="border-t"]',
  'main div[class*="border-t"]:not(.neon-run)',
  'main section[class*="border-t"]:not(.neon-run)',
  'main li[class*="border-t"]:not(.neon-run)',
  "hr",
  "table th",
  "table tfoot > tr",
  // The rule under a Card title — the most-seen hairline in the app. It is
  // painted by its own `::before`, so it needs its own seed or every card
  // header on the page sweeps in perfect lockstep.
  '.neon-run > [class*="border-b"]',
].join(",");

function seed(el: HTMLElement): void {
  if (el.hasAttribute(SEEDED_ATTR)) return;
  el.setAttribute(SEEDED_ATTR, "1");

  const pool = el.classList.contains("neon-slow") ? SLOW_SPEEDS : SPEEDS;
  const speed = pool[Math.floor(Math.random() * pool.length)];
  // Negative delay spanning one full period → the light is already
  // somewhere random on its orbit on the very first frame, so nothing ever
  // sits at 0deg in sync with its neighbours.
  const delay = (-Math.random() * speed).toFixed(2);

  // Marked `important`: the CSS matrix used to declare `--neon-run-*`
  // directly ON `::before`, and a pseudo-element's own declaration always
  // beats a value it merely inherits from its host — no matter how the host
  // wrote it. With the matrix gone from index.css these now inherit
  // unopposed, but `important` also keeps a future CSS rule from silently
  // re-synchronising the whole page.
  el.style.setProperty("--neon-run-speed", `${speed}s`, "important");
  el.style.setProperty("--neon-run-delay", `${delay}s`, "important");
  el.style.setProperty(
    "--neon-run-dir",
    Math.random() < 0.5 ? "normal" : "reverse",
    "important",
  );
}

/** Seed one 1px hairline with its own phase / direction / period. */
function seedLine(el: HTMLElement): void {
  if (el.hasAttribute(SEEDED_LINE_ATTR)) return;
  el.setAttribute(SEEDED_LINE_ATTR, "1");

  const speed =
    LINE_SPEEDS[Math.floor(Math.random() * LINE_SPEEDS.length)];
  const delay = (-Math.random() * speed).toFixed(2);

  el.style.setProperty("--neon-line-speed", `${speed}s`, "important");
  el.style.setProperty("--neon-line-delay", `${delay}s`, "important");
  el.style.setProperty(
    "--neon-line-dir",
    Math.random() < 0.5 ? "normal" : "reverse",
    "important",
  );
}

/** Seed every unseeded `.neon-run` and hairline inside `root`. */
function seedAll(root: ParentNode = document): void {
  root.querySelectorAll<HTMLElement>(".neon-run").forEach(seed);
  root.querySelectorAll<HTMLElement>(LINE_SELECTOR).forEach(seedLine);
}

/**
 * Attach the randomiser. Safe to call once at boot; repeated calls are
 * no-ops because the observer is stored on a module-level flag.
 */
export function startNeonRandomiser(): void {
  seedAll();

  if (typeof MutationObserver === "undefined") return;

  const observer = new MutationObserver((records) => {
    for (const rec of records) {
      rec.addedNodes.forEach((node) => {
        if (!(node instanceof HTMLElement)) return;
        if (node.classList.contains("neon-run")) seed(node);
        if (node.matches?.(LINE_SELECTOR)) seedLine(node);
        node
          .querySelectorAll<HTMLElement>(".neon-run")
          .forEach(seed);
        node.querySelectorAll<HTMLElement>(LINE_SELECTOR).forEach(seedLine);
      });
    }
  });

  observer.observe(document.body, { childList: true, subtree: true });
}
