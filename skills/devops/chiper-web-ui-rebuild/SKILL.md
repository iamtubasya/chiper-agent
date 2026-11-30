---
name: chiper-web-ui-rebuild
description: Use when changing or shipping the Chiper dashboard web UI — theming (Neon Void tokens, neon running-light animation), patching the vendored @chiper-research/ui package, rebuilding chiper_cli/web_dist, restarting chiper-dashboard, verifying through the Cloudflare tunnel, or making a fresh server install serve a prebuilt UI instead of running npm. Covers dist-vs-src traps, inline-style vs class conflicts, aspect-square/leading-0 button bugs, randomisation via MutationObserver, and edge-vs-local bundle verification.
version: 1.0.0
author: Chiper Agent
license: MIT
metadata:
  chiper:
    tags: [web-ui, dashboard, theming, neon-void, vite, vendored-ui, cloudflare-tunnel, prebuilt-dist]
    related_skills: [chiper-agent-skill-authoring, chiper-core-development, browser-testing-with-agent-browser]
---

# Chiper Dashboard Web UI — Rebuild, Theme, Ship

## Overview

The dashboard is a Vite + React SPA in `web/`, rendered with a **vendored,
precompiled** UI kit at `packages/chiper-research-ui/`. The build output lands
in `chiper_cli/web_dist/` (not `web/dist/`), which is what the Python server
serves. Three consequences drive every task in this skill:

1. Editing `packages/chiper-research-ui/src/` alone changes **nothing** at
   runtime — the package's `main` points at `dist/`.
2. Editing `web/src/` alone changes **nothing** until you rebuild and restart
   the service, because the server reads `web_dist/` from disk at boot.
3. A fresh server install has no `node_modules`, so it must serve the
   committed `web_dist/` bundle — never attempt an npm build there.

## When to Use

- Changing the dashboard look: colours, tokens, fonts, borders, animation.
- Patching a UI-kit component (button, card, segmented, input…).
- Rebuilding / deploying the dashboard and proving the edge serves the new bundle.
- Making a new server install show the already-built UI without npm/internet.
- Debugging "my CSS edit didn't apply" / "the deployed page is different from local".

Don't use for: agent core behaviour, gateway adapters, skills, config schema
(see `chiper-core-development`).

## The five moving parts

| Part | Real path | Notes |
|---|---|---|
| Dashboard source | `web/src/` | Themes, pages, components, `index.css` |
| Vendored UI kit | `packages/chiper-research-ui/` | **runtime uses `dist/`**, source in `src/` |
| Build output | `chiper_cli/web_dist/` | `vite.config.ts` → `outDir: "../chiper_cli/web_dist"` |
| Service | `systemd --user chiper-dashboard` | reads dist at boot |
| Public edge | Cloudflare tunnel → `ai.chiper.site` | auth-gated |

## Change-and-ship loop (memorise this order)

```
1. edit              web/src/**            (and packages/.../dist/** if UI kit)
2. build             npm run build -w web
3. restart           systemctl --user restart chiper-dashboard
4. wait              edge returns 302 (502 = still booting, keep polling)
5. verify            CSS/JS hash at edge == hash on disk
6. screenshot        agent-browser, after buttons actually render
```

Skipping step 3 is the single most common "fix didn't work" cause: the build
wrote new files, the running process keeps serving the old ones.

## Vendored UI kit — the dist/ src/ trap

- `packages/chiper-research-ui/package.json` → `"main": "./dist/index.js"`.
- Tailwind scans it via `@source '../node_modules/@chiper-research/ui/dist'`.
  A **new utility class** (e.g. `w-fit`) only exists in the CSS after a
  rebuild — and only if the class appears somewhere Tailwind scans.
- Therefore: patch **both** `dist/*.js` (so it runs now) and `src/*.tsx`
  (so a future package rebuild doesn't silently revert you).

```bash
# correct
packages/chiper-research-ui/dist/ui/components/button.js
packages/chiper-research-ui/src/ui/components/button.tsx
```

Inline `style` on a component beats any class you add. If a component sets
`style={{ boxShadow: "var(--x)" }}`, no `.neon-run` class can override it —
declare `--x` in the theme instead (`web/src/index.css` `:root`).

## Neon Void theme — token map

Everything is token-driven, so a token block re-skins ~100 components.

| Token | Value |
|---|---|
| background | `#07030D` |
| foreground | `#E8DFFF` |
| accent border | `rgba(168,85,247,.45)` |
| status ok | `#39FF14` |
| series input / output | `#A855F7` / `#00E5FF` |
| radius | `0` |
| font | JetBrains Mono (local, no Google Fonts) |

Files: `web/src/index.css` (`:root` tokens + `.neon-*` layers),
`web/src/themes/presets.ts` (preset defaults incl. `default-large`),
`chiper_cli/web_server.py::_BUILTIN_DASHBOARD_THEMES` (labels only).

Card glow must live in a CSS variable, because `card.js` sets it inline:

```css
--component-card-box-shadow:
  0 0 26px -8px rgba(192, 38, 255, 0.55),
  inset 0 0 44px -32px rgba(192, 38, 255, 0.95);
```

Hairlines (sidebar dividers, `hr`, `th`, the rule under a Card title) get
their sweep from a `::before` gradient; boxes get a rotating conic inside a
border mask. `.neon-line` for 1px rules, `.neon-run` for boxes.

## Randomisation — JS, not CSS

CSS position selectors **cannot** randomise here: each Card sits in its own
grid-cell wrapper, so every card is the first child of a different parent.
`nth-child(8n+1)` matched 68 of 70 boxes; `nth-of-type` was equally blind.
A matrix declared on `::before` always beats a value inherited from the host.

`web/src/lib/neon-random.ts` (started from `main.tsx`) writes per element:

| Custom property | Meaning |
|---|---|
| `--neon-run-speed` | period, picked from a small pool |
| `--neon-run-delay` | **negative** delay → starts mid-path |
| `--neon-run-dir` | `normal` / `reverse` (50-50) |
| `--neon-line-*` | same three, for hairlines |

Rules that keep it looking right:

- Seed once, mark with `data-neon-seeded` — re-rolling on every keystroke makes
  elements visibly jump.
- `setProperty(..., "important")` so a future CSS rule can't re-synchronise.
- `MutationObserver` on `document.body` for lazily rendered pages/dialogs/tables.
- Guard the count: first ~16 list rows / ~12 cards animate, the rest stay
  static and light up on hover — 450 animated rows stutter.
- Respect `prefers-reduced-motion`.

Measured result on `/models`: 17 boxes (7 normal / 10 reverse, 17/17 unique
combinations), 28 hairlines (21 / 7, 28/28 unique).

## Two real component bugs (do not reintroduce)

**1. Icon button balloons to a huge square.** `aspect-square` + `grid-cols-1`
with no intrinsic width: a single `1fr` column stretches to the block parent
(≈115px), then `aspect-square` derives height from it — a 12px icon renders as
116×116. Fix: give icon variants `w-fit justify-self-start`.

**2. Labelled button collapses to a sliver.** `leading-0` in the base variant
line exists for icon-only buttons; a button with visible text becomes 7.5px
tall (padding only). `size="xs"` is icon-only by contract — labelled buttons
use `size="sm"`.

Audit for both across all pages:

```js
[...document.querySelectorAll("button")].forEach(b => {
  const r = b.getBoundingClientRect();
  if ((b.className || "").includes("w-fit") && (r.width > 70 || r.height > 70))
    console.log("melar", b.textContent.trim(), r.width, r.height);
  if ((b.textContent || "").trim().length > 2 && getComputedStyle(b).lineHeight === "0px")
    console.log("gepeng", b.textContent.trim());
});
```

## Build & deploy commands

```bash
cd ~/chiper
npm run build -w web                      # ~9s, outputs chiper_cli/web_dist/
systemctl --user restart chiper-dashboard
for i in $(seq 1 8); do
  code=$(curl -s -o /dev/null -w "%{http_code}" https://ai.chiper.site/)
  echo "try$i:$code"; [ "$code" = "302" ] && break; sleep 8
done
```

`502` right after restart is normal — the service is booting / re-checking the
dist. Only `302` means the gateway is up and auth is redirecting.

Verify the edge serves **the same bytes** as disk:

```bash
curl -s https://ai.chiper.site/ | grep -o 'index-[A-Za-z0-9_-]*\.css'
ls chiper_cli/web_dist/assets/*.css
```

Hashes must match. If they don't, the service didn't restart or the tunnel
points at another port.

## Shipping a prebuilt UI to fresh installs

`chiper_cli/web_dist/` is gitignored (`.gitignore` ~line 82) but already
included in packaging (`pyproject.toml`: `chiper_cli = ["web_dist/**/*", …]`).
To make new servers serve the built UI instead of running npm:

```bash
git add -f chiper_cli/web_dist        # -f overrides the ignore rule
git add -f chiper_cli/web_dist/.vite  # manifest, if present
```

Then make sure the staleness check cannot force a rebuild where npm is
unavailable. `_web_ui_build_needed()` in `chiper_cli/main.py` compares source
mtimes against `chiper_cli/web_dist/index.html`; a tarball/git extraction
gives every file nearly the same mtime, so a source file can easily look
"newer" and trigger `npm install` on a machine that has no network. Guard it:

```python
if not (web_dir / "node_modules").is_dir() and not (
    web_dir.parent / "node_modules"
).is_dir():
    return False  # prebuilt bundle wins on a machine that cannot build
```

`_build_web_ui()` then returns early and `chiper web` / `chiper dashboard`
serve the committed bundle. A developer tree (node_modules present) keeps the
normal mtime staleness path.

## Verification discipline

Never report "it works" from a screenshot alone.

- **Vision models get contrast wrong.** One claimed 3.0–3.6:1 on text that
  measured 6.86–15.98:1. Compute contrast from `getComputedStyle` + WCAG maths,
  not from an image.
- **Screenshots catch loading states.** Pages lazy-render; a screenshot taken
  during the spinner "proves" the page is empty. Poll until the expected
  buttons exist, then shoot.
- **Measure, don't eyeball.** Count elements, print px sizes, print custom
  property values. Numbers survive scrutiny.

```bash
agent-browser navigate "https://ai.chiper.site/skills"
agent-browser eval '[...document.querySelectorAll("button")].length'
agent-browser screenshot /tmp/proof.png
```

## Common Pitfalls

1. **Editing `packages/chiper-research-ui/src/` only.** Runtime uses `dist/`.
   Patch both.
2. **Editing `web/src/` and not rebuilding.** The server keeps serving the old
   bundle; hard-reload won't help.
3. **Building without restarting.** New files on disk, old process in memory.
4. **Trusting `enabled: false` / config state without checking the live
   process.** Verify ports and responses, not config text.
5. **Assume the tunnel is fine because curl to localhost works.** Bind address
   matters: loopback-only gives a 400 at the edge.
6. **Shell-expanded secrets.** `$16384` inside a double-quoted password
   becomes `6384`; hash gets corrupted. Always single-quote.
7. **Screenshot during spinner → "page is empty".** Poll for real content.
8. **Pushing themed UI before the user has seen it.** Confirm first, push after.
9. **Forgetting `git add -f` for `web_dist`.** It is gitignored; a plain
   `git add` silently adds nothing and the fresh install still runs npm.
10. **Assuming new Tailwind classes exist.** `w-fit`, arbitrary values, etc.
    are only generated if Tailwind scanned them — rebuild after adding.

## Verification Checklist

- [ ] Build succeeded and a **new** `index-*.css` hash appeared in `chiper_cli/web_dist/assets/`
- [ ] `systemctl --user restart chiper-dashboard` ran *after* the build
- [ ] Edge returns `302` (not `502`, not `400`)
- [ ] Edge CSS/JS hash == local hash
- [ ] Affected elements measured in the browser (px, counts, custom props)
- [ ] Whole-page sweep found no `melar` / `gepeng` buttons
- [ ] `chiper_cli/web_dist/` staged with `-f` when shipping to fresh installs
- [ ] `_web_ui_build_needed()` cannot force npm on a machine without `node_modules`
- [ ] Commit + push only after the user has seen the result

## One-Shot Recipes

**Change one colour:** edit `web/src/index.css` `:root` → build → restart →
verify hash → screenshot.

**Patch a UI-kit component:** edit `dist/*.js` + `src/*.tsx` → build (new
Tailwind classes only) → restart → measure in browser.

**Deploy to a brand-new server:** `git add -f chiper_cli/web_dist` → commit →
on the server `chiper dashboard` → confirm it serves without npm and
`node_modules` is absent.
