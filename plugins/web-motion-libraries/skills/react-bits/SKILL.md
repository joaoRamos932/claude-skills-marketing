---
name: react-bits
description: 'React Bits: open source library of animated React components (text animations, backgrounds, cursors, galleries, menus, micro-interactions), in JS or TS, CSS or Tailwind. Use when the user wants an animated React component, an eye-catching hero background, a text effect, or asks for React Bits by name.'
---

# React Bits

Source: github.com/DavidHDev/react-bits (site reactbits.dev). The TypeScript + Tailwind source of every component is in `references/ts-tailwind/<Category>/<Component>/`.

## Workflow
1. Pick the component from the catalog below that matches the request.
2. Install it with the shadcn CLI: `npx shadcn@latest add @react-bits/<Component>-<TS|JS>-<TW|CSS>` (for example `@react-bits/SplitText-TS-TW`), or with jsrepo: `npx jsrepo@latest add https://reactbits.dev/r/<Component>-TS-TW`.
3. When the CLI is not available, copy the files from `references/ts-tailwind/...`, and install the dependencies they import (often gsap, motion, three, ogl, @react-three/fiber).
4. Read the component's props from its source before using it, and keep heavy WebGL backgrounds out of critical paths on mobile.

## Catalog
- **Animations**: AnimatedContent, BlobCursor, ClickSpark, Crosshair, CrystalizedBall, Cubes, CursorGrid, DitherVeil, ElasticMesh, ElectricBorder, ElectricLogo, FadeContent, GhostCursor, GlareHover, GlowCursor, GradualBlur, HalftoneReveal, ImageTrail, LaserFlow, LogoLoop, Magnet, MetaBalls, MetallicPaint, Noise, OrbitImages, PixelSwap, PixelTrail, PixelTransition, Ribbons, RippleDistortion, ScrollExpand, ShapeBlur, SplashCursor, StarBorder, StickerPeel, Strands, SwarmCursor, TargetCursor
- **Backgrounds**: AcidSquares, AeroShards, Antigravity, Aurora, Balatro, Ballpit, Beams, CRTWarp, ColorBends, DarkVeil, Dither, DotField, DotGrid, EvilEye, FaultyTerminal, Ferrofluid, FloatingLines, FluxLines, Galaxy, GhostFibers, GradientASCII, GradientBlinds, GradientWaves, Grainient, GridDistortion, GridMotion, GridScan, Hyperspeed, Iridescence, LetterGlitch, LightPillar, LightRays, LightTunnel, Lightfall, Lightning, LineWaves, LiquidChrome, LiquidEther, MagicRings, MagnetLines, MicroSlats, MoltenMetal, Orb, Particles, PatternWaves, PixelBlast, PixelSnow, Plasma, PlasmaWave, Prism, PrismaticBurst, Radar, RippleGrid, Scanner, ShapeGrid, ShapeWaves, SideRays, Silk, SlicedWaves, SoftAurora, Threads, Topography, Waves, WebThreads
- **Components**: AccordionGallery, AnimatedList, BorderGlow, BounceCards, BubbleMenu, CardNav, CardSwap, Carousel, ChromaGrid, CircularCarousel, CircularGallery, Counter, CurvedInput, DecayCard, DepthCarousel, Dock, DomeGallery, DriftWall, ElasticSlider, FlexCarousel, FlowingMenu, FluidGlass, FlyingPosters, Folder, GlassIcons, GlassSurface, GooeyNav, HoloCard, InfiniteMenu, InfiniteSpiral, Lanyard, LineSidebar, MagicBento, Masonry, ModelViewer, MorphSlider, OptionWheel, PillNav, PixelCard, ProfileCard, ReflectiveCard, ScrollStack, SpecularButton, SpotlightCard, Stack, StaggeredMenu, Stepper, TiltedCard
- **Micro**: BellToggle, BranchedMenu, CallChip, CodeSlots, CometDial, DodgeField, FlipCard, FlyingButton, FolderFloat, FuseButton, GlideSelect, HoldButton, JellyRadio, LatticeLoader, PaperCrumple, PeekRating, PromptBar, PulseHeart, RefineFrame, RubberSegment, ScrubField, Shredder, SlideCommit, SlingButton, SloshGauge, SpringCheck, SquishSwitch, StatusMark, SwipeRow, SwipeToast, TearTicket, ThoughtLine, VoicePill, WakeSlider, WarmTooltip
- **TextAnimations**: ASCIIText, BlurText, CircularText, CountUp, CurvedLoop, DecryptedText, DepthText, EchoText, FallingText, FoldText, FuzzyText, GlitchText, GradientText, MaskedHeading, ParticleText, RotatingText, ScrambledText, ScrollFloat, ScrollReveal, ScrollVelocity, ShinyText, Shuffle, SplitFlapText, SplitText, StrokeText, TechText, TextCursor, TextLoop, TextPressure, TextType, TrueFocus, VariableProximity, WarpText

Closely related: `animated-component-libraries` (Magic UI + React Bits patterns) in creative-3d-dev-skills.
