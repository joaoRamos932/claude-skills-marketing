---
name: lenis
description: Lenis smooth scroll library by darkroom.engineering (core, React, Vue, Snap). Use when adding smooth or inertia scrolling to a site, syncing Lenis with GSAP ScrollTrigger, scroll snapping, or debugging Lenis setup in vanilla JS, React, Next.js, Vue or Nuxt.
---

# Lenis

Source: github.com/darkroomengineering/lenis. Full docs are in `references/`: `README.md` (core API, options, events, methods, GSAP integration, troubleshooting), `react.md`, `vue.md`, `snap.md`.

## Workflow
1. Read the matching reference file for the user's stack before writing code.
2. Install `lenis` (core), use `lenis/react` (ReactLenis, useLenis) or `lenis/vue` for frameworks, `lenis/snap` for snapping, and import `lenis/dist/lenis.css`.
3. With GSAP ScrollTrigger: call `lenis.on('scroll', ScrollTrigger.update)`, drive Lenis from `gsap.ticker`, and set `gsap.ticker.lagSmoothing(0)`.
4. Use `data-lenis-prevent` on nested scroll areas (modals, dropdowns), and keep native behavior for reduced motion when relevant.
