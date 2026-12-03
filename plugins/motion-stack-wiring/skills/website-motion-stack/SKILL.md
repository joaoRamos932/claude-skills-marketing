---
name: website-motion-stack
description: Wire the pro motion stack into every website or landing page you build - Lenis for smooth scroll, GSAP ScrollTrigger for scroll effects, React Bits for animated text, backgrounds and buttons - so the site feels premium instead of static. Use automatically whenever building, redesigning or polishing a website, landing page, portfolio or web app front end, and when the user asks for motion, animation, scroll effects, smooth scroll, a more expensive or award-winning feel, or mentions GSAP, Lenis or React Bits together.
---

# Website motion stack: GSAP + Lenis + React Bits

A layout without motion reads as template. Same layout, same copy, with rhythm, reads as expensive. Each tool has one job:
- **Lenis**: the scroll itself feels smooth and weighted (`lenis` skill for the full API).
- **GSAP + ScrollTrigger**: what happens as you scroll: reveals, pins, scrubs, parallax (`gsap` and `gsap-scrolltrigger` skills).
- **React Bits**: ready-made moving pieces: text effects, backgrounds, buttons, cards (`react-bits` skill for the catalog and install commands).

## 1. Install and wire (once per project)
`npm i gsap @gsap/react lenis` and add React Bits components with `npx shadcn@latest add @react-bits/<Component>-TS-TW` (React) as needed. For a plain HTML site, use GSAP and Lenis from jsDelivr and skip React Bits or port the component's source.

Sync Lenis with GSAP so ScrollTrigger reads the smooth scroll, never two competing loops:

```tsx
// app/providers/SmoothScroll.tsx (client component)
'use client';
import { ReactLenis } from 'lenis/react';
import { useEffect, useRef } from 'react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import 'lenis/dist/lenis.css';
gsap.registerPlugin(ScrollTrigger);

export function SmoothScroll({ children }: { children: React.ReactNode }) {
  const lenisRef = useRef<React.ElementRef<typeof ReactLenis>>(null);
  useEffect(() => {
    const update = (time: number) => lenisRef.current?.lenis?.raf(time * 1000);
    gsap.ticker.add(update);
    gsap.ticker.lagSmoothing(0);
    lenisRef.current?.lenis?.on('scroll', ScrollTrigger.update);
    return () => gsap.ticker.remove(update);
  }, []);
  return <ReactLenis root options={{ autoRaf: false, lerp: 0.1 }} ref={lenisRef}>{children}</ReactLenis>;
}
```
Vanilla: `const lenis = new Lenis(); lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0);`

Check the current API in the `lenis` and `gsap` skill references before writing code: versions change.

## 2. Choreography (the part that makes it award level)
Plan motion per section before coding, like a beat sheet:
- **Hero**: one signature moment: a React Bits text effect on the headline (SplitText, BlurText, ShinyText, TextType) or a background (Aurora, Silk, Particles, Iridescence, Grainient), never both fighting. Content staggers in 0.05 to 0.1 s apart.
- **Sections**: GSAP reveals on enter (`y: 40, autoAlpha: 0` to visible, `ease: "power3.out"`, 0.8 to 1.2 s), one pinned or scrubbed storytelling section at most, subtle parallax on images (`yPercent` scrub).
- **Interactions**: React Bits buttons, magnet or spotlight cards, cursor effects only on desktop pointer devices.
- **Rhythm rules**: one easing family across the site; durations from a small scale (0.3 / 0.6 / 1.0 s); animate transforms and opacity only; stagger lists; leave calm sections between loud ones.

## 3. Quality gates
- Wrap all GSAP code in `useGSAP()` (React) or `gsap.context()` and clean up on unmount; call `ScrollTrigger.refresh()` after images and fonts load.
- `prefers-reduced-motion`: disable Lenis smoothing, replace reveals with simple fades, stop autoplaying backgrounds (`gsap.matchMedia()`).
- Mobile: lighter or no WebGL backgrounds, no cursor effects, check 60 fps; keep LCP content visible without waiting for an animation.
- Nested scroll areas (modals, menus): `data-lenis-prevent`.
- Test on a real scroll: nothing jumps, pinned sections release cleanly, no layout shift.

For a video or showreel of the site, add the sound layer with `motion-sound-design`.
