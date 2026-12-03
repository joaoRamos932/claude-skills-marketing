# Pack de skills & plugins Claude

48 plugins et environ 1 200 skills : marketing, ads (Meta, Google, LinkedIn, TikTok), SEO, sales, design, problem solving, productivité, dev web, 3D et gamedev.

Deux façons de les installer selon ton usage de Claude.

## 1. Claude Code (terminal, desktop, VS Code)

Le repo est une marketplace de plugins. Dans Claude Code :

```
/plugin marketplace add joaoRamos932/claude-skills-marketing
/plugin
```

Le second écran liste les 48 plugins : installe ceux que tu veux (pas besoin de tout prendre, ça alourdit le contexte).
Repo privé : connecte-toi d'abord à GitHub (`gh auth login`) avec un compte qui a accès au repo.

Installation directe d'un plugin :

```
/plugin install marketing-growth-skills@joao-skills-pack
```

## 2. App Claude / claude.ai

Les skills sont prêts à uploader dans `claude-ai-zips/<plugin>/<skill>.zip`.

1. Paramètres > Capacités : active "Exécution de code et création de fichiers".
2. Paramètres > Skills (ou Capacités > Skills) > Importer un skill.
3. Choisis le `.zip` du skill voulu. Un zip = un skill.

Les plugins complets (avec connecteurs MCP, commandes, agents) s'installent aussi depuis la section Plugins de claude.ai en ajoutant ce repo comme marketplace, si ton offre le permet.

## À savoir

- **mcpmarket-me** : la clé API d'origine a été retirée. Remplace `<TON_USER>`, `<TON_TOOLKIT_ID>` et `<TA_CLE_MCPMARKET>` dans `plugins/mcpmarket-me/.mcp.json` par tes propres identifiants mcpmarket.com, sinon le plugin ne se connectera pas.
- Les plugins avec connecteurs (Figma, Wix, Slack, Apollo, Sanity...) demandent de connecter ton propre compte sur le service concerné.
- Licences : les plugins de tiers gardent leur fichier LICENSE d'origine (MIT / Apache 2.0). Garde le repo privé et ne le revends pas.
- Non inclus : 5 skills internes d'Anthropic (computer-use, chrome-browser, built-in-browser, artifact-emulator, video-making) dont la licence interdit la redistribution. Ils sont de toute façon déjà fournis dans Claude.

## Contenu

### Marketing, ads & growth

| Plugin | Skills | Description |
|---|---|---|
| `marketing-growth-skills` | 116 | Marketing: coreyhaines31 marketingskills, paid/SEO skills (irinabuht12), AI marketing suite (zubair-trabzada). |
| `business-marketing-skills-2` | 92 | Cogny marketing ops, ScaleBrick founder marketing, marketing research, didi business skills, AI real estate suite. |
| `marketing-skills` | 35 | 35 marketing skills for conversion optimization, SEO, copywriting, paid ads, analytics, growth, and revenue operations. Built by Corey Haine |
| `marketing` | 8 | Create content, plan campaigns, and analyze performance across marketing channels. Maintain brand voice consistency, track competitors, and  |
| `rampstack-agency-skills` | 103 | Rampstack agency skills: brand, SEO, CRO, content, product, ops and web engineering. |
| `brand-voice` | 3 | Brand Voice transforms scattered brand materials into enforceable AI guardrails , automatically. It searches across Notion, Google Drive, Co |
| `mcpmarket-me` | 2 | Connect your Claude Code sessions to MCPmarket skills via MCP. Syncs baseline skills to local filesystem and provides on-demand skill search |
| `bellair-prompt-skills` | 46 | Bibliothèque de prompts de Patrick Bellair (La Dictature du Beau) convertie en 46 skills : prompts image et vidéo, méthodes d'amélioration d |

### Sales & prospection

| Plugin | Skills | Description |
|---|---|---|
| `sales` | 36 | Sales skills that work with the tools your team already uses - your CRM, email, calendar, chat and call recorder - or with uploaded files. P |
| `sales-playbook-skills` | 9 | Sales playbook knowledge from Harvey (Roshin Jose fork): prospecting, qualification, cold email, LinkedIn, objections, offers, signals. |
| `apollo` | 3 | 3 pre-built skills that chain multiple Apollo APIs into complete sales workflows , no manual steps, no tab switching. Enrich any contact fro |
| `client-room-skill` | 1 | Lock 12 Claudes in a room until they find you paying clients: four ways to hunt, a secret vote, and your top 3 clients with proof and the fi |

### Design, UI & motion

| Plugin | Skills | Description |
|---|---|---|
| `design-ui-skills` | 65 | Design & UI: UI/UX Pro Max, UX/UI agent skills, design-partner prompts, hallmark, logo, motion, garden, Waza. |
| `design-styles-skills` | 67 | 67 visual style systems (bergside awesome-design-skills): minimal, brutalism, glassmorphism, editorial, retro, etc. |
| `design` | 7 | Accelerate design workflows , critique, design system management, UX writing, accessibility audits, research synthesis, and dev handoff. Fro |
| `figma` | 36 | Plugin that includes the Figma MCP server and Skills for common workflows |
| `adobe-for-creativity` | 15 | Brings together Adobe Creative Cloud tools for images, vectors, design, and video. Edit multiple assets at once, adapt for different platfor |
| `web-motion-libraries` | 3 | GSAP, Lenis and React Bits as skills, built from their official repositories. |
| `motion-stack-wiring` | 1 | website-motion-stack: wires GSAP, Lenis and React Bits together into every site you build. Uses the gsap, lenis and react-bits skills from w |
| `sound-skills` | 5 | earshot, real-sound, Freesound and Openverse search, and motion-sound-design (sound layer for every motion design render). |
| `cloudinary` | 3 | Use Cloudinary directly in Claude. Upload, manage, optimize, and transform images and videos at scale using natural language. |

### Problem solving, productivité & métiers

| Plugin | Skills | Description |
|---|---|---|
| `joao-standalone-skills` | 80 | Skills individuels (ads Meta, UGC, tests, 3D, dev, docs...) regroupés en un plugin. |
| `product-management` | 8 | Write feature specs, plan roadmaps, and synthesize user research faster. Keep stakeholders updated and stay ahead of the competitive landsca |
| `productivity` | 4 | Manage tasks, plan your day, and build up memory of important context about your work. Syncs with your calendar, email, and chat to keep eve |
| `operations` | 9 | Optimize business operations , vendor management, process documentation, change management, capacity planning, and compliance tracking. Keep |
| `enterprise-search` | 5 | Search across all of your company's tools in one place. Find anything across email, chat, documents, and wikis without switching between app |
| `data` | 10 | Write SQL, explore datasets, and generate insights faster. Build visualizations and dashboards, and turn raw data into clear stories for sta |
| `finance` | 8 | Streamline finance and accounting workflows, from journal entries and reconciliation to financial statements and variance analysis. Speed up |
| `legal` | 9 | Speed up contract review, NDA triage, and compliance workflows for in-house legal teams. Draft legal briefs, organize precedent research, an |
| `human-resources` | 9 | Streamline people operations , recruiting, onboarding, performance reviews, compensation analysis, and policy guidance. Maintain compliance  |
| `customer-support` | 5 | Triage tickets, draft responses, escalate issues, and build your knowledge base. Research customer context and turn resolved issues into sel |
| `engineering` | 10 | Streamline engineering workflows , standups, code review, architecture decisions, incident response, and technical documentation. Works with |
| `extras-skills` | 10 | Extras: token optimizer protocols, MemOS skills, DESIGN.md library. |
| `reverse-engineering-skills` | 1 | REA reverse-engineer-anything skill (needs the REA MCP server for full use). |
| `cowork-plugin-management` | 2 | Create, customize, and manage plugins tailored to your organization's tools and workflows. Configure MCP servers, adjust plugin behavior, an |
| `pdf-viewer` | 1 | View, annotate, and sign PDFs in a live interactive viewer. Mark up contracts, fill forms with visual feedback, stamp approvals, and place s |
| `desktop-commander` | 6 | MCP server for terminal commands, process management, and file operations across text files, code, PDF, DOCX, Excel, images, and structured  |
| `slack-by-salesforce` | 2 | Official Slack MCP server for interactive and collaborative workflows. Surface insights, draft messages, and engage teams directly within Sl |

### Web, CMS & dev

| Plugin | Skills | Description |
|---|---|---|
| `wix` | 51 | Build your entire site and buy a domain right from the chat. Just ask Wix for the website you want, including all the functionality you need |
| `sanity` | 8 | Sanity plugin for Claude Code with MCP server, agent skills, agent rules, and slash commands. |
| `cloudflare` | 24 | Build, test, and deploy applications on Cloudflare with platform guidance Skills and the Cloudflare MCP server. |
| `planetscale` | 19 | An authenticated hosted MCP server that accesses your PlanetScale organizations, databases, branches, schema, and Insights data. |

### 3D, gamedev & Roblox

| Plugin | Skills | Description |
|---|---|---|
| `creative-3d-dev-skills` | 84 | Web 3D & animation, Blender (two suites), ComfyUI, Live2D, CAD/3D printing, 3D icons, 3dviz, ROCm, universal game modder, AIS-OS. |
| `gamedev-agent-skills` | 72 | Cross-engine game development skills (Godot, Unity, Unreal, Bevy, Phaser, PixiJS, three.js, Defold, LOVE, pygame, Ebitengine), disciplines,  |
| `roblox-dev-skills` | 23 | 23 Roblox development skills by EL4CTEO (Luau, architecture, data stores, networking, security, UI, monetization, Studio MCP, Open Cloud...) |
| `roblox-extra-skills` | 50 | Roblox game design, economy, growth, liveops, publishing and QA skills (AshExplained) plus asset generation pipelines for 3D models, texture |

### Finance de marché & science

| Plugin | Skills | Description |
|---|---|---|
| `trading-skills` | 74 | tradermonty trading & market analysis skills (screeners, market environment, earnings, backtests). |
| `bio-research` | 6 | Connect to preclinical research tools and databases (literature search, genomics analysis, target prioritization) to accelerate early-stage  |