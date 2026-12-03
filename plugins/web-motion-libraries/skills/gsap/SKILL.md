---
name: gsap
description: 'Official GSAP (GreenSock) animation library: core tweens, timelines, eases and every plugin (ScrollTrigger, ScrollSmoother, SplitText, Flip, Draggable, MorphSVG, DrawSVG, MotionPath, Observer, Inertia, ScrambleText...), all free since 3.13. Use when writing or debugging GSAP code, choosing a GSAP plugin, or animating DOM, SVG, canvas or WebGL with GSAP, in vanilla JS, React (useGSAP) or Vue.'
---

# GSAP

Source: github.com/greensock/GSAP (README and TypeScript definitions in `references/`).

## Workflow
1. Install with `npm install gsap` (or the jsDelivr CDN). Import the core and the plugins you need, then always `gsap.registerPlugin(...)` before use.
2. Check exact signatures and options in `references/types/` (one `.d.ts` per plugin: `gsap-core.d.ts`, `timeline.d.ts`, `scroll-trigger.d.ts`, `split-text.d.ts`, `flip.d.ts`...) instead of guessing.
3. Prefer `gsap.timeline()` for sequences, `gsap.context()` (or `useGSAP()` from `@gsap/react` in React) for scoping and cleanup, and `gsap.matchMedia()` for responsive or reduced-motion variants.
4. Animate transforms and opacity (x, y, scale, rotation, autoAlpha) rather than layout properties.
5. Respect `prefers-reduced-motion`.

## Plugins in this release
CSSPlugin, CSSRulePlugin, CustomBounce, CustomEase, CustomWiggle, Draggable, DrawSVGPlugin, EasePack, EaselPlugin, Flip, GSDevTools, InertiaPlugin, MorphSVGPlugin, MotionPathHelper, MotionPathPlugin, Observer, Physics2DPlugin, PhysicsPropsPlugin, PixiPlugin, ScrambleTextPlugin, ScrollSmoother, ScrollToPlugin, ScrollTrigger, SplitText, TextPlugin

For scroll-driven work, the `gsap-scrolltrigger` skill (creative-3d-dev-skills) has deeper patterns. For smooth scroll, pair ScrollTrigger with ScrollSmoother or Lenis (`lenis` skill).
