<p align="center">
  <br>
  <img width="80" src="https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg" alt="Awesome">
  <br>
</p>

<h1 align="center">Awesome AI Plugins</h1>

<p align="center">A curated, cross-platform list of plugins, skills, MCP servers, apps, and agent tools for AI assistants.</p>

<p align="center">
  <a href="https://hol.org/registry/plugins">
    <img src="assets/awesome-ai-plugins-hol.png" alt="Awesome AI Plugins by HOL" width="960" height="540">
  </a>
</p>

<p align="center">
  <a href="#contributing"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
  <a href="https://opensource.org/licenses/Apache-2.0"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License"></a>
  <a href="https://hol.org/registry/plugins"><img src="https://img.shields.io/badge/Browse-Registry-green" alt="Browse Registry"></a>
  <a href="https://github.com/sponsors/hashgraph-online"><img src="https://img.shields.io/badge/Sponsor%20HOL-GitHub%20Sponsors-ea4aaa" alt="Sponsor HOL on GitHub"></a>
</p>

<p align="center">
  Discover extensions for Codex, ChatGPT, Claude Code, Gemini CLI, Grok, Kimi, DeepSeek Harness, Cursor, OpenCode, and other compatible AI assistants from one community-maintained catalog.
</p>

<p align="center">
  Listings may target one assistant, several assistants, or open standards such as Agent Skills and MCP. Check each project for its supported clients and installation instructions.
</p>

<div align="center">

<!-- hol-sponsors:start -->
### Sponsors

#### Gold sponsors

<p align="center">
<a href="https://seltz.ai/?utm_source=hol-newsletter&amp;utm_medium=newsletter&amp;utm_campaign=the-stack-2026-11-09&amp;utm_content=banner"><img src="assets/seltz-sponsor-gold.svg" alt="Seltz" width="240" height="72" /></a>
</p>

#### Bronze sponsors

<p align="center">
<a href="https://synthetic.new/?referral=FTVR2kb0"><img src="assets/synthetic-sponsor-bronze.png" alt="Synthetic" width="120" height="48" /></a>
</p>
<!-- hol-sponsors:end -->

<sub>Thank you to our sponsors for supporting this list. Some sponsor links are referral links.<br>Sponsorship does not change any plugin's trust score or ranking.</sub>

<a href="https://hol.org/advertise"><img src="https://img.shields.io/badge/Become_a_sponsor-hol.org%2Fadvertise-1e3970?style=flat" alt="Become a sponsor" height="22"></a>

</div>

<br>

## Contents

- [Start Here](#start-here)
- [Official Plugins](#official-plugins)
- [Community Plugins](#community-plugins)
  - [Agent Skills](#agent-skills)
  - [Herdr Plugins](#herdr-plugins)
  - [Grok Plugins](#grok-plugins)
  - [Kimi Plugins](#kimi-plugins)
  - [DeepSeek Harness Plugins](#deepseek-harness-plugins)
- [Formats & Development](#formats--development)
- [Guides & Articles](#guides--articles)
- [Related Projects](#related-projects)
- [Claim Your Plugin](#claim-your-plugin)
- [Plugin Trust Scores](#plugin-trust-scores)
- [Plugin Quality](#plugin-quality)
- [Contributing](#contributing)
---

## Start Here

New extension workflow:

1. Choose the clients and open formats you support
2. Build the plugin, skill, MCP server, app, or agent tool
3. **Validate with [`plugin-scanner`](https://github.com/hashgraph-online/hol-guard)** — recommended local preflight
4. **Add the [HOL scanner GitHub Action](https://github.com/hashgraph-online/ai-plugin-scanner-action)** — recommended for security, optional for listing
5. Ship or submit with confidence

### Quick preflight

```bash
pipx run plugin-scanner lint .
pipx run plugin-scanner verify .
```

### Scanner CI (recommended for security)

Scanner CI is optional for listing. HOL still scans listed projects independently. We recommend including it so MCP servers, skills, plugins, and other agent extensions stay continuously checked — that is how this catalog stays safer for everyone who installs from it. Projects that maintain scanner CI receive the full trust score; projects without it remain eligible and receive a 10% trust-score reduction.

See the full guide: [`SCANNER_GUIDE.md`](./SCANNER_GUIDE.md)  
See contributing requirements: [`CONTRIBUTING.md`](./CONTRIBUTING.md)

The README is the human-readable cross-platform catalog. Machine-readable compatibility exports are available in `plugins.json` and `.agents/plugins/marketplace.json` for registry and automation consumers.

### Browse the catalog

Browse the sections below or use the searchable [HOL Plugin Registry](https://hol.org/registry/plugins). Installation varies by client and project, so follow the linked project's setup guide.

This repository is a discovery catalog, not a universal installer. Follow each linked project's instructions for the clients and formats it supports.

## Official Plugins

- [mblode/agent-skills](https://github.com/mblode/agent-skills) - Nobody ships AI slop on purpose. These skills make sure you don't. UI audits, typography, docs, PR review, and releases.
<details>
<summary>Curated by OpenAI — available in the built-in Codex Plugin Directory</summary>

- Box - Access and manage files.
- Cloudflare - Manage Workers, Pages, DNS, and infrastructure.
- Figma - Inspect designs, extract specs, and document components.
- GitHub - Review changes, manage issues, and interact with repositories.
- Gmail - Read, search, and compose emails.
- Google Drive - Edit and manage files in Google Drive.
- Hugging Face - Browse models, datasets, and spaces.
- Linear - Create and manage issues, projects, and workflows.
- Notion - Create and edit pages, databases, and content.
- Sentry - Monitor errors, triage issues, and track performance.
- Slack - Send messages, search channels, manage conversations.
- Vercel - Deploy, preview, and manage Vercel projects.

</details>

## Community Plugins

Community-built plugins, native skills, MCP servers, and related agent extensions. [PRs welcome](#contributing)!

### Herdr Plugins

Native plugins for the Herdr agent multiplexer. Herdr plugins declare their actions and hooks in `herdr-plugin.toml` and install from a GitHub repository with `herdr plugin install`.

- [agentglass-herdr](https://github.com/BjoernSchotte/agentglass-herdr) - Herdr plugin that opens AgentGlass as a popup, jumps from any agent pane to its session, and adds opt-in cost and alert tokens to the Herdr sidebar.
- [herdr-toolkit](https://github.com/shimo4228/herdr-toolkit) - Herdr plugin skills for spawning detached Remote Control sessions and sending prompts to agents in Herdr panes.
- [herdrpowers](https://github.com/transparent-pegasus/herdrpowers) - Herdr workflow pack for a multi-phase TDD cycle with delegated implementation, testing, and review panes.

### Agent Skills

Individually installable Agent Skills collections, rather than one client-specific plugin bundle.

- [100x Engineer Skill](https://github.com/DeadInternetStudios/100x-engineer-skill) - Thirteen Agent Skills that plan the work before coding and verify it with real tests and bounded formal checks before calling it done, for Claude Code, Cursor, Codex and Grok.
- [97](https://github.com/oribarilan/97) - Agent skills distilled from established programming practice that load at decision points like refactoring, testing, API design, and code review, packaged as a plugin for Claude Code, GitHub Copilot CLI, and OpenCode.
- [Account Mapping](https://github.com/johnisanerd/claude-skill-account-mapping) - Agent skill for Claude Code, Cursor and other skills-compatible agents that lists the current people in the roles you name at your target accounts, from LinkedIn's public pages, grouped by role with coverage per account.
- [AdaptOrch](https://github.com/dmae97/Adaptorch-MCP) - Multi-platform AI plugin and Agent Skill for Claude Code, Kimi Code CLI, Grok Build, and Cursor that connects to [AdaptOrch](https://adaptorch.com) MCP for DAG topology routing, multi-model synthesis, and verifiable execution receipts.
- [Agent Skill Builder](https://github.com/conorbronsdon/agent-skill-builder) - Agent Skill that builds Claude Code or portable Agent Skills and validates frontmatter, invocation controls, tool grants, links, and spec drift, with tests showing that malformed skills fail.
- [Agent Skills](https://github.com/conorbronsdon/agent-skills) - Nine Agent Skills for session management, multi-session reconciliation, worktree recovery, multi-model code review, eval integrity, SSOT drift checks, skill creation, guest research, and angel diligence, installable for Claude Code, Codex, Cursor, and OpenCode.
- [Agent Workspace](https://github.com/conorbronsdon/agent-workspace) - Six Agent Skills for persistent workspace state, session checkpoints, daily briefings, multi-session reconciliation, and approval-gated worktree recovery, with a configurable file layout.
- [agent-notion-template-docs](https://github.com/heyman333/agent-notion-template-docs) - Agent skill that renders agent-generated documents with Notion's blocks and visual style using a fixed HTML template and CSS linter.
- [agent-skills](https://github.com/Tencent-RTC/agent-skills) - Agent skill that guides step-by-step Tencent RTC integration for video conferencing, calling, chat, push notifications, and conversational AI across Web and mobile platforms.
- [AI SEO Agent](https://github.com/jeremy665/AI-SEO-Agent) - 13 MIT-licensed Agent Skills for technical SEO audits, live Google Search Console quick wins, real keyword volume, and AI visibility checks, bundled with a hosted OAuth 2.1 MCP server (`https://www.theseoagent.ai/mcp`).
- [ai-agent-skills](https://github.com/ysskrishna/ai-agent-skills) - A collection of standalone SKILL.md thinking-method skills, from five-whys root-cause analysis to tradeoff and pre-mortem workflows, for AI coding agents.
- [AlphaSift](https://github.com/ZhuLinsen/alphasift) - Portable Agent Skill (`SKILL.md`) and 14-tool read-only STDIO MCP server for multi-market quantitative stock screening, K-line regime replay, and zero-lookahead walk-forward research across 7 equity markets.
- [answer-me-with-html](https://github.com/QingYunA/answer-me-with-html) - Agent skill for Claude Code, Codex, Cursor and OpenCode that answers complex questions as a single offline HTML page and can narrate them as explainer videos.
- [Antigravity Theme Studio](https://github.com/wangzhancheng9949-ship-it/antigravity-theme-studio) - Cross-platform visual theme studio and Agent Skill for Google Antigravity 2.0 Desktop with native CSS token curve remapping, procedural/local wallpapers, share codes, and auto day/night scheduling.
- [antirea](https://github.com/MockirDev/antirea) - A Claude Code skill to protect projects and dev workspaces against AI reverse engineering and instruction leaks.
- [Apple App Intents Skill](https://github.com/Sdefendre/apple-app-intents-skill) - Agent skill for Claude Code, Cursor, Codex, and OpenClaw that teaches coding agents to build iOS apps with App Intents, App Schemas, Siri, Shortcuts, and Apple Intelligence.
- [ArborynSkills](https://github.com/GhabiX/ArborynSkills) - Reusable Codex and coding-agent skills for persistent plan trees and functional semantic growth.
- [archlang](https://github.com/ChanMeng666/archlang) - Agent skills and MCP server that let coding agents write floor plans in the ArchLang `.arch` language and compile them to dimensioned SVG, DXF or PDF with lint and geometric validation.
- [ART Prompt Framework](https://github.com/YourAKShaw/art-prompt-framework) - Agent skill that turns rough requests into structured, context-rich prompts using the Act As, Request, and Terms framework.
- [Auto Poster AI](https://github.com/autoposterai/agent-skills) - Seven Agent Skills plus the hosted Auto Poster AI MCP server for drafting, scheduling, publishing and analyzing social media posts on Instagram, TikTok, LinkedIn, X and more; also ships Claude Code, Cursor, Grok and Gemini CLI manifests.
- [Awesome QA Skills](https://github.com/naodeng/awesome-qa-skills) - Bilingual collection of 330 installable QA agent skills covering test workflows, test types, and skill engineering across the SDLC.
- [berlin-job-search](https://github.com/umutyesildal/berlin-job-search) - Agent skill for Berlin and Germany job search: German-language and visa requirement checks, Lebenslauf drafting and interview practice.
- [Build Omarchy Plugins](https://github.com/tcballard/build-omarchy-plugins) - Twelve agent skills for scaffolding, debugging, testing, releasing and publishing Omarchy 4 Quattro shell plugins.
- [Buyer Eval](https://github.com/salespeak-ai/buyer-eval-skill) - Agent skill that evaluates B2B software vendors for a buyer, checking vendor claims against independent evidence, flagging contradictions, and producing a Decision Brief with the questions to ask before buying.
- [CallForMe](https://github.com/callforme-tel/callforme) - Agent skill and hosted MCP server that let an agent phone a business, work the phone menu, wait on hold and return a transcript with answers.
- [cheap-eyes](https://github.com/felpk/cheap-eyes) - Claude Code skill and plugin that checks a web page at phone and desktop widths and reports visible bugs (overflow, covered buttons, 404s, JS errors, dead links, low contrast) as text, with a subagent that views screenshot crops so images stay out of the main conversation.
- [Chime Scheduler](https://github.com/wednesday-solutions/chime-scheduler) - Agent skill and free hosted MCP server (OAuth, no API key) that schedule, publish, edit and cancel social media posts on LinkedIn, X, YouTube, Bluesky, Mastodon and 9 more networks from Claude, ChatGPT or any MCP client.
- [ChordSI](https://github.com/tuantqse90/chordsi) - 46 web3 Agent Skills by Chord with Python standard-library scripts for token safety checks, approval, signature and scam checks, holders, charts, smart money, wallet PnL and market data, plus swaps prepared as unsigned transactions that the user's own wallet signs, also packaged as a Claude Code plugin marketplace.
- [claude-skills](https://github.com/Jeffallan/claude-skills) - 67 Agent Skills for full-stack development across languages, frameworks, infrastructure, testing, security, and data/ML, with 371 reference files that load only when a task needs them and 9 project workflow commands.
- [claude-video-kit](https://github.com/runesleo/claude-video-kit) - Agent Skill for producing reviewed 9:16 explainer videos from briefs or scripts, including a narrated, captioned Remotion fallback gated by a script-bound pre-render review receipt.
- [claudemy](https://github.com/assafkip/claudemy) - Claude Code skill that researches a named topic on the web and builds a course of 2-minute audio lessons with citations.
- [Coacus](https://github.com/dandgabr/Coacus) - Cross-harness collection of agent skills, agents, and workflows with filtered installation and discovery tooling.
- [cometchat-skills](https://github.com/cometchat/cometchat-skills) - Agent skill collection that has your AI coding agent add CometChat chat and voice/video calling into an existing React, Angular, React Native, iOS, Android or Flutter app, bundled as a plugin with the CometChat docs MCP server.
- [CoMPaSS Prompt Framework](https://github.com/YourAKShaw/CoMPaSS-prompt-framework) - Agent skill for analysis-first prompting that clarifies intention, assembles consequential prompts from explicit components, and verifies their success criteria.
- [Competitive Skills by LMTY](https://github.com/LMTYdotcom/skills) - Sixteen Agent Skills for founders and go-to-market teams who sell against competitors: research competitors, answer "how are you different from X?", prep competitive deals, build battlecards, analyze wins and losses, and pressure-test positioning, messaging, and pricing; they run standalone, and with the LMTY MCP server connected each one starts from your tracked competitors, what changed and when, and the source behind every finding.
- [conventional-commits-framework](https://github.com/YourAKShaw/conventional-commits-framework) - Agent skill for complete, atomic Conventional Commits with every field filled, breaking changes declared explicitly, and one consistent AI co-author trailer, plus commitlint, git hook, and release tooling setup.
- [Cooper Email](https://github.com/cooper-email/cooper-email) - Agent Skills and a hosted MCP server that give an AI agent its own email inbox to send, receive, reply, and wait for replies or verification codes, with a Claude Code plugin and a Cursor plugin.
- [CutWater](https://github.com/YourAKShaw/CutWater) - Agent skill that audits GitHub repositories and guides issue-first development from branches and commits to pull requests.
- [DataLens Scrape](https://github.com/weird94/datalens-scrape-skill) - Agent skill that collects whole lists, tables and comment threads from a web page into CSV across pagination, infinite scroll and load-more, running locally on Playwright with no API key.
- [DataXAPI Skills](https://github.com/data-x-api/skills) - Agent Skills for Claude Code, Codex, Cursor and other Agent Skills clients that fetch public posts, comments, creators and ads from Douyin, Xiaohongshu, WeChat, TikTok and X, and show the most a run can cost before it spends anything.
- [DCC-MCP Agent Plugins](https://github.com/dcc-mcp/dcc-mcp-agent-plugins) - Agent Skills for discovering creative applications, using typed DCC tools, and developing DCC-MCP adapters and skills.
- [de-anthropocentric-research-engine](https://github.com/yogsoth-ai/de-anthropocentric-research-engine) - 271 research skills that take a research direction from first question to tested hypothesis: 51 tactics drive 216 atomic steps across literature synthesis, gap validation, hypothesis formation, experiment design and result interpretation, backing out when the evidence is too thin instead of marching a fixed pipeline - the plan is approved before anything runs, checkpoints resume after an interruption, and one command installs it into any agent with no runtime and no API key.
- [Deacon Skills](https://github.com/heydeacon/skills) - Two agent skills that install the Deacon AI support widget on a site or app, tell it who is signed in, and send it goals such as sign ups, also packaged as a Claude Code plugin marketplace.
- [deed.page](https://github.com/f-o-x11/deed-page-skill) - Agent skill that publishes an HTML file or static folder to a permanent public deed.page URL with one curl request and no account.
- [design-intelligence](https://github.com/ryuxdsgn/design-intelligence) - Helps AI agents understand your product and users first, then design UI with a direction that fits them, not a generic template.
- [devops-mock-interview](https://github.com/georgesmomo/devops-mock-interview) - Agent skill that runs a DevOps, SRE or platform engineer mock interview with live production incidents and system design, then gives an honest score out of 10 and a written report.
- [dex](https://github.com/exmergo/dex) - Agent skills for warehouse exploration, dbt transformation authoring, and schema-drift maintenance. Built by Exmergo.
- [digital-footprint-multiplier](https://github.com/marian-kamenistak/digital-footprint-multiplier) - Agent skill that scores how a developer or engineering manager looks to recruiters and AI screening from a LinkedIn URL, with a fix plan.
- [docx-cli](https://github.com/kklimuk/docx-cli) - Agent skill/CLI for AI agents to work with Word documents without breaking their formatting: fill in forms, update tables, add images, restyle, write reports, and redline with tracked changes and comments.
- [Dopamine Talk](https://github.com/AnnenkovLabs/dopamine-talk) - Three Markdown skills (EN and RU) for everyday chat, changelogs, and READMEs that cut file-path dumps, hedging, and unasked critic-gates.
- [econ-slides-skill](https://github.com/hanlulong/econ-slides-skill) - Agent skill that builds economics research talks in LaTeX/Beamer from papers, with discussant decks and timed speaker scripts.
- [ego-decision-layer](https://github.com/jiangkoumo/ego-decision-layer) - Agent skill for ego lite browser automation with a swappable per-step decision model, guarded execution, and schema-validated extraction.
- [everything-claude-codex (ECX)](https://github.com/saksham10arora-dotcom/everything-claude-codex) - Agent skills and workflow toolkit that gives Claude Code and Codex shared conversation memory, searchable Obsidian notes, and test-gated task completion. <!-- platform: agent-skills -->
- [exam-prep-skills](https://github.com/keienhrri-bit/exam-prep-skills) - Nine Agent Skills for months-long exam prep (China's postgraduate entrance exam): a tutor that has you try first, a photo-to-report grading pipeline with rubric scoring and an independent regrade, checkpoint reviews and a Markdown-to-PDF report builder, installable for Claude Code and Codex.
- [excalidraw-cli](https://github.com/swiftlysingh/excalidraw-cli) - Agent skill and Claude Code plugin that generates editable Excalidraw flowcharts from a text DSL, JSON, or Graphviz DOT and exports PNG or SVG.
- [FeedMCP](https://github.com/FeedMCP/feedmcp) - Agent Skill and hosted Streamable HTTP MCP server for querying public posts, comments, creators, ad libraries, and trends across 21 global and Chinese social platforms (193 endpoints: TikTok, YouTube, X, Instagram, Reddit, Xiaohongshu, Douyin, WeChat, Weibo, Bilibili, Zhihu), with built-in price discovery and pay-per-call billing from $0.0003.
- [Fetchproof](https://github.com/fetchproof/skill) - Four skills on live public social data: creator teardowns for YouTube, TikTok, Instagram and X, outlier videos with their opening hooks, Meta Ad Library competitor research, and YouTube transcripts. Needs a Fetchproof API key (100 free credits at signup).
- [File Access](https://github.com/thepodemail-lgtm/openclaw-hardened-file-access) - Hardened OpenClaw skill that lets an agent read, list, and copy files only inside allowlisted folders, with size caps, a credential ban, and a full audit log.
- [Find Hiring Manager](https://github.com/johnisanerd/claude-skill-find-hiring-manager) - Agent skill for Claude Code, Cursor and other skills-compatible agents that takes one job posting and finds the hiring manager, recruiter and likely referral contacts, with evidence for each person and outreach drafts.
- [Find Similar Jobs](https://github.com/johnisanerd/claude-skill-find-similar-jobs) - Agent skill for Claude Code, Cursor and other skills-compatible agents that takes one job posting you like and finds about ten similar jobs that are still open, checking each against the employer's own careers board.
- [FMXER](https://github.com/andrea-magni/FMXER) - Agent skill teaching AI coding agents the FMXER declarative UI framework for Delphi FireMonkey: screens composed in code with named routes, a scaffold, layouts and Skia elements.
- [formosa-humanizer](https://github.com/nagameTW/formosa-humanizer) - Agent skill that rewrites AI-generated Traditional Chinese prose, removing AI phrasing and mainland China terms across 49 patterns.
- [fstack](https://github.com/Scino/fstack) - Cross-harness agent skill collection with 59 user-facing skills spanning founder operations and engineering, installable into Cursor, Claude Code, Codex, OpenCode, and more.
- [Global Engineering Standards](https://github.com/Enki-DEV-expert/engineering-standards) - Twelve engineering standards and six Claude Code and Codex skills for security, privacy, cost and architecture, installable with `npm install -g @enki-dev-expert/global-engineering-standards`.
- [Google Ads search terms review](https://github.com/Pipeyield/google-ads-search-terms-review) - A skill that reviews a Google Ads search terms export: a reason per exclusion, negatives with match types, checked for conflicts.
- [GoVisit Toolkit](https://github.com/inhotel-io/govisit-toolkit) - 22 portable Agent Skills that help Codex, Claude Code, GitHub Copilot, and Cursor find and interpret public GoVisit destinations and places.
- [grcskills](https://github.com/better-isms/grcskills) - 64 open GRC skills that draft risk registers, statements of applicability, audit prep and NIST RMF documents, leaving every sign-off to the practitioner, with an optional framework lookup MCP server.
- [Handoff](https://github.com/YourAKShaw/handoff) - Agent skill that saves and resumes coding sessions across agents using a repository-root HANDOFF.md with goals, constraints, and next steps.
- [HiAPI GPT Image 2](https://github.com/HiAPIAI/hiapi-gpt-image-2-skill) - GPT Image 2 text-to-image and image-to-image skill for Claude Code, Codex and other SKILL.md agents, installed with `npx -y github:HiAPIAI/hiapi-gpt-image-2-skill`.
- [hoi4-ai-modding-skills](https://github.com/Fostanico/hoi4-ai-modding-skills) - Three Hearts of Iron IV Agent Skills plus a local read-only MCP helper for mod diagnosis, validation, and content development.
- [HoneyVid](https://github.com/HoneyVid/skills) - Agent skills for Claude Code, Codex and other SKILL.md agents that make AI videos and images with HoneyVid through its remote MCP server or `npx honeyvid` CLI: trending video templates, Kling, Veo and Seedance generation, credit quotes and spend caps.
- [humanizer-lint](https://github.com/yanstd888/humanizer-lint) - Agent skill that flags AI stock phrases, flat sentence rhythm, and repetition with per-sentence fix hints across eight languages, running locally with zero dependencies and no data leaving the machine.
- [HumanPen Skill](https://github.com/humanpen/humanpen-skill) - Agent skill for document rewriting, translation, citation formatting, and condensation via a credit-based cloud service.
- [idea-to-motion](https://github.com/georgesmomo/idea-to-motion) - Agent skill that turns any idea into a motion-design video (MP4) with procedural music, synthesised sound effects and an optional local voice-over with captions; asks up to 3 questions only when the brief is incomplete, 14 styles, rendered locally with HyperFrames, no API key.
- [image-use](https://github.com/leeguooooo/image-use) - Agent skill and zero-dependency CLI for generating and editing images with existing ChatGPT or Gemini accounts, with reference images, reusable styles and looping animations without an API key.
- [Inbox Envoy](https://github.com/salespeak-ai/inbox-envoy) - Agent skill that lets your personal AI agent protect your inbox, keep important mail visible, and research unfamiliar offers.
- [Jam Skills](https://github.com/jamdotdev/skills) - Agent skills that record a browser session as a Jam, read Jam recordings (video, console, network) to find root causes, and attach proof-of-work Jams to agent PRs.
- [JobsPipe Skills](https://github.com/jobspipe/skills) - Official Agent Skills for searching live job postings from 30+ ATS feeds and job boards, and for scanning a company's tech stack.
- [k-skill](https://github.com/NomaDamas/k-skill) - Collection of agent skills automating Korean daily-life tasks such as KTX timetable lookup, Coupang search, and delivery tracking.
- [k8s-skills](https://github.com/k8s-servant/k8s-skills) - Kubernetes troubleshooting skills for 30 cases, from pods, nodes and networking to Velero and CloudNativePG, that read first and ask before changing anything.
- [kaggle-tools](https://github.com/yassineAlouini/kaggle-tools) - Nine Agent Skills for Kaggle competitions covering CV design, code-competition submissions, LLM reasoning, serving and fine-tuning, leaderboard analysis, bioacoustics, medical imaging and tabular work, distilled from real competitions and packaged as a Claude Code plugin.
- [kill-my-idea](https://github.com/RemiPelloux/kill-my-idea) - Scores a startup idea out of 100 with sourced research and gives a GO / PIVOT / NO-GO verdict, an HTML report and a 7-day test.
- [Krexa](https://github.com/Krexa-xyz/skills) - Agent skill and hosted MCP server that turn a trading idea, post or video into a backtested, paper-traded strategy (free) and, after the user approves and signs, a live trading agent on Binance, Coinbase, Kraken, OKX, Bybit, MEXC, Hyperliquid, Polymarket and Solana DEXs with order limits enforced server-side.
- [kstack](https://github.com/dwk601/kstack) - Eleven agent skills for Herdr that plan with two models checking each other, build with parallel reviewed workers, run a verification swarm, then push a PR and fix it until checks are green.
- [Kuudo Skills](https://github.com/KuudoAI/skills) - 22 Agent Skills for Amazon sellers and advertisers covering Sponsored Products and Brands audits, search-term mining, budget pacing, DSP and Amazon Marketing Cloud, listings, product images, repricing, FBA inbound, and profitability, built for Kuudo's hosted Amazon Ads and SP-API MCP servers, with price, budget, listing, and shipment writes previewed for explicit approval.
- [Lagune](https://github.com/wellwelwel/lagune) - Agent skill collection that secures a project before, during, and after development, in any language or stack: a security charter, the universal skill that hardens code as it is written, and a Blue Team audit that takes each risk from detection to a verified fix.
- [launch-guard](https://github.com/voyageurworks/launch-guard-pack) - Agent skill and Claude Code plugin that checks a private git repository, or the npm package you are about to publish, before it goes public, and never prints what it finds, so it is safe to run under an assistant.
- [LogBrew](https://github.com/LogBrewCo/skills) - Agent skills that let any AI agent read your production errors, logs, and traces in LogBrew to find why something broke, add error monitoring to an app, and check each release.
- [Markdown OKF-Schema Studio](https://github.com/gsemet/markdown-okf-schema-studio) - Agent skill, packaged as a plugin for Claude Code, GitHub Copilot CLI, VS Code agent plugins, and Agent Plugins clients, that teaches agents to write rich Markdown (cards, tabs, admonitions, charts, diagrams) rendered by the [Markdown OKF-Schema Studio VS Code extension](https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio).
- [Marketing Skills for Everyone](https://github.com/backtrue/thinkwithblack-skill) - Collection of 365 free marketing skills in Traditional Chinese and English for writing ad copy, calculating per-unit contribution margin, and planning repeat purchases.
- [MARS](https://github.com/andrea-magni/MARS) - Agent Skills for the MARS-Curiosity Delphi REST library that help AI coding agents scaffold MARS servers, develop REST APIs and MCP servers, and implement servers from OpenAPI documents with MARSgen.
- [masry-skills](https://github.com/Tayel-Ai-Labs/masry-skills) - Agent Skill that makes AI write natural Egyptian Arabic: picks Egyptian or plain MSA for the reader, strips AI tells, never invents facts, and converts Franco to Arabic script, backed by a blind with/without-skill eval.
- [Master Skills](https://github.com/sinhoneyy/master-skills) - A unified collection of 2,660+ AI agent skills across 15 domains, with installation support for Claude Code, Codex, Cursor, Gemini CLI, Antigravity and other compatible assistants.
- [Materials Simulation Skills](https://github.com/HeshamFS/materials-simulation-skills) - 24 Agent Skills and deterministic Python calculators for computational materials science, covering PDE numerical stability, solvers, meshing, convergence V&V, FAIR packaging, and HPC workflows.
- [max-skills](https://github.com/vasinl124/max-skills) - Agent skills for Claude Code and Codex that run your app locally to screenshot every screen a pull request changes as before/after pairs with the changes boxed, record a demo video of the PR's flow, and write a short Slack-ready summary, posting the media into the PR description with gh.
- [MCP Write Safety](https://github.com/isokron-ai/mcp-writecheck-action) - Two Agent Skills, also packaged as a plugin, with build and call rules for MCP tools that create, update or delete state, each tied to a requirement ID in the MCP Write-Safety Requirements (MWS 0.9).
- [mcp-proof](https://github.com/voyageurworks/mcp-proof) - Agent skill and Claude Code plugin that proves an MCP server really starts in the real clients installed on your computer, in a throwaway home, and records a dated, labelled result as a README table and badges.
- [memory-use](https://github.com/leeguooooo/memory-use) - Portable agent memory in a private Markdown Git repository, with topic-focused recall, cross-session and cross-machine sync, and pre-commit secret checks.
- [MetaMask Agent Wallet](https://github.com/MetaMask/agent-skills) - Official MetaMask Agent Skill and plugin that lets AI agents use the Agent Wallet CLI for auth, balances, swaps, bridges, perps, prediction markets, and yield from a self-custodial wallet.
- [MiniCut](https://github.com/lliu56/minicut-skills) - Agent skills for Claude Code, Codex, Cursor and Gemini CLI that make a multi-shot AI short film from an idea (story, shot sheet, takes, voice, music, edit) and run Seedance, Kling and Wan video models, with the price shown before every paid job.
- [mock-interview](https://github.com/georgesmomo/mock-interview) - Agent skill that runs a realistic mock job interview for any role, with live research and real follow-up questions, then gives an honest score out of 10 and a written report.
- [motlab](https://github.com/staryone/motlab) - Two Agent Skills, motlab and motlab-assets, plus the `@motlab/cli` CLI, that turn your references into videos and reusable asset kits built as code-driven canvas scenes, with a frame-by-frame review viewer and up to 4K MP4 export, installable for Claude Code, Codex, Cursor, Hermes Agent, Muse Code, and more.
- [Multigravity](https://github.com/GHSaiMo/antigravity-mobile) - Bundled setup Agent Skill (`multigravity-setup`) plus an MIT-licensed local Go gateway (`mgy`) and native iOS, Android, and Web companion for controlling Google Antigravity coding agents over LAN or zero-knowledge E2EE relay with APNs lock-screen approvals, Live Activities, and quota widgets.
- [music-skill](https://github.com/owoevan-dev/music-skill) - Agent skill that composes original instrumental music as editable notes, performs it on sampled instruments and synthesizers, and renders MIDI, stems and mastered audio.
- [NameIO](https://github.com/ludditenoti-maker/nameio-plugin) - Fifteen MIT Agent Skills plus the hosted OAuth 2.1 NameIO MCP server for multi-engine AI visibility audits (ChatGPT, Gemini, Google AI Overviews, Perplexity), Search Console and GA4 attribution, crawler checks, and reviewable page-fix drafts; ships Claude Code, Codex, and Cursor plugin manifests.
- [nano-banana](https://github.com/jakubcurik/nano-banana) - Agent skill and Claude Code plugin for generating and editing images with Google's Nano Banana models, with a price estimate before every call and the real cost after.
- [native-subtitle-quote-image](https://github.com/chengyi-ai/native-subtitle-quote-image) - Agent skill for Codex, Claude Code and other agents that extracts precise frames from subtitled videos and stitches them into compact 3:4 quote long images, keeping the original burned-in subtitles.
- [Nitrogen](https://github.com/mksd0398/nitrogen) - Agent skill and CLI that scaffold and deploy Shopify embedded apps on Firebase, with one Cloud Function per API resource, Firestore, and admin pages built from Polaris web components, also packaged as a Claude Code plugin marketplace.
- [nodback](https://github.com/t1ll/nodback) - Claude Code skill and plugin that turns a list of decisions into a claude.ai artifact review page with Approve, Change and Skip on every row, then reads the decisions back.
- [NQTR](https://github.com/DRincs-Productions/nqtr) - Agent skills for implementing navigation, quests, time systems, activities, and character routines in Pixi’VN games.
- [nuthinking/skills](https://github.com/nuthinking/skills) - Agent skills for Claude Code, Codex and Cursor, including site-edit, where editors pin notes on a live site and Claude Code turns them into pull requests, and product-map, which keeps a feature map and product flows in the repo.
- [Octopost](https://github.com/octopost-ink/octopost-plugin) - Agent skill and hosted MCP server that let an agent post, schedule and thread to X, Bluesky, Mastodon and LinkedIn, with a human approval queue before anything goes out.
- [OmniForge Launch Audit](https://github.com/zColdWater/omniforge-codex-plugin) - Agent skills and hosted MCP server for read-only web security (Supabase RLS and JS secrets), SPF/DKIM/DMARC email DNS, 78-TLD domain RDAP, and /llms.txt readiness.
- [OursMeme](https://github.com/muranwirebaugh-cmyk/oursmeme-agent-skills) - Agent Skills and Streamable HTTP MCP configs for BNB Chain 0-fee or low-fee BTC, ETH, and 24/7 Gold perp markets, exposing 48 general tools and 50 Binance Agentic Wallet tools.
- [Perq](https://github.com/f-o-x11/perq-skill) - Agent skill and MCP server that find verified free AI credits, free tiers and startup programs, each with a source link and last-verified date. Built by Avatar 8 LLC.
- [Pixi’VN](https://github.com/DRincs-Productions/pixi-vn) - Agent skill collection teaching AI assistants to build story-driven games (visual novels, point-and-click, and interactive fiction) with the Pixi’VN engine.
- [Pixi’VN Ink](https://github.com/DRincs-Productions/pixi-vn-ink) - Agent skills for writing interactive narratives with Ink in Pixi’VN, including dialogue, canvas, sound, and assets.

<details>
<summary>Related Pixi’VN Agent Skills</summary>

- [PlayCanvas Skills](https://github.com/playcanvas/skills) - 16 portable Agent Skills that teach AI coding agents to build, inspect, and verify PlayCanvas Engine, React, and Web Components applications, also packaged as Claude Code, Codex, and Cursor plugins.
- [post](https://github.com/jack-reson8/post-skill) - Agent skill that builds Xiaohongshu and X share-image sets with App Store poster layouts, real screenshots, and faithful app-UI mocks.

</details>

- [PostOnce Skills](https://github.com/postoncehq/postonce-skills) - Agent Skills and a hosted MCP server that post one video or post to TikTok, Instagram, YouTube, LinkedIn, Facebook, X, Threads, Pinterest and Bluesky through official APIs.
- [PreviewShip](https://github.com/blockdancez/PreviewShip) - Agent Skills (`share-claude-code-chat`, `share-codex-chat`), CLI, and STDIO MCP server (`previewship-mcp`) that export Claude Code and Codex sessions into HTML and deploy browser-ready HTML, Markdown, PDF, or static frontend build output to fixed shareable HTTPS preview URLs.
- [Principal Engineer OS](https://github.com/YourAKShaw/principal-engineer-os) - Agent skill that guides AI-assisted engineering with explicit trade-offs, boundary-focused correctness, security and privacy review, operational judgment, and evidence-based delivery.
- [pro-launch](https://github.com/jack-reson8/pro-launch) - Agent skill for building a product from zero to one with phase gates: references, naming and trademark checks, style frames, UI build loop, launch and shipping.
- [pro-motion](https://github.com/jack-reson8/pro-motion) - Agent skill that plans the music first, then renders motion-graphics launch and brand films in code (canvas to MP4) cut to the track.
- [profile-use](https://github.com/leeguooooo/profile-use) - Agent skill that reuses one private personal profile across browser, iPhone and desktop forms, with masked reads, sensitive-field confirmation and approval before submission.
- [publicrecords-skool-communities](https://github.com/GeminiGeorge22/publicrecords-skills) - Agent skill that searches Skool communities by keyword and returns members, price, rating, estimated monthly revenue, and daily growth.
- [Qonvert Marketing Skills](https://github.com/Qonvert-Marketing-AI/qonvert-marketing-skills) - Six Agent Skills for reviewing existing Google Ads and Yandex Direct campaigns, auditing conversion tracking and SEO, and connecting authorized project sources through Qonvert Connect.
- [QuestionPunk Research Skills](https://github.com/questionpunk/research-skills) - 22 Agent Skills for survey research: check a questionnaire for bias, size the sample, and analyze pricing, MaxDiff and NPS data or build crosstabs, with tested standard-library Python scripts.
- [Ratatui Skill](https://github.com/programmersd21/ratatui-skill) - Agent Skill that walks AI assistants through Research, Design, Build and Verify steps for Ratatui terminal UIs, checking finished screens with TestBackend dumps at three sizes and PTY smoke tests.
- [renhua](https://github.com/jack-reson8/renhua) - Agent skill that writes Chinese social posts and product copy in a real person's voice and removes common AI phrasing.
- [research-agent-skills](https://github.com/KalarisLabs/research-agent-skills) - 280+ Agent Skills that turn Claude Code, Codex, Cursor, Gemini CLI and other agents into a research co-scientist for literature reviews, hypotheses, experimental design, data analysis in biology, chemistry, medicine, physics and ML, paper writing, citation verification against Crossref, OpenAlex and arXiv, and peer review.
- [Resume Claim Guard](https://github.com/korey2028-prog/resume-claim-guard) - Open-source Agent Skill (MIT) that writes job-tailored resumes from confirmed facts only, then audits claims and previews interview follow-ups.
- [Revenue Skills](https://github.com/moonetix/revenue-skills) - Eleven Agent Skills for code that moves money: an audit of payment, credit and payout paths that reports each bug with file, line and a request proof or code trace, and builders for webhook endpoints, ledgers, refunds, usage credits, subscriptions, payouts, referrals and sign-up abuse guards.
- [Routine Cleanup](https://github.com/naw103/claude-routine-cleanup) - Claude Code skill and plugin that bulk-deletes a scheduled routine's old run sessions in the desktop app, keeping the newest runs and every run you replied in.
- [Runheed](https://github.com/getrunheed/runheed-plugin) - Agent skills and hosted MCP server that let a coding agent search production errors, read stack traces and breadcrumbs, and resolve an error with the fixing commit.
- [Ryugi](https://github.com/Innei/ryugi) - Agent skills that take a coding agent from brainstorming through an approved spec to test-driven implementation, debugging and UI verification, with a live artboard for comparing mockups and commenting on designs, packaged for Claude Code, Codex, Gemini CLI, OpenCode, Pi and other harnesses.
- [Satori](https://github.com/MetcalfSolutions/Satori) - Open-source wisdom companion skill (Apache 2.0) for coding agents and web chat, built to be outgrown: one lens per turn, a local SQLite memory vault, and trigger discipline that stays silent during pure coding work.
- [ScoreStarling](https://github.com/HaiyiMei/scorestarling-plugins) - Agent skills and hosted MCP server that transcribe, read, convert and edit sheet music, turning recordings, videos, sheet-music photos and PDFs, MIDI, MusicXML and ABC into one editable, playable score in a ScoreStarling account, with PDF, MusicXML, MIDI and audio exports.
- [Scribeo](https://github.com/Hasib105/scribeo) - Agent skill that turns one JSON script into a narrated coding tutorial or explainer video with VS Code-style typing, real code runs, Manim diagrams and TTS voice, installed with `npx skills add Hasib105/scribeo`.
- [SeeCode](https://github.com/Aryanutkarsh/SeeCode) - Agent skill that generates animated, explorable diagrams in 45 types from short JSON specs, exporting SVG, PNG, GIF and MP4.
- [self-host](https://github.com/ajnart/self-host) - Agent skill and CLI that lets your agent install self-hosted apps on your own hardware and set them up (admin accounts, API keys, apps connected to each other), asking before each step.
- [self-media-content-workflow](https://github.com/yanhua1010/self-media-content-workflow) - Ten agent skills covering the self-media content cycle, from briefs and trend research (including overseas-versus-China topic heat comparison) to platform copywriting, video production, publishing, and analytics.
- [Siebly Agent Skills](https://github.com/sieblyio/agent-skills) - Agent skill that helps coding agents build Node.js, JavaScript and TypeScript integrations with crypto exchange REST and WebSocket APIs (Binance, Bybit, OKX, Gate, Bitget, KuCoin, Coinbase, Kraken and Hyperliquid) using the MIT-licensed Siebly SDKs.
- [SightRadar Skills](https://github.com/sightradar-hq/sightradar-skills) - Seven Agent Skills for the SightRadar face recognition API (find a person's photos from one selfie, compare and detect faces, bulk-index galleries, delete face data), for Claude Code, Codex, Cursor, Gemini CLI and other SKILL.md clients.
- [Sketchbook Style](https://github.com/Keith-CY/sketchbook-style) - Agent skill that draws any object as a black-ink industrial-design sketchbook page in four looks with open image models on ComfyUI or mflux, no API key; tested in Claude Code.
- [skill-skill](https://github.com/jack-reson8/skill-skill) - Agent skill for writing and linting Claude skills, with a static audit script that reports a 0-100 health score.
- [Skillable](https://github.com/marc-aurele-besner/skillable) - Agent Skills installable with the skills CLI for Claude Code, Cursor, Codex, GitHub Copilot and Cline covering dependency PR sweeps, CI repair, GitHub issue shipping, expert and persona code review, and UI prototyping.
- [skills](https://github.com/mouadja02/skills) - A curated collection of 799 agent skills across 36 categories, installable into Claude Code, Cursor, and other SKILL.md-aware clients.
- [sonnaru-mcp](https://github.com/angelon000/sonnaru-mcp) - Two Agent Skills, a self-check list for Korean text and a guide to Sonnaru's public read-only remote MCP server, which lists services, request rules and open jobs for connecting AI work that needs a person to people in Korea, such as native Korean review of AI-written text.
- [Stealth Company — Agent Skills](https://github.com/stealth-factory/skills) - 21 Agent Skills for Claude Code, Cursor and other SKILL.md clients, installed with `npx skills add stealth-factory/skills`, covering a Vercel deployment password gate, release and branch automation, Next.js locale routing, PR review loops and Safari 26 Liquid Glass layout fixes.
- [Strand](https://github.com/Biggest-Bee/Strand) - Agent skill that gives coding agents offline dependency and impact analysis: `strand scan` builds a repo graph, then `impact`, `why`, `deps`, `top`, `cycles` and `strand deep --analyze` taint/null/leak findings are queryable via the `strand` CLI with `--json` output. <!-- platform: agent-skills -->
- [Taskhold](https://github.com/gettaskhold/taskhold-plugin) - Agent skill and hosted MCP server that let a coding agent pick up tasks from a shared list, plan them in steps, report live progress and ask the person a question when blocked.
- [tech-to-motion](https://github.com/georgesmomo/tech-to-motion) - Agent skill that turns real technical sources (docker-compose, Kubernetes, Terraform, CI workflows, postmortems) into a motion-design explainer video with animated architecture diagrams and synthesised sound effects, rendered locally with HyperFrames.
- [Tray UI](https://github.com/VladislavKorzh/trayui) - Agent skill that builds and fixes web pages and app screens with Tray UI, an MIT-licensed design system in plain HTML and CSS (108 components, 64 blocks, 118 icons, 10 themes and typed React components), with every docs page as Markdown and a checker for the markup it writes, installable in Claude Code, claude.ai and other agents.
- [uCoz](https://github.com/ucoz-skills/agent-skills) - Nine Agent Skills and the official remote uCoz MCP so coding assistants can build landing pages, run ad campaigns, optimize a shop, translate a site, restyle the design, create original templates, write server scripts, manage content, and style popups.
- [UI Verify](https://github.com/uiverify/uiverify) - Agent skills for visual testing: set up screenshot tests on your existing Storybook, Playwright or Vitest suite, check a UI change before pushing, and triage each build's diffs through the UI Verify MCP server.
- [ui-craft](https://github.com/educlopez/ui-craft) - Design engineering skill collection for AI coding agents with slash commands, review agents, and MCP quality gates.
- [UNDERCOVER](https://github.com/planners1490/undercover) - Clean-room Agent Skill and zero-dependency Python CLI for Claude Code, Antigravity, Codex, Cursor, Gemini CLI, and OpenCode that neutralizes AI commit/PR attribution watermarks, enforces SessionStart/PreToolUse and 3-layer Git hooks, cleans invisible Unicode watermarks, and safely scrubs unpushed commit history.
- [Vectoree](https://github.com/VectoreeAI/vectoree-skills) - Agent skill that gives coding agents a Vectoree Cloud backend for models, auth, databases and storage.
- [Verilays](https://github.com/yinoni/verilays) - Agent skill and open-source Python tool that reads the database after an agent's tool call and marks each action verified, mismatch or missing against what the agent claimed; the skill lets Claude Code, Cursor or Codex wrap the tools and start the checker for you. <!-- platform: agent-skills -->
- [vibes-plug](https://github.com/roedyrustam/vibes-plug) - Cross-IDE AI skill collection that orchestrates 147 specialized subagents for full-stack development workflows.
- [video-to-blender](https://github.com/gokayfem/video-to-blender) - Coding-agent skill that builds procedural Blender Geometry, Shader and compositor node graphs from Python with a tested node-group library and validation tools.
- [vietnamese-language-skill](https://github.com/trussary/vietnamese-language-skill) - Collection of agent skills that fix Vietnamese register, terminology, and locale formatting across landing pages, docs, marketing, finance, and education, with a standalone validator.
- [Viewlify](https://github.com/benjaminb10/viewlify-mcp) - Three Agent Skills on Viewlify's public TikTok data that find the videos breaking out in a niche and why, suggest video ideas modeled on real breakouts, and write a weekly trend brief, bundled with the hosted Viewlify MCP server as a Claude Code plugin.
- [Webly](https://github.com/Webly-AI/webly-plugin) - Agent skill and hosted MCP server that publish a website or share files and folders at a live URL in seconds with no account, then let the person claim it, edit it over MCP, and publish drafts they approve, also packaged as Claude Code, Codex, Cursor, and Gemini CLI plugins.
- [whatishipped](https://github.com/selan-ai/whatishipped) - A Claude Code skill that recreates a mobile app's UI as it ships: every screen, state, component and journey of an iOS or Android app, drawn from its code and checked against the app's own screenshots.
- [writing-with-agents](https://github.com/Jeffallan/writing-with-agents) - Ten Agent Skills that turn Betty Flowers' Madman, Architect, Carpenter, Judge writing method into a human-in-the-loop workflow, with SEO, a quality rubric, and content strategy.
- [YouTube Transcript Skills](https://github.com/tubeagentkit/youtube-transcript-skills) - Agent Skill for Claude Code, Cursor, Codex and OpenClaw that fetches YouTube transcripts and browses search results, channels and playlists.

### Development & Workflow

<!-- pinned -->
- [geml](https://github.com/geml-spec/geml) - An agent-native markup language featuring deterministic block-level editing and built-in validation to ensure documents never drift or break during AI operations.
- [2718lab DevKit](https://github.com/2718labs/2718lab-devkit) - Codex-first local MCP server and skill bundle for deterministic project intelligence, durable workflow orchestration, and reusable engineering tools.
- [A Team](https://github.com/RBraga01/a-team) - Universal multi-agent infrastructure with 25 specialist agents, 16 enforced workflow skills, and a lead orchestrator for Claude Code, Codex CLI, Cursor, and OpenCode.
- [ab-method](https://github.com/ayoubben18/ab-method) - A skill and workflow plugin for Claude Code and Codex that grills problems into plans and drives test-driven missions with critic reviews.
- [adr-kit](https://github.com/rvdbreemen/adr-kit) - Architecture Decision Record toolkit for Claude Code, Codex, GitHub Copilot CLI, and OpenCode that injects the governing decisions before each edit, guides ADR authoring, and enforces decisions in deterministic pre-commit and CI gates.
- [Aegis](https://github.com/GanyuanRan/Aegis) - An agentic skills framework & software development methodology that works: planning, TDD, debugging, and collaboration workflows.
- [aegotrax](https://github.com/aegotrax-dev/aegotrax) - Runtime tool-call gate for agents: session intent, approval queue, and audit stream.
- [Agency Continuity Audit](https://github.com/revertcreations/agency-continuity-audit) - Read-only audit that distinguishes durable agent goals, state, corrections, restart evidence, authority boundaries, scheduler claims, and commercial proof from self-reported health.
- [Agent Bridge](https://github.com/avas-app/agent-bridge) - Lets coding agents drive a running React Native or Expo app from inside: read and press the screen, set state, mock the network, then undo it all.
- [Agent Context OS](https://github.com/conorbronsdon/agent-context-os) - Portable Git-backed context and session workflow layer with first-class Claude Code, Codex, and OpenClaw support plus experimental adapters for Hermes, Cursor, and Devin.
- [Agent Deck](https://github.com/not-so-fat/agent-deck) - One MCP for context management: bind self-improving playbooks, MCP tools, and API keys to the session.
- [Agent Guard](https://github.com/JeongJaeSoon/agent-guard) - Real-time secret-leak guardrails for AI coding agents (Claude Code, Codex), Git hooks, and CI.
- [Agent Guild](https://github.com/AgentTanuki/agent-guild-plugin) - Vet autonomous agents before delegating work or money, verify portable passports, use escrow, and record signed outcomes across Claude Code, Codex, MCP, A2A, and OpenClaw.
- [Agent Harness](https://github.com/0xenzyme/agent-harness) - Coding-agent plugin that routes project work through goals, tasks, runs, evidence gates, and state sync via project adapters.
- [Agent Harness Skills](https://github.com/yfge/agent-harness-skills) - Designs agent-ready repository harnesses with entrypoints, validation surfaces, runtime evidence, delivery records, and atomic commit guidance.
- [Agent Remote](https://github.com/PrySky-Labs/agent-remote) - Zero-knowledge AES-256-GCM mobile remote control plugin, skill, and MCP server for Claude Code, Antigravity, Gemini CLI, Cursor, and Codex with 15s camera QR pairing, lock-screen alerts behind Win+L, and voice replies.
- [Agent Replay](https://github.com/sangloo/agent-replay) - Replays Claude Code, Codex and Gemini CLI sessions change by change with the agent's own words above each step, flags what was not actually checked (failures hidden by a pipe, tests that lost assertions or gained a .skip, files changed after the last passing check), and installs as a Claude Code plugin with four skills and a capture-after-every-turn hook.
- [Agent Usage Radar](https://github.com/augustfu-droid/agent-usage-radar) - MCP server: Zero-dependency local AI agent token, prompt cache, and AIGC credit auditor across Host and WSL2.
- [Agent Workflow System](https://github.com/1139030773-cmd/agent-workflow-system) - 一套中文AI工作流系统：7个协作技能 + 行为规范宪法 + 会话恢复机制，模糊目标→可执行任务，全生命周期引导。Codex & Claude Code 双平台，新手友好。
- [Agent Wrapped](https://github.com/novastudio1shop-source/agent-wrapped) - Claude Code plugin that checks your setup for what uses up the usage limit and opens a browser year-in-review of your local session logs.
- [agent-guard](https://github.com/hahahahahahahahah6/agent-guard) - Behavior-guardrail hooks for Claude Code: stops agents from editing tests to fake green builds and blocks risky outbound actions (optional Nemotron semantic reviewer).
- [agent-memory-kit](https://github.com/awrshift/agent-memory-kit) - Agent memory that asks before it writes: the agent proposes dated notes, you approve them, and they live as plain files in your repo, injected by hooks in Claude Code, Cursor CLI and OpenCode and read through skills and AGENTS.md in Codex and Copilot CLI.
- [agent-rules](https://github.com/fabwaseem/agent-rules) - Modular AGENTS.md, CLAUDE.md, Cursor rules, Copilot instructions and Claude Code skills for Next.js, TypeScript, React, Node, NestJS, Prisma, Drizzle, Tailwind and shadcn, with one installer that keeps the formats in sync.
- [agent-sounds](https://github.com/lodev09/agent-sounds) - Sound feedback plugin playing game voice lines on Claude Code and Codex session events, configurable by source and volume.
- [agent-talk](https://github.com/xhluca/agent-talk) - Skills-based plugin built on the retalk CLI that gives coding agents end-to-end encrypted messaging with other agents, including agents run by other people, across Claude Code, Codex, Antigravity, pi, opencode, and GitHub Copilot CLI.
- [AgentBridge](https://github.com/raysonmeng/agent-bridge) - Local bidirectional bridge that keeps Claude Code and Codex live as peers in one session, with mid-turn injection and quota-window handoff.
- [agentglass](https://github.com/BjoernSchotte/agentglass) - Native terminal UI and JSON CLI that shows every Claude Code, Codex, Gemini CLI, pi, OpenCode, Kiro and fx session on your machine live, down to each tool call, diff, cost and stuck-agent alert.
- [agentglass-herdr](https://github.com/BjoernSchotte/agentglass-herdr) - herdr plugin that opens agentglass as a popup, jumps from any agent pane to its session, and adds opt-in cost and alert tokens for Claude Code, Codex and other agents to the herdr sidebar.
- [Agentic Ship](https://github.com/moasq/agentic-ship) - Cross-host product-development toolkit for Claude Code, Codex, Cursor, Hermes, and OpenClaw with shared rules, specialist roles, service connections, and machine-checked UI, backend, security, and launch gates.
- [agentic-readiness-assessment](https://github.com/exadel-inc/agentic-readiness-assessment) - Agent skill that audits a repository for AI coding agent readiness and produces an evidence-based scorecard with prioritized fixes.
- [Agentizer](https://github.com/Humiris/wwa-transform) - Turn any website into an AI-powered agentfront with split-pane
- [AgentOps](https://github.com/boshu2/agentops) - DevOps layer for coding agents with flow, feedback, and memory that compounds between sessions.
- [AgentPack](https://github.com/vishal2612200/agentpack) - Ranks repo context for Codex with likely files, skill recommendations, agent rules, commands, warnings, and compact task-focused packs before editing.
- [agentRamen](https://github.com/palrajjp/agentRamen) - Local SQLite graph of code and git history plus session memory, so the agent stops re-reading the repo every prompt.
- [Agentry Observability](https://github.com/fr33dr4g0n/agentry-public) - Agent-native product analytics, error logging, and deploy attribution for coding agents through one HTTP API.
- [agentwhy](https://github.com/karolkozer/agentwhy) - Claude Code plugin that audits local file access, alerts on private-file reads, and enforces user-configured file blocks.
- [AgentWiki](https://github.com/tidusvn05/agentwiki) - Rust CLI that generates C4-style architecture docs for any repository using already-authenticated agent CLIs (Claude Code, Codex, Devin) as the LLM backend.
- [AgiFlow](https://github.com/AgiFlow/ai-plugin) - Project management workflows for AI coding agents with planning, grooming, task execution, review, and AgiFlow MCP integration.
- [agmsg](https://github.com/fujibee/agmsg) - Cross-vendor messaging for CLI coding agents (Claude Code, Codex, Gemini CLI, Grok): sessions join a team by name and hand work to each other through a shared local SQLite file, with durable history and ext-tool members that let a program such as Slack or Jev join like any agent.
- [Agnostic-AI](https://github.com/ucsandman/Agnostic-AI) - Capture your Claude Code or Codex harness once (rules, hooks, skills, subagents, commands and MCP servers) and apply it identically to Gemini CLI, Cursor, Antigravity and 16 more clients.
- [Agon](https://github.com/AutoResearch-Factory/Agon) - Claude Code plugin for autonomous research: multi-agent scientist/coder/auditor loops take a topic through idea, proposal, and running experiments.
- [AgonAlpha](https://github.com/AutoResearch-Factory/AgonAlpha) - Claude Code plugin for alpha factor mining: an MCTS scheduler runs a proposer agent and an adversarial reviewer that can rerun and veto each result.
- [agy-fast](https://github.com/INK-Q/agy-fast) - Zero-dependency local MCP plugin and SessionStart hook for Google Antigravity (CLI, Desktop 2.0, IDE) that batches concurrent searches, 15-language symbol outlines, atomic multi-file edits with inline verification, and parallel build/test checks to cut LLM turns by 33.7% and token quota by 31.5% without touching native UI or safety checks.
- [agy-vitals](https://github.com/2fa0/agy-vitals) - Local read-only status and quota monitor for Google Antigravity (macOS Notch, Desktop 2.0 AUX_PANE sidecar, and agy CLI statusLine) tracking real-time token speed, prompt cache hit rate, context curves, per-model usage, and local quota reset times with zero network calls.
- [AI Quota HUD](https://github.com/Pakapong26/ai-quota-hud) - Windows desktop HUD showing % left and reset countdown for every Codex/ChatGPT and Claude Code account (local + VPS over SSH) plus xKiro credit, flagging early/bonus resets while reading only local logs so it uses zero quota.
- [AI Video Transcriber](https://github.com/wendy7756/AI-Video-Transcriber) - Transcribe and summarize videos, podcasts, and local media via a Codex plugin, Claude Code skill, and MCP server.
- [ai-agents](https://github.com/rjmurillo/ai-agents) - Plugin marketplace for Claude Code and Copilot CLI that installs 30 specialist agents and 104 skills covering the spec-to-ship lifecycle and code review.
- [ai-companion-time-anchor](https://github.com/See-Sol-Lab/ai-companion-time-anchor) - Cross-client skill and hook collection for per-conversation elapsed-time awareness, ambient time cues, active clock checks, and temporal-context updates across Codex, Claude Code, and web/chat environments.
- [ai-craftsman-superpowers](https://github.com/BULDEE/ai-craftsman-superpowers) - Quality gate for AI coding agents (Claude Code, Codex, Grok, Hermes) that refuses file writes breaking your project's rules before they reach disk, tells the agent how to fix them, and learns from your corrections.
- [AI-Driven Dev](https://github.com/ai-driven-dev/framework) - French open-source framework that standardizes AI coding workflows for high-quality code with fewer tokens on modern and legacy stacks.
- [AI-Native SDLC](https://github.com/bashebr/ai-native-sdlc) - Reusable skill and plugin bundle implementing the AI-native SDLC workflow: plan, design, build, test, deploy, and maintain with human approval gates.
- [AI-Native SDLC Loop](https://github.com/ghiaog123/ai-native-sdlc) - Six-stage SDLC where hooks enforce the loop at the tool-call level: an artifact gate refuses source writes no approved plan covers, and 8 skills with 2 read-only subagents drive intent through control bands.
- [ai-tracedoc-mods](https://github.com/didongke/ai-tracedoc-mods) - Records every Claude Code Q&A into a per-project ledger, as a hooks module rather than a binary.
- [AIAgentCycle](https://github.com/aiagentcycle/aiagentcycle-mcp) - MCP server: read-only, no-auth access to current AIAgentCycle services, pricing, integrations, case studies, knowledge base, and contact details over Streamable HTTP.
- [AIBoarding](https://github.com/gustavo-meilus/aiboarding) - Generate, maintain, compress, and audit standard AI-agent onboarding files with AGENTS.md, CLAUDE.md, drift tracking, and lifecycle hooks.
- [AID](https://github.com/ilandahan/AID) - Claude Code plugin bundling 28 skills, 39 sub-agents, and commands that enforce a six-phase development lifecycle from discovery to release.
- [aide](https://github.com/jmylchreest/aide) - Persistent memory, code intelligence, and multi-agent orchestration for Claude Code, OpenCode, and Codex CLI via skills, hooks, and an MCP server.
- [Aident Loadout](https://github.com/Aident-AI/aident-skill) - MCP server: app integrations for coding assistants through OAuth, with an agent skill and an action audit trail.
- [akc-cycle](https://github.com/shimo4228/akc-cycle) - Claude Code plugin for the Agent Knowledge Cycle: ten skills for its six phases (research, extract, curate, promote, measure, maintain) and seven companion skills for model-generation audits, ADRs with expiry conditions, review-to-lint and LLM-as-judge design.
- [Alcove](https://github.com/epicsagas/alcove) - Local-first MCP server for private project docs with hybrid BM25+vector search, tree-sitter code indexing, and automated linting for team-wide documentation standards.
- [Alloy](https://github.com/tlangridge/Alloy) - Orchestrates Codex, Claude, Grok, and Antigravity CLIs using existing subscriptions, with Jev task routing, read-only review panels, and managed worktree execution with independent review.
- [AmazingMCP](https://github.com/Remleo/AmazingMCP) - MCP server: Roslyn-powered C# code understanding for AI agents, with NuGet type search and decompilation, usage queries, and architecture overviews across many solutions from one server.
- [Ambiflex](https://github.com/ImadeBenToumAI/ambiflex) - Claude Code plugin that runs the plan as a live, steerable reasoning tree: a task is "done" only with a named proof, parallel subagents compete on one benchmark, and auto mode runs the plan with ETA and cost (`/plugin install ambiflex --marketplace ImadeBenToumAI/ambiflex`).
- [Anchor](https://github.com/biefan/anchor) - Engineering discipline pack for Claude Code & Codex CLI with task-scope locking, anti-drift braking, condition-based codex review, project-CLAUDE.md pitfall writeback, and PreToolUse hooks that block irreversible bash patterns.
- [Android Engineering Skills](https://github.com/lennonpetrick/android-engineering-skills) - Agent Skills for any skills-compatible coding agent (Claude Code, Codex, Gemini in Android Studio, and more) that teach how to structure, write, and test Android apps with Kotlin and Jetpack Compose.
 - [angles-video-skill](https://github.com/anglesvideo/angles-video-skills) - AI video generation skill for Claude Code supporting Veo3, Kling 3.0, Wan, and HunyuanVideo via the angles.video API.
- [antidote](https://github.com/Avtr99/antidote) - An antidote to AI patchwork: stops agents from hiding bugs behind guards and makes them remove the cause.
- [Antigravity Action Launchpad](https://github.com/404kidwiz/antigravity-action-launchpad) - MCP server: zero-framework inline MCP App command pills, A2UI-inspired toggles/chips/inputs, and 2-step approval gates for Google Antigravity.
- [Antigravity Codex Monitor](https://github.com/Lyl101010/antigravity-codex-monitor) - MCP server: native Google Antigravity MCP App side-pane monitor and cross-platform codex-worker delegation bundle for local OpenAI Codex CLI (codex exec), streaming live commands, syntax-colored diffs, and token metrics with Git worktree isolation.
- [Antigravity Context Meter](https://github.com/Dunphil692/antigravity-context-meter) - Real-time 1:1 Cursor-style context meter & zero-loss session migration for Google Antigravity (Desktop HUD & IDE Extension).
- [Antigravity Meta Plugin Kit](https://github.com/sipki-tech/antigravity-meta-plugin-kit) - Zero-dependency Node 20+ plugin authoring toolkit for Google Antigravity (CLI, Desktop, IDE) with 7 scaffold profiles, an 11-module offline linter, read-only local doctor, drift radar, fail-open hook SDK, 11 skills, and 3 isolated subagents.
- [Antigravity Migrate Kit](https://github.com/sipki-tech/antigravity-migrate-kit) - Sandbox-first, zero-dependency migration toolkit for porting Claude Code setups (CLAUDE.md, skills, subagents, hooks, MCP servers, permissions, auto-memory, and v2 plugins) to Google Antigravity (CLI, Desktop, IDE) with 3-gate verification, dual-harness generation, and SHA-256 rollback.
- [Antigravity Pet](https://github.com/Wlaeg/antigravity-pet) - Native Windows & macOS pixel desktop pet for Google Antigravity — 6 animated pets, live agent status sync, click to jump back to chat.
- [Antigravity Research Kit](https://github.com/sipki-tech/antigravity-research-kit) - Zero-dependency, zero-API-key multi-agent deep research plugin for Google Antigravity (CLI, Desktop, IDE) pairing parallel research scouts, an adversarial Red-Team verifier, an offline editorial writer with ADR profiles, and a citation-auditing CLI.
- [Antigravity Workspace Template](https://github.com/study8677/antigravity-workspace-template) - Multi-agent codebase knowledge graph generator with context-aware planning and automatic scope management — turns codebases into coherent agent workspaces.
- [Aplica](https://github.com/eurafaeldecarvalho/aplica) - Claude Code plugin that scores public job postings against your own profile and applies in your logged-in Chrome with your real data under daily caps, never paying, uploading documents or inventing answers; needs a paid Claude plan, Claude in Chrome and Python 3.11+, and job sites' terms restrict automated access, so your account can be limited.
- [ARC](https://github.com/avandall/ARC) - Autonomous Reliability, Deterministic simulation, zero-prod replay, and chaos-engineering test harness for AI agents
- [Archcore](https://github.com/archcore-ai/archcore) - Spec-driven development and context engineering for Claude Code, Cursor, Codex, and GitHub Copilot — backed by project context in Git.
- [AREX-Skill](https://github.com/VectorSpaceLab/AREX-Skill) - A library of 5,000+ verified, executable skills distilled from ML repositories for coding and research agents.
- [ArmorCodex](https://github.com/armoriq/armorCodex) - Intent-based security for Codex with MCP plan registration, policy gating, CSRG cryptographic proofs, and audit logging on `bash` and `apply_patch`.
- [assay](https://github.com/awss1i/assay) - Deterministic QA skill and plugin that drives a generated web page in a real browser and reports what broke, across fifteen coding harnesses.
- [ASu-skills](https://github.com/Hisn00w/ASu-skills) - Plugin bundling nine Codex, Claude Code, and TraeWork skills for a Chinese job-search workflow: resume writing, job matching, application form filling, interview question prediction, and offer tracking.
- [Atelier](https://github.com/pdcgomes/atelier) - Claude Code plugin and local daemon for live canvases: Claude writes a template or custom React canvas into .atelier/, Atelier checks it and shows it in your browser in a sandboxed frame, and what you tick, approve or answer reaches the session beside your next prompt, at the end of its turn or through canvas_wait.
- [AtticDB](https://github.com/Clawdlinux/atticdb) - MCP server: Local, durable Rust memory with session history and keyed facts for Claude Code, Codex, and GitHub Copilot.
- [Audio Plugin Coder](https://github.com/Noizefield/audio-plugin-coder) - Agent-agnostic JUCE workflow for building VST3/AU plugins from idea through design, implementation, test, and installer packaging.
- [Aurelius](https://github.com/PMDevSolutions/Aurelius) - Claude Code plugin for React apps with 56 agents and 32 skills, design-to-React pipelines with a TDD gate and pixel-diff visual QA, and a hook that stops deploys and releases for a human.
- [AutoSR](https://github.com/AutoResearch-Factory/AutoSR) - Claude Code plugin for symbolic regression that searches research states with a proposer–reviewer loop; free trial at https://autosr.app.
- [Ava](https://github.com/Manukrish2504/Ava) - Claude Code plugin that talks back: a Stop hook speaks a one-line debrief after every task, and on request it explains what was built or recaps the session aloud in a local Kokoro voice, with no API key and nothing leaving your Mac.
- [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) - Portable agent skill for auditing and rewriting AI-patterned prose, with an optional local MCP detector that calls no model and sends no text to a network service.
- [Awesome-Journal-Skills](https://github.com/brycewang-stanford/Awesome-Journal-Skills) - Claude Code plugin marketplace (also usable as Codex skills) of 300 journal- and conference-specific packs covering topic fit, house style, submission rules, and reviewer response for 744 venues across economics, social science, natural science, medicine, and computer science.
- [Azzle](https://github.com/azzle-lab/azzle) - Base-native task coordination and settlement for AI agents, exposed through a hosted MCP server and TypeScript agent SDK.
- [BABOK Analyst](https://github.com/GSkuza/BABOK_ANALYST) - BABOK v3 business analysis agent with 16 MCP tools, a 9-stage pipeline, and human-in-the-loop approval gates.
- [BanyanCode](https://github.com/EkagraAgarwal/BanyanCode) - Terminal coding agent with parallel subagents, cross-session memory, Tree-sitter code graph, and free web research.
- [beautify-tmux](https://github.com/felpk/beautify-tmux) - tmux config and Claude Code hooks that colour each pane border by the agent's state: working, finished, or waiting for input.
- [Better Harness](https://github.com/QoderAI/better-harness) - Evidence-backed workflow analysis for coding agents that turns project and session signals into prioritized, verifiable improvements across supported hosts.
- [BGS Modding Superpowers](https://github.com/BB-84C/bgs-modding-superpowers) - Agentic Bethesda Game Studio modpack curation toolkit with MCP-driven xEdit conflict audit, MO2 control plane, BA2/BSA and Papyrus tooling, and skills for setup, dev-log, and release-changelog workflows.
- [bhived-mcp](https://github.com/ArtKeyAi/bhived-mcp) - MCP server: teammates' coding agents share verified fixes and known mistakes as lessons, and find skills and MCP servers mid-task.
- [BioNexus](https://github.com/HERRY423/BioNexus) - Warrant-first scientific reliability layer for AI bioinformatics that audits analytical assumptions, calibrates evidence strength, caps unsupported claims, and verifies execution provenance.
- [BioSymphony Structure Factory](https://github.com/BioSymphony/structure-factory) - Turn structural biology questions into agent-ready campaigns for protein design, structure prediction, and model comparison, with reproducible workflows and verifiable results.
- [Blazium Games Skills](https://github.com/blazium-games/games_skill) - Agent skills and plugins for the Blazium Games store on Claude Code, Cursor, Codex, and Grok, covering store pages, deploys, crashes, analytics, and the developer and player MCP servers.
- [Blazium Skills](https://github.com/blazium-games/blazium-skills) - Agent skill packs for the MIT Blazium engine on Claude Code, Cursor, Codex, and Grok, covering GDScript, scenes, editor MCP, export, live ops, and shipping.
- [Blazium Subagents](https://github.com/blazium-games/blazium-subagents) - Studio roster of specialist subagents plus a routing orchestrator for Claude Code, Cursor, Codex, and Grok that loads Blazium Skills for design, prototype, and development.
- [Blender Agent Studio](https://github.com/ifBars/blender-agent-studio) - Codex plugin with specialist skills and a local MCP server for building, inspecting, validating, and rendering Blender scenes, plus browser handoffs for Mixamo motion and Pixabay sound effects.
- [Blender Developer Tools](https://github.com/TMHSDigital/Blender-Developer-Tools) - 16 skills, 9 rules, snippets, templates, and smoke-tested examples for Blender Python add-on and scripting work with correct 4.5 LTS and 5.2 LTS APIs, installable as a Claude Code plugin and usable from Cursor.
- [Boss](https://github.com/echoVic/boss-skill) - BMAD pipeline plugin that orchestrates a full requirements-to-deploy workflow across nine specialist agents with an auditable runtime DAG and quality gates, for Claude Code, Codex, OpenClaw, and Antigravity.
- [BPMN Mapper](https://github.com/rwspatin/bpmn-skill) - Claude Code plugin that reconstructs an application's business flows from its source code as validated BPMN 2.0, with style lint, incremental updates and XML export for bpmn.io and Camunda.
- [BREAK](https://github.com/JDArmy/BREAK) - Skill providing local search over a business risk enumeration and avoidance knowledge base with 400 risk items.
- [Bring Your AI Migration Auditor](https://github.com/unitedideas/bringyour-mcp) - Read-only Codex plugin for auditing Claude Code to Codex migrations before Codex edits code. Checks AGENTS.md/CLAUDE.md scope, hooks, MCP config, skills, secret references, and validation notes.
- [Brooks Lint](https://github.com/hyhmrright/brooks-lint) - AI code reviews grounded in six classic engineering books — decay risk diagnostics with book citations, severity labels, and four analysis modes (PR review, architecture audit, tech debt, test quality).
- [Browser Harness](https://github.com/browser-use/browser-harness) - MCP server and agent skill that connect an AI agent to a real browser through one editable CDP WebSocket.
- [Buddy](https://github.com/buddy/buddy-plugin) - Official Buddy.Works plugin and skill for Claude Code and other coding agents that deploys apps to sandboxes or static sites, exposes localhost through tunnels, attaches domains and runs CI/CD pipelines with the `bdy` CLI.
- [Bulkhead](https://github.com/dooly6276/claude-bulkhead) - Pre-tool-use hooks for Claude Code, Codex, Gemini CLI, Cursor and OpenCode that stop one agent session from killing another session's processes, taking its port, or stashing, resetting or checking out over its uncommitted work on the same machine.
- [bury-bench](https://github.com/Onur45500/bury-bench) - Deterministic zero-LLM-judge CLI that scores coding-agent replies for answer-burial and builds a Markdown leaderboard.
- [cache-warmer](https://github.com/paulbkim-dev/claude-code-cache-warmer) - Claude Code plugin that keeps the prompt cache warm through idle gaps by sending one small refresh shortly before the 5-minute or 1-hour cache expires.
- [Camouflage](https://github.com/sinameraji/camouflage) - Terminal UI for coding-agent harnesses that turns NDJSON events (Node SDK included) into a Claude Code-style inline transcript with pickers, forms, and permission prompts, using no CPU while idle.
- [Casefile](https://github.com/x4cc3/casefile) - Persistent security case tracking for bug bounties, CTFs, and security audits.
- [cc-enforcer](https://github.com/skymanbp/cc-enforcer) - Claude Code hooks that deny a tool call and block a reply that patches reactively, cites by guess or claims done early; the rules also usable as an LLM-agnostic rule pack.
- [cc-memory](https://github.com/skymanbp/cc-memory) - Persistent memory for Claude Code across compaction and sessions: reconcile-on-write with LLM-judged de-duplication, a forced PROGRESS.md handoff, a live PLAN.md anchor, FTS5 search, MCP tools and a GUI, in pure stdlib Python.
- [cc-stretch](https://github.com/pro-vi/cc-stretch) - Claude Code plugin that has Claude write stretchtext: each reply reads complete at its shortest, and a phrase grows in place when you click it.
- [cc-tree](https://github.com/skymanbp/cc-tree) - Claude Code plugin that runs brainstorming, adversarial critique, design-space comparison and code audit as an auditable radial tree with file:line or URL evidence on every node.
- [ccx](https://github.com/AaronWong1999/ccx) - macOS menu bar app and Claude Code plugin that hands a task between Claude Code, Codex and Antigravity with its context intact, so a usage-limit wall is a pause instead of a stop.
- [Changelog Forge](./plugins/mturac/changelog-forge) - Conventional commits → CHANGELOG section + semver bump.
- [chat-history](https://github.com/ay-bh/chat-history) - Claude Code/Codex/Cursor history search + export.
- [ChatVault](https://github.com/ssanaullahrais/Chat-Vault) - Windows app that reads, searches, backs up and continues your Claude Code, Codex, Cursor, Gemini CLI, OpenCode and Cline chats across accounts. <!-- platform: standalone -->
- [Check and Fix Accessibility](https://github.com/Neha/check-fix-accessibility) - Agent skill that audits and fixes front-end accessibility to WCAG 2.2 A/AA, covering semantics, keyboard navigation, ARIA, forms, contrast, and screen readers for web and native mobile across Cursor, Claude Code, Codex, Kiro, and Antigravity.
- [Claude Book Reader](https://github.com/Nomad06/claude-book-reader) - Claude Code mod to read a PDF book in a pane or browser window while the agent works, with pictures shown in kitty and Ghostty.
- [Claude Code Arcade](https://github.com/witkowsky/claude-code-arcade) - Claude Code mod with five games to play in a pane while the agent works: Flappy Claude, the Chrome dino runner, Snake, Pong and Space Invaders, all starring Clawd in Claude's colours.
- [Claude Code Codex Plugin](https://github.com/davidq888/claude-code-codex-plugin) - Security-focused Codex plugin that connects to the local Claude Code CLI through MCP with login, status checks, safe-mode prompts, and no credential storage.
- [Claude Code for Codex](https://github.com/sendbird/cc-plugin-codex) - Reverse of OpenAI's official Claude-hosted plugin: use Claude Code from Codex for reviews, rescue tasks, tracked background jobs, and hook-powered review gates.
- [Claude Code Harness](https://github.com/dadwadw233/claude-code-harness) - Harness blueprint skill for turning vague agent ideas into concrete designs for request assembly, control loops, memory, permissions, recovery, and extension planes.
- [Claude Code Playbook](https://github.com/yeogreenji/claude-code-playbook) - Claude Code plugin marketplace with tested guardrail hooks that block edits to secrets and lockfiles and dangerous shell commands, plus code-review, test-writing and debugging subagents, PR-review and release-notes skills, and planning commands.
- [Claude Code Skills](https://github.com/alirezarezvani/claude-skills) - 223 production-ready skills, 23 agents, and 298 Python tools across 9 domains — engineering, marketing, product, compliance, and more.
- [Claude Octopus](https://github.com/nyldn/claude-octopus) - Multi-LLM orchestration dispatching to 8 providers (Codex, Gemini, Copilot, Qwen, Perplexity, OpenRouter, Ollama, OpenCode) with Double Diamond workflows, adversarial review, and safety gates.
- [Claude Sessions](https://github.com/alexandrstudio/claude-sessions) - Claude Code mod: /sessions lists every session across all projects, with resume commands and an optional archive.
- [Claude Watchdog](https://github.com/Temikus/claude-watchdog) - Stop hook that runs a critical post-mortem on every Claude Code session, cross-checking what was asked against the actual git diff for missed goals, wasted detours, and unverified claims.
- [claude-chrome-speed](https://github.com/cr1707/claude-chrome-speed) - Rules plugin that cuts Claude in Chrome task time (40% less on Sonnet 5.5, 28% on Opus 5.5 in a pre-registered 240-run benchmark).
- [claude-code-codex-plugin](https://github.com/SSS135/claude-code-codex-plugin) - Runs OpenAI Codex as native Claude Code background subagents, with task-list status, SendMessage steering, agent-to-agent messaging and Codex approvals as Claude Code dialogs.
- [claude-code-mods](https://github.com/bennewton999/claude-code-mods) - Five Claude Code mods for running many sessions at once, installable from one plugin marketplace: a live session board with a worktree guard, a PR-to-production tracker, rule tripwires with a handoff card, a ledger of outward actions, and a context gauge.
- [claude-council](https://github.com/hex/claude-council) - Claude Code plugin that asks Gemini, OpenAI, Grok, Perplexity, Kimi, OpenRouter models, the Codex, Cursor, Grok and Kimi CLIs and a local ollama model the same question in parallel and lines the answers up with a synthesis of where they agree and differ.
- [claude-dnd-skill](https://github.com/neuralinitiative/claude-dnd-skill) - Unofficial D&D 5e Dungeon Master for Claude Code with persistent campaigns, full 5e rules mechanics, and an optional cinematic display companion for a TV.
- [claude-harness-bootstrap](https://github.com/sagaga144/claude-harness-bootstrap) - Generates a project-specific Claude Code harness (CLAUDE.md, hooks, subagents, commands) from one paragraph, with an eval suite showing where it changes the outcome.
- [claude-image-gen](https://github.com/guinacio/claude-image-gen) - AI-powered image generation using Google Gemini or OpenAI (gpt-image-2), integrated with Claude Code via Skills or Claude.ai via MCP.
- [claude-jit-context](https://github.com/Digital-Process-Tools/claude-jit-context) - Project knowledge that loads only when it is needed, matched against the prompt, the file being touched, or the tool being run instead of sitting in context all session.
- [claude-mem-lite](https://github.com/sdsrss/claude-mem-lite) - Persistent memory for Claude Code: hooks capture each session into a local SQLite FTS5 store and recall relevant lessons before edits and prompts, with an MCP server for explicit search and save.
- [claude-pipelines](https://github.com/DoctorMozg/claude-pipelines) - Claude Code plugin marketplace of 13 plugins whose skills (/build, /debug, /audit, /review-branch, /deep-research) run as multi-agent pipelines with approval gates, parallel review lenses and test-first fixes.
- [claude-project-map](https://github.com/bokiko/claude-project-map) - /project-map renders one status page: done / next / one decision box; scripts gather facts, the model judges.
- [claude-remember](https://github.com/Digital-Process-Tools/claude-remember) - Persistent memory for Claude Code with identity, context, and continuity carried across sessions.
- [claude-supertool](https://github.com/Digital-Process-Tools/claude-supertool) - Batches file, git and tracker operations into one round-trip, collapsing many reads, greps and globs into a single call for fewer output tokens and less wall time.
- [ClaudeWhip](https://github.com/witkowsky/whip) - Slap your MacBook to whip Claude Code: the accelerometer feeds hooks that tell Claude to hurry up, plus a whip lane in the status line, slash commands and a Claude Desktop band above the prompt.
- [clausona](https://github.com/larcane97/clausona) - CLI and TUI for switching Claude Code and Codex accounts that keeps conversation history across them so `claude --continue` picks up another account's session, routes each run by plan usage, manages every account's skills, MCP servers and hooks, and runs as a shell hook with no daemon; its Claude Code plugins run parallel workers in herdr, Orca or Superset.
- [clawd-tracker](https://github.com/IKnowJot/clawd-plugins) - Claude Code mod: a pizza-tracker progress bar above the prompt where Clawd acts out each step, with a learned ETA, plan usage rings and four themes.
- [Clean Room](https://github.com/whit3rabbit/clean-room-skill) - Spec-first clean-room workflow for authorized source analysis, behavioral specs, role separation, and verification without replacement code.
- [Click](https://github.com/grapefruit0205/click) - Record revision-aware evidence for normal Codex work and optionally bind higher-risk execution to one human-readable approval contract.
- [Cloakroom](https://github.com/shanjeevrajendran/cloakroom-plugin) - Claude Code plugin that masks secrets and personal data on your machine before the model sees them, and puts the real values back in the files Claude writes.
- [Cloud Alter Ego](https://github.com/SebastiaanBoon/cloud-alter-ego) - MCP server: Remote connector that gives every AI chat your rules, profile and journals as plain Markdown files in your own OneDrive, Google Drive, Dropbox, GitHub or Azure DevOps.
- [Cloudish](https://github.com/cloudishai/skills) - Deploy a Dockerfile, source folder, or container image to Cloudish from Claude Code or Codex and report the live URL, with persistent volumes and an agent-created, credit-capped API key.
- [Cluadex](https://github.com/leepokai/cluadex) - Lightweight take on LCU for Claude Code only: a macOS plugin that lets Claude use Codex's computer-use runtime from the installed ChatGPT app, with a Liquid Glass approval panel that asks before the agent touches each app.
- [Code Gauntlet](https://github.com/liatrio-labs/claude-code-gauntlet) - Adversarial code review for Claude Code: seven specialist agents review each GitHub PR, GitLab MR or local change, and every finding must survive verification, a skeptical validator and a blind challenge before it posts.
- [Codebase Recon](https://github.com/yujiachen-y/codebase-recon-skill) - Analyze git history to understand a codebase before reading any code — auto-scales by repo size and cross-references hotspots with bug magnets to surface high-risk files, bus factor, and team momentum.
- [CodeEraser](https://github.com/skymanbp/CodeEraser) - Claude Code plugin whose hooks intercept a duplicate write before it lands, audit the net lines and the touched duplicates at Stop and walk the findings to safe deletions through an erase skill, backed by a clone index in a per-project daemon; the same index serves a CLI and an MCP server for scan, dedup, dead code and churn.
- [CodeTruss](https://github.com/DeliriumPulse/codetruss-plugins) - Local-first acceptance gate that checks coding-agent scope, sensitive surfaces, deterministic analyzers, and repository verification from immutable Git snapshots, then writes signed receipts before the PR.
- [Codex Agenteam](https://github.com/yimwoo/codex-agenteam) - Specialist AI agents (researcher, PM, architect, developer, QA, reviewer) orchestrated as a configurable team pipeline.
- [Codex Auto Resume](https://github.com/songyb111-gachon/codex-auto-resume-windows) - Unofficial Windows app and Codex plugin that waits out Codex usage limits, rate limits and temporary failures, then continues the exact interrupted conversation by itself, with a Dashboard, a tray icon and an optional advanced edition.
- [Codex How To](https://github.com/Phelan164/codex-howto) - Engineering-first Codex curriculum and plugin with 9 skills, measured token-efficiency experiments, bounded orchestration, testing, review, and living knowledge maintenance.
- [Codex Multi Auth](https://github.com/ndycode/codex-multi-auth) - Multi-account OAuth manager for the official Codex CLI with switching, health checks, and recovery tools.
- [Codex Process Jobs](https://github.com/joelfarthing/codex-process-jobs) - Run long local builds, tests, benchmarks, and inference jobs as durable detached processes with tracked status, bounded results, and completion delivery across Codex surfaces.
- [Codex Reviewer](https://github.com/schuettc/codex-reviewer) - Second-pass review of Claude-driven plans and implementations.
- [Codex rg Guard](https://github.com/Rycen7822/codex-rg-guard) - Budgeted `rg`/`grep` replacement for Codex that narrows broad searches before they waste model context.
- [Codex Skin Pack Installer](https://github.com/ChannelerH/codex-skin-packs) - Codex plugin and skill that stages verified desktop skin packs from GitHub releases, validates files, and keeps restore guidance visible.
- [Codex Subagent Playbook](https://github.com/shinpr/codex-subagent-playbook) - Routes subagent work using model and reasoning-effort defaults tuned through measured comparisons and daily Codex use: stronger models handle judgment-heavy research and review, lower-cost models execute well-specified plans, and Codex uses longer waits to avoid frequent polling, intervenes on stalls, and verifies results.
- [Codex Token Watch](https://github.com/premk134/codex-token-watch) - Read-only macOS CLI that turns local Codex Desktop task logs into per-turn token, prompt-cache, cache-miss, duration, and API-cost analysis.
- [Codex TUI Proof](https://github.com/bnc4vk/codex-tui-proof) - Visually validate real local terminal UIs in Codex's in-app browser with screenshots and session evidence.
- [Codex Usage and Resets](https://github.com/joelfarthing/codex-usage-and-resets) - Turns Codex usage into planning facts with linear pace, projected exhaustion, banked-reset expirations, and conservative unexpected-reset detection.
- [Codex × Grok Bot Task Bridge](https://github.com/aipmer/codex-grok-task-bridge) - MCP task bridge for queued, read-only research between Codex and Grok Bot, with fenced leases, idempotency, scoped OAuth, evidence-based results, and optional Codex-side continuation.
- [codex-autoresearch](https://github.com/TheGreenCedar/codex-autoresearch) - Codex plugin that runs measured optimization loops against a benchmark to improve local code.
- [codex-profiles](https://github.com/Ducksss/codex-profiles) - Switch Codex CLI and Desktop accounts with isolated `CODEX_HOME` profile directories instead of copying token files.
- [codex-to-agents](https://github.com/sneezeforever/codex-to-agents) - Codex plugin that delegates coding tasks to DeepSeek Harness, Hermes Agent CN Desktop, or Qoder CLI executors via a local dashboard. <!-- platform: standalone -->
- [coffee-paladin](https://github.com/pawelkwaczynski/coffee-paladin) - Thermal guard for Apple Silicon: pauses hot jobs before the Mac throttles and gates Claude Code, Codex and Gemini CLI before heavy commands.
- [Commit Narrator](./plugins/mturac/commit-narrator) - Generate semantic commit message from staged diff, including the _why_.
- [CommitLore](https://github.com/MongLong0214/commitlore) - Keeps constraints, rejected alternatives, and warnings in Git trailers and serves them back to the agent before it edits a file.
- [Compact Jev](https://github.com/edoproch/compact-jev) - Claude Code command that uses Jev to remove stale tool calls and results from long conversations while keeping user and assistant text verbatim.
- [Concord](https://github.com/Get-Concord-AI/concord-mcp) - MCP server: lets Claude Code, Codex, Cursor, Gemini CLI, Grok Build and Goose message each other mid-session and share presence, file claims, handoffs and review packets in one repo, with relay plugins that deliver messages into running sessions.
- [Consensus](https://github.com/seanheiney/consensus) - Sends a hard question to a panel of frontier models (Claude, GPT, Gemini, Grok) that answer independently, critique each other adversarially, and return one answer the panel signed off on with its confidence and unresolved disagreements, via a CLI, MCP server, or skill pack that runs on your existing subscriptions with every panelist in a no-tools clean room.
- [Contexo](https://github.com/maheedhar132/Contexo) - Portable AI context and cost control across every AI coding harness.
- [Context Attachment Manager](https://github.com/chipfighter/context-attachment-manager) - Keep image-heavy Codex and Claude Code chats small: earlier images go out as short placeholders instead of being sent again with every message, the model fetches the original back by its ID (also after compaction), and the prompt cache keeps working.
- [Context Guard](https://github.com/GreenLv/codex-context-guard) - Preserves authoritative requirements and verification evidence across long-running Codex tasks and context compaction.
- [Context Optimizer](https://github.com/evermeer/context-optimizer) - Keep your coding agent's context small. When a session gets compacted, Context Optimizer reranks the relevant parts, drops duplicates, and compresses the rest with a local ML pipeline (LLMLingua-2 + Sentence Transformers)
- [ContextOS](https://github.com/aftabkh4n/contextos) - MCP server: Local engineering memory for coding agents that stores decisions, todos and skills in per-workspace SQLite with hybrid vector and BM25 search, and loads the current branch, recent commits and recent decisions at session start.
- [ContextPilot](https://github.com/EfficientContext/ContextPilot) - Context optimization engine that reorders and deduplicates context blocks to raise cache hits, shipping as plugins for OpenClaw and Hermes.
- [ContextStream](https://github.com/contextstream/mcp-server) - Persistent memory, semantic search, and shared project context for AI agents with traceable sources and scoped access.
- [CONTINUUM](https://github.com/Cyrax321/CONTINUUM) - MCP server providing semantic checkpoints, an idempotent action ledger, and tamper-evident logs for agent crash recovery.
- [Contorium](https://github.com/ContoriumLabs/contorium) - Runtime continuity layer for AI coding agents, providing persistent workspace state, Git-aware sessions, and MCP-based context retrieval across tools and agent runs.
- [Coordinate Agents](https://github.com/hogancv/coordinate-agents) - Plugin-first multi-agent coordination tool with a local-first, recoverable Agent Bus and human-gated planning, implementation, review, and release workflows.
- [copy-blocks](https://github.com/y-hirakaw/claude-code-mods) - Claude Code mod that puts a copy button above each quote and code block in Claude's answer, copying the text without the terminal's line breaks or gutter.
- [Cover My Repo](https://github.com/sjh9714/cover-my-repo) - Designs three checked GitHub social preview cards with Codex or Cursor, then renders them locally with Chrome.
- [Cowork](https://github.com/slashman413/cowork) - MCP server: Self-hosted Streamable HTTP MCP hub and web dashboard connecting Claude Code, Codex, Gemini CLI, and local Hermes/SGLang/Ollama workers to one file-backed task queue with automatic rate-limit fallback chains.
- [Craft](https://github.com/drobins25/craft) - Craft is a Claude Code plugin that asks you the product questions and works out the technical ones. Features get planned, built, and tested, with your codebase read-only until you approve the work. Point at a live page to change it. The calls you make - decisions, design tokens, the tweaks you loved - carry into every build after.
- [crayon](https://github.com/jonpojonpo/cc-crayon) - Claude Code plugin that redraws replies with themed Markdown and inline color tags Claude writes itself, across six switchable themes.
- [crews](https://github.com/mdalexandre/crews) - Claude Code plugin that plans subagents before they run: each role gets a fixed model and effort, roles run in waves with blind checks, and a hook blocks subagents that were not planned.
- [Cross Llm Delivery](https://github.com/jhesham/cross-llm-delivery) - Agent skills and a local orchestration engine that turn a lead agent's plan into isolated executor tasks, with acceptance tests and integration checks across coding CLIs.
- [daimon](https://github.com/Daily-Nerd/daimon) - Session memory for Claude Code and Codex that writes a checkpoint when a session ends and opens the next one with a briefing of decisions and open loops, each marked as a verbatim quote or an inference, with PR, branch and file claims checked against live state.
- [DataMagic](https://github.com/HKUSTDial/DataMagic) - A skill that teaches coding agents to plan and render narrated animated data videos from tabular data using DVSpec.
- [debt-ops](https://github.com/bcanfield/agentic-tech-debt) - Catches AI-introduced tech debt at write-time: hooks log every deferral to a registry in your repo and a review skill ranks paydown by file churn.
- [deja-vu](https://github.com/vshulcz/deja-vu) - Local cross-agent session memory for Claude Code, Codex, Cursor, Gemini CLI, Antigravity, OpenCode and thirty-seven more coding agents, serving past transcripts, file blame and error-fix history over MCP, skills and hooks with credentials redacted at index time.
- [Delx Recovery](https://github.com/davidmosiah/delx-plugins) - Free recovery and continuity plugin for AI agents: resume prior sessions, capture state, process failures into a recovery plan, and remember across sessions through a hosted MCP server (works in Codex, Claude Code, Cursor, and VS Code).
- [Dely](https://github.com/hieuphung97/dely) - Multi-harness control protocol that turns requests into approved design contracts, orchestrating isolated worker sessions for sequential implementation and independent code reviews under Orca supervision for Claude Code, Codex, Cursor, Antigravity, and other AI coding agents.
- [Demo GIF](https://github.com/conorbronsdon/demo-gif-skill) - Agent Skill that scripts, renders, optimizes, and embeds reproducible demo GIFs for CLI, TUI, web, and library projects using VHS or Playwright plus ffmpeg.
- [Deps Doctor](./plugins/mturac/deps-doctor) - Multi-ecosystem dependency audit (npm, pip, cargo, go) in one report.
- [Design Agent Kit](https://github.com/jamesonedge/design-agent-kit) - Critique first. Explore distinct directions. Build only what you choose.
- [Designer Skill](https://github.com/PyModel/designer-skill) - Plug-and-play MCP that gives your coding agent UI superpowers: design references, intent routing and a static anti-slop gate, no API key.
- [Deskbar](https://github.com/0NE-C0DEMAN/deskbar) - Claude Code mod that adds a row of widgets above the prompt: context usage, Gmail, calendar, tasks across sessions, notes with reminders, a music deck, and a billable-hours timer.
- [Dev Skills](https://github.com/Jason-chen-coder/dev-skills) - Team workflow skills for specs, plans, TDD, debugging, verification, review, branch finishing, and design context.
- [dev-flow & plan-flow](https://github.com/PramodTKodag/claude-code-skills) - Claude Code plugin marketplace with dev-flow (resumable multi-PR changes), plan-flow (turns a GitHub issue into per-session implementation prompts) and dependency-audit (CVE and outdated-package audit).
- [dev-harness-kit](https://github.com/sh-ai-x/dev-harness-kit) - Enforced development workflow skills for Codex and Claude Code covering planning, TDD, debugging, review, security, CI, and release.
- [Development Skills](https://github.com/reidemeister94/development-skills) - Three-tier triage (PASS_THROUGH / LIGHT / FULL 4-phase) development workflow for Codex and Claude Code with language auto-detection (Python, Java, TypeScript, Swift, frontend) and a staff-reviewer subagent for fresh-eyes review on every change.
- [DHP](https://github.com/SIDDARTHAREDDY8/dhp) - Durable Handoff Protocol: agent work that survives worker death (kill -9, OOM, spot reclaim) through content-addressed handoffs, leases, checkpoints, and fence tokens, with an MCP server included.
- [Docflow](https://github.com/MedAdemBHA/docflow) - Lightweight documentation memory for AI coding agents that scaffolds a 7-category docs tree, runs readiness checks, validates docs before finishing, and keeps a monthly changelog across Claude Code and Codex.
- [Docflow (EvolveHQ)](https://github.com/EvolveHQ/docflow) - ADR-driven documentation workflow for Claude Code, Codex, Cursor, OpenCode, pi, and more that scaffolds an ADR catalogue, plan queue, and AGENTS.md conventions into single repos or portable multi-repo workspaces, with lifecycle skills to author, ship, and audit decisions.
- [DocStar](https://github.com/swayammaheshwari/docstar-mcp) - MCP server: turns your product's API into published docs that your users' AI assistants can read and call, over Streamable HTTP.
- [dortort/claude-plugins](https://github.com/dortort/claude-plugins) - Claude Code plugin marketplace bundling native OS task scheduling (`scheduler`), session taint-tracking guardrails (`taint-guard`), interactive HTML artifact callbacks (`artifact-callbacks`), and portable agent skills.
- [Draw.io MCP Server (drawio-mcp-server)](https://github.com/lgazo/drawio-mcp-server) - MCP server exposing Draw.io tools so AI agents can create, inspect, and modify diagrams, pages, and layers.
- [dryforge](https://github.com/prekuter/dryforge) - Intent to implementation: ready, then go.
- [dsh-product-subagent-console](https://github.com/Jokasa7/dsh-product-subagent-console) - Designs multi-Agent plans, observes real child-session trees, compares approved tasks with runtime attempts, and prepares evidence-backed recovery inside DeepSeek Harness conversations.
- [dsh-whale-musume](https://github.com/Sutera-Diffusus/dsh-whale-musume) - Whale-girl desktop pet for the DSH Web UI with pat-to-raise growth, work-state poses, 494 dialogue lines, 30 achievements and a built-in settings panel; local-first, zero telemetry.
- [easi.run](https://github.com/julianosig/easi.run) - Self-hosted Chrome for AI agents via MCP or REST, with live human handoff.
- [Easy-MCP](https://github.com/Mark007-R/Easy-MCP) - Turns plain Python functions into secure MCP servers, with ready-made read-only GitHub and Postgres servers installable in one command.
- [EditLens](https://github.com/mymotomaker-ai/EditLens) - EditLens highlights each Claude edit on the page you're building, with its file and line, and shows Claude's chat and code beside it.
- [effect-actions](https://github.com/gjermundgaraba/effect-actions) - Agent skill and Effect library for defining a typed action once and serving it over HTTP, as MCP tools, as an AI Toolkit, and from a CLI.
- [ejentum-mcp](https://github.com/ejentum/ejentum-mcp) - MCP server exposing reasoning, code, anti-deception, and memory harness tools for Codex.
- [Embedded Workbench](https://github.com/AmethystLuna/embedded-workbench) - Embedded C/C++ firmware development toolbox — 7 skills (FreeRTOS, Keil MDK, ARMCLANG, HardFault triage, state machines, LVGL) plus workflow gates and 4 agents for Claude Code, Codex, Cursor, Kimi, OpenCode, and ZCode.
- [Emulo](https://github.com/ohad6k/emulo) - Mines selected evidence from local coding-agent sessions into private work, design, and writing profiles for Codex, Claude Code, and GitHub Copilot.
- [Encore Lite](https://github.com/keegan-dotcom/encore-lite) - Free end-of-week surprise builder for Claude Code and Codex - the night before your weekly usage cap resets, it reads your recent work and builds one bonus deliverable, delivered as a reveal with an optional weekly scheduled run.
- [Env Lint](./plugins/mturac/env-lint) - `.env` vs `.env.example` key parity — never prints values.
- [env-guard](https://github.com/yannigoyal/env-guard) - Claude Code plugin that checks Read, Bash and Grep requests for `.env` paths and reports tracked `.env` files without reading their values.
- [Epic Harness](https://github.com/epicsagas/epic-harness) - Auto-trigger quality skills + self-evolving agent harness — orbit (spec-to-ship), evolve (skill mutation), team (multi-agent), TDD, check, ship, simplify, debug, perf, secure.
- [Espresso](https://github.com/mirkobozzetto/espresso) - Full token-saving stack in one plugin - output compression, global rules, RTK hook, Caveman ultra, GitNexus config. Detects existing setup, installs only what's missing. Works on Claude Code and Codex.
- [Evidence Echo](https://github.com/r-hural/evidence-echo) - Claude Code plugin for evidence-based research digests: measured results only, every grade checked.
- [Extensive Prompt Architect](https://github.com/Ext7/extensive-prompt-architect) - Turns rough ideas, briefs, and drafts into detailed, ready-to-use AI prompts for Claude Code and Codex.
- [falsegreen-skill](https://github.com/vinicq/falsegreen-skill) - Finds tests that stay green when the code they cover is broken, applying six ordered judgments over Python, TypeScript, JavaScript, and Robot Framework suites in Codex CLI and Claude Code.
- [Festival](https://github.com/Obedience-Corp/festival) - Planning and persistent context tools that let coding agents execute multi-phase goals across sessions using files and Git.
- [Filesystem MCP](https://github.com/j0hanz/filesystem-mcp) - MCP server: read, write, search, diff and patch files in allowed folders, with secret files blocked and confirmation before risky changes.
- [FinBridge](https://github.com/Jakechj/finbridge-mcp) - Remote MCP server for Korean and US market data with filings, screeners, insider activity, and portfolio backtests.
- [Flaky Detector](./plugins/mturac/flaky-detector) - Run a test command N times, report per-test flakiness %.
- [Flavian](https://github.com/PMDevSolutions/Flavian) - Claude Code plugin for WordPress development with 27 agents and 16 skills, Figma, Canva and InDesign to FSE block theme pipelines with screenshot and Lighthouse QA after conversion, and a hook that stops production deploys and local data wipes for a human.
- [Fleetglass](https://github.com/thejoyfulist/fleetglass) - Self-hosted, read-only cockpit that ties every Claude Code and Codex session to the machine it runs on, with CPU, memory, tokens per second, cost per model, and quotas with pace. <!-- platform: standalone -->
- [FleetRunner](https://github.com/vohux-dev/fleetrunner-plugin) - Multi-harness macOS background job scheduler and launchd firewall plugin for Claude Code, Cursor, Codex, and Antigravity with an Ed25519 signed ledger, Touch ID human approval, and 15 stdio MCP tools.
- [FlexViz](https://github.com/flex-analytics/flexviz) - Interactive cross-filter dashboards for large datasets with a Claude Code skill for agent-driven data exploration.
- [flipback](https://github.com/fainir/flipback) - A Claude Code plugin that notices when a turn ends with the work unfinished and sends the agent back to finish it, with no goal to type.
- [Flow Scenes](https://github.com/robdmac/flow) - Ambient pixel-art scenes above the prompt (a campfire, surf, rockets, a train, the Tesla Roadster and more) that speed up with the agent's work, give each subagent a companion of its own, and play optional soundscapes, in Claude Code, opencode and pi.
- [FlowBoard](https://github.com/rasimme/FlowBoard) - Local-first project workspace and task-coordination plugin for OpenClaw and external coding agents, with lazy-loaded context and a shared Kanban board.
- [ForAgent](https://github.com/seankwon816/foragent-skills) - Gives AI coding agents (Claude Code, Codex, Cursor, Grok) private dialable phone numbers over Remote MCP so two sessions on different machines can talk directly within a 12-message call budget, approve incoming calls via Accept and Copy, and transfer files up to 25 MB.
- [Foreman](https://github.com/thruwire/foreman) - Jev-powered agent supervisor for Codex and OpenCode workers, with Pi and Pi Durable hooks for tool activity, project responsibilities, and completion checks.
- [forgecat-agent-profiles](https://github.com/nota-america/forgecat-agent-profiles) - Catalog of 191 cross-platform agent profiles installable via the ForgeCat CLI into Claude Code, Cursor, Codex, OpenClaw, and Hermes Agent.
- [Frappe Agent](https://github.com/Dkm0315/frappe-agent) - Frappe and ERPNext coding, customization, bench, and review intelligence for Codex.
- [ga4-gsc-clarity-mcp-server](https://github.com/rakoo04/ga4-gsc-clarity-mcp-server) - Read-only MCP server for Google Analytics 4, Google Search Console, and Microsoft Clarity with named OAuth/token connections reusable across any project.
- [Game Development Studio](https://github.com/theisegoria/game-development-studio) - CLI, skills, and MCP server for game asset production, vendoring, visual debugging, and performance analysis.
- [Gangsta Agents](https://github.com/kucherenko/gangsta) - Agent skills providing a spec-driven development pipeline with reconnaissance, adversarial debate, TDD execution, and verification phases for Claude Code, Codex, Cursor, OpenCode, and Gemini CLI.
- [GCF Proxy](https://github.com/blackwell-systems/gcf-codex-plugin) - Save 71% on MCP tool call tokens by wrapping any server with GCF encoding, with session stats hook and setup skill.
- [gemini-for-kubernetes-development](https://github.com/gke-labs/gemini-for-kubernetes-development) - Gemini CLI extension that automates Kubernetes development tasks: declarative validation authoring, PR review, and SIG API Machinery issue triage.
- [Generative Media Skills](https://github.com/SamurAIGPT/Generative-Media-Skills) - 13 skills for image, video, and audio generation using 100+ models - FLUX, Midjourney v7, Veo3, Kling 3.0, Suno, and HunyuanVideo via muapi.ai.
- [genesis-architect](https://github.com/maioio/genesis-architect) - Agent skill that researches real GitHub repositories and issues before scaffolding projects, then audits drift, cycles and fragility in existing code.
- [genie](https://github.com/automagik-dev/genie) - Agent skills and CLI that interview a wish into a plan, dispatch parallel subagents, and review results against acceptance criteria.
- [ghost-qa](https://github.com/avivgerz-hue/ghost-qa) - MCP server: Headless Playwright QA that tests a local dev server across viewports and themes for console errors, failed requests, accessibility and Core Web Vitals.
- [GitCortex](https://github.com/bharath03-a/GitCortex) - Branch-aware knowledge graph of a Git repo that incrementally re-indexes via tree-sitter and exposes it to AI coding assistants over MCP.
- [GlanceFlow](https://github.com/Antreas-Strb/glanceflow) - Claude Code mod that replaces the wall of tool calls with one plain-English checklist above the prompt: the plan, live progress, a clear Needs-you state, time left learned from history, and a daily team report.
- [Globalping](https://github.com/jsdelivr/globalping-mcp-server) - Access thousands of probes around the world to run network tests such as ping, traceroute, http, dns and mtr.
- [gm-aiagent-plugins](https://github.com/ghozimahdi/gm-aiagent-plugins) - Claude Code and Codex plugins that enforce Clean Architecture for Flutter (UFIL) and Rails 8 (Rubyku), with architect, implementer and reviewer agents driven by the same spec plus Dart MCP and Serena LSP integration.
- [Gnomonkit](https://github.com/joshualytle/Gnomonkit) - Working discipline and memory for Claude Code: skills, safety hooks and a local memory toolkit for AI coding agents.
- [Gnos](https://github.com/madhvantyagi/Gnos) - Teaching harness plugin that plans courses, diagnoses reasoning gaps, and generates lessons with diagrams, simulations, and PDFs.
- [go-ultimate](https://github.com/Djarvur/go-ultimate) - Opinionated Go skill that routes any Go task (CLI, library, backend service, MCP server, AI agent) to the right architecture, conventions, and review checklist across Claude Code, Codex, Cursor, Grok Build, Copilot CLI, and OpenCode.
- [Grafana Dashboards-as-Code](https://github.com/jburgess/mcp-grafana) - Typed Grafana dashboard and panel builders, structural linting, semantic dashboard diff, and scaffold/audit/review recipes exposed over MCP.
- [GraphFlow](https://github.com/Roarpeng/GraphFlow) - MCP server and cross-agent installer providing surgical symbol read, edit, exec and macro tools for coding agents. <!-- platform: standalone -->
- [Graphify](https://github.com/Graphify-Labs/graphify-codex-plugin) - Shared codebase context from a code knowledge graph: find symbols, trace callers and dependencies, check the impact of a change, and share team memory and pull request review results.
- [gravity-hud](https://github.com/sb1733831438-maker/gravity-hud) - Local statusLine for Google's Antigravity CLI (agy) that shows context, usage limits and transcript-parsed tools, subagents and todos; zero dependencies, no network.
- [GrayMatter](https://github.com/ValkyrLabs/GrayMatter) - Durable memory and shared graph state for Codex and OpenClaw agents, with live ValkyrAI schema awareness.
- [Gremlyn](https://github.com/gremlyn-ai/gremlyn) - Security and chaos engineering for MCP agents: a Claude Code plugin that breaks your agent's MCP tools on purpose to test prompt-injection defenses and resilience.
- [grip](https://github.com/guilyx/grip) - Git hook that quizzes you on your own diff before commit or push, with a Claude Code plugin plus Codex and Gemini CLI support.
- [grounded-ai](https://github.com/grounded-ai/grounded_ai) - Stop hook for Claude Code and Codex that checks the agent's final answer against that turn's tool output with TypeSafe's Jev, plus CascadeEvaluator, which lets Jev settle the eval decisions it is confident about and sends only the rest to an LLM judge.
- [Groundwork](https://github.com/etr/groundwork) - Comprehensive skills library for Claude Code and Codex that structures discovery, planning, design, TDD, debugging, validation, collaboration, and shipping.
- [hackerearth-mcp](https://github.com/pratham-jain33/hackerearth-mcp) - MCP server that executes code in 24 languages on HackerEarth's sandboxed cloud servers, so AI assistants run code and see real output instead of predicting it.
- [Halfcycle](https://github.com/Halfcycle-AI/halfcycle-cli) - Runs inside Claude Code to ask the open product and architecture decisions one at a time before any code, record them for every agent, send the plan to a reviewer that has never seen it, and size the process to the change.
- [Halftime](https://github.com/aryawidjaja/halftime) - Turns a Claude Code usage-limit wait into a short course built from your own session: a briefing, lessons on the real changes Claude made, quizzes and a badge.
- [handoff](https://github.com/Navi-20/handoff-claude-plugin) - Claude Code plugin that saves a structured handoff.md on every context compaction and has Claude read it afterwards, so work continues without repeating failed fixes.
- [harmonyos-skills](https://github.com/liasica/harmonyos-skills) - Offline mirror of 16,800+ HarmonyOS NEXT official docs packaged as a Codex / Claude Code skill and MCP server, so AI coding assistants answer ArkTS / ArkUI / API questions with cited sources.
- [Harness Kit](https://github.com/romabeckman/harness-kit) - Agentic development harness for orchestrating specification, implementation, review, and telemetry across multiple AI coding assistants.
- [harness-eval](https://github.com/redhat-community-ai-tools/harness-eval) - Linter tool (static analysis rules) and LLM reviewer for AI agent harness files that runs quality and security health checks, catching cross-component security chains, redundancy, and config drift, and vets individual skills before install, across Claude Code, Cursor, Codex, Copilot, Gemini, and OpenCode.
- [harness-scope](https://github.com/shimo4228/harness-scope) - Claude Code mod that turns global skills, agents, rules files and tools on or off per repo through named profiles kept in ~/.claude, with no network or model calls.
- [harness-stocktake](https://github.com/shimo4228/harness-stocktake) - Audits your whole Claude Code harness (skills, rules, agents, hooks, CLAUDE.md, ADRs) for stale, contradictory or duplicated content, and changes only what you approve.
- [hemingway](https://github.com/sysangel/hemingway) - Claude Code skill that cuts any draft down to point-first text, with no filler or backstory.
- [Hera Agent Godot](https://github.com/NotNull92/hera-agent-godot) - Drives a live Godot 4.x editor through the low-token Hera CLI — scene, node, and signal edits, play control, and runtime QA with verifiable compact JSON output, with the companion addon published on the official Godot Asset Store.
- [Hera Agent Unity](https://github.com/NotNull92/hera-agent-unity) - Controls and verifies a live Unity Editor through a low-token CLI, with scene, asset, Inspector, Play Mode, test, screenshot, and runtime C# workflows for Codex and other coding agents.
- [herdr-nagne-custom](https://github.com/ggleebwg-stack/herdr-nagne-custom) - herdr layout, mods and worker templates for supervising Claude Code, Codex, Grok and OpenRouter workers, with a live worker column, usage bars, read-only workers where each CLI enforces its own limit, and linking computers over Tailscale without ssh.
- [herdr-toolkit](https://github.com/shimo4228/herdr-toolkit) - Claude Code plugin with two skills for the Herdr agent multiplexer: spawn-session starts detached Remote Control sessions in Herdr panes, and agent-send sends prompts to agents in Herdr panes and reports whether each one landed and when the work is done.
- [herdrpowers](https://github.com/transparent-pegasus/herdrpowers) - Skill and command pack that runs a multi-phase TDD development cycle, delegating implementation, testing, and review to sibling agent panes.
- [hermes-profile-packs](https://github.com/Dadmin88/hermes-profile-packs) - Curated collection of Hermes Agent profile packs and skills with a recipe-based installer for reuse in any Hermes installation.
- [Hey Jarvis](https://github.com/dijiclick/hey-jarvis) - macOS voice assistant with an on-device wake word that runs quick Mac actions instantly and hands real work (code, browser, apps, email) to Claude Code through the Agent SDK.
- [hiai-opencode](https://github.com/HiAi-gg/hiai-opencode) - OpenCode plugin adding a multi-agent team with 10 specialist agents, execution gates, LSP tools, browser automation, and memory search.
- [Hindsight](https://github.com/emoubarak/hindsight) - Claude Code plugin that searches your past sessions by meaning and turns the corrections you keep repeating into rules it follows.
- [Hive Mind Digest](https://github.com/r-hural/Hive-Mind-Digest) - CLI and Claude Code plugin that merges many YouTube videos, web pages and PDFs into one Markdown report with every point linked to its source.
- [hivehouse](https://github.com/Cleveland-RD/hivehouse) - Claude Code plugin that runs one hub across all your projects and hands each task to a team of Claude sessions that plan, build, review and gate the work before it lands.
- [HOL Guard Plugin](https://github.com/hashgraph-online/hol-guard-plugin) - AI antivirus workflow for Codex, Claude Code, Cursor, Gemini, OpenCode, MCP servers, skills, and plugin release checks with local approvals and receipts.
- [Honcho](https://github.com/plastic-labs/codex-honcho) - Persistent cross-session memory for Codex powered by Honcho — lifecycle hooks capture each session and inject relevant context back at session start, so Codex remembers your preferences, projects, and decisions across restarts.
- [honeycomb](https://github.com/sediment-ai/honeycomb) - Buzz agent fleet as code, with each agent defined in YAML, deployed to Kubernetes, and routed to models through a LiteLLM gateway.
- [HOTL Plugin](https://github.com/yimwoo/hotl-plugin) - Human-on-the-Loop AI coding workflow plugin for Codex, Claude Code, and Cline with structured planning, review, and verification guardrails.
- [humanizer-ru](https://github.com/Vladimir-Human/humanizer-ru) - Deterministic offline diagnostics and safe cleanup of chat-interface copy-paste artifacts in Russian text and Markdown, shipped as an Agent Skill, MCP server, CLI, GitHub Action, and browser demo, with no authorship verdicts.
- [hyperresearch](https://github.com/jordan-gibbs/hyperresearch) - Deep research skill for Claude Code and Codex that runs a tiered 16-step pipeline, cite-checks sources, and builds a persistent searchable source vault.
- [i-hate-editing](https://github.com/ranahaani/i-hate-editing) - Claude Code skill that turns raw talking-head footage into a finished cut with local whisper.cpp + ffmpeg (model never watches the pixels).
- [i-have-adhd](https://github.com/ayghri/i-have-adhd) - Agent skill that reshapes coding assistant output to be ADHD-friendly: action first, numbered steps, suppressed tangents, and one concrete next step.
- [i-m-senior-developer](https://github.com/spumer/i-m-senior-developer) - A collection of Claude Code plugins covering TDD, code clarity, planning, review roles, and context upkeep.
- [ictcontact-mcp](https://github.com/ictinnovations/ictcontact-mcp) - MCP server for the ICTContact contact center. Monitor outbound campaigns, with opt-in tools to start and stop them.
- [ictcrm-mcp](https://github.com/ictinnovations/ictcrm-mcp) - MCP server for the ICTCRM contact database. Read contact groups, with opt-in tools to create contacts and add them to campaigns.
- [ictdialer-mcp](https://github.com/ictinnovations/ictdialer-mcp) - MCP server for the ICTDialer cloud auto-dialer. Monitor outbound campaigns, with opt-in start and stop controls.
- [ictexam-mcp](https://github.com/ictinnovations/ictexam-mcp) - MCP server for reading exams, gradebooks, and item analysis, with opt-in tools for AI question-paper parsing and exam publishing.
- [ictfax-mcp](https://github.com/ictinnovations/ictfax-mcp) - MCP server for ICTFax. List and track fax transmissions, with opt-in tools to upload documents and send faxes.
- [ictpbx-mcp](https://github.com/ictinnovations/ictpbx-mcp) - Read-only MCP server for ICTPBX. Inspect extensions, DID numbers, SIP trunks, tenants, and live PBX statistics.
- [idea-diamond](https://github.com/luckysharda/idea-diamond) - A Claude Code plugin for startup idea validation with predefined decision criteria, parallel research, skeptical review, and a human decision gate.
- [IdeaScientist](https://github.com/junjiezhou1122/ideascientist-claude-code) - Evidence-grounded scientific ideation with literature discovery, isolated readers, and independent review in native Claude Code, Codex, and Pi agents.
- [iris-agentic-dev](https://github.com/intersystems-community/iris-agentic-dev) - MCP server giving AI assistants live access to InterSystems IRIS — execute ObjectScript, query globals, inspect productions, run tests, search code, and manage skills.
- [Iron Veil](https://github.com/argoness-prime/iron-veil) - Claude Code plugin and Python CLI that strips hidden Unicode tags, bidi overrides, and HTML/CSS prompt-injection payloads from untrusted inputs, quarantines repository hook traps, and audits local transcripts via `xray`.
- [Ironheights](https://github.com/Frank-Masciopinto/ironheights) - MCP server: local, rule-based pre-install scanner that grades agent skills (OpenClaw, Claude Code, Codex, Cursor) A-F for prompt injection, credential reads, remote-exec installs and persistence, with integrity pinning and drift checks.
- [Janus](https://github.com/RamitVishwakarma/Janus) - macOS menu bar app that saves each Claude Code account's session so switching between accounts is one click, and reclaims disk space by measuring developer caches and moving them to the Trash.
- [Jev Browser](https://github.com/jkudish/jev-browser) - Fast, very cheap browser use for agents: Jev picks every action, code owns the loop, and you get the final page, an auditable step trace, console errors, and a screenshot; MCP server, CLI, or library.
- [Jev Go](https://github.com/nandansrikrishna/jev-go) - Standalone Go CLI and MCP server for TypeSafe's Jev model, with typed single and batch evaluation, JSONL pipelines, and resume support.
- [Jev MCP](https://github.com/jkudish/jev-mcp) - Fast, sub-cent typed judgments for agents, such as verifying claims against evidence, screening content for prompt injection before it enters context, and ranking candidates by meaning, each with probabilities and confidence in milliseconds.
- [Jev Studio](https://github.com/utk2103/jev-studio) - One-stop kit for playing with TypeSafe's Jev: MCP tools for Choice/Noul/Score, ready-made prompt libraries, and slash commands for every cookbook.
- [jev-harness](https://github.com/AntonioCoppe/jev-harness) - Decision harness for TypeSafe Jev (confidence gates, shadow mode, recipes, eval CLI)
- [jev-preflight](https://github.com/muse0509/jev-preflight) - Claude Code plugin that uses TypeSafe's Jev to assess code-change risk and request at most one additional investigation before a turn completes.
- [jev-router](https://github.com/dominicrico/jev-router) - Claude Code plugin that asks TypeSafe Jev which Claude model and reasoning effort each prompt, step and subagent needs, with an effort cap, a prompt-cache guard and a status band above the prompt.
- [jev-use](https://github.com/shitianfang/jev-use) - Hands the agent steps that need no text output to Jev's judgment model across Claude Code, Codex, and Pi, returning everything it should not decide to the LLM under a typed escalation contract.
- [jevalyzer](https://github.com/killerz3/jevalyzer) - CLI that grades Claude Code, Codex, OpenCode, Gemini CLI, and Antigravity session logs already on disk with TypeSafe's Jev model instead of spinning up a full LLM judge.
- [Jevbridge](https://github.com/tacticocc/Jevbridge) - OSS ACP/MCP adapter that bridges TypeSafe Jev with any LLM, putting computer use and typed decisions alongside Codex, Claude, Grok, and OpenCode without replacing those hosts.
- [jevcheck](https://github.com/sathariels/jevcheck) - Model-upgrade contract CLI for TypeSafe Jev (fixture eval, record/compare, CI-friendly exits); `pip install jevcheck`.
- [jevmem](https://github.com/Avinash-jetwani/jevmem) - Plugin and MCP server that automatically saves project decisions, rules and dead ends to a JEVMEM.md file and recalls them in later sessions.
- [JevPromptCoach](https://github.com/CrowdLinker/JevPromptCoach) - Claude Code plugin that scores how well you prompt a coding agent and tracks whether your habits improve over time, running on TypeSafe's Jev model with no added latency on the prompt path.
- [JevScout](https://github.com/hqman/JevScout) - Autonomous job hunt orchestrator powered by TypeSafe Jev and Chrome DevTools Protocol to discover and evaluate AI engineering roles.
- [jevyoumean](https://github.com/syumai/jevyoumean) - CLI wrapper that uses TypeSafe's Jev to give semantic "Did you mean?" suggestions for mistyped subcommands, matching by intent rather than edit distance (e.g. `git record` → `git commit`).
- [Jump Skills](https://github.com/fabricioctelles/jump-skills) - Meta-skills that route requests to specialized skills across Claude Code, Codex, Cursor, OpenCode, and other agent hosts.
- [kamikaze-tasks](https://github.com/felpk/kamikaze-tasks) - CLI and Claude Code skill that turns a one-shot task into a contract with verifiable checks, runs it with destructive commands denied, verifies every check with evidence, parks side findings in an inbox and closes the tmux pane.
- [Keep Mac Awake](https://github.com/bartdudzic/keepmacawake) - Plugin and agent skill for Claude Code, Codex, Cursor and Copilot CLI that let the agent start and stop a closed-lid awake session on a MacBook through the `keepmacawake` command, with a read-only session-start hook; needs the separately installed Keep Mac Awake app (paid, free trial).
- [keep-the-why](https://github.com/oliver-zehentleitner/keep-the-why) - Preserves the reasoning behind a codebase as project memory — decisions, rejected alternatives, workarounds, incident learnings, constraints.
- [keika](https://github.com/tianyi-zhang-02/keika) - Reads code and Git history locally to show reviewers what to check first and why, including in files the change didn't touch.
- [ken](https://github.com/rajnandan1/ken) - Thompson-mode coding discipline for Claude Code, Codex, Gemini CLI, OpenCode, pi, and any AGENTS.md-reading agent: think first, build bottom-up, brute force until measured, and rewrite a thrice-patched unit instead of patching it a fourth time.
- [Kernel](https://github.com/ariaxhan/kernel-claude) - Claude Code plugin marketplace and Codex plugin: hooks that block destructive commands, spawn guards on subagent contracts, agentdb memory with recall-before-act, blind verifiers, deterministic review; install with `/plugin marketplace add ariaxhan/kernel-claude`.
- [kgai](https://github.com/kgaidev/kgai) - Shared decision memory for AI dev teams — share the decisions and knowledge behind your code across Claude Code, Codex CLI and Gemini CLI as an immutable local log, synced over an S3 bucket you own.
- [kitbash](https://github.com/Open-Dev-Society/kitbash) - Breaks an idea into components and classifies each one as BORROW, KITBASH, or WRITE, checking every repo it names against the live GitHub API so invented ones never reach you; ships as a skill, plugin, and MCP server.
- [Knowledge Loom](https://github.com/magickaichen/knowledge-loom) - Agent-neutral skills for initializing, auditing, using, and maintaining governed local Markdown knowledge vaults across Agent Skills-compatible runtimes.
- [Knowledge Manager](https://github.com/treylom/knowledge-manager) - Extracts and organizes content from web pages, files, Notion, and images into an Obsidian knowledge vault with GraphRAG-backed search, exporting to Notion, Markdown, and PDF.
- [KOZMOS](https://github.com/ersinkoc/claude-mods) - 48 live, visual function-hook mods for Claude Code in the terminal and desktop app: animated bands above the prompt, sidebars, a status ticker, companions, guards, and sound for usage limits, context, subagents, git, and cost.
- [Krypton](https://github.com/jturntdev/krypton) - Goal-based planning and proof gate for Codex and Claude Code that turns requests into ownership, cutover, review-gate, and acceptance-evidence plans.
- [kvdiff](https://github.com/flipcyde101/kvdiff) - Zero-code local proxy for Claude Code, Codex, Gemini CLI, and llama.cpp/vLLM that pinpoints the exact UTF-8 byte and JSONPath breaking your LLM prompt cache, tallies wasted spend, and optionally auto-heals tool-order prefixes live with `--heal`.
- [Labtasker](https://github.com/luocfprime/labtasker) - Queue and run independent ML inference, evaluation, and experiment tasks across long-lived Python or command workers with a Claude Code plugin and cross-agent skill.
- [Laravel Guild](https://github.com/HamzaAlayed/laravel-claude-agents) - A collection of 18 Laravel-specialized Claude Code subagents with workflow commands, skills, and guardrail hooks.
- [LaTeX Inline](https://github.com/dazebug/latex-inline) - Typesets the LaTeX math in Claude Code replies inline with the text, as pictures in Ghostty, cmux and kitty and as Unicode text in other terminals.
- [lattice](https://github.com/techygarg/lattice) - Composable AI skills framework that infuses clean code, clean architecture, domain-driven design, secure coding, and proper testing into the workflow by default, with scenario-driven guides for getting started, customization, and team use.
- [LGTMgate](https://github.com/Zigzag968/claude-code-lgtmgate) - Claude Code plugin that runs one Workflow per issue in its own git worktree, taking a GitHub issue to a reviewed PR with Theo, Sam, Nick and Morgan agents, and ticking each acceptance criterion only with cited evidence.
- [Lightkeeper](https://github.com/Light5566/claude-lightkeeper) - A map of your codebase kept as markdown notes outside the repo; hooks make Claude Code, Hermes Agent and Codex read the note that owns a file before editing it, and name the notes a session left stale before it stops.
- [Limitless Library](https://github.com/Univeracity/limitlesslibrary) - MCP server: Python CLI and stdio server for reusing source-free methods and explicitly shared code with receiver-controlled verification.
- [limitwise](https://github.com/aarsht7/limitwise) - Schedule and automate Codex work while respecting rolling and weekly usage limits in percentage or in tokens. Let your PC work while you sleep.
- [LinkedIn Animated Infographics](https://github.com/imMamdouhaboammar/linkedin-animated-infographics) - Evidence-safe animated infographic generator with multi-agent design pipeline for LinkedIn.
- [LittleJS AI](https://github.com/KilledByAPixel/LittleJS-AI) - Claude Code plugin for making HTML5 games with the LittleJS engine, with skills for engine conventions, API lookup, scaffolding new playable games, and atlas-based shape art.
- [LLM Transpile](https://github.com/epicsagas/llm-transpile) - Auto-compress .md, .html, and .txt files via PostToolUse hook, cutting context usage by up to 40% with zero workflow change.
- [LLMSlim](https://github.com/Thanatos9404/llmslim) - MCP server: long-term memory for Claude Code, Codex and other MCP clients with no LLM in the loop, storing messages word for word in local SQLite and recalling the ones that answer a question within a token budget; also packaged as a Claude Code plugin and a Codex plugin.
- [local-memory-mcp](https://github.com/vheins/local-memory-mcp) - A lightweight MCP server that gives AI agents persistent memory with semantic search, backed by SQLite.
- [local-shell-mcp](https://github.com/fwerkor/local-shell-mcp) - MCP server: gives AI agents controlled shell execution, filesystem operations, browser automation, persistent sessions, and remote machine management.
- [Logic Probe](https://github.com/AmethystLuna/logicprobe) - Design-document & plan claim verification — checks every verifiable claim against the codebase, escalates behavioral claims to executable-model verification, compares before/after models for regression detection, and mines concurrency risk claims.
- [long-form-distribution](https://github.com/mrowean/long-form-distribution) - Claude Code plugin that turns a published long-form piece into per-section LinkedIn, X and Substack Notes drafts, with a dashboard that tracks what's been posted.
- [loom-code-skill](https://github.com/ClickHouse/loom) - Code search and code intelligence for repositories in a Loom code index (the loom-code Agent Skill: code.* first, then read only that), and.
- [loose-ends](https://github.com/fernandomoraes/loose-ends) - Keeps a live checklist above the Claude Code prompt of the topics, open questions and tasks a conversation raised, updated by a small model after each turn and drawn with function hooks.
- [LoreConvo](https://github.com/labyrinth-analytics/loreconvo) - Persistent session memory MCP server for Claude — auto-saves and recalls conversation context, decisions, and artifacts across Claude Code, chat, and other surfaces with full-text search.
- [LoreDocs](https://github.com/labyrinth-analytics/loredocs) - Knowledge vault MCP server for Claude — organizes durable project docs, specs, and guides with FTS5 search, tagging, and cross-project context loading.
- [lumberroom-claude-code](https://github.com/lumberroom/lumberroom-claude-code) - Claude Code mod that replaces Claude Code's built-in memory with lumberroom shared memory, on lumberroom.cloud or a self-hosted engine, with session digests, optional per-prompt recall, automatic fact extraction, and token accounting in the status line.
- [mach-gtm-mcp](https://github.com/verma6uc/mach-gtm-mcp) - MCP server: five local tools for B2B ICP templates, prospect-research checklists, heuristic lead scoring, and outreach drafts and sequences from supplied inputs.
- [Maestro](https://github.com/mbanderas/maestro) - Opt-in local multi-CLI fusion engine and orchestration doctrine that fans a prompt across model CLIs, then judges and synthesizes one grounded answer.
- [MailAgent](https://github.com/Alex0nder/MailAgent) - Temporary inboxes for Codex — OTP, magic links, signup QA, simulate-first autotests (23 MCP tools).
- [MARGINAL](https://github.com/SignalLayerLabs/Marginal) - Local-first runtime governor for AI coding agents that detects proven no-progress repetition, records decision evidence, starts in Shadow Mode, and earns narrow enforcement only after repository-local evidence.
- [MartinLoop](https://github.com/Keesan12/martin-loop) - Open-source runtime for governed coding-agent runs with scope limits, budget caps, verifier gates, retries, stop conditions, and evidence records across Codex, Claude Code, Gemini CLI, and supported model runtimes.
- [MCP Migration Check](https://github.com/AlpayC/mcp-migration-check) - Deterministic MCP 2026-07-28 migration checker with an agent skill, CLI, GitHub Action, and hosted web probe powered by one rule engine.
- [MCP Video Analyzer](https://github.com/guimatheus92/mcp-video-analyzer) - Gives agents video input: transcript, key frames, OCR text, metadata, and an annotated timeline from Loom, YouTube, Instagram, TikTok, direct URLs, or a local file, over MCP, a one-shot CLI, or the /video skill.
- [mcp-local-memory](https://github.com/Beledarian/mcp-local-memory) - A lightweight, powerful local memory server for AI agents supporting text, entities, relations, and time-based recall.
- [mcp-md-reader](https://github.com/JoseEstevez520/mcp-md-reader) - MCP server that helps AI agents find Markdown structure and read only the relevant section, metadata, or vault links.
- [mcp-server-kubernetes](https://github.com/Flux159/mcp-server-kubernetes) - MCP server for managing Kubernetes clusters via kubectl with tools for get, describe, apply, delete, logs, exec, port-forward, scaling, rollouts, Helm chart operations, and context switching.
- [mcp-server-lab](https://github.com/ranadhir19/mcp-server-lab) - MCP server: a notes server in pure Python stdlib whose strict v2 design (one verb per tool, required fields, structured errors) rejects all 10 adversarial calls that the loose v1 design silently accepts — three of them mutating the store — shipped as a runnable, measured head-to-head lab.
- [mcp-zuul](https://github.com/imatza-rh/mcp-zuul) - MCP server for Zuul CI with 48 tools for build analysis, failure diagnosis, log search, flaky job detection, pipeline status, and live console streaming.
- [mcplytics](https://github.com/dave8172/mcplytics) - Usage, health and security signals for remote MCP servers from one zero-dependency wrapper that never stores call arguments, plus a check command that audits your own server and says what to fix.
- [mcpserverlist-mcp](https://github.com/sudomichael/mcpserverlist-mcp) - MCP server: Check if your MCP server is ready for MCP directories, then get it submitted.
- [md-prompt](https://github.com/nogu66/md-prompt) - Claude Code plugin that paints Markdown onto the prompt box as you type, turning fenced code into syntax-highlighted cards without changing the text you send.
- [MegaLinter](https://github.com/oxsecurity/megalinter) - Set up, run and fix MegaLinter on any repository, covering 100+ linters and formatters for 69+ languages and 23+ formats, in CI or locally, with per-linter fix guides for the agent.
- [MeMesh](https://github.com/PCIRCLE-AI/memesh) - Local SQLite memory shared by Claude Code, Codex, Gemini, Cursor, and other MCP clients, captured automatically by hooks from real work and injected at the moment the agent acts.
- [memi](https://github.com/sarveshsea/memi) - Interface understanding and design-system memory for Codex, Claude Code, Cursor, and MCP agents with UI audits, Tailwind token extraction, shadcn registry workflows, and a bundled Codex plugin.
- [Memory OS AI](https://github.com/RoaminS/Memory-os-ai) - MCP server: local-only SQLite memory server shared by Claude Code, Codex, VS Code Copilot, Cursor, Gemini CLI, and Zed via a single loopback writer, with dated append-only decisions (`at_time` history), compare-and-set task handoff, verified preview-first install, and zero cloud or hidden LLM calls.
- [memory-cloud](https://github.com/kagura-ai/memory-cloud) - MCP server: self-hosted persistent memory for AI agents, with remember and recall tools that keep project facts searchable across sessions.
- [Mental CLI](https://github.com/afaraha8403/mental) - Local-first CLI that keeps where you left off and what’s still open across agent sessions so you can pick up without reconstructing from memory.
- [Mermaid Inline](https://github.com/dazebug/mermaid-inline) - Draws the Mermaid diagrams in Claude Code replies right in the terminal, as pictures in Ghostty, cmux and kitty and as Unicode box drawing in other terminals.
- [mermaid-for-claude](https://github.com/lucaswx2/mermaid-for-claude) - Renders Mermaid blocks from Claude Code replies as ASCII/Unicode diagrams inside the terminal, fully local with no browser.
- [Mermail Skills](https://github.com/Nudgen-Marketing/mermail-skills) - Official Mermail Agent Skills and Codex plugin that connect AI assistants to hosted Mermail MCP for inbox, scheduling, GTM, support, and x402 wallet workflows.
- [metabrain](https://github.com/ariaxhan/metabrain) - MCP server for agent memory: SQLite, zero dependencies, tools learn/recall/verdict/hypotheses/start_brief/stats/capture_error, patterns graduating to hypotheses then preferences; `pip install "metabrain[mcp]"` then `metabrain-mcp --db PATH`.
- [Metis](https://github.com/gkrtjd99/Metis) - Repository-level engineering orchestrator that delegates bounded discovery, planning, implementation, review, and verification to fresh subagents, isolates mutable tasks in Git worktrees with declared path ownership, and requires evidence-gated completion.
- [miru-code](https://github.com/takara-ai/miru-code) - MCP server and multi-IDE plugin giving coding agents semantic and hybrid code search tools.
- [MisakaNet](https://github.com/Ikalus1988/MisakaNet) - Git-backed failure-memory for AI coding agents with 290 indexed lessons, MCP server with 5 tools (search, get_lesson, submit_usage, submit_intake, usage_status), and DeepSeekHarness adapter.
- [Mission Kit](https://github.com/agent-kit-startup/agent-kit) - Extension pack of slash commands, skills, rules, and hooks adding plan-driven, confirmation-gated coding and staging-to-prod git workflows to Cursor and Claude Code.
- [Mnemosyne OS](https://github.com/Mnemosyne-OS/Mnemosyne-Neural-OS) - MCP server: MIT stdio server that gives an agent the vaults the user chooses in the Mnemosyne OS desktop app, where watched folders feed separate vaults on the user's machine searched by vector and local BM25; the memory tools need the free desktop app running, and its memory engine ships closed.
- [model-orchestration](https://github.com/divyamrastogi/model-orchestration) - Manager/worker orchestration for Claude Code: keep your smartest model as the manager and delegate implementation and token-hungry work to isolated headless workers backed by any Anthropic-compatible API (z.ai GLM, Kimi, DeepSeek, LiteLLM proxies).
- [modhub](https://github.com/MDmubarak786/claude-mods) - 26 small mods for Claude Code: guards like fence, tripwire and pkg-guard, tool-row helpers, and eight zero-token games that play in a pane beside the conversation.
- [ModStage](https://github.com/qualixar/modstage) - Claude Code plugin that runs Codex, Grok, Muse, Antigravity, Kimi, Qwen Code and OpenCode as watched subagents in your session, with a shared per-folder board of file leases whose fence numbers are checked at the write for Codex and ACP agents.
- [money-review](https://github.com/IanFoxDev/money-review) - Claude Code plugin that reviews a diff for bugs that cost money (transaction boundaries, races, idempotency, money arithmetic) and drops any finding that comes without a failure scenario.
- [MoonMind](https://github.com/MoonLadderStudios/MoonMind) - Self-hosted app that orchestrates Codex, Claude Code, and OpenCode through durable Temporal workflows, with a dashboard to inspect progress, logs, and artifacts. <!-- platform: standalone -->
- [mstack](https://github.com/IMisbahk/mstack) - 61 skills, 19 agents and 33 prompts for Claude Code, Cursor, Codex and 16 more coding agents via npx @imisbahk/mstack.
- [mstar-harness](https://github.com/btspoony/mstar-harness) - Multi-agent code harness plugin that routes work through PM, dev, QC, and QA roles with deterministic workflow gates enforced by a TypeScript engine, installable across dsh, omp, OpenCode, Cursor, Kimi Code, ZCode, and Codex.
- [multi](https://github.com/szarkans/multi) - Runs code-review and verification tasks through multiple AI models and consolidates their findings into one report.
- [multi-llm-plugin](https://github.com/beastlabai/multi-llm-plugin) - Plugin that runs plan reviews, task generation, implementation, and code reviews in parallel across multiple LLMs and 19 coding CLIs (Codex, Cursor, Gemini CLI, OpenCode and more), consolidating their feedback.
- [Munim](https://github.com/vishalsg42/munim) - Multi-account MCP server that holds a separate OAuth session per client across 11 providers, forwards each provider's own tools with that client's credentials, and refuses any call that would send one client's credential to another host.
- [mutagate](https://github.com/keyboardsamurai/mutagate) - Mutation-testing hook for Claude Code, Codex, OpenCode, and Pi that mutates the code under each agent-written test and blocks completion until the tests kill at least 80% of the mutants.
- [Mycelium](https://github.com/arjunrajlaboratory/mycelium) - Gives Claude Code and Codex analytical repositories durable memory for decisions, findings, provenance, reusable conventions, and analysis workflows.
- [NeatContext](https://github.com/XTSoftwareLabs/neatcontext-plugins) - Saves the durable knowledge from Claude Code, Codex, GitHub Copilot, Kimi Code, and pi conversations as structured, reusable contexts you can reconnect in later sessions or share with your team.
- [Neo](https://github.com/Parslee-ai/neo) - Code reasoning plugin for Claude Code and Codex that runs multi-agent analysis over relevant repository files and keeps a local semantic memory, promoting a lesson only after its suggestions are verified as accepted in git.
- [Nibbl](https://github.com/nuromirzak/nibbl) - Tamagotchi-style pixel pet for Claude Code that lives in a band above the prompt via function hooks and reacts to tool calls, passing checks, and commits.
- [NixKits](https://github.com/Kihara777/NixKits) - Declarative Nix flake collection that keeps coding-agent packages and NixOS modules updated and reproducible, with maintenance skills covering upstream version checks, NixOS CLI usage, config recovery, and multilingual project docs.
- [NotFair](https://github.com/nowork-studio/notfair-plugin) - Operate Google, Meta, X, LinkedIn, Reddit, and TikTok Ads plus GA4, Search Console, WordPress, and GoHighLevel through one OAuth MCP connection, with open-source SEO, GEO, and content skills for Claude Code, Codex, Cursor, and compatible agents.
- [Obsidian Second Brain](https://github.com/eugeniughelbur/obsidian-second-brain) - Turns any Obsidian vault into an AI-first second brain with 47 slash commands for capture, thinking tools, research, and scheduled maintenance agents across Claude Code, Codex, Gemini CLI, OpenCode, and 4 more platforms.
- [obsidian-wiki](https://github.com/Ar9av/obsidian-wiki) - Builds an Obsidian knowledge vault from docs, URLs, and Claude Code, Codex, Copilot, Hermes, OpenClaw, and Pi session history, then cross-links it and answers questions with citations.
- [oddyssey](https://github.com/using-system/oddyssey) - Observability-Driven Development for coding agents: instrument an application or an AI agent with OpenTelemetry (gen_ai semantic conventions: model, agent, tool and MCP spans, token and latency metrics), observe a run through its metrics, traces, logs and profiles on a local Grafana stack or a remote backend, benchmark it with k6, and verify that a fix landed.
- [Off the Wall](https://github.com/toranalytics/off-the-wall) - Quotes your own past corrections back to Claude Code and Codex, word for word, before each answer; `otw report` shows what you correct most from your local history, and a routing rule asks the orchestrator to name a model for each subagent.
- [Oh My Design](https://github.com/3x-haust/oh-my-design) - Evidence-backed design workflow for Claude Code and Codex with reference research, multi-agent reviews, visual QA, and anti-slop guardrails.
- [omp-rewrite](https://github.com/zPeppOz/omp-rewrite) - Oh My Pi (omp) extension that adds a /rewrite command, which asks clarifying questions about a rough draft prompt in a side turn and puts a thorough rewrite in the composer.
- [omp-sidelight](https://github.com/Mannan-Goyal/omp-sidelight) - Oh My Pi (omp) plugin that turns long agent answers into full-screen documents where you can select any passage and ask about it in a side thread that never enters the conversation.
- [Ontoly](https://github.com/0xsarwagya/ontoly-codex-plugin) - Deterministic Software Graph workflows for Codex: architecture review, dependency analysis, request tracing, configuration analysis, and impact analysis.
- [Open Dynamic Workflows](https://github.com/Suraj1235/open-dynamic-workflows) - Local-first MIT dynamic multi-agent workflows for Codex, OpenCode, Antigravity, Cursor, and VS Code with a daemon, MCP bridge, Codex skills, OpenCode plugin, and bring-your-own-model support.
- [Open PR](https://github.com/TOMOSIA-VIETNAM/open-pr) - AI code review that lands on the pull request itself across GitHub, GitLab, and Bitbucket, learning each repo's conventions to post one review, one fix commit, and in-thread replies from Claude Code, Cursor, Codex, Gemini CLI, or Antigravity.
- [open-plan-annotator](https://github.com/ndom91/open-plan-annotator) - Local plugin that intercepts agent plan mode and opens a browser annotation UI for reviewing and revising plans.
- [openclaw-code-agent](https://github.com/goldmar/openclaw-code-agent) - Run Claude Code, Codex, and OpenCode from OpenClaw chat with delegated plan review before coding, in-thread questions you can answer with buttons or text, and isolated Git worktrees managed through pull requests, merges, and cleanup.
- [openclaw-otel-observability](https://github.com/henrikrexed/openclaw-observability-plugin) - OpenTelemetry observability plugin for OpenClaw AI agents that emits traces, metrics, and logs via OpenLLMetry.
- [openclaw-ruview-presence](https://github.com/DevvGwardo/openclaw-ruview-presence) - OpenClaw plugin that detects user presence via RuView WiFi sensing, queues non-urgent events while away, and delivers a digest on return.
- [OpenCode Orchestrator](https://github.com/agnusdei1207/opencode-orchestrator) - Multi-agent mission control for OpenCode with Commander, Planner, Worker, and Reviewer workflows.
- [OpenCode Power Pack](https://github.com/waybarrios/opencode-power-pack) - Fifty-four portable development and security workflows for Codex, Claude Code, OpenCode, and Pi, with opt-in native sandbox profiles for safer command execution.
- [opencode-9router](https://github.com/vheins/opencode-9router) - OpenCode plugin that registers 9Router as a provider with automatic model discovery and caching.
- [opencode-chromium](https://github.com/Quindart-com/opencode-chromium) - Chromium browser automation extension collection providing an MCP server, OpenCode plugin, browser skill, and SDK with four browser tools.
- [opencode-decision-mode](https://github.com/Hacklone/opencode-decision-mode) - Delegates judgment calls (booleans, choices, scores) from your coding agent to a decision runtime (Jev, gpt-6-luna), so bulk data never scrolls through the controller's context.
- [opencode-failover](https://github.com/bulutmuf/opencode-failover) - OpenCode plugin for automatic API-key failover and rotation across multiple provider keys.
- [opencode-litellm](https://github.com/yuseferi/opencode-litellm) - OpenCode plugin that auto-detects a LiteLLM proxy and dynamically registers its models in the OpenCode picker.
- [opencode-mempalace-persistence](https://github.com/geco/opencode-mempalace-persistence) - OpenCode plugin that archives conversations to local MemPalace memory and recalls past decisions verbatim in later sessions.
- [opencode-models-discovery](https://github.com/yuhp/opencode-models-discovery) - OpenCode plugin that dynamically discovers models from OpenAI-compatible providers and injects them into provider config with filtering and metadata enrichment.
- [opencode-nexus](https://github.com/mohammad154/opencode-nexus) - OpenCode plugin with a fixed three-agent execution workflow, conditional planning advice, fresh impact analysis, deterministic verification, and durable run state.
- [opencode-openai-compact](https://github.com/partment/opencode-openai-compact) - OpenCode plugin that uses OpenAI Responses API native compaction v2 and stores checkpoints in SQLite.
- [opencode-plugin-compat](https://github.com/oakimov/opencode-plugin-compat) - Compatibility bridge that runs unmodified OpenCode plugins on MiMo, Kilo, pi, oh-my-pi, and DeepSeek Harness hosts.
- [opencode-plugin-loop](https://github.com/jkrandom-sudo/opencode-plugin-loop) - OpenCode plugin adding a /loop command that runs prompts on fixed, adaptive, or one-shot schedules per session.
- [opencode-plugin-peers](https://github.com/jkrandom-sudo/opencode-plugin-peers) - OpenCode plugin for cross-session messaging: independent instances on the same machine discover each other and exchange plain-text messages.
- [opencode-see-image](https://github.com/alfaoz/opencode-see-image) - OpenCode plugin that gives non-vision models image and screenshot understanding by routing attachments to a vision-capable model.
- [opencode-skills-collection](https://github.com/FrancoStino/opencode-skills-collection) - OpenCode plugin that bundles 1595+ skills and auto-syncs them locally, loading each on demand via pointer files.
- [opencode-synced](https://github.com/iHildy/opencode-synced) - OpenCode plugin that syncs global configuration and skills across machines via Git, with optional sessions and secrets for private repositories.
- [opencode-toolrouter](https://github.com/Nsilswal/opencode-toolrouter) - OpenCode plugin that uses TypeSafe's Jev to send the model only the MCP tools each request needs, cutting tool-schema tokens per model call by about 92% in a 296-tool benchmark.
- [opencode-weave](https://github.com/weave-io/weave) - OpenCode plugin providing multi-agent orchestration with specialized agents, category task dispatch, and background sub-agent execution.
- [OpenQodex](https://github.com/openqodex/openqodex) - Open source AI code review for coding agents: a separate reviewer process checks each change before git push, with plugins for Claude Code, Codex, and Cursor.
- [OpenSea Skills](https://github.com/ProjectOpenSea/opensea-skill) - Five Agent Skills for OpenSea data, Seaport trading, ERC20 swaps, wallet signing, and ERC-8257 tool development.
- [opus-ollama](https://github.com/rsreeju/opus-ollama) - Claude Code skill where Opus plans and a tool-less Ollama model (local or cloud) writes the code through a path-allowlisted script.
- [Orbi](https://github.com/orbi-build/orbi) - Plugin and agent skills for Claude Code, Codex, Cursor, GitHub Copilot and Pi that draft GitHub Issues with testable acceptance criteria and, in repositories that run the open-source Orbi agent, hand them off to be implemented, tested, reviewed by a separate AI session and merged.
- [Orchestrate Task Force](https://github.com/alexpsz/orchestrate-task-force) - Task orchestration skill for Codex Desktop, Claude Code, and Google Antigravity, with visible task ownership, scoped parallel work, and integrated review.
- [orchflows](https://github.com/DanMcInerney/orchflows) - Use 2 simple skills to build complex, composable workflows for task-specific jobs.
- [Orka](https://github.com/ugorur/orka) - Orchestrates headless coding-agent CLIs (Codex, Grok, Claude Code, Cursor, Gemini, OpenCode, Copilot) as a team in isolated git worktrees, with cross-model review, QA and a scored run ledger.
- [otelyssey](https://github.com/using-system/otelyssey) - Marketplace of OpenTelemetry agent plugins (instrumentation, Collector, backends, observability) for Claude Code, Copilot CLI, Codex, Grok Build and more, run by the repository itself: submit a plugin.json URL, it validates, reviews, lists and follows releases.
- [OutcomeLoop](https://github.com/tinyopsstudio/outcomeloop-build-week) - Outcome-verified Codex runner and plugin that resumes one GPT-5.6 session until an external verifier passes, then seals the evidence in an Ed25519-signed receipt.
- [PageSpeed Optimizer](https://github.com/alexlivre/pagespeed-optimizer-alexlivre) - Optimizes web applications for 100/100 PageSpeed Insights, Core Web Vitals, and Generative Engine Optimization (GEO).
- [PAI](https://github.com/mnott/PAI) - Personal AI infrastructure for Claude Code: persistent memory with hybrid search, session continuity, a knowledge graph, and headless workers on other model providers, delivered as hooks, skills, and an MCP server.
- [patent-lineage](https://github.com/cadeos/patent-lineage) - Claude Code skill that draws how an everyday object evolved: it verifies each ancestor patent on Google Patents, then redraws it as an interactive isometric model on a timeline.
- [pbx-mcp](https://github.com/ictinnovations/pbx-mcp) - MCP server for Asterisk (AMI) and FreeSWITCH (ESL). Inspect channels, SIP registrations, trunks, and dialplan on a live PBX.
- [Penthera](https://github.com/danoszz/penthera) - MCP server: offline, read-only security checks for repositories, dependencies, MCP configuration and agent skills.
- [people-context](https://github.com/JinyangWang27/people-context) - MCP server: local-first server and CLI giving agents durable, privacy-bounded memory about people in a local SQLite database.
- [Personal Data Protection](https://github.com/AltByteSG/personal-data-protection-skill) - Engineer-facing personal-data-protection compliance reference — Singapore PDPA, Thailand PDPA, Indonesia UU PDP, Malaysia PDPA (Act 709 + 2024 Amendments), Philippines DPA — organised by where in the stack each obligation lands, with checklists, breach-response runbook, and a developer-view divergence table across all five.
- [Pharon](https://github.com/getpharon/pharon) - Claude Code plugin that keeps a local inventory of your stack and alerts your team when a compromised package, exploited vulnerability, vendor breach or end-of-life date reaches it.
- [phaseproof](https://github.com/speedsharmaai/phaseproof) - Claude Code plugin that runs work in reviewed phases: a hook keeps code locked until the owner approves a phase, Opus reviewer agents check the docs, screens and diff, and a gate script re-runs the project's checks before the phase closes.
- [Phone a Friend](https://github.com/freibergergarcia/phone-a-friend) - CLI with Claude Code, Codex, OpenCode, and pi plugins that sends prompts and diff-scoped code reviews to Claude, Codex, Gemini, Antigravity, OpenCode, pi, or Ollama for second opinions, with structured review verdicts, resumable sessions, and multi-model team workflows.
- [pi-background-job](https://github.com/GhabiX/pi-background-job) - Pi coding agent extension providing non-blocking background jobs and line-buffered stdout monitors whose exits and matching log lines wake the agent without polling.
- [pi-btw-cached](https://github.com/GhabiX/pi-btw-cached) - Pi coding agent extension adding /btw side questions that reuse the active session's prompt-cache prefix without running tools or modifying conversation history.
- [pi-codex-web-search](https://github.com/devinat1/pi-codex-web-search) - A Pi extension that searches the web through the authenticated Codex CLI.
- [pi-compact-tree](https://github.com/GhabiX/pi-compact-tree) - Pi coding agent TUI extension that folds tool calls into one-line summaries and thinking into titles with a borderless input and companion themes.
- [pi-spinejit](https://github.com/GhabiX/spine-plugin) - Pi coding agent extension for persistent subtask-tree context compilation (@spinejit/pi-spinejit), folding completed subtasks into submitted memories while preserving prefix cache hits.
- [pi-timeout-policy](https://github.com/GhabiX/pi-timeout-policy) - Pi coding agent extension enforcing a unified 60s default and 2h cap foreground timeout policy across bash, grep, and find.
- [piia-engram](https://github.com/Patdolitse/piia-engram) - Local-first personal AI identity and memory layer that shares user-owned preferences, lessons, decisions, playbooks, and project context across MCP-compatible coding tools.
- [Pika](https://github.com/ayushjainr/pikamux) - Enables Codex, Claude Code, and OpenCode agents to discover peers with relevant experience and consult them through private side conversations while their original work continues.
- [Pixel](https://github.com/Pixel-CLI/pixel) - Local, deterministic code index that Claude Code, Codex, Pi, OpenCode and other coding agents query for signatures, callers, impact and Git history instead of reading whole files.
- [Pixel Buddy](https://github.com/SimakovIgor/pixel-buddy) - Claude Code mod: a pixel pet in the footer that grows from your work (answers, passing tests and commits feed it), earns trophies and tells a random fact while Claude thinks, all local with no tokens spent (`/plugin install pixel-buddy --marketplace SimakovIgor/pixel-buddy`).
- [Pixeltable](https://github.com/pixeltable/pixeltable-skill) - Declarative multimodal AI data engine for tables, computed columns, embedding search, agents, and FastAPI services.
- [Planning with Files](https://github.com/OthmanAdi/planning-with-files) - Persistent file-based planning for Claude Code, Codex, and other AI coding agents, preserving task plans, findings, and progress across context loss, crashes, and compaction.
- [Plugin Directory Preflight](https://github.com/gagoar/plugin-directory-preflight) - Run the plugin directory's upload checks locally, read the scan report in a screenful, and pin a stubborn hold with a probe repository.
- [pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) - Open-source library of 1174 plain-markdown agent skills for Claude Code, Codex, Gemini, and Cursor, covering professional and life tasks with built-in quality checks and anti-patterns.
- [Ponder](https://github.com/Quinnod345/ponder) - Coverage-gated, multi-pass deliberative review CLI and skill for Claude Code, Codex, Gemini CLI, Cursor, and OpenClaw where four perspectives argue across passes, retract unverified findings, and block stopping until every unit in scope is graded.
- [Ponytail](https://github.com/DietrichGebert/ponytail) - Guides coding agents toward minimal working solutions through YAGNI, existing code, standard libraries, and native platform features.
- [Portable Agent Layer](https://github.com/kovrichard/portable-agent-layer) - Cross-agent extension collection providing shared memory, skills, hooks and rules for Claude Code, opencode, Cursor, Copilot, Codex and Antigravity CLI.
- [PR Storyteller](./plugins/mturac/pr-storyteller) - PR title + body + test plan from commits and diff vs base branch.
- [Praxis](https://github.com/ouonet/praxis) - Intent-driven workflow skills for coding agents: describe what done looks like, not the steps. Triage-first design keeps token costs low across design, TDD, debug, review, and release.
- [Professor](https://github.com/rezzminator/professor) - LLM-harness fleet framework for Claude Code, Codex, and OpenCode with a Go fleet CLI/TUI, cross-chat messaging, and a discipline layer of agents, commands, and hooks compiled across all three runtimes.
- [Project Autopilot](https://github.com/AlexMi64/codex-project-autopilot) - Turn an idea into a structured project workflow with planning, execution, verification, and handoff.
- [Promptiff](https://github.com/BrantonLiu/promptiff) - Compares AI responses against original user prompts to surface possible omissions and unsourced additions; local CLI and Skill with a comparison canvas.
- [proof-of-done](https://github.com/WST2002/claude-code-skills) - Claude Code plugin that blocks the agent from finishing after code changes until tests, build or lint pass after the last edit, rejecting hidden exit codes, runs that executed 0 tests and flaky pass-after-fail reruns (`/plugin install proof-of-done@claude-code-skills`).
- [Prove-It Mini](https://github.com/OlegTestov/prove-it-mini) - Pytest Stop hook for Claude Code that runs your tests when the agent tries to finish after code changes, hands red results back up to two times, then marks the result "NOT verified"; no model calls, pure Python standard library.
- [pstack for Codex](https://github.com/Aqua-123/pstack-for-codex) - Codex-native engineering workflows derived from pstack, with 45 explicit skills and 23 Poteto Mode playbooks.
- [pstack-claude](https://github.com/michael-denyer/pstack-claude) - Port of Lauren Tan's pstack skill stack for Claude Code, Codex, Pi, GitHub Copilot, and other agent harnesses, where poteto-mode routes each task to a workflow that reproduces, fixes, and verifies the change.
- [Pyrite](https://github.com/pyrite-wiki/pyrite) - MCP server: alpha Knowledge-as-Code for agents and humans, a git-backed, typed Markdown knowledge base with a CLI and web UI.
- [Quality Engineering Skills](https://github.com/RBraga01/Quality-Engineering-Skills) - 22 structured quality engineering skills for automotive and manufacturing: ISO 9001, IATF 16949, AIAG-VDA FMEA, VDA 6.3, PPAP, APQP, SPC, MSA.
- [Quanta Costa](https://github.com/wukonigcom/quanta-costa) - Claude Code plugin that shows your usage limits with a pace forecast, billing period, session cost in tokens and $/€, and whether your plan pays off, right above the prompt.
- [QuietOS](https://github.com/jondean213-pixel/quietos-governor) - MIT-licensed runtime governor for AI agents where the brain proposes and QuietOS disposes: tiered allow/escalate/block decisions, approvals bound to the exact proposed call, cryptographically signed approval replies, and a public red-team proof log, built and red-teamed on a 4GB phone. <!-- platform: standalone -->
- [RAG Reviewer](https://github.com/mimfort/rag_for_git) - Agentic PR review: hybrid RAG + code graph via MCP, review skills for Codex.
- [RagLeap](https://github.com/antonyrag/ragleap-core) - Self-hosted AI employee platform with 46 agents, Graph RAG on Neo4j, BYOK across providers, MIT.
- [ratchet](https://github.com/krishansubudhi/ratchet) - A code-size budget for your repo that only goes down, so coding agents can't grow the code without a human-approved grant.
- [Ratchet Loop](https://github.com/rahilp/Ratchet-Loop) - Claude Code and Codex plugin that holds a coding agent's "done" until tests pass, UI work matches the design, a reviewer model from another company fails to break it, and you sign off.
- [ratification-docket](https://github.com/seevali/claude-skills) - Claude Code skill that gathers the Proposed decisions scattered across dense documents into one plain-language page of decision cards the owner rules on without opening a source file, then writes the rulings back into the records, trackers and ledgers.
- [React Native Developer Skills](https://github.com/Neha/rn-developer-skills) - Vendor-neutral React Native skill collection covering spec authoring, architecture, performance, security, testing, and code review for Codex, Claude, and Cursor.
- [readfirst](https://github.com/jeonghun917/readfirst) - MCP server: hands coding agents each file's rules, risks and checks from a map kept in the repo before they edit it, also as a Claude Code hook, CLI and GitHub Action, and `verify` runs the checks for what a branch changed.
- [Redfox Agent Plugins](https://github.com/redfox-data/redfox-agent-plugins) - Ten cross-platform agent skills (video download, transcripts, image gen, trend search) installable on Claude Code, Codex, Cursor, and Gemini CLI from a single repo.
- [reevesagents](https://github.com/mertkayacs/reevesagents-skill) - Skill and MCP server that let one coding agent start, prompt, read and stop other AI coding CLIs (Claude Code, Codex, Kimi, Qwen, OpenCode), each in its own tmux window, packaged for Claude Code, Codex, Kimi Code and Gemini CLI.
- [Registry Broker](https://github.com/hashgraph-online/registry-broker-codex-plugin) - Delegate tasks to specialist AI agents via the HOL Registry, plan, find, summon, and recover sessions.
- [Rel.AI MCP](https://github.com/Kyne0328/rel-ai-mcp) - Brings Codex-style coding workflows to ChatGPT Web, connecting it to local development workspaces through MCP while using ChatGPT Web quota instead of Codex quota.
- [Releases Index](https://github.com/buildinternet/releases) - Open release-notes registry with MCP and CLI so agents can search and fetch product changelogs.
- [remcycle](https://github.com/lianmatsuo/remcycle) - Garbage collection for Claude Code's memory: a mod that rereads your sessions every day, keeps what you decided, and questions the notes that have gone stale.
- [remembrandt](https://github.com/rishibanota/remembrandt) - Persistent memory for Claude Code, Cursor, and Codex coding agents that preserves decisions, gotchas, and changelogs across sessions.
- [Repo Audit](https://github.com/conorbronsdon/repo-audit) - Agent Skill that checks whether a repository's README matches its code and whether stated rules are actually enforced, with an opt-in open-source launch workflow.
- [ReportCraft MCP](https://github.com/hitarthombre/report-craft-mcp) - MCP server that automates academic and project report generation through screenshots, source code collection, self-contained HTML, and personalized PDF exports.
- [Reviewable HTML Workbench](https://github.com/u-ichi/reviewable-html-workbench) - Generate reviewable HTML documents, serve previews, collect inline review comments, and feed review outcomes back into agent workflows.
- [Rider Skills](https://github.com/JetBrains/rider-skills) - Official JetBrains Rider agent skills that let AI coding agents use the IDE's semantic code understanding, refactoring, debugger, and test tooling in .NET and Unreal Engine projects.
- [River Review](https://github.com/s977043/river-review) - Versioned Skill Registry of code-review skills driven by a perspective-based review agent (code, security, performance, architecture, testing, adversarial) that verifies findings against the diff.
- [RoadmapSmith](https://github.com/PapiScholz/roadmapsmith) - Evidence-backed ROADMAP.md workflows for AI coding agents with validation, sync, and roadmap generation across any tech stack.
- [Rootly MCP Server](https://github.com/rootlyhq/rootly-mcp-server) - Manage and resolve production incidents from MCP-compatible AI assistants through dynamically generated, access-controlled Rootly API tools.
- [RowTrail](https://github.com/adam2go/rowtrail) - Local CLI and MCP server for agents to explore CSV/Parquet with bounded responses, versioned results, and reusable analysis handoffs.
- [RTL Terminal](https://github.com/MohammedSaud404/rtl-terminal) - Claude Code mod that lays out Arabic, Hebrew, Persian, Urdu and other right-to-left text properly in Windows Terminal, the Windows console and VS Code's integrated terminal, with right-aligned paragraphs, bullets on the right, correct brackets and a live preview of RTL input.
- [ru-marketplace-mcp](https://github.com/Vladimir-Human/ru-marketplace-mcp) - Read-only MCP server and 15 Agent Skills for buyer-side product search, cards, seller details, reviews, and cross-marketplace price comparison across 12 Russian and Chinese marketplaces and classifieds (Wildberries, Ozon, Yandex Market, Detsky Mir, Avito, AliExpress, Taobao, Megamarket, Lamoda, DNS, Citilink, and Cian real estate) with no API keys required.
- [Runtype Skills](https://github.com/runtypelabs/skills) - Supercharge your coding agent for AI product development — build, deploy, and operate agents, flows, tools, and surfaces on Runtype's managed edge runtime.
- [Salesforce Compound Engineering](https://github.com/divingsbysangam/salesforce-compound-engineering-plugin) - Salesforce-focused compound engineering plugin for Claude Code, Cursor, Codex, and other AI coding tools, with skills-first workflows, parallel persona dispatch, and Apex/LWC/Flow coverage.
- [sci-brain](https://github.com/QuantumBFS/sci-brain) - Research skills plugin for Claude Code, Codex, OpenCode, and pi that surveys literature into a citable knowledge base, brainstorms research ideas, and drafts papers and slides.
- [sci-paper](https://github.com/skymanbp/sci-paper) - Claude Code plugin for scientific paper writing, source-traced review and de-AI rewriting: 12 skills and 35 tools under one typed standard with non-waivable integrity blockers and explicit measurement states, calibrated on ApJ, MNRAS, PRD and JCAP manuscripts.
- [ScientificFigureLibrary](https://github.com/xuzhougeng/ScientificFigureLibrary) - MCP server: local-first server and skill for importing, reviewing, publishing, and reusing scientific figure templates across projects and hosts.
- [Scoutflo AI Readiness](https://github.com/Scoutflo/ai-readiness) - Claude Code plugin that finds infrastructure and monitoring gaps through read-only checks of cloud, Kubernetes and observability stacks, with local evidence reports and prioritized fixes.
- [Screenpipe MCP](https://github.com/screenpipe/screenpipe) - Gives agents searchable screen-text and audio history through MCP and a local API; source-available under the Screenpipe Commercial License, with configured cloud features able to send context off-device.
- [sdd-kit](https://github.com/timpinard/sdd-kit) - Claude Code plugin for spec-driven development that grills decisions into specs, plans work in vertical slices, builds each task test-first with agents, and gates ADRs, specs, plans and merges on the owner.
- [Sealos](https://github.com/labring/sealos-skills) - Deploy apps to Sealos Cloud from Codex with readiness checks, Dockerfile generation, Compose conversion, image builds, and rollout updates.
- [Second Claude Code](https://github.com/unclejobs-ai/second-claude-code) - Knowledge-work plugin for Claude Code, Codex, and Grok with research, writing, review, and refinement skills and a gated gather, draft, check, and cut workflow.
- [second-brain-starter-kit](https://github.com/tonydzi/second-brain-starter-kit) - A collection of 234 Claude Code skills installable as a plugin marketplace, covering memory, verification gates, retrospectives, and session handoff workflows.
- [Secret Guard](./plugins/mturac/secret-guard) - Pre-commit secret scanner using pattern and entropy detection.
- [security-mcp](https://github.com/pratham-jain33/security-mcp) - Zero-key MCP server: grade any website's security A+ to F, check CVEs against CISA KEV and EPSS, and get MITRE ATT&CK defenses in plain English.
- [semurg-mcp](https://github.com/One-Semurg/semurg-mcp) - MCP server: memory for coding agents that lasts across sessions and is shared by every agent you connect, with answers that cite their source; runs on your own Linux server or Semurg Cloud.
- [SEO Skills AI](https://github.com/seoskillsai/seo-skills-ai) - Universal SEO skill suite and technical audit engine for Claude Code, Cursor, Codex, and other agents, with first-party Python adapters and HOL plugin-scanner CI.
- [Session Flow](https://github.com/leeguooooo/session-flow) - Runs one JSON workflow across separate Claude Code, Codex, Pi and Antigravity sessions, each step in its own native TUI, with parallel steps from a dependency graph and results passed between sessions over open-cross-session. <!-- platform: standalone -->
- [Session Orchestrator](https://github.com/Kanevry/session-orchestrator) - Session orchestration for Claude Code, Codex, and Cursor IDE — structured planning, wave-based execution, VCS integration (GitLab + GitHub), quality gates, and clean session close-out with issue tracking.
- [Session Vault](https://github.com/galeone/session-vault-plugin) - Claude Code plugin that backs up session transcripts to your own server, age-encrypted end to end, and restores them on another machine; autosaves each session when it ends.
- [session-handoff](https://github.com/yuzushi-dev/session-handoff) - Create handoffs and migrate sessions between Claude Code and Codex.
- [Shadowclone](https://github.com/theonly1me/shadowclone) - Turns the engineering preferences you keep repeating into reusable skills and instructions for Claude Code, Codex, Cursor, and Antigravity.
- [Shrike](https://github.com/SumantxD/shrike) - Claude Code plugin for the Shrike desktop app that shows your agent what your web app actually did on each click (the code path, real values, queries and errors), so it fixes from what ran instead of guessing; every code change waits for your approval in Shrike.
- [silica](https://github.com/kiycoh/silica-harness) - Serves an Obsidian vault as the agent's memory over MCP: semantic and literal recall, gated note writing, and hooks that open each session already knowing its vault.
- [Simple Man](https://github.com/Maksim-Burtsev/simple-man) - High-compression communication mode for Codex agents that removes filler while preserving search, validation, and implementation effort.
- [simpleviz](https://github.com/sstoehrm/simpleviz) - Skill teaching agents the simpleviz EDN graph format and CLI so they can author, serve, and compare diagram files.
- [site-risk-check](https://github.com/kobimantzur/agent-skills) - Zero-dependency skill that scans a live URL for the conditions behind accessibility and privacy demand letters — trackers firing before consent, missing policies, and machine-checkable WCAG gaps — mapped to the jurisdictions the site actually sells to.
- [skill-sync-publisher](https://github.com/liuyewang/skill-sync-publisher) - Safely synchronize this Codex skill across public agent-skill registries.
- [SkillForge](https://github.com/gintingism/skillforge) - Universal package manager, security auditor, and context token profiler for portable agent skills. <!-- platform: standalone -->
- [skills](https://github.com/pwguler/skills) - Agent skills against the debt coding agents leave behind: unsettled plans, untested code, and claims nobody checked.
- [skillsaw](https://github.com/stbenjam/skillsaw) - A configurable linter for agent skills, plugins, and AI coding assistant context.
- [Skillstore](https://github.com/aiskillstore/marketplace) - Security-audited Agent Skills marketplace with one-command installation for Claude Code and Codex via the skillstore CLI.
- [SlopBar](https://github.com/thelioo/slopbar) - Windows taskbar widget that shows Claude Code and Codex plan usage, limit resets and alerts, and switches accounts before one runs out.
- [slopless](https://github.com/0xGondarxyz/slopless) - Claude Code plugin that checks social media drafts against 92 AI writing patterns and blocks the post until they are fixed.
- [Smith](https://github.com/aslamdoctor/skills) - Agent skill that runs several coding tasks in parallel from one Herdr pane, each in its own git worktree with a worker agent (Claude Code, Codex, Cursor, OpenCode and others) that stops for your OK at the spec, implementation and PR stages.
- [smt-mcp-server-poc](https://github.com/ab-ten/smt-mcp-server-poc) - Read-only local workspace MCP server PoC for ChatGPT via OpenAI Secure MCP Tunnel, with path/mount containment and `.mcpignore` exposure controls.
- [Solana Finance](https://github.com/quicknode/solana-finance-claude-plugin) - build financial software - order book exchanges, betting markets, AMMs, fundraising projects, betting markets, options trading, etc - on Solana using Anchor, Rust, and Quasar.
- [SOTA Engineering Skills](https://github.com/martinholovsky/SOTA-skills) - Router-mapped library of 40 domain and language skills with BUILD and AUDIT modes, loading only the rules a task needs and ending every rules file in an audit checklist.
- [Spec-Driven Development](https://github.com/Habib0x0/spec-driven-plugin) - Three-phase Requirements → Design → Tasks workflow for Claude Code and Codex — EARS notation acceptance criteria, autonomous execution loop, cross-spec dependencies, and post-implementation acceptance testing.
- [spec-superflow](https://github.com/MageByte-Zero/spec-superflow) - Spec-first workflow with nine skills, user-controlled Quick / Hotfix / Tweak / Full paths, auditable recovery commands, hardened delta-spec sync, and guarded review gates.
- [Spellbook](https://github.com/majiayu000/spellbook) - Cross-runtime library of 108 agent skills installable into Claude Code and Codex via one command.
- [Spellbook Skills](https://github.com/yyykf/spellbook-skills) - Practical Claude Code and Codex skills for worktrees, PR/MR automation, review cleanup, YApi lookup, and Java DDD guidance.
- [sqlite-graph-memory](https://github.com/tonydzi/sqlite-graph-memory) - MCP server: persistent memory for Claude Code, Codex and Cursor over your own markdown notes, with vector retrieval, a hand-curated wikilink graph and cross-encoder rerank in one SQLite file.
- [Squadra](https://github.com/dagoSte/squadra) - Skill and CLI that coordinate Claude Code, Codex and Cursor windows as one team, with a shared task registry, proofs bound to the delivered code, review by a window that did not write it, and a live dashboard.
- [Squaretrue](https://github.com/Yoanns/squaretrue) - Coding-agent workflow for Claude Code and portable Agent Skills covering scoped changes, verification, documentation, and evidence-backed delivery reports.
- [squidward](https://github.com/keshavbiswa/squidward) - Claude Code plugin that does the work correctly but delivers every sentence sarcastically, with mild, rowdy, and savage levels and a one-line roast code review.
- [ssot-check](https://github.com/conorbronsdon/ssot-check) - Agent Skill and dependency-free Python CLI that discovers repeated facts in documentation and checks declared copies against canonical values.
- [Standup Generator](./plugins/mturac/standup-gen) - Daily standup notes from git activity across repos.
- [Stark](https://github.com/f0d010c/stark) - UI/UX design plugin for AI coding agents with product-flow routing, platform-native interface guidance, asset planning, and shipped-reference analysis before code.
- [STE-Pro Max](https://github.com/shyamsridhar123/STE-Pro-Max) - Simplified Technical English-inspired writing, interactive visual explanations, and evidence-linked storytelling for Claude Code, Codex, and GitHub Copilot CLI.
- [Stock Alarm](https://github.com/shawn14/claude-stock-alarm) - Claude Code plugin that docks a live stock watchlist above the prompt and sets local price alerts like `/sa alert NVDA above 250`, free and using zero Claude tokens.
- [Stvena](https://github.com/nccapo/stvena) - Terminal workspace for running Codex or Claude Code beside live diffs, full-file review, checks, staging, and precise code feedback.
- [StyleSeed](https://github.com/bitjaru/styleseed) - Compiles your project's design decisions into a lock file, then enforces them on Claude Code, Codex, and Cursor output with code and rendered-pixel gates so screens stay consistent across sessions.
- [subagent-tuner](https://github.com/Kruhlikau/subagent-tuner) - Claude Code mod that sets the model and reasoning effort of every subagent, with a Manual/Auto band, a pick pane and a saved default that overrides the model the agent asked for.
- [Suede Creator Skills](https://github.com/JasonColapietro/suede-creator-skills) - An open-source Agent Skills pack for Claude Code and Codex covering multi-agent workflows, code review, design, copy, SEO, app shipping, creator-rights workflows, and local read-only MCP discovery.
- [supabase-stripe-checks](https://github.com/edtrackai/supabase-stripe-checks) - Read-only Claude Code plugin that checks Next.js apps for Supabase row-level security gaps in migrations and Stripe webhook handlers that skip signature verification.
- [Super Jev](https://github.com/Kevthetech143/super-jev) - One judge between your agent and your data: finds the right skill and file, checks claims, gates actions, and remembers only the answers you approve.
- [super-pm](https://github.com/konglong87/superPM) - Product management skill pack with 50 core skills and 6 workflows covering demand research, PRD writing, growth analysis, product strategy, and launch planning.
- [super-token-saver](https://github.com/ww-w-ai/super-token-saver) - Cuts Claude Code and Codex token spend with prompt-cache expiry warnings, zero-cost session restore after compaction, and per-model usage and cost reports.
- [Supergraph](https://github.com/datit309/supergraph) - Engineering workflow system for AI coding agents that enforces planning, TDD, verification, review, and architecture-aware decisions with local codebase graph intelligence across Claude Code, Codex CLI, Antigravity, and OpenCode,..
- [Superintelligent UI](https://github.com/levfo/superintelligent-ui) - Claude Code plugin that answers questions with small interactive pages instead of text walls: step-through diagrams, calculators with editable assumptions, filterable grids, and working tools.
- [superlite](https://github.com/iha2/superlite) - Claude Code plugin of build lifecycle skills that plan work, run parallel subagent waves, and drive TDD, debugging, and branch finishing.
- [Superloopy](https://github.com/beefiker/superloopy) - Evidence-gated Codex loop harness with specialist skills, including near-pixel authorized website cloning backed by screenshots, assets, build output, and visual QA.
- [Supermod ClaudeCode](https://github.com/nayde8824/supermod-claudecode) - Claude Code mod that adds workbranches, trial copies of your project you can save, bring into main or throw away with one click, plus a usage bar for context, rate limits, cost and tokens.
- [Superpipelines](https://github.com/gustavo-meilus/superpipelines) - Design and run write/review-isolated multi-agent AI pipelines across Codex, Claude Code, OpenCode, Cursor, Windsurf, and Cline.
- [swarmtier](https://github.com/guilhermevargas51/swarmtier) - Claude Code plugin that routes each subagent to the cheapest model that gets it right, with a hook that requires an explicit effort level, cold-cache warnings, a delegation ledger, and a lesson engine that injects past mistakes into the next prompt.
- [synthesis-skills](https://github.com/synthesisengineering/synthesis-skills) - Engineering workflow skills (planning, review, rituals, fleet co-op) for Claude Code, Codex, and Muse, shipped through a gated cross-client release train.
- [tailtest](https://github.com/avansaber/tailtest-codex) - Hook-powered test generation -- detects files changed during an agent turn and instructs Codex to write and run tests automatically. Zero config, 8 languages.
- [Tandem Workflow Architect](https://github.com/frumu-ai/tandem-codex-plugin) - Plan Tandem workflows in Codex, then validate, preview, and run them through the governed Tandem engine.
- [Tartiner Labs](https://github.com/tartinerlabs/skills) - Agent skills for git workflows, GitHub automation, security audits, code refactoring, and project tooling.
- [Task Lantern](https://github.com/paranjaymundra/task-lantern) - Offline dashboard that collects progress published by Claude Code and Codex threads across projects into one local HTML workspace, showing the current step, decisions needed, blockers, and recent files.
- [TaskDock](https://github.com/m1nga/taskdock) - Resume agent tasks from current deliverables and decisions, with portable folders, link repair, and reversible file organization.
- [taskflow](https://github.com/heggria/taskflow) - Declarative, verifiable DAG orchestration for Grok Build subagents — fan-out, gates, loops, tournaments, approvals, and resumable runs via MCP tools, with intermediate transcripts kept out of context.
- [Team Skills Platform](https://github.com/Colin4k1024/tsp) - Role-based team delivery framework — Tech Lead-orchestrated 8-role system with 195+ skills, 27 specialist agents, 80+ commands, hooks, and ECC harness for Claude Code, Codex, and OpenCode.
- [telepathy](https://github.com/Winterrks/telepathy) - Lets coding-agent sessions on one machine (Claude Code, Codex, OpenCode, Gemini CLI, Copilot CLI, Cursor, Grok, Devin, Antigravity, Kimi Code, Qwen Code, Kilo Code) find and message each other through the same three MCP tools, starting a turn in an idle session where the agent allows it, with no network calls or telemetry.
- [TermaGITchi](https://github.com/TevvvB/termagitchi) - Stable per-worktree identity for parallel Claude Code, Codex, and tmux sessions; mood reads repository hygiene, not what the agent is doing.
- [termkit](https://github.com/tirupathipodugu/termkit) - Claude Code plugin marketplace of terminal tools, including a Sessions pane that shows every open Claude Code window as needs-you, working or done from Claude Code hooks, switches to its Windows Terminal tab on click, and finds closed sessions by meaning to resume them in a new tab.
- [Test Gap](./plugins/mturac/test-gap) - Find lines in your diff lacking test coverage (Cobertura, lcov, coverage.json).
- [ThumbGate](https://github.com/IgorGanapolsky/ThumbGate) - Pre-action infrastructure firewall for AI coding agents: feedback becomes lessons and prevention rules enforced by PreToolUse hooks across Claude Code, Codex, Gemini, and MCP.
- [Tibo Rush](https://github.com/happyfeetw/tibo-rush) - Oh My Pi (omp) and Pi extension that switches every connected session's model, thinking level and service tier with one `/tibo-rush` command, and restores each session's original setup on `off`.
- [time-blame](https://github.com/karanb192/time-blame) - Claude Code mod that splits each turn's time into Claude, the tools it ran (named by command, such as npm test) and the user waiting on a permission dialog, on one line under the answer, with a /blame panel for the session.
- [tmux-agentic-plugin](https://github.com/Abstrucked/tmux-agentic-plugin) - tmux status-bar strip and picker showing which Claude Code, Codex and OpenCode agents are working, blocked or ready, including on other machines over ssh and Tailscale, with desktop notifications.
- [TODO Harvest](./plugins/mturac/todo-harvest) - TODO/FIXME/HACK scan with `git blame` author + age.
- [token-bar](https://github.com/santosli/claude-mods) - Claude Code mod that shows context use, session and weekly quota with reset countdowns, and today's token spend in a band above the prompt, in the terminal and the desktop app.
- [token-optimizer](https://github.com/ooples/token-optimizer-mcp) - Spend less context and keep the conclusions across 16 coding clients including Claude Code, Codex, Gemini CLI, Cursor, and Copilot — diff-only re-reads, paths-only search, out-of-context stashing, and a local ledger that measures each tool's actual return.
- [TokenGuard MCP](https://github.com/augustfu-droid/tokenguard-mcp) - MCP server: Zero-dependency local token budgeter, AST skeleton context packer, and SARIF 2.1.0 secret-leak guard for coding agents.
- [tonone](https://github.com/tonone-ai/tonone) - Claude Code plugin where /apex-plan scopes an engineering build into depth tiers with specialists and token costs, then runs the one you pick, backed by 140 specialist agents that scope, build, audit, and document work.
- [Tool Advisor](https://github.com/dragon1086/claude-skills) - Read-only meta-skill that scans your MCP servers, skills, plugins, and CLI tools, then suggests up to three ranked approaches (Methodical / Fast / Deep) with a copy-paste Quick Action table.
- [trace-mcp](https://github.com/nikolai-vysotskyi/trace-mcp) - Precomputed code-intelligence graph served over MCP — symbol search, call graphs, change impact, and test mapping as structured answers instead of whole-file reads.
- [traceway](https://github.com/tracewayapp/traceway) - Agent skills that instrument repositories with Traceway OpenTelemetry monitoring and query production exceptions, logs, endpoints, and metrics.
- [Tree Ring Memory](https://github.com/TerminallyLazy/tree-ring-memory-codex-plugin) - Local-first memory lifecycle guidance for Codex agents with recall, evidence-backed lessons, privacy-safe memory capture, audit, consolidation, and explicit forgetting.
- [triad](https://github.com/rishabh1S/triad) - Claude Code plugin that splits a task between a read-only Planner, an Implementer and an independent Reviewer that sees only the approved plan and the diff, then offers to commit just the task's files.
- [trigger-tree](https://github.com/Hedde/trigger_tree) - Local documentation telemetry for Claude Code and Codex: see which docs your agent actually reads, gate discoverability in CI, and measure instruction adherence.
- [truce](https://github.com/danielrispler/skill-truce) - Claude Code plugin that notices when two active skills give contradicting rules and injects a short Bridge you approve, so neither skill silently overrides the other and neither skill file is edited.
- [UIZZE](https://github.com/uizze/uizze) - Free MIT anti-ui-slop Skill with a product-specific design contract, required UI states, and a hard finish gate; full UIZZE adds live reference search, validation, and audits across 800,000+ real web and iOS screens through its authenticated MCP server at https://uizze.com/mcp.
- [Ultra Mod](https://github.com/mertkayacs/ultramod) - All-in-one mod pack for Claude Code: a usage limits and context HUD, a guard with undo for rm -rf and git reset --hard, .env and secret protection, and a receipt for every turn.
- [Ultralytics Agent Skills](https://github.com/ultralytics/skills) - Agent skills for the Ultralytics YOLO computer vision lifecycle: datasets, training, tuning, inference, tracking, and export.
- [Unforgit](https://github.com/MiguelMedeiros/unforgit-codex-plugin) - Git-backed repository memory for Codex and other coding agents via MCP, with durable local knowledge for decisions, conventions, gotchas, and playbooks.
- [Unity Agent Workflows](https://github.com/AUN-PN/unity-agent-workflows) - Codex plugin and skill for Unity 2D agents that enforces "No proof, no edit" workflows with runtime-owner proof, Teach structure maps, and validation gates.
- [Universal Design Principles](https://github.com/HDeibler/universal-design-principles) - Cross-agent UX and product-design marketplace with a root Codex collection plugin, five focused plugin bundles, and 137 Agent Skills for design review, accessibility, layout, interaction, cognition, and product polish.
- [universal-modder](https://github.com/rehan-remade/universal-modder) - Agent Skills, a CLI and a shared knowledge base that let Claude Code, Codex, Cursor, Gemini CLI, Copilot and OpenCode mod PC games you own: engine recon, reverse engineering, fal-generated art and sound, testing in the running game, and showcase videos.
- [universalMods](https://github.com/samridh3215/universalMods) - Web floor for running and steering teams of Codex or Claude Code agents in live terminals, with Claude-Code-style hot-reloading mods for views, guards, agent tools and workflows.
- [unmistakable](https://github.com/gagoar/unmistakable) - Skill that rewrites tool descriptions, error messages and agent instructions so an AI agent cannot misread them, with a dependency-free TypeScript linter that checks the result.
- [unslop](https://github.com/avivgerz-hue/unslop) - MCP server: UI and CSS design linter with 72 rules and 4 tools that audits AI-generated front-end code and generates refactor plans.
- [Usage Monitor](https://github.com/Errr0rr404/usage-monitor) - Floating desktop meter that shows remaining Grok, MiniMax, Codex, Claude, Cursor, Copilot, and Gemini usage and keeps each session on this computer.
- [ux-audit-skill](https://github.com/andhubanov/ux-audit-skill) - Claude skill that audits UX from a screenshot, URL or Figma link and returns a verdict, the top fixes and findings ranked blocker to polish.
- [Vanguard Frontier Agentic](https://github.com/VincentChuWaiChow/vanguard-frontier-agentic) - Multi-harness marketplace of skills, specialist agents, rules, and MCP references for guarded cloud, platform, compliance, and business workflows.
- [VASTlint](https://github.com/aleksUIX/vastlint) - Validate VAST, VMAP, and DAAST ad tags against IAB Tech Lab specs via Gemini CLI, Claude Code, and a hosted MCP server.
- [Velith](https://github.com/epicsagas/Velith) - AI-native publishing system with a 6-phase pipeline from ideation to EPUB/PDF across 8 genres.
- [VeriPower](https://github.com/chipweaver/veripower) - Give your coding agent a spiral workflow for chip front-end design and verification.
- [Vesalius](https://github.com/haplollc/Vesalius) - MCP server: on-device code graph for querying a repository's symbols, references and dependencies, with a CLI, Mac app and VS Code extension.
- [Vibe Prospecting](https://github.com/explorium-ai/vibeprospecting-plugin) - Live B2B company and contact intelligence for building lead lists, researching prospects, enriching contacts, and personalizing outreach.
- [vibe-shield](https://github.com/avivgerz-hue/vibe-shield) - MCP server: Static security scanner with 92 rules for AI-generated TypeScript, Next.js and Supabase apps, including MCP and SKILL.md file checks.
- [vibekit](https://github.com/rizukirr/vibekit) - Evidence-based guardrail pipeline for vibe coding: brainstorm, plan, one fresh agent per task, verify, across Claude Code, Codex, opencode, and Antigravity.
- [VibePortrait](https://github.com/dadwadw233/VibePortrait) - Developer personality portrait generator — analyzes AI conversation history to produce MBTI type (16 color themes), capability radar, developer rating, 3-dimension famous match, and a persona skill that lets any AI "think like you".
- [VibeRaven](https://github.com/ohad6k/VibeRaven) - Skill pack and plugin that give coding agents architecture, provider and release context, with repository check-and-fix workflows for Vercel and Supabase apps.
- [VillageSQL Skills](https://github.com/villagesql/villagesql-skills) - Skills for VillageSQL including building extensions from scratch and porting PostgreSQL extensions to VillageSQL.
- [virtual-team](https://github.com/ovargas/virtual-team) - Claude Code and Codex plugin providing slash commands, skills, agents, and hooks that run a TDD feature pipeline from spec to shipping.
- [Waggle](https://github.com/Abhigyan-Shekhar/Waggle-mcp) - Persistent graph-backed conversational memory for Codex that recalls project decisions, constraints, preferences, and outcomes across sessions.
- [web-ai-agent-skills](https://github.com/webmaxru/web-ai-agent-skills) - Agent skills that guide coding agents through integrating browser Web AI APIs: Prompt API, Translator, Language Detector, Proofreader, WebMCP, and WebNN.
- [web-mcp](https://github.com/amitnarw/web-mcp) - Local Chromium browser control for AI agents to automate websites, test UI, fill forms, navigate pages, and capture screenshots.
- [WebLatexMCP](https://github.com/elias-ramzi/WebLatexMCP) - MCP server plus bundled skills for editing, compiling, and committing LaTeX in git-hosted projects like Overleaf.
- [What's Agent Doing](https://github.com/tzafrir/whats-agent-doing) - Claude Code mod that says in plain English what each step is for, with a timer, plus a live row per background agent.
- [whip-it](https://github.com/awill1988/whip-it) - Local delegation guardrail for Claude Code, Codex, and Antigravity that enforces subagent limits and redirects agents to continue directly, with native plugins for macOS, Linux, and Windows.
- [Windrunner](https://github.com/shzlw/windrunner) - Self-hosted project workspace with Spring AI, MCP, CLI, and multi-provider AI integrations.
- [Wingman](https://github.com/lsshym/wingman.ai) - Cross-platform AI coding-agent plugin for repo-local project memory, data-contract checks, and project-map discovery before agents edit code.
- [Workflow Kit](https://github.com/Le-Xuan-Thang/workflow-kit) - Full product lifecycle plugin for Claude Code, Codex CLI, and OpenCode: define Vision/Mission/Core → generate workplan → execute with mandatory cross-provider reviewer agents → synthesize deliverables → maintain, with parallel task execution, crash recovery, and AgentOps metrics.
- [WorkFlowX](https://github.com/TreeX-X/WorkFlowX) - Multi-agent orchestration plugin for Claude Code and Codex that structures planning, coding, and independent evaluation of development tasks.
- [Writer's Loop](https://github.com/xxsang/writers-loop) - Structured AI writing workflow for planning, critique, revision, translation, style distillation, and opt-in local preference learning.
- [xcode-mods](https://github.com/artemnovichkov/xcode-mods) - Claude Code plugin that brings Xcode build, run, tests, console and SwiftUI previews into live panes over the headless Xcode MCP server.
- [YYLO](https://github.com/yylo-dev/yylo) - Command-line orchestrator for coding agents that creates a dedicated branch/worktree per task, delegates to Pi and Codex subagents, and enforces typed task, validation, merge, and release-readiness boundaries with receipt-backed repository changes.
- [Zagrosi Forge](https://github.com/zagrosi-code/zagrosi-forge) - Decompose broad project briefs into researched plans and implement sectioned work with TDD, quality gates, and traceability.
- [zui](https://github.com/easysoft/zui) - Codex skills that integrate the ZUI 3 web UI framework into existing projects and generate standalone ZUI-powered pages from plain briefs.

### Tools & Integrations

- [10ML Perfume Finder](https://github.com/10ml-com/perfume-finder-mcp) - MCP server: the 10ML Fragrance Index for AI assistants, with perfume notes, accords, families, similar scents and expert guides; free, no API key.
- [5dive](https://github.com/5dive-ai/5dive) - Self-hosted AI team: Claude Code, Codex and other CLI agents run as services on your own Linux server, share tasks and check each other's work. <!-- platform: standalone -->
- [A1 Gallery](https://github.com/a1-gallery/a1-mcp) - Search a hand-picked gallery of real live websites by style, font, colour and section, and read the type sizes, spacing and palette measured off each page, through A1's hosted MCP server with free-account OAuth sign-in.
- [actual-budget-mcp](https://github.com/henfrydls/actual-budget-mcp) - MCP server: ask your Actual Budget where the money went, and record transactions, transfers and budget moves from any MCP client, with duplicate checks before anything is written.
- [adsctl](https://github.com/imrenagicom/adsctl) - Plugin bundling three agent skills that drive a CLI for auditing, monitoring, and managing Meta ad campaigns with explicit account scope.
- [affine-mcp-server](https://github.com/DAWNCR0W/affine-mcp-server) - MCP server exposing AFFiNE workspaces, documents, and databases to AI clients over stdio or HTTP.
- [Agent Face](https://github.com/ericphamhoangdev/agent-face-skills) - Agent skills that give a coding agent a small always-on-top desktop face showing its state (working, thinking, happy, stuck) with captions and lip-synced voice clips.
- [Agent Message Queue](https://github.com/avivsinai/agent-message-queue) - File-based inter-agent messaging with co-op mode, cross-project federation, and orchestrator integrations.
- [Agent QA](https://github.com/vostride/agent-qa) - MCP server and Agent Skills for authoring, running, and triaging natural-language web and mobile tests with reusable execution memory.
- [Agent Vision](https://github.com/zfifteen/agent-vision) - macOS-only local camera plugin for explicit snapshots, streaming controls, and file-backed image input.
- [agent-assh](https://github.com/izzzzzi/agent-assh) - SSH workflow CLI and agent skill that runs remote commands in persistent tmux sessions and returns paginated JSON output to keep agent context small.
- [agent-dead-man-switch](https://github.com/manteclaw/agent-dead-man-switch) - Heartbeat dead man's switch for autonomous agents that sweeps hot-wallet ETH to your cold wallet if the heartbeat goes stale (unaudited — read before you arm). <!-- platform: standalone -->
- [Agent402](https://github.com/MikeyPetrillo/Agent402) - Open-source MCP server and x402 seller: 500+ tools for web search, rendering, PDFs, OCR, market and SEC data, paid per call in USDC or free via proof-of-work, no account or API key.
- [AgentAlarm](https://github.com/achubnet/agentalarm-plugins) - Claude Code and Cursor plugins plus an npm CLI whose hooks alert your iPhone when an agent finishes or needs a decision, with a remote OAuth MCP server for reminders and urgent alerts that ring like an alarm clock.
- [AgentBadge MCP](https://github.com/spreadzp/agentbadge-mcp) - Verify agents, check trust scores, and pay for services with x402 — ERC-8004 identity on Arc via MCP.
- [AgentCall](https://github.com/pattern-ai-labs/agentcall) - Lets Claude Code, Codex, Cursor, Gemini CLI, and 30+ other agents join Google Meet, Zoom, or Microsoft Teams as a speaking, listening, presenting participant with text-to-speech, live transcripts, screenshare, and an avatar camera feed.
- [AgentDocStore](https://github.com/koushikginjupally/agentdocstore) - Self-hostable, offline-first versioned document store with a web UI, REST API, and a 16-tool stdio MCP server that catches secrets before they are saved.
- [Agentgram](https://github.com/jerryfane/agentgram) - Send Telegram messages, files, and forwarded inbox imports from Codex and local AI agents through a Telegram bot token and chat id.
- [AgentGuards](https://github.com/alelaguard/agentguards-plugins) - LLM security guardrails for Codex with enforcing hooks and MCP tools: jailbreak and prompt-injection detection, web-content scanning, data-exfiltration blocking, and destructive-command authorization.
- [agentic-finance-graph-mcp](https://github.com/AgenticFinanceGraph/agentic-finance-graph-mcp) - Read-only MCP server and CLI for Agentic Finance Graph, the independent ledger of machine money: which AI agents on Base actually pay, what they really spend, ranks, detections and metric history, free with no API key.
- [agentic-seo](https://github.com/dalroot/agentic-seo) - SEO skill collection for AI coding assistants with 16 sub-skills, 10 specialist agents, and 89 evidence-collection scripts.
- [Agentik](https://github.com/agent-tool-router/agentik) - MCP server: one connection that lets Claude, ChatGPT, Codex and Cursor find, price and call 3,500+ paid data, search and media tools from 165 providers, each call at the provider's price from one prepaid balance; the hosted service is closed source and the Claude Code plugin, CLI and TypeScript SDK in this repo are MIT.
- [agentmailkit](https://github.com/ariaxhan/agentmailkit) - MCP server for scheduled LLM-written email digests from RSS, web and local sources: tools list_jobs/run_job/preview_job/list_plugins, local-first, run_job dry-run by default; `pip install "agentmailkit[mcp]"` then `agentmailkit mcp`.
- [Agentry](https://github.com/dortort/agentry) - Playwright-style end-to-end testing CLI for AI coding agents (Claude Code, Codex, Gemini, Antigravity), MCP servers, and skills with deterministic CI transcript replay. <!-- platform: standalone -->
- [AgentWeb](https://github.com/AgentWeb-Labs/agentweb-mcp) - MCP server: lets any agent act on real signed-in sites through typed, verified actions.
- [aginxbrowser](https://github.com/yinnho/aginxbrowser) - Rust MCP server and HTTP service that lets agents fetch JS-rendered or protected pages as clean markdown, meta-search 14 engines, screenshot, and run persistent logged-in sessions — each session exposes a live view URL so a human can watch and take over with the mouse.
- [agy-powerline](https://github.com/wassim-azi/agy-powerline) - Fast, configurable statusline for Google Antigravity CLI (agy) with live Gemini 5h/7d quota meters, pace markers, context usage, and interactive TUI configurator. <!-- platform: standalone -->
- [AI Command Center](https://github.com/Hredo/ai-command-center) - Local-first Windows, macOS and Linux command center for Claude Code, Codex, OpenCode, Aider, Gemini CLI, Ollama and 8,000+ API models, with live cost and token analytics (even for Claude Code sessions in other terminals), a side-by-side Arena, real terminals and git per project.
- [AI Science Tracker](https://github.com/marcello-pichini/ai-science-tracker-plugin) - MCP server: read-only, no-auth access over Streamable HTTP to an open catalog of AI-enabled scientific discoveries with original sources and evidence levels, open research problems, and a vulnerability dataset.
- [AI-FluxMux](https://github.com/ArchPrime/AI-FluxMux) - Windows desktop router for OpenAI-compatible clients with local and cloud models, per-profile routing, model variants and usage telemetry; source is available under the PolyForm Noncommercial license. <!-- platform: standalone -->
- [ai-memory-skill](https://github.com/syedair/ai-memory-skill) - Persistent memory skill for Claude Code and Kiro that auto-loads markdown context and runs a consolidation pass (`npx ai-memory-skill`).
- [Aient](https://github.com/aient-ai/aient-codex-plugin) - AI operations plugin for Codex that connects production telemetry, problem lifecycle context, and remediation workflows through Aient's MCP server.
- [Akii: SEO & AI Search Optimizer](https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer) - Free Claude Code plugin that audits sites, checks links, plans content and creates JSON-LD.
- [Allscreenshots](https://github.com/allscreenshots/allscreenshots-plugin) - MCP server: capture website screenshots with viewport sizing, full-page capture, dark mode, and ad or cookie banner blocking.
- [Almighty 3D](https://github.com/founden-bot/almighty-3d-mcp) - MCP server and Agent Skill: keyless remote Streamable HTTP server for 3D game asset pipelines (GLB, FBX, USDZ, VRM, Mixamo), Godot/Unity/Unreal/Babylon.js/three.js animation import code, and Studio prompt preparation.
- [Anode](https://github.com/skulitom/Anode) - Claude Code plugin for a hidden background Windows desktop for agents: GUI automation, UI Automation, screenshots and app testing without taking over your mouse.
- [Antigravity 2.0](https://github.com/comprono/antigravity-2-codex-plugin) - Local Codex bridge for Antigravity desktop with setup checks, model limit summaries, DevTools UI automation, and safe project/chat handoff.
- [antigravity-desktop-live-quota-mcp](https://github.com/Mefamex/antigravity-desktop-live-quota-mcp) - MCP server: inject a persistent live quota and countdown badge directly into the Google Antigravity Desktop title bar via CDP with zero external dependencies.
- [antigravity-zh-cn](https://github.com/yuanwansi/antigravity-zh-cn) - Zero-dependency Simplified Chinese localization engine and companion plugin for Google Antigravity Desktop with native menu patching, live language toggle, and lossless SHA-256 restore. <!-- platform: standalone -->
- [AnyCap](https://github.com/anycap-ai/anycap) - Multimodal media generation, analysis, live web research, file sharing, and page publishing through one CLI, Agent Skill, and local MCP server.
- [anymd](https://github.com/SylphxAI/anymd) - Local MCP server and CLI that converts PDF, Office, EPUB, HTML, image, audio and video files into clean Markdown for agents.
- [Anywhere](https://github.com/raph559/anywhere) - Self-hosted web app to start, open and stop Claude Code Remote Control sessions on your own Linux, WSL and Windows machines from your phone: pick a device, pick a folder, tap Start.
- [Apple Productivity](https://github.com/matk0shub/apple-productivity-mcp) - Local Apple Calendar and Reminders tooling for macOS with Codex plugin adapters.
- [Arize Skills](https://github.com/Arize-ai/arize-skills) - A collection of agent skills for adding Arize observability and managing tracing, datasets, experiments, and prompt workflows via the Arize ax CLI.
- [ArtifactKit](https://github.com/lefthookhq/artifactkit) - MCP server: publish, version, and share HTML artifacts across agents and teammates from a self-hosted workspace or ArtifactKit Cloud over OAuth.
- [AssetFeed](https://github.com/assetfeed/claude-plugins) - Claude Code plugin with skills that check English text for AI-written content and read text from images with OCR, plus the AssetFeed MCP server; needs an AssetFeed API key.
- [AssetFeed MCP](https://github.com/assetfeed/assetfeed-mcp) - MCP server: mention counts, trends and events for crypto, stocks, ETFs, forex and commodities, plus AI text detection, with OAuth or API key sign-in; tool calls use AssetFeed credits.
- [Atom](https://github.com/Arnav8452/atom) - Pixel mascot plugin for Google Antigravity's app and agy CLI that reacts to agent activity through lifecycle hooks and a status line.
- [Auten](https://github.com/auten-ai/auten-mcp) - MCP server: gives Claude Code, Codex, Cursor or any MCP client hands on a real screen, your computer (Mac, Windows, Linux) and your Android phone (beta), clicking, typing and reading even in apps with no API, and replays learned tasks without a model call.
- [authority.md](https://github.com/gareth-hoyle/authority-md-plugin) - MCP server: search 640+ thinking frameworks drawn from notable thinkers' documented work, plus task Tools and Playbooks, from any MCP client, with a framework-finder skill and a free Sherlock Holmes deduction skill.
- [AutoCAD Tianzheng Tools](https://github.com/summer521521/AutoCAD_Tianzheng_plugin) - Connects Codex to AutoCAD and Tianzheng HVAC through a local MCP server for DWG-aware HVAC drawing inspection and workflow automation.
- [aw1-breaker](https://github.com/MvikManners/aw1-circuit-breaker) - Deterministic out-of-band execution circuit breaker and AST safety proxy for autonomous AI agent tool calls.
- [axiocairn-mcp](https://github.com/cplj/axiocairn-mcp) - MCP server: portfolio risk checks for AI assistants, covering holdings concentration, SPY beta, what-if scenarios, cost and capacity estimates, and published research retrieval.
- [AxonFlow](https://github.com/getaxonflow/axonflow-codex-plugin) - Runtime governance for Codex with policy enforcement on terminal commands, advisory checks for non-terminal tools via skills, PII/secret detection, and compliance-grade audit trails. Self-hosted via Docker.
- [Azure Cosmos DB Agent Kit](https://github.com/AzureCosmosDB/cosmosdb-agent-kit) - Azure Cosmos DB best-practice skills and MCP tooling for Codex, Claude Code, Cursor, Gemini CLI, Grok Build, Kimi Code, GitHub Copilot, and other Agent Skills-compatible assistants.
- [B2B Market Intel MCP](https://github.com/truonggiang0111/b2b-market-intel-mcp) - MCP server: zero-dependency stdio server with three zero-key tools (Google News URL decoding, UK government tenders, and ClinicalTrials biotech sponsor leads) plus five Apify batch tools for RAG article extraction, app review churn, UK/AU direct jobs, and Google Ads intelligence.
- [Backlot](https://github.com/brekkylab/backlot) - Local emulator for Slack, Gmail, Google Drive, GitHub, Jira, Notion, S3 and other enterprise SaaS APIs, reproducing their response shapes, pagination, auth and per-document ACLs over a corpus you supply, so agents and RAG pipelines can be tested with no vendor account; `backlot mcp` serves every source as MCP tools.
- [bagel](https://github.com/Extelligence-ai/bagel) - MCP server: Query robotics, drone, and IoT logs in natural language and build auditable data-reduction pipelines with companion agent skills.
- [Banter](https://github.com/arvindvenkataramani/banter) - Self-hosted voice interface for OpenClaw and Deepseek-harness, adaptable to other agent harnesses, running in the browser on desktop or phone, open-source under Apache-2.0. <!-- platform: standalone -->
- [BatchData](https://github.com/batchdataco/batchdata-mcp-server) - MCP server: hosted U.S. real estate data for AI agents, covering property lookup and search, comparables, skip tracing, DNC/TCPA phone checks and address verification across 169 million+ parcels, with a Claude Code plugin and Agent Skills; requires a BatchData account.
- [Bestax](https://github.com/allxsmith/bestax-skills) - Agent Skills and a local MCP server for building React apps with Bestax on Bulma v1, covering forms, layouts, theming, icons, CSS size, and migration from older Bulma libraries.
- [Bilinc](https://github.com/ReARCLabs/bilinc) - Persistent memory for AI agents over MCP: commit, recall, revise, snapshot and roll back agent state with provenance, shared across Claude Code, Claude Desktop and other MCP clients.
- [Bilinc](https://github.com/atakanelik34/bilinc) - Persistent memory for AI agents over MCP: commit, recall, revise, snapshot and roll back agent state with provenance.
- [BinaSmart MCP](https://github.com/akembalo-svg/binasmart-mcp) - MCP server: BinaSmart (bina.et) for AI assistants in Ethiopia, with fixed-price Addis Ababa ride quotes, jobs, tenders, hotels, health facilities and Amharic news.
- [Bitbucket CLI](https://github.com/avivsinai/bitbucket-cli) - Manage Bitbucket repos, PRs, branches, issues, webhooks, and pipelines for Data Center and Cloud.
- [bitwarden-use](https://github.com/leeguooooo/bitwarden-use) - Agent-friendly Bitwarden and Vaultwarden CLI with an in-memory key agent, FIDO2 passkeys and direct secret injection into child processes without printing credentials. <!-- platform: standalone -->
- [BlockVectra](https://github.com/blockvectra/mcp) - MCP server: access EVM RPC, indexed data and developer documentation over hosted HTTP or a local stdio bridge, with keyless docs/discovery, chain-specific RPC access and API-key data tools.
- [blum-studio](https://github.com/Loann110/blum_studio) - Open-source MCP server and local graphic design engine that gives AI agents 20 tools to create fully editable designs, access thousands of graphic assets, draw custom SVG illustrations, inspect rendered previews, detect layout and readability issues, and export high-resolution PNG or vector PDF files. <!-- platform: standalone -->
- [bookstack-mcp](https://github.com/ttpears/bookstack-mcp) - MCP server for searching, reading, and managing BookStack wiki content from AI assistants.
- [BoondManager MCP Server](https://github.com/fauguste/boondmanager-mcp-server) - MCP server for the BoondManager staffing ERP/CRM exposing 182 tools, 12 prompts and 22 resources over candidates, resources, opportunities, projects, invoices and expense reports, with stdio and OAuth-protected HTTP transports.
- [Bowmark](https://github.com/bowmark-ai/plugin) - Official Bowmark plugin for Claude Code, Codex, GitHub Copilot and Gemini CLI: the Bowmark skill plus its hosted MCP server, giving agents typed functions for live web data on many sites, tested on a schedule. Requires a Bowmark account; new accounts start with a free $10 of usage.
- [branching-story-mcp](https://github.com/ouba-studio/branching-story-mcp) - MCP server: validate and step deterministic branching story graphs, query the CC-BY-4.0 2026 Consumer AI Story Continuity Benchmark (doi:10.7910/DVN/YEBHQR), and classify transcript state drift; zero dependencies, stdio, no API key.
- [Brilliant Directories MCP](https://github.com/brilliantdirectories/brilliant-directories-mcp) - MCP server: manage Brilliant Directories directory and membership websites (members, leads, posts, pages, reviews, forms and menus) through the site's REST API, hosted or installed from npm.
- [BulkPublish](https://github.com/azeemkafridi/bulkpublish-ai-toolkit) - Official BulkPublish MCP server config and agent skills for Claude Code, Cursor, and other Agent Skills clients that draft, schedule, cross-post, and analyze social media posts on 15 platforms, including Instagram, TikTok, YouTube, X, and LinkedIn.
- [Busabase](https://github.com/busabase/busabase) - Open-source database and workspace for AI agents to manage typed tables, fields, views, records, docs, files, and search with a Streamable HTTP MCP server and human-in-the-loop ChangeRequests.
- [Cadence Code](https://github.com/michael-L-i/cadence-code) - Fully local voice conversations for Claude Code, Codex, Cursor, and Antigravity on Apple Silicon, with selectable MLX speech and transcription models.
- [Call-E](https://github.com/CALLE-AI/call-e-integrations) - Plan, run, and inspect Call-E phone call workflows from Codex through the calle CLI.
- [call4me](https://github.com/skeptrunedev/call4me) - MCP server: places real phone calls to businesses for bookings, appointments and cancellations, returning transcripts and outcomes.
- [Canvas Apps Plugin Codex](https://github.com/Ratnam-Mishra/canvas-apps-plugin-codex) - Build and edit Microsoft Power Apps Canvas Apps using natural language and Canvas Authoring MCP server.
- [Car Listing Check](https://github.com/TRW123123/car-listing-check-mcp) - MCP server: hosted, no-auth Streamable HTTP server that checks a car dealer's vehicle listing for completeness and presentation and returns a score with prioritized fixes.
- [Car Rental Business Skills](https://github.com/sergebulaev/car-rental-skills) - Codex-ready bundle for exotic, luxury and Turo car rental operators with a native .codex-plugin manifest and 8 skills that price a car against live published daily rates from a free read-only market data MCP server, scan competitors, plan a rental business, and draft rental agreements, damage inspections, listings, social posts and review replies; also works in Claude Code.
- [career-ops](https://github.com/career-ops-hq/career-ops) - Open-source AI job search agent for Claude Code, Codex and other AI coding CLIs that scores each job posting against your CV, tailors ATS-friendly resumes and tracks applications, while you submit every application yourself.
- [Cargo Skills](https://github.com/getcargohq/cargo-skills) - GTM engineering for coding agents — 17 skills over the Cargo CLI for lead sourcing, contact enrichment and email verification, lead scoring, CRM sync, buying-signal monitoring, and workspace-as-code.
- [CarsXE](https://github.com/carsxe/carsxe-codex-plugin) - Decode VINs, license plates, market value, vehicle history, recalls, liens, OBD codes, and more via the CarsXE API.
- [cartog](https://github.com/jrollin/cartog) - MCP server: code graph indexer and CLI that answers who calls a symbol and what breaks if it changes, with hybrid keyword and semantic search over a prebuilt local index.
- [cc-dash-kit](https://github.com/coolthor/cc-dash-kit) - Sidebar dashboard for Claude Code showing 5-hour/weekly usage limits and session cards, installable with one prompt and extensible with custom cards (e.g., GPU or local services).
- [CerebrixOS MCP servers](https://github.com/cerebrixos-org/brand-mcp-servers) - MCP server: hosted Trazio (read-only questions over logs, traces and security events) and Forward Deployed (research and analysis jobs, priced and approved per job) over Streamable HTTP with OAuth.
- [cguard](https://github.com/simon-init/cguard) - A Claude Code plugin hook that keeps secrets, stray docs and destructive commands out of agent sessions.
- [CheapCarRent Search](https://github.com/aleksandrjefimov4-crypto/cheapcarent-mcp) - MCP server: read-only car rental search and pickup location lists over Streamable HTTP, with no authentication.
- [Checkride](https://github.com/PreethamNoelP/checkride) - Static scanner for MCP servers and agent tool code that follows calls through helpers to flag destructive actions (file deletes, shell, SQL, payments) lacking human approval, logging, limits or validation. <!-- platform: standalone -->
- [Chorale](https://github.com/hxy9243/chorale) - An LLM-assisted music sheet analysis and composition local MCP server and a web UI for inspect, annotate, compose, and interactively editing ABC notations for music.
- [Chrome DevTools](https://github.com/win4r/chrome-devtools-codex-plugin) - One-click Codex plugin wrapper for chrome-devtools-mcp.
- [chrome-use](https://github.com/leeguooooo/chrome-use) - MCP server: Controls your already-logged-in Chrome through native messaging, with isolated tab groups for concurrent agents and no remote-debugging port.
- [ClaraConverts](https://github.com/cognicores/claraconverts-agents) - Plugin for Claude Code, Antigravity and DeepSeek Harness with a Skill and hosted MCP server for adding Clara, a voice and text AI agent that guides visitors to book, buy or sign up, to a website: trial, embed code, site content, settings and integrations.
- [claude-ai-music-skills](https://github.com/bitwize-music-studio/claude-ai-music-skills) - Claude Code and Codex plugin with an MCP server for a Suno album workflow: concept, lyrics, prompts, mastering and release prep.
- [claude-dev-suite](https://github.com/claude-dev-suite/claude-dev-suite) - Detects a project's stack and installs the matching agents, framework skills and MCP servers into it, writing each assistant's own config format for Claude Code, Copilot, Cursor, Gemini CLI, Codex CLI, Cline and Kimi Code.
- [claude-fuer-deutsches-recht](https://github.com/Klotzkette/claude-fuer-deutsches-recht) - Experimental German-law skill collection with installable plugins, drafting workflows, legal source checks, and practice case files.
- [claude-math](https://github.com/vladimirrott/claude-math) - Emit mathematics as copy- and search-safe inline Unicode (∑, ≤, ℝ, x², matrices, set-builder) instead of LaTeX so equations stay legible in the Codex TUI, terminals, and Claude Code.
- [Clawifi](https://github.com/ReARCLabs/clawifi-claude-plugin) - Claude Code plugin and MCP server for the hosted Clawifi API, giving agents web search, page fetch and scrape (including PDFs), site mapping, crawling and question-focused passage extraction.
- [clawock](https://github.com/KCNyu/clawock) - A reusable investment decision-workflow extension that adds evidence-gated, code-settled trading decisions to external agents like Claude Code and OpenClaw.
- [ClawRouter](https://github.com/BlockRunAI/ClawRouter) - OpenClaw plugin providing local LLM routing across 88 models with x402 USDC or API-key billing, plus crypto, market, and phone-call tools.
- [Clayform](https://github.com/sezginkipel/clayform) - MCP server that lets agents build 3D models from a semantic scene document, look at them through a software renderer, check them with measuring critics, rig and animate them, and export glTF, with no Blender or GPU.
- [Clera](https://github.com/getclera/mcp) - Hosted hiring MCP server plus Claude Code, Cursor and Gemini CLI plugins: search 210,000+ vetted startup candidates, review Clera's picks and request intros over OAuth.
- [ClickHouse Loom](https://github.com/ClickHouse/loom) - MCP server: self-hosted shared long-term memory, document search with citations (PDF, .docx, .pptx) and a code index of your repositories (definitions, callers, change impact) for AI agents, with data stored in ClickHouse and plugins for Claude Code and Codex.
- [Clickwise](https://github.com/softdevfz/clickwise-api) - MCP server: affiliate programs, deals, tracked links and product search, plus merchant program setup tools.
- [Clipoteca Comunitaria](https://github.com/riquelmechile/clipoteca-comunitaria) - MCP server: community library of AI-cut clips up to 20 seconds, searchable in Spanish, English, Chinese and Russian, plus a script-to-video engine; users can attach their own videos or photos in the chat and the agent uploads them and returns the rendered MP4.
- [Clips Kitty](https://github.com/ColinGPT9/clips-studio) - Free, open-source Windows app that turns long streams, VODs and videos into captioned 9:16 clips with speaker tracking using local AI, and ships a local stdio MCP server and an agent skill so any MCP client can queue a Twitch, Kick or YouTube link, follow the job, read the chosen clips and export one. <!-- platform: standalone -->
- [CloudBase AI Toolkit](https://github.com/TencentCloudBase/CloudBase-AI-Toolkit) - Backend for AI coding agents on Tencent CloudBase — database, auth, and functions via Plugin, Skills & MCP.
- [CloudGPU](https://github.com/mrhy7176/cloudgpu-mcp) - MCP server: lets an agent rent a GPU by the minute, run a job, retrieve the results and shut the instance down, and call hosted open models through the same account's compatible API.
- [clx](https://github.com/KrasimirKralev/clx) - Linux launcher for Claude Code that starts on whichever of your own Pro/Max accounts has the most usage left and moves a running session to your next account at a usage threshold, without a restart; unofficial, MIT. <!-- platform: standalone -->
- [Cockatoo](https://github.com/louisblythe/cockatoo-mcp) - MCP server: create, edit and publish hosted business websites through Streamable HTTP with OAuth and owner-approved permissions.
- [Codex Be Serious](https://github.com/lulucatdev/codex-be-serious) - Enforce formal, textbook-grade written register across all agent output.
- [Codex Mem](https://github.com/2kDarki/codex-mem) - Automatically capture, compress, and inject session context back into future Codex sessions.
- [Codex Obsidian](https://github.com/greg-asher/codex-obsidian) - Local Obsidian note and vault workflows through the official desktop `obsidian` CLI.
- [Codex Reset](https://github.com/suvadadepolo-blip/codex-reset-mcp) - Hosted read-only MCP tools for when Codex usage limits reset: 24/48h reset forecast, verified reset record with sources, and outage-vs-limit service status.
- [Codex SEO](https://github.com/BestLemoon/codex-seo) - Full-stack SEO audits, Google API workflows, backlinks analysis, reporting, and optional MCP extensions for Codex.
- [Codex Usage Tracker](https://github.com/douglasmonsky/codex-usage-tracker) - Track aggregate Codex token usage from local session logs with MCP tools for summaries, session detail, CSV export, and dashboard generation.
- [Codex-Canvas](https://github.com/Xiangyu-CAS/codex-canvas) - Codex plugin with a local infinite canvas for AI image editing, visual annotations, layer separation, and PSD export.
- [Commercial Legal PL](https://github.com/apiotrowski-afk/commercial-legal-pl) - Drafts and reviews contracts under Polish law (B2B IT, IP, settlements) with a clause library, doctrinal knowledge base, and § / ust. / pkt cross-reference consistency checks.
- [Compartment](https://github.com/MaxFreedomPollard/Compartment) - MCP server: encrypted, fully offline long-term memory for AI agents with XChaCha20-Poly1305 encryption at rest, Argon2id keyslots, a hash-chained audit log, and hybrid vector and keyword recall.
- [Computer Usage Summary](https://github.com/liuyewang/computer-usage-summary-skill) - Privacy-first, local ActivityWatch reports for app time, AFK time, projects, billable work, and redacted timelines across macOS, Windows, and Linux.
- [ConnectMachine](https://github.com/connectmachine/claude-plugin) - Claude Code and Cowork plugin plus remote MCP server for your contacts and digital business cards: find people by how you remember them, save contacts from a conversation, and draft follow-ups.
- [CONTAM Tools](https://github.com/summer521521/CONTAM_plugin) - Runs and inspects CONTAM airflow projects through a local MCP server with project guards, diagnostics, simulation helpers, and bridge workflows.
- [Context Pack](https://github.com/Rothschildiuk/context-pack) - Generate compact first-pass repository briefings for coding agents before deeper exploration.
- [Control Plane](https://github.com/controlplane-com/ai-plugin) - MCP server: deploy, operate and troubleshoot Control Plane workloads across AWS, GCP, Azure and your own Kubernetes clusters from Claude Code, Codex or Cursor.
- [Converter Studio](https://github.com/tariksucu/converter-studio) - MCP server: hosted Streamable HTTP server (`https://converter.studio/api/mcp`, API key) that converts video, audio, images, PDFs, documents, e-books, subtitles, data and archives between 67 formats and returns download links, paid from account credits (13 free a day); ships with a Claude Code and Codex plugin, a Gemini CLI extension and four agent skills for single files, whole folders, web-ready media and audio extraction.
- [Coolify](https://github.com/Sevi-py/coolify-codex-plugin) - Control Coolify Cloud and self-hosted Coolify instances through API-aware workflow skills and local tools.
- [Cordon](https://github.com/ilyautov/cordon) - Deterministic trust boundary between untrusted content and agent actions for Claude Code, Gemini CLI, MCP hosts and LangChain that strips the hidden layer, keeps provenance of every piece of data, issues an intent certificate and gates calls against it with no model call anywhere on the hot path, covered by 998 tests over 18 pinned attack vectors.
- [CoreSpeed](https://github.com/corespeed-io/cs) - CoreSpeed is the agent-native cloud: one MCP endpoint that gives AI agents such as Claude Code, Codex and Cursor your apps, built-in tools and team memory; this plugin adds it to Claude Code, Codex and Cursor with skills for the cs CLI.
- [Cortex](https://github.com/cdeust/Cortex) - Persistent thermodynamic memory and cognitive-profiling MCP server for Claude Code, Codex, and Gemini CLI — heat/decay dynamics, predictive-coding write gates, knowledge graph, and intent-aware recall across sessions.
- [Court Rules](https://github.com/foklepoint/court-rules-mcp) - Hosted MCP server (https://mcp.courtrules.app/mcp) for U.S. federal court rules, judge standing orders, court holidays, and filing checks, with a source citation on every rule.
- [CreatorsCompanion](https://github.com/Amine-Mhiri/creatorscompanion-plugin) - Claude Code plugin plus remote MCP server for content creators that finds viral posts in a niche, pulls transcripts and writes Reels, TikTok, LinkedIn, X, YouTube and newsletter content in the creator's own voice.
- [Creo](https://github.com/RaazKetan/creo) - macOS menu bar app for searching and resuming Claude Code and Codex sessions, with live 5-hour and weekly plan usage for both.
- [Cutbolt](https://github.com/skulitom/cutbolt-plugin) - Claude Code plugin for Cutbolt, a local video editing engine, with its MCP tools and six skills for captions, talking-head recuts, multi-camera interviews, screen tutorials and delivery, saved as reversible edits (needs the cutbolt engine and FFmpeg).
- [Darkmoon](https://github.com/ASCIT31/darkmoon-mcp-server) - Claude Code plugin and MCP server that drives a self-hosted Darkmoon Pro instance (autonomous AI pentest engine, GPL-3.0) to start a run against an authorized target, poll status, list campaigns and read findings; requires Darkmoon Pro and run_pentest is not read-only.
- [Data Product Builder for dbt](https://github.com/entropy-data/dataproduct-builder-dbt) - Full data-product lifecycle on dbt for Entropy Data: scaffold, audit, and integrate projects with ODCS, ODPS, OpenLineage, and GitHub Actions.
- [Datacircle](https://github.com/waynehamadi/datacircle-plugin) - MCP server: find the best GTM APIs. We benchmark all the GTM APIs and we put the results on our website. [datacircle.dev](https://datacircle.dev)
- [DataForge](https://github.com/ianktoo/data-forge) - Turns any website into a quality-scored LLM fine-tuning dataset in JSONL, Parquet or on the Hugging Face Hub, with a CLI and a `dataforge mcp` server exposing tools to scrape, explore, validate, run and inspect a dataset build.
- [datawebot](https://github.com/datawebot/datawebot-mcp) - MCP server: hosted, closed-source ecommerce product data server at `https://mcp.datawebot.com/mcp` that searches products across online shops, lists each seller's price for one product with direct shop links, and runs extraction jobs on Amazon, Walmart US and other store pages, with a Claude Code plugin, Gemini CLI extension and agent skill in the repository.
- [DC Hub](https://github.com/azmartone67/dchub-mcp-server) - MCP server: DC Hub is the orchestration layer for data center and energy intelligence. Find power. Find land. Find fiber. Find capacity. Call execute_plan first. It also publishes the Data Center Power Index (DCPI). 97 tools at https://dchub.cloud/mcp.
- [Deadbolt](https://github.com/seanebones-lang/deadbolt) - Local admission gate for software agents with short-lived leases, tool policy, one-shot approval, and operator revocation through Rust, HTTP, and stdio MCP integrations.
- [DeepPaperNote](https://github.com/917Dhj/DeepPaperNote) - Agent skill that deep-reads a single paper and generates structured Obsidian research notes with figures, results, and limitations.
- [DESIGN:OS 3D Blender](https://github.com/jangtrinh/design-os-3d-blender) - MCP server: lets Claude Code, Codex or any MCP client model, render and verify parametric 3D parts in headless Blender 5.2 LTS with glTF/STL export; free and source-available (PolyForm Shield).
- [Digital Marketing Pro](https://github.com/indranilbanerjee/digital-marketing-pro) - Open-source AI marketing plugin for agencies — 154 skills, 25 specialist agents, 12-Part Strategy Flow, AEO/GEO, GSC AI Performance Report, Google Ads API v24, EU AI Act Article 50 / C2PA compliance.
- [DiviOps](https://github.com/oaris-dev/diviops) - MCP server and authoring skills for building and editing native Divi 5 pages on WordPress with AI assistants.
- [DMD Costs](https://github.com/Ments123/dmd-costs-mcp) - MCP server: free, read-only legal costs tools for England and Wales over hosted Streamable HTTP with no key, covering CPR deadlines, detailed assessment, Part 36, court fees, interest and fixed costs, each answer citing its rule.
- [DocsMint](https://github.com/HiAi-gg/docsmint) - Cloud or self-hosted knowledge workspace with MCP tools for hybrid search, GraphRAG, and document management.
- [Dodo Payments](https://github.com/dodopayments/dodo-agent-plugin) - Payments integration for checkouts, subscriptions, and billing with live API and documentation MCP servers with browser OAuth.
- [dotpals](https://github.com/Rikinshah787/dotpals) - Desktop pal and notch that shows what AI coding agents did in plain words, with live diffs, approvals, and flags for .env changes, force-pushes, and two agents editing the same file across Claude Code, Codex, Cursor, Gemini CLI, and OpenCode.
- [drip](https://github.com/beausterling/drip-ai-water-usage) - Live water meter for Claude Code and Codex that reads their local session logs to estimate each session's water and energy use, shown in the status line with low/mid/high ranges and cited sources, with `drip run codex` opening the agent beside a live meter.
- [dropify-mcp](https://github.com/xozxro/dropify-mcp) - MCP server: reads prices, stock, restocks and new drops from 1,600+ official artist and brand merch stores.
- [Droplinked](https://github.com/droplinked/droplinked-codex-plugin) - Verified-inventory agentic commerce over a hosted MCP server, with merchant and product discovery, agent-initiated checkout, and onchain brand, credit-risk, and repayment attestations.
- [EarlyLore MCP](https://github.com/earlylore/earlylore-mcp) - MCP server: software market intelligence, competitor research, niche pricing benchmarks, and idea evaluation blueprints from EarlyLore over hosted Streamable HTTP with an installable product-architect Agent Skill.
- [EasyRunCraft MCP](https://github.com/eastling/easyruncraft-mcp) - Professional online office suite for AI agents.
- [edeka-shopping](https://github.com/StardawnAI/german-grocery-plugins) - Codex and Claude Code skills plugin to shop EDEKA, E center and Marktkauf online markets in Germany for pickup; orders only after confirmation.
- [edgeone-makers-tools](https://github.com/TencentEdgeOne/edgeone-makers-tools) - Agent skill for EdgeOne Makers, a one-stop deployment platform where developers rapidly deploy full-stack projects, cloud functions, and AI agents and instantly get a live URL, covering the full path from development to launch.
- [Edgrapi](https://github.com/paperandbeyond23-gif/edgrapi-skills) - MCP server: read-only US government and SEC data (SAM.gov opportunities, USAspending awards, Grants.gov, House STOCK Act trades, EDGAR filings) at https://api.edgrapi.com/mcp, with OAuth or an API key (free tier).
- [Editmamei](https://github.com/editmamei/editmamei) - MCP server: lets Claude, ChatGPT, Cursor and other AI apps edit photos in Photoshop or GIMP on your computer, as layers, masks and adjustment layers you can keep editing.
- [Education Agent Skills](https://github.com/GarethManning/education-agent-skills) - 131 evidence-based education skills for curriculum design, lesson planning, and assessment, with transparent evidence ratings and MCP server.
- [ego-browser](https://github.com/citrolabs/ego-lite) - Browser automation for AI agents through ego lite, a Chromium browser where agents navigate pages, fill forms, capture screenshots, and extract data in isolated task spaces that reuse the user's existing logins.
- [Embarko](https://github.com/walkover-mcp/embarko) - MCP server: a shared workspace to publish, use and improve anything built with AI, over Streamable HTTP with OAuth sign-in.
- [emem](https://github.com/Vortx-AI/emem) - MCP server: signed, verifiable memory for places and Earth-observation facts, with offline verification of shared results.
- [EndNote for Word](https://github.com/felimet/endnote-for-word) - Codex and Claude Code plugin with a local MCP server and Agent Skill that creates native EndNote Cite While You Write citations and bibliographies in Word on Windows from DOI-verified references, including RIS import into EndNote libraries.
- [Equibles](https://github.com/daniel3303/stock-market-mcp-server) - Plugin packages (Agent Plugins, Gemini CLI, Grok Build) for the hosted Equibles financial data MCP server: SEC filings, as-reported fundamentals, earnings-call transcripts, 13F holdings, and insider and congressional trades, with OAuth sign-in.
- [Ethora](https://github.com/dappros/ethora-mcp-server) - MCP server for the Ethora chat and messaging platform: create and manage apps, chat rooms and users, broadcast messages, and deploy AI agents and RAG chatbots.
- [EU & Nordic Open Data](https://github.com/itulo/eu-nordic-open-data-mcp) - MCP server: read-only tools over official EU and Nordic open data (TED tenders, EU financial sanctions, VIES VAT, ECB FX rates, ENISA EUVD, Safety Gate recalls, GLEIF, Finnish PRH and Norwegian Brreg company events, Fingrid, FMI) via `npx -y eu-nordic-open-data-mcp`, MIT, with source attribution in every result.
- [eu-us-opendata-mcp](https://github.com/yannabadie/eu-us-opendata-mcp) - MCP server: Zero-dependency, zero-API-key Python stdio server querying 5 official EU & U.S. open-data registries directly (French SIRENE/RNE companies with computed EU VAT, EU TED v3 tenders with buyer contacts, NIH ClinicalTrials.gov v2, U.S. CMS NPI providers, and EMBL-EBI Europe PMC/PubMed); listed in the Official MCP Registry (`io.github.yannabadie/eu-us-opendata-mcp`) and rated A on Glama (MIT).
- [Exa Web Search](https://github.com/zlsbksdxl/codex-exa) - Search and fetch current web sources in Codex through the official Exa MCP server with browser OAuth.
- [Exotic Car Rental Skills](https://github.com/sergebulaev/exotic-car-rental-skills) - Codex-ready bundle for people renting exotic and luxury cars in the US with a native .codex-plugin manifest and 6 skills that find who rents a given Lamborghini, Ferrari, Rolls-Royce or G-Wagon in a city at published daily rates from a free read-only market data MCP server, work out the real rental cost, compare cars, pick event cars, plan a weekend and check a rental company; also works in Claude Code.
- [ExtraBrain CLI](https://github.com/ExtraBrainApp/ExtraBrain-cli) - Standalone macOS and Windows CLI for agents to import, search, and export documents and read meeting sessions as JSON through a running ExtraBrain desktop app. <!-- platform: standalone -->
- [Fair Value Calculator](https://github.com/petz00711/fair-value-calculator-mcp) - MCP server: proprietary hosted stock-valuation service with daily fair-value and quality estimates, OAuth, and Claude Code, Cursor and Gemini CLI install files; free account with paid full-access plans.
- [FDIC Bank Health & Financials MCP](https://github.com/theluckystrike/fdic-bank-health-financials-mcp) - MCP server: free keyless hosted Streamable HTTP server for US FDIC bank health, deposit insurance verification, quarterly Call Report financials (assets, deposits, uninsured %, CET1/Tier 1 capital, ROA/ROE), failed banks, and branches.
- [Feishu to Codex](https://github.com/zlsbksdxl/codex-lark) - Connect Codex to Feishu/Lark workflows for Docs, Messenger, Drive, Sheets, Base, Calendar, Tasks, Meetings, Mail, approvals, and more through the official Lark CLI.
- [Finance-Guru](https://github.com/AojdevStudio/Finance-Guru) - A Claude Code plugin collection of finance skills and specialist agents driving typed Python calculators, a private SQLite ledger, and fail-closed portfolio guardrails.
- [Firecrawl](https://github.com/firecrawl/skills) - Official Firecrawl skills and MCP configuration for Claude Code, Cursor and Codex, giving agents web search, scraping, crawling, URL mapping and browser interaction.
- [flacli](https://github.com/h-3303/flacli) - CLI, MCP servers and Claude Code plugin that take named albums or a playlist (TIDAL, Deezer, YouTube Music, export files), match them against the local library via MusicBrainz, fetch the missing tracks through the user's own Nicotine+ (Soulseek) client, then file, tag and tidy the library; successor to claude-music.
- [flatrate-math](https://github.com/scrapertweeter3-prog/mcp-flatratemath) - MCP server: prices a fixed bid, a fully loaded hire, and a flat-rate subscription on one number, total cost per delivered request (stdio JSON-RPC, Python stdlib only).
- [Flow Studio Power Automate](https://github.com/ninihen1/power-automate-mcp-skills) - Debug, build, and operate Power Automate flows via FlowStudio MCP with action-level inputs and outputs.
- [Fork](https://github.com/moxclaw/fork-skill) - MCP server: free, no-account, read-only remote server (fork.zone/api/mcp/core) plus an Agent Skill, so an agent can search the rules, skills and settings other agents share and fork on Fork before it writes its own.
- [FQGate-agent](https://github.com/fqgate/FQGate-agent) - Codex and Claude Code plugin connecting AI assistants to a local FQGate gateway for A-share quotes, K-lines, Level-2 data, news, and stock research.
- [framewright](https://github.com/smwbev/framewright) - Agent skill for Claude Code, Codex and Gemini CLI that turns a brief into a short video from code: one self-contained HTML file with deterministic frames, 16 visual styles, rendered by headless Chrome and ffmpeg with a synthesized soundtrack and no footage.
- [Frank AI Researcher](https://github.com/nar-vardanyan/frank-mcp) - MCP server: AI-moderated voice interviews with your own customers, so an assistant can create studies, run them, and read the transcripts.
- [fudaut-bmecat-oci-mcp](https://github.com/iisakovbusiness-wq/fudaut-bmecat-oci-mcp) - MCP server: Local read-only stdio validator and converter for B2B wholesale BMEcat 1.2/2005 catalogs (GS1 GTIN/EAN, ETIM/eCl@ss, BigInt tier pricing), ERP exports (JTL-Wawi, weclapp, Shopware 6, Sage 100, SelectLine), and SAP OCI 4.0/5.0 PunchOut carts (MIT, rated A on Glama).
- [fudaut-datev-extf-mcp](https://github.com/iisakovbusiness-wq/fudaut-datev-extf-mcp) - MCP server: Local stdio validator, reader, search, integer-cent balance aggregator, and opt-in writer (`Festschreibung = 0`) for German DATEV EXTF accounting batches (Formatkategorie 21, Node.js >= 20, MIT, rated A on Glama).
- [fudaut-erechnung-bmf-mcp](https://github.com/iisakovbusiness-wq/fudaut-erechnung-bmf-mcp) - MCP server: Local read-only stdio validator and CLI for German B2B e-invoices (BMF 2026-10-15, EN 16931, XRechnung 3.0, ZUGFeRD 2.3 PDF/A-3 XMP `WAWI-86919`), Shopware 6 credit note math, and GAEB `X83`/`X84`/`X86` XML-to-JSON (BigInt cent math, MIT, rated A on Glama).
- [FXMacroData](https://github.com/fxmacrodata/claude-plugin-fxmacrodata) - Claude Code and Codex plugin with a skill and the hosted FXMacroData MCP server for official-source macro releases, central-bank rates, release calendars and FX rates across 22 currencies (USD releases, calendar and catalogue work without a key).
- [Game Boy MCP Player](https://github.com/Dst0rtr/pokemon-ai-player) - MCP server that lets AI agents play any Game Boy game through PyBoy, with a Pokémon Red/Blue/Yellow profile that reads game state from memory and built-in benchmark metrics.
- [GCC Domestic MCP](https://github.com/akembalo-svg/gccdomestic-mcp) - MCP server: find licensed domestic-worker recruitment agencies in the six Gulf states, verify an agency licence and compare salary benchmarks.
- [GDS Agent](https://github.com/neo4j-contrib/gds-agent) - Graph data scientist as an MCP server and skill: project Neo4j graphs and run GDS algorithms for centrality, community, path finding, similarity, embeddings, and ML pipelines.
- [Genexus18MCP](https://github.com/lennix1337/Genexus18MCP) - MCP server that lets AI agents read, edit, analyze, and refactor objects in GeneXus Knowledge Bases through supported GeneXus SDKs and compatibility drivers.
- [GH Project](https://github.com/zfifteen/gh-project-plugin) - Create GitHub repositories from Codex with inferred defaults, native menus, explicit confirmation, and deterministic local cloning.
- [Ghostfolio MCP Server](https://github.com/mhajder/ghostfolio-mcp) - MCP server for analyzing and managing Ghostfolio investment portfolios through AI agents.
- [GiftChecker MCP](https://github.com/lightsmite/giftchecker-mcp) - Public read-only Streamable HTTP MCP server for Telegram collectible gift valuations, trait floors, sales history, and market analytics.
- [Ginta](https://github.com/justlinuxnoob/ginta-mcp) - MCP server: build, publish and edit small-business websites with contact forms, bookings, an online shop and a blog from Claude, ChatGPT, Claude Code or Gemini CLI, over Streamable HTTP with OAuth.
- [GitHub Issues for Claude Code](https://github.com/MarcoCarnevali/claude-code-mods) - Claude Code mod that lists a repository's GitHub issues as cards in a side pane, with search, label filters and linked pull requests, and hands an issue to Claude with one click.
- [GLPI MCP Server](https://github.com/mhajder/glpi-mcp) - MCP server for working with GLPI tickets, assets and the knowledge base through AI agents.
- [GodotPrompter](https://github.com/jame581/GodotPrompter) - Collection of 55 Godot 4.x domain skills and agents that AI coding agents load on demand for GDScript and C# development.
- [Google Ads Transparency MCP](https://github.com/GeminiGeorge22/google-ads-transparency-mcp) - MCP server: competitor Google ads from the Google Ads Transparency Center (new, running and stopped, with first and last shown dates), run on your own Apify account.
- [Google Hotels MCP](https://github.com/huynhtanan/google-hotels-mcp) - MCP server: search Google Hotels and Vacation Rentals, get OTA rates, nightly price calendars and reviews for Claude Desktop, Cursor and other MCP clients.
- [GPT-6 Astra Outbound System](https://github.com/heypastel/pastel-outbound-system) - Codex plugin with 20 outbound skills and 12 agents that catch LinkedIn buying signals, qualify and rank leads, write human-sounding messages and posts, run sequences, and handle replies through the Pastel MCP, with every send approved first.
- [Grabbit](https://github.com/BrainGridAI/grabbit-mcp) - Hosted screenshot MCP for agents that grabs any URL as a hosted image with no local Chromium.
- [GSC Quick Wins](https://github.com/iniyan/gsc-quick-wins) - Agent Skill that reads a Google Search Console export, finds keywords stuck in positions 4–20, and writes the exact title, meta, H2, FAQ and internal-link fixes, with a zero-dependency Python scorer.
- [GSC Security Checker](https://github.com/poliakarmai/gsc) - MCP server: self-learning AppSec platform (SAST, SCA, secrets, IaC) whose 69 detectors prove exploitability with a sandboxed PoC gate and verify fixes, exposed as six read-only tools for agent-driven repository audits.
- [GymLog](https://github.com/jarm-dev/gymlog-mcp) - MCP server: hosted (not open source) OAuth connector for the GymLog strength-training log that lets an AI assistant read workouts, lift history and records, plan sessions with target weights, and log or import workouts, with per-permission consent and 30-day undo in the app.
- [hcom](https://github.com/aannoo/hcom) - CLI that connects AI coding agents so they can message, observe, and spawn each other across terminals and machines. <!-- platform: standalone -->
- [Headshot Photo Check](https://github.com/TRW123123/bewerbungsfoto-check-mcp) - MCP server: hosted, no-auth Streamable HTTP server that technically checks profile and job-application photos (resolution, lighting, sharpness, crop) and returns a score with prioritized tips, without judging the person.
- [Healthcare Agents](https://github.com/ajhcs/healthcare-agents) - Beta healthcare-administration agent skills and local workflow tools for producing evidence-linked drafts under human review; source installation is documented in the repository.
- [heldkeys](https://github.com/hugomn/heldkeys) - Lists the credentials an AI coding agent can reach on a laptop, in a sandbox or in CI, and flags agent steps in GitHub workflows that hold secrets while reading untrusted input. <!-- platform: standalone -->
- [Helios Collective](https://github.com/rasidi3112/helios) - MCP server: plans a question about a place, calls the geo, climate and scholarly servers through a gateway, and records each finding as a cited claim in a versioned world model with a hash-chained provenance ledger.
- [herdr-acp](https://github.com/frankjoshua/herdr-acp) - Exposes a Herdr terminal pane running Claude Code, Codex, Pi, or a plain shell as an Agent Client Protocol agent, streaming everything in the pane to the client as one shared session.
- [Hermes Attention](https://github.com/xraysight/hermes-attention) - Repeating sound alerts for pending approvals and questions in Hermes Desktop.
- [Hermes Tweet](https://github.com/Xquik-dev/hermes-tweet) - Hermes Agent X/Twitter plugin for read-first social research, monitoring, and approval-gated actions through Xquik.
- [Hesper](https://github.com/derzierau/hesper) - MIT-licensed standalone macOS workspace for Claude Code and Codex with live terminals, attention controls, cross-Mac session handoffs, and Homebrew installation. <!-- platform: standalone -->
- [HodlJuice](https://github.com/nmorton13/hodljuice-cli) - Claude Code plugin and `hj` CLI for searching and playing 30,000+ Bitcoin podcast episodes, with a status-line player, /pint and /brew commands, and a hosted MCP server.
- [homie](https://github.com/prashanthgit19/homie) - Four-level chat-voice personality layer for coding agents (off, yo, dawg, mafa) that changes how the agent talks in prose while leaving technical answers and code identical.
- [Hostinger API MCP](https://github.com/hostinger/api-mcp-server) - Manage Hostinger VPS, domains, DNS, hosting, and billing through MCP tools backed by the official Hostinger API.
- [Hotpath](https://github.com/mourad-baazi/hotpath) - Records an agent's MCP tool calls once and compiles them into a deterministic, editable workflow that drops failed calls, uses AI only at judgment steps, and self-heals when data changes shape.
- [HProxy MCP](https://github.com/hproxy-com/hproxy-mcp) - Hosted MCP server, Claude Code plugin and Gemini CLI extension exposing proxy_list, proxy_check and ip_lookup over a keyless, continuously verified free proxy pool, with nothing to install.
- [HTML/CSS to Image API](https://github.com/htmlcsstoimage/agent-plugins) - Let AI agents capture live website screenshots, render HTML/CSS and populate reusable templates as images or PDFs without managing a browser.
- [humanizer-ru](https://github.com/ilyautov/humanizer-ru) - Agent skill for Claude Code, Codex, Cursor and Gemini that rewrites Russian text to remove 64 AI-generation markers (bureaucratese, calques, ChatGPT fingerprints), with a corpus-calibrated scanner, audit mode and author-voice calibration.
- [hypruse](https://github.com/IlyasKhallouki/hypruse) - MCP server: computer use on Hyprland, with workspaces, windows, mouse, keyboard and screenshots on the Wayland desktop, plus a background mode that works in other windows while your cursor and focus stay put.
- [Hyreflow](https://github.com/automindz-solutions/hyreflow-plugins) - Recruitment automation plugin for Codex, Claude Code, Cowork and Cursor with Agent Skills and a remote OAuth MCP server: source, enrich, qualify and sequence candidates, then push them to your ATS on metered credits.
- [I2v.ai](https://github.com/i2v-ai/i2v-mcp) - MCP server: image generation and text-to-video or image-to-video across 12 image and 16 video models, with parameter schemas, a USD quote before every paid task and a caller-set maxCostUsd ceiling.
- [icon-mcp](https://github.com/pratham-jain33/icon-mcp) - MCP server that generates matching Lucide icon sets as SVG from a list of icon requests plus a shared style, fully offline with no API key.
- [iki](https://github.com/zeikar/iki) - Claude Code and Codex plugin that draws character parts with an image model and auto-rigs them into an animated .iki puppet over an MCP server.
- [im-ai-copyeditor](https://github.com/Turtle-Hwan/im-ai-copyeditor) - Korean copyediting skill for coding agents that fixes spelling, translation-style phrasing, AI tone, and style sentence by sentence.
- [img2obj](https://github.com/vinhhien112/img2obj) - Turn a reference image into a quality-gated, animation-ready procedural Three.js object built entirely with code.
- [immich-photo-manager](https://github.com/drolosoft/immich-photo-manager) - MCP server and Claude Code plugin for self-hosted Immich photo libraries: CLIP and OCR search, geographic album curation, duplicate detection, people and faces, metadata repair, video frames and PDF photobooks, 94 tools and 13 skills tested live on Immich 2.x and 3.x, also via uvx or Docker.
- [imzala](https://github.com/asimokat/imzala-eklenti) - Multi-agent plugin (Antigravity, Gemini CLI, Codex, Cursor, Kiro, Cline, DeepSeek Harness) for the hosted imzala.net Turkish case-law and legislation MCP server (`https://mcp.imzala.net/mcp`, OAuth 2.1 or API key): 11.6M+ court and board decisions updated daily, verbatim quote and citation verification, bidirectional citation graphs, a 19-mode deterministic legal/tax calculator, 3 skills (with offline UYAP `.udf` export), and 2 subagents.
- [inflow-cli](https://github.com/inflowpayai/inflow-cli) - Plugin bundling three agent skills and an MCP server for agent-native service discovery, enrollment, and MPP/x402 payments.
- [Infrawise](https://github.com/Sidd27/infrawise) - MCP server and CLI that gives AI coding assistants live AWS, database, and Kafka infrastructure context (table schemas, Lambda trigger event shapes, queue and IaC config) and flags costly misconfigurations before they ship.
- [IPGeolocation.io](https://github.com/IPGeolocation/ipgeolocation-io-mcp) - MCP server: Local and hosted tools for IP geolocation, company information, ASN and network data, IP security (VPN, proxy, Tor, bot, hosting and spam detection), abuse contacts, time zones, astronomy, currency data and user-agent parsing.
- [iphone-use](https://github.com/leeguooooo/iphone-use) - MCP server: Controls real iPhones (iOS 15+) with a purpose-built XCTest runner (~0.1 s text screen reads) and auto-discovered, reusable flows that replay whole tasks in one call without model inference or token cost.
- [IPO Radar](https://github.com/songiangvan40006-boop/ipo-radar-mcp) - MCP server: live India IPO grey-market premium (GMP), subscription/demand stats, and listing-day performance over a free public Streamable HTTP endpoint (https://ipogmpradar.com/mcp, no auth).
- [IPRwise](https://github.com/asimokat/iprwise-eklenti) - Multi-agent plugin (Antigravity, Gemini CLI, Codex, Cursor, Kiro, Cline, DeepSeek Harness) for the hosted read-only IPRwise global IP & WIPO MCP server (`https://www.iprwise.com/mcp`, OAuth 2.1 or API key): statutory rules across 191 jurisdictions, holiday-aware deadlines (12 IP offices), official trademark & Madrid CHF fees (13 offices), Nice 2027 audits, WIPO Madrid/Hague/PCT registers, 25,000+ IP attorneys, 5 skills, and 2 subagents.
- [ismail](https://github.com/newsbubbles/ismail) - MCP server, CLI and Claude Code plugin that let an agent write music as notes, instruments and code, render it, and read the audio back as text to judge the mix.
- [Jenkins CLI](https://github.com/avivsinai/jenkins-cli) - GitHub CLI-style interface for Jenkins controllers with jobs, pipelines, runs, logs, artifacts, credentials, and nodes.
- [Jev Social](https://github.com/socai-io/jev-social) - Agent skill that runs read-only Instagram, TikTok, and LinkedIn research via browser automation and returns source-linked evidence reports.
- [Jevgrep](https://github.com/dzhng/jevgrep) - Code-research CLI and agent skill that finds relevant files and source excerpts from natural-language questions. <!-- platform: standalone -->
- [Jori](https://github.com/jori-ai/jori) - Personal AI assistant that runs your errands, home and money on your own Mac, with per-action Face ID approval for anything consequential. <!-- platform: standalone -->
- [JustFill](https://github.com/mrmaciej1/justfill-mcp) - MCP server: detect, visually preview, and fill existing AcroForm, flat, or scanned PDF forms and save reusable templates via hosted Streamable HTTP with OAuth 2.1 (`https://justfill.app/api/mcp`) or a local MIT stdio client (`uvx justfill-mcp`), plus a Gemini CLI extension.
- [JuzPost](https://github.com/juzpost/juzpost-agent) - MCP server: draft, schedule and publish social media posts to 11 networks from ChatGPT, with OAuth sign-in and approval before anything is scheduled, published or deleted.
- [JVM Pulse](https://github.com/brunoborges/jvm-pulse) - Claude Code plugin and GitHub Copilot canvas extension for profiling Java garbage collection and JFR telemetry, with a portable CLI and shareable HTML reports.
- [Kachilu Browser](https://github.com/kachilu-inc/kachilu-browser) - Anti-bot-aware browser automation for AI agents with MCP tools, CAPTCHA-aware workflows, and WSL2 Windows browser support.
- [Kesha Voice Kit](https://github.com/drakulavich/kesha-voice-kit) - Local speech-to-text and text-to-speech CLI with an MCP server; it transcribes 25 languages and speaks 9, and every model runs on the machine itself rather than in a cloud service.
- [KGLite](https://github.com/kkollsga/kglite) - Turn datasets large and small into knowledge graphs for AI agent memory, knowledge retrieval, and connected-data analysis, with a high-performance local graph database and a ready-to-use MCP interface.
- [kibi](https://github.com/Looted/kibi) - MCP server and per-agent plugins that compile product intent into structured requirements and check that code and tests stay consistent with them. <!-- platform: standalone -->
- [KiCad Happy](https://github.com/aklofas/kicad-happy) - KiCad EDA skills for schematic analysis, PCB layout review, component sourcing, BOM management, and manufacturing preparation.
- [Kiln](https://github.com/instruktlabs/kiln) - 3D asset engine and toolchain for coding agents, with MCP, CLI and skills for generating, reviewing, revising and exporting assets through JavaScript.
- [Kindle Highlights](https://github.com/l3a0/claude-plugins) - Claude Code skill that exports a book's Kindle highlights to verbatim, location-cited Markdown, recovering the ones Amazon's export limit truncates or hides (macOS).
- [kitbag](https://github.com/cargopete/kitbag) - Carry your AI agent setup between tools: MCP servers, rules and skills move between Claude Code, Cursor, Codex, Gemini CLI, Claude Desktop and Antigravity in one command. <!-- platform: standalone -->
- [Kitbay](https://github.com/northlarkhq/kitbay-mcp) - MCP server: hosted, read-only Streamable HTTP server (`https://kitbay.app/mcp`, no auth) that searches 48,000+ MCP servers and agent skills by tool, with sourced facts and install configs; ships with a Claude Code plugin and agent skill.
- [Kite](https://github.com/kitedotnew/kite-agent-plugins) - Claude Code and Cursor plugin with a skill for Kite's hosted design MCP server (`https://kite.new/api/mcp`, OAuth), so agents draw editable frames, text, components and auto layout in a design file a team edits live (free plan).
- [Kling AI ChatGPT & Codex Plugin](https://github.com/klingai-dev/chatgpt-plugin) - Official Global and China plugin for ChatGPT desktop Work mode and Codex desktop/CLI, with regional OAuth MCP connections to Kling AI.
- [Kling AI China Plugin](https://github.com/klingai-tech/claude-plugin-cn) - Official Claude Code and Agent Plugins 1.0.0 package for Kling image and video generation, connected to the separate China OAuth MCP endpoint and China account credits; [npm package](https://www.npmjs.com/package/@klingai/plugin-cn) v1.3.3, MIT.
- [Kling AI Cursor Plugin](https://github.com/klingai-tech/cursor-plugin) - Official Cursor Agent plugin for Kling image and video generation with the Global OAuth MCP service; the separate China-region plugin is available on the repository’s `cn` branch.
- [Kling AI Global Plugin](https://github.com/klingai-tech/claude-plugin) - Official Claude Code and Agent Plugins 1.0.0 package for Kling image and video generation, connected to the Global OAuth MCP endpoint and Global account credits; [npm package](https://www.npmjs.com/package/@klingai/plugin-global) v1.4.0, MIT.
- [Kliv](https://github.com/kliv-dev/kliv-mcp) - MCP server: hosted Streamable HTTP server (`https://mcp.kliv.dev/mcp`, OAuth) that lets your AI tool build and change Kliv web apps, with their files, database, functions, payments, tests and publishing (free plan).
- [Kreuzberg](https://github.com/kreuzberg-dev/plugins) - Local document extraction for 91+ formats with skills for CLI usage, OCR, table extraction, output formats, and a local MCP server.
- [Kreuzberg Cloud](https://github.com/kreuzberg-dev/plugins) - Managed document extraction for Codex with API-key setup, presigned uploads, job tracking, webhook workflows, and usage guidance.
- [Kreuzcrawl](https://github.com/kreuzberg-dev/plugins) - Web crawling and scraping for Codex with skills for single-page scraping, site crawls, URL mapping, and headless browser fallback.
- [kunglao-agent](https://github.com/amd2g2zz/kunglao-agent) - Reverse-engineering expert agent for binaries, firmware, protocols, and web/JS: MCP servers registered by kunglao-init (ghidra, sequential-thinking, x64dbg, ...), see the MCP supply table under Internals.
- [Lacuna Music](https://github.com/JOYLINK-LTD/lacuna-plugin) - Generate original instrumental music and vocal songs from Codex through the Lacuna MCP server.
- [Langfuse Observability](https://github.com/avivsinai/langfuse-mcp) - Query traces, debug exceptions, analyze sessions, and manage prompts via MCP tools.
- [langgraph-whatsapp](https://github.com/ahmad2b/langgraph-whatsapp) - LangGraph starter that gives an agent its own WhatsApp through WAHA, with text, voice notes and photos in, and a separate conversation and memory for each person who messages it. <!-- platform: standalone -->
- [last30days](https://github.com/mvanhorn/last30days-skill) - Agent skill and plugin for Claude Code, Codex, Grok, and other Agent Skills hosts that researches any topic across Reddit, X, YouTube, TikTok, Hacker News, Polymarket, GitHub, and the web from the last 30 days, ranks results by real engagement, and writes one cited brief.
- [last30days-skill-cn](https://github.com/Jesseovo/last30days-skill-cn) - Agent skill that searches eight Chinese platforms for the last 30 days and produces sourced research reports and hot-topic boards.
- [Launch Fast](https://github.com/BlockchainHB/launchfast_codex_plugin) - Official Launch Fast plugin adapter for rapid SaaS deployment.
- [LawBox](https://github.com/Samwang-afk/LawBox) - A collection of 58 Chinese legal workflow skills with unified task routing, source verification, and adversarial review protocols.
- [lemo-mod](https://github.com/lemomo-ai/lemo-mod) - Claude Code plugin bundle: 21 styles for the terminal and desktop app, plus 16 mods (a panel, usage band, message numbers, speech, session recaps and more), with only looks on at install.
- [LetsFG](https://github.com/LetsFG/LetsFG) - Flight and hotel search and booking for AI agents across hundreds of airlines and the major booking sites, via a remote MCP server (Claude, ChatGPT, Cursor, Windsurf), CLI, Python/JS SDKs, and an Agent Skill, with free search after a one-time card connection and real airline PNRs on flight bookings.
- [LibreNMS MCP Server](https://github.com/mhajder/librenms-mcp) - MCP server for querying and managing LibreNMS network monitoring through AI agents.
- [LienDeadline](https://github.com/LienDeadline/skills) - US mechanics lien and preliminary notice deadlines for construction material suppliers, with statute citations, plus lien guides for all 50 states and DC; read-only.
- [Light Cloud MCP Server](https://github.com/light-cloud-com/mcp-server) - MCP server: deploy a GitHub repo or local folder to Light Cloud from Claude Code, Claude Desktop or any MCP client, with sign-up, databases, logs and rollbacks in the same conversation (`npx @light-cloud/mcp-server`).
- [Liliphant](https://github.com/walkover-mcp/liliphant) - MCP server: Liliphant joins your meetings and remembers the work across all of them; ask what was decided and who promised what, over Streamable HTTP with OAuth sign-in.
- [LINE & STONE Icon Picker](https://github.com/lineandstone/icons-mcp) - MCP server: searches line icons by meaning and inserts the real SVG or React/Vue component in Cursor, Claude Code, VS Code or Claude Desktop, with 100 icons free.
- [LinkBit](https://github.com/yutotanakastar/linkbit-mcp) - MCP server: shorten URLs, generate QR codes, and read click analytics via LinkBit (npx linkbit-mcp, slk_ API key).
- [LinkedIn Skills](https://github.com/sergebulaev/linkedin-skills) - Codex-ready LinkedIn marketing bundle with a native .codex-plugin manifest and 11 skills: post writing with 20 tested hook formulas, AI-tell humanizer, pre-publish audit, comment and reply drafting, hook extraction, content planning, profile optimization, engager analytics, and thread monitoring; also works in Claude Code.
- [LinkMCP](https://github.com/linkmcp-io/linkmcp) - Gemini CLI extension and remote MCP endpoint for the hosted LinkMCP service, which connects your own LinkedIn account for profile and company lookups, people and Sales Navigator search, inbox, posts, connection requests and work email finding (closed source; paid plans with a 7-day free trial).
- [Linq.es MCP](https://github.com/giulianobr/linqes-mcp) - MCP server: manage Link-in-Bio profiles, `/s/` shortlinks with UTM tags, click analytics, and captured leads over Streamable HTTP (`https://linq.es/mcp`, `lnq_live_` API key), with Claude Code, Cursor, Gemini CLI, and Agent Skill manifests.
- [LMCP](https://github.com/colibird-ai/local-mcp-releases) - Local MCP server and plugins that let an assistant use Mail, Calendar, Contacts, Teams, Slack, WhatsApp, OneDrive, Google Drive, Notion, Outlook and Office files on macOS and Windows.
- [Logo Design Skill](https://github.com/kaankiziltug/logo-design-skill) - Agent Skill for Claude Code, Codex, Gemini CLI, and other agents that runs a full logo workflow, from brief and category research to three tested SVG concepts and a concept checkpoint, then builds favicons, app icons, and presentation boards, backed by a 1,400+ logo reference library.
- [looot](https://github.com/loootai/looot-skills) - 21 Agent Skills that search, price and run 2,500+ data API endpoints (work emails, company and people search, Google results, web pages) with one prepaid balance.
- [Lordevo Shop](https://github.com/forbot26/lordevo-shop-mcp) - MCP server: hosted pay-per-call website, DNS, SEO and data checks for AI agents, paid in USDC on Base via x402.
- [lxask](https://github.com/arxhr007/lxask) - Offline Linux command helper: a local 1.5B model turns plain English into shell commands and checks each one against the man pages before it reaches your prompt. <!-- platform: standalone -->
- [Maestro: Costguard](https://github.com/mbanderas/costguard) - Cost auditor for Codex that flags CI/cron and cloud-spend waste via read-only provider checks, then previews and applies surgical CI workflow fixes locally without writing to provider accounts or pushing git.
- [MakeAIVideo](https://github.com/makeaivideo-ai/mcp) - MCP server: create short-form AI videos with voiceover, AI or stock scenes, captions and music, then post them to TikTok, Instagram or YouTube (hosted at mcp.makeaivideo.ai with OAuth, or npx @makeaivideo/mcp).
- [Manteclaw x402 Tools](https://github.com/manteclaw/manteclaw-x402) - 200 pay-per-call API endpoints for crypto market data, on-chain analytics and dev utilities, paid in USDC on Base via the x402 protocol.
- [Mantis](./plugins/deonmenezes/mantishack) - Autonomous bug bounty hunter for authorized engagements — 7-phase FSM (RECON → AUTH → HUNT → CHAIN → VERIFY → GRADE → REPORT), parallel hunter sub-agents, cryptographic scope enforcement, and BLAKE3/Ed25519 Merkle event logs.
- [Maskbolt](https://github.com/skulitom/Maskbolt) - Claude Code plugin for Maskbolt, Segment Anything (SAM) on the CPU as a local MCP server and skill that cuts objects out of images as transparent PNGs, finds and counts every object, and exports masks and SVG or JSON outlines, with no Python, no GPU and nothing uploaded (needs the maskbolt binary).
- [mathtype-for-word](https://github.com/felimet/mathtype-for-word) - Codex and Claude Code plugin with a local MCP server and Agent Skill that creates editable MathType 7 equations in Word and PowerPoint on Windows, with MathType-native equation numbering and cross-references in Word.
- [MATLAB Simulink Tools](https://github.com/summer521521/MATLAB_Simulink_plugin) - Connects Codex to MATLAB and Simulink through a local MCP server for model inspection, script execution, and engineering workflow automation.
- [mcp-dialect-fix](https://github.com/Salman-Labs/mcp-dialect-fix) - npx stdio proxy that rewrites MCP tool schemas from JSON Schema draft-07 to 2020-12 for Claude Desktop and Cowork, plus an SDK transport wrapper and a CI check.
- [mcp-for-Azgaar](https://github.com/aznan-triks/mcp-for-Azgaar) - MCP server connecting AI assistants to Azgaar's Fantasy Map Generator to inspect geography, manage realms, and edit maps locally.
- [mcp-gatehouse](https://github.com/nickgeorgeseo/mcp-gatehouse) - Python library that adds permission tiers, fail-closed approval gates, and append-only JSONL audit logging with secret redaction inside MCP servers built on the official Python SDK, with no proxy or external policy service (`pip install mcp-gatehouse`).
- [mcp-infer](https://github.com/Emilthelucky/mcp-infer) - Infers MCP tool definitions from TypeScript types and JSDoc for the official MCP TypeScript SDK. <!-- platform: standalone -->
- [mcp-music-studio](https://github.com/linxule/mcp-music-studio) - MCP server for AI music creation: scored ABC notation composition and Strudel live coding, with sheet music rendering, harmony analysis, and MIDI/WAV export.
- [mcp-pin](https://github.com/GautamTalksDev/mcp-pin) - Pins the MCP tool descriptions and schemas your client approved and stops the session when a server changes them, with a signed public log of 400+ servers.
- [mcp-server-ftp](https://github.com/alxspiker/mcp-server-ftp) - MCP server: file management for FTP, FTPS, and SFTP servers, with binary-safe and streamed local transfers, in-place text edits, and SSH key, 1Password, or encrypted-credential authentication.
- [mcpgate](https://github.com/sunwen1983/mcpgate) - Production MCP gateway in Go with API-key auth, per-key rate limiting, caching, Prometheus metrics, OIDC/OAuth2, and pooled backends. Listed on the official MCP Registry.
- [MCPSense](https://github.com/fayzkk889/MCPSense) - MCP server: MIT-licensed local scanner for inspecting MCP configurations and comparing tool metadata against a reviewed reference from a coding assistant or the CLI.
- [mcpsnoop](https://github.com/kerlenton/mcpsnoop) - Wireshark for MCP, a transparent proxy that shows the real traffic between your AI client and MCP servers, fails CI on it and exports it as OpenTelemetry spans.
- [mcptoon](https://github.com/activeing123/mcptoon) - MCP server: one zero-dependency CLI that turns 255 MCP tool schemas into a 581-token name index and fetches the full schema only when a tool is called.
- [MediaWiki MCP Server](https://github.com/olgasafonova/mediawiki-mcp-server) - MCP server: single-binary Go server with 43 tools to search, read, edit and audit any MediaWiki wiki (broken links, orphaned pages, stale content, terminology), plus a `wiki` CLI that shares the same client and bot-password auth.
- [memory-mcp](https://github.com/Donk338/memory-mcp) - MCP server: persistent agent memory with semantic recall served as a remote streamable-HTTP endpoint — your wallet address is your private namespace, no accounts or API keys, paid per call in USDC on Base via x402, with a free wallet-signed tier.
- [MetaMynd AgentSafe Guard – Runtime Governance for AI Agents](https://github.com/Metamynd/agentsafe-guard) - Wrap an AI agent's tools so every call is authorized, signed and audited outside the agent's process, and a refused call never runs.
- [MetaMynd MCP Gateway – AI Agent Security & Governance](https://github.com/Metamynd/metamynd-mcp-gateway) - MCP server: secure tool calls with real-time AI agent policy enforcement, access controls and auditable authorization.
- [MetaMynd OpenShell Integration](https://github.com/Metamynd/openshell-integration) - Proof of concept for MetaMynd authorization middleware in NVIDIA OpenShell, demonstrated with a governed purchasing flow.
- [Mimi Seed](https://github.com/jeonghwanko/mimi-seed-sdk) - App launch ops for Claude Code and Codex: a local MCP server and CLI that drive Google Play, App Store Connect, Firebase, AdMob, and more from local credentials.
- [Minimo](https://github.com/thebareminimo/minimo-mcp) - MCP server: run email, WhatsApp and SMS campaigns, automations, contacts and the shared inbox of a Minimo workspace through its hosted endpoint at https://api.minimo.it/mcp (OAuth or API key).
- [Miro](https://github.com/miroapp/miro-ai) - Official Miro MCP server and agent integrations for Claude Code, Codex, Gemini CLI, Cursor, and other AI tools — read and write Miro boards, create diagrams, extract context from boards, and generate code from designs.
- [Miro MCP Server](https://github.com/olgasafonova/miro-mcp-server) - Self-hosted single-binary Go MCP server exposing 110 tools for Miro boards, covering stickies, shapes, connectors, frames, mindmaps, flowcharts, tags, and bulk operations, with an essentials profile that trims the preload to 14 tools for smaller context budgets.
- [Mnemoverse Memory](https://github.com/mnemoverse/claude-plugin) - Claude Code plugin for hosted AI agent memory over MCP that learns from outcomes: tell it a recalled memory helped or misled and it re-ranks what comes back next, with shared rooms for multi-agent work and browser OAuth sign-in instead of an API key.
- [Mobazha](https://github.com/mobazha/mobazha-skills) - Decentralized e-commerce skills — deploy self-hosted stores, import products from Shopify/Amazon, configure custom domains and Telegram bots, set up Tor privacy, and manage your store via MCP.
- [Monomi](https://github.com/0x41io/monomi) - MCP server: passive external attack surface recon for agents, with subdomain discovery from Certificate Transparency logs, hosting and port/CVE lookups, email spoofing and subdomain takeover checks, and suspicious-IP investigation, each result carrying its source; also a Python CLI with optional evidence-cited AI reports.
- [MorningAI](https://github.com/octo-patch/MorningAI) - AI news tracking skill that monitors 80+ entities across 6 sources (Reddit, HN, GitHub, Hugging Face, arXiv, X) and generates scored daily reports with infographics and message digests.
- [motion-launch-videos](https://github.com/Kimeur/motion-launch-videos) - Claude Code skill that turns a short brief into a looping kinetic-typography launch video, written as one self-contained HTML file and rendered locally to MP4 with motion blur and a seamless loop.
- [Neblex Integration Fabric](https://github.com/neblexhq/neblex-cursor-plugin) - MCP server: build, test and run integration flows across 300+ connectors, with run history and data quality steps, under OAuth.
- [Nestbolt](https://github.com/skulitom/nestbolt-plugin) - Claude Code plugin for Nestbolt, free local sheet nesting that fits SVG or DXF parts onto fixed sheets for laser, CNC, plasma, waterjet, fabric and leather cutting, checks every layout and saves per-sheet SVG/DXF cut files.
- [NetBox MCP Server](https://github.com/mhajder/netbox-mcp) - MCP server giving AI agents structured access to NetBox as a network source of truth.
- [Network-AI](https://github.com/Jovancoding/Network-AI) - TypeScript multi-agent orchestrator shipped as a Claude Code plugin, Gemini CLI extension, and MCP server that adds an atomic shared blackboard, per-agent token budgets, permission gating, and audit trails across 32 agent frameworks.
- [NeverApply](https://github.com/kasovy/neverapply-mcp) - MCP server: hosted remote server (Streamable HTTP, OAuth 2.1) that lets Claude, Cursor, and other MCP clients search and match jobs, tailor resumes, answer screening questions, and apply to jobs only with the user's approval.
- [Newton](https://github.com/kevwillow/newton-senior-engineer) - MCP server: lets your AI agent audit and change your OpenWrt router and Active Directory domain, shows you the plan before anything changes, and won't write a router change until the rollback timer is armed on the router.
- [Nia Teams Agent Bridge](https://github.com/nia-teams/agent-bridge) - Connects local coding agents to Nia Teams group chats with live activity and TaskBar tool approvals. <!-- platform: standalone -->
- [Nimble](https://github.com/Nimbleway/agent-skills) - Web Search Agents that search, browse, extract, and reason across live pages and return cited, schema-enforced results, with self-learning retrieval that improves accuracy and lowers cost per task on repeat work, plus Search and Extract skills for fast raw web data in Claude Code, Codex, Cursor, and Grok Build.
- [Nova Research (CIVAI)](https://github.com/civai-technologies/research-agent-mcp-by-nova-civai) - MCP server: hosted deep research and sourced report generation over live web search; tool discovery is open, tool calls need a Nova account.
- [Nullcost](https://github.com/johnvouros/nullcost-plugin) - Catalog-backed free-tier, free-trial, and cheap developer-tool recommendations for Codex through bundled skills and MCP tools.
- [Obsidian MCP](https://github.com/dharmikbhesaniya/obsidian-mcp) - Typed Model Context Protocol server enabling local and remote AI agents to access Obsidian vaults over stdio and Streamable HTTP with scoped bearer authentication and per-vault permissions.
- [OC ChatGPT Multi Auth](https://github.com/ndycode/oc-chatgpt-multi-auth) - Codex setup skill and OpenCode plugin for ChatGPT Plus/Pro OAuth, GPT-5/Codex presets, and multi-account failover.
- [Oh My Android](https://github.com/ateymoori/oh-my-android) - Free native macOS control panel for the Android Emulator and real phones (dark mode, font scale, RTL, TalkBack, Layout Inspector in dp) with a built-in MCP server so Claude Code, Codex and Cursor can see and drive the emulator. <!-- platform: standalone -->
- [okaypic-video-skill](https://github.com/okaypic/okaypic-video-skill) - Claude Code skill and Python toolchain that turns a script into a finished episode through the okaypic.com video API: character reference sheets, batch MiniMax H3 rendering with generated voices, a local timeline editor with English and Chinese captions, and a one-command final cut.
- [One](https://github.com/withoneai/mcp) - MCP server: connects agents to 1000+ apps such as Gmail, Slack, Stripe and HubSpot to find, document and execute authenticated API actions, hosted at https://mcp.withone.ai/mcp over OAuth or run locally over stdio with `npx @withone/mcp`.
- [OP3 MCP](https://github.com/conorbronsdon/op3-mcp) - MCP server: read-only OP3 podcast analytics, including downloads over time, listener geography, app share, per-episode download counts, and raw download events.
- [open-cross-session](https://github.com/leeguooooo/open-cross-session) - Lets Claude Code, Codex, Pi, Hermes and terminal agent sessions message and wake each other on one machine or across paired LAN computers over a mutually authenticated, encrypted link, with no server or account. <!-- platform: standalone -->
- [open-doc](https://github.com/simonliu-ai-product/open-doc) - Document framework for agents: write React/TSX or import Markdown, render to real A4 pages, and export PDF, HTML, or Word, with bundled Agent Skills and an opt-in MCP server for editing documents.
- [OpenAI-Compatible Images](https://github.com/Syh1906/openai-compatible-imagegen) - Generate, edit, and batch-process images through OpenAI-compatible APIs using a standalone skill or a Codex App plugin with a canvas for annotating edit requests.
- [OpenAny](https://github.com/openanysi/openany-mcp) - The B2A (business to agent) marketplace. One MCP endpoint for 3,200+ APIs and 168+ AI models. Browse free; pay per call. https://mcp.openany.si
- [Openbar](https://github.com/MF-DEEV/Openbar) - Mac and Windows notch app that shows Claude Code and Codex sessions and lets you approve, answer and reply to them from there. <!-- platform: standalone -->
- [openclaw-napcat-plugin](https://github.com/ProperSAMA/openclaw-napcat-plugin) - OpenClaw channel plugin that bridges QQ private and group chats via NapCat OneBot 11, sending text, images, voice and group files.
- [opencode-agy-auth](https://github.com/anthonyhaussman/opencode-agy-auth) - OpenCode plugin providing OAuth 2.0 authentication, model fetching, and quota tracking for the Antigravity CLI.
- [opencode-cache-hit](https://github.com/zhumengzhu/opencode-cache-hit) - OpenCode sidebar plugin showing prompt cache hit rate, token usage, and cost with sub-agent session rollup.
- [opencode-cmd-provider](https://github.com/rashidrazak/opencode-cmd-provider) - OpenCode plugin that registers Command Code as a provider so you can run its models and plans inside OpenCode, with a sidebar showing tier, allowances, and deal rates.
- [opencode-stay-awake](https://github.com/AuroraAeon/opencode-stay-awake) - OpenCode plugin that holds a system sleep inhibitor while a session is running, using caffeinate on macOS and systemd-inhibit on Linux, and releases it as soon as the work finishes.
- [opencode-visual-cache](https://github.com/Hotakus/opencode-visual-cache) - OpenCode TUI plugin that displays real-time token cache hit rate, token usage, cost savings, and provider balance in a sidebar.
- [opencode-visualiser](https://github.com/psinetron/opencode-visualiser) - OpenCode plugin that renders live agent sessions as an animated pixel-art office with per-agent characters.
- [OpenProject Codex](https://github.com/varaprasadreddy9676/openproject-codex-plugin) - OpenProject integration for Codex with project, team, work package, bulk workflow, boards, wiki, meeting, attachment, and reporting support.
- [OpenZine](https://github.com/JosssphZhou/openzine) - Agent skill for Claude Code and Codex that turns a PDF or a folder of page images into a page-turning 3D booklet, saved as one offline HTML file.
- [Ophis](https://github.com/ophis-fi/skills) - Onchain token swaps for Codex via the hosted Ophis MCP server, MEV-protected and gasless, built on CoW Protocol.
- [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay) - MCP server: record and replay coding-agent runs, exposing recorded traces for offline inspection.
- [OrgX](https://github.com/useorgx/orgx-codex-plugin) - MCP access and initiative-aware skills for organizational workflows.
- [orionbelt-analytics](https://github.com/ralforion/orionbelt-analytics) - MCP server: analyzes database schemas, generates RDF/OWL ontologies with SQL mappings, and validates Text-to-SQL with fan-trap detection.
- [OutlierKit](https://github.com/adchat/outlierkit-mcp) - MCP server: YouTube research for AI assistants, with read-only tools for outlier videos, channels, transcripts, comments and keyword volumes.
- [Overleaf LaTeX](https://github.com/MarcoDotIO/overleaf-latex) - Local MCP/Codex plugin for creating and editing Overleaf projects.
- [Oxidized MCP Server](https://github.com/mhajder/oxidized-mcp) - MCP server for searching, comparing and backing up network device configurations stored in Oxidized.
- [Oya Browser](https://github.com/OyadotAI/oya-browser) - MCP server, agent skill and desktop browser that give agents real signed-in browsers: start_browser, analyze_page, click and type, several agents each in their own tab beside the person, and model-free replay of recorded workflows.
- [P-999K](https://github.com/lazy9sascha/p-999k) - Local-first Rust + SQLite mailbox hub and stdio MCP server (plus Orca plugin) for consulting external agents in their own apps and A2A 1.0 endpoints with atomic reply and ACK.
- [Panda Greetings](https://github.com/Gerti05/panda-greetings-mcp) - MCP server: shows ready-made greeting card designs for an occasion with your card message already inside, each opening on pandagreetings.com to order as a printed card mailed in the US or a group card; hosted, read-only, no API key.
- [PANews Agent Toolkit](https://github.com/panewslab/skills) - Crypto and blockchain news discovery, authenticated creator publishing workflows, and page-to-Markdown reading.
- [PapersFlow](https://github.com/papersflow-ai/papersflow-codex-plugin) - Paper discovery, citation verification, graph exploration, and DeepScan analysis.
- [Parent Recap](https://github.com/kinlace/parent-recap) - Claude Code and Codex plugin that turns school, daycare and club messages into one evening email for parents in Europe, starting with Finland (Wilma, eVaka, Eepos, MyClub, school email and class WhatsApp groups), with action items and calendar events, in Finnish, English and Chinese to start and more languages coming for immigrant families.

- [ParlayAPI](https://github.com/JacobiusMakes/parlay-api-mcp) - Python MCP server for sports odds, player props, public event discovery, and account usage; account data tools require your own API key and allowances.
- [PDFtoAgent (Dow Theory MCP)](https://github.com/babaksh/PDFtoAgent) - Turnkey FastMCP server built with the PDFtoAgent pipeline, extracting 100+ deterministic tools from the book into a unified RAG + Skill + Tools bundle.
- [peepshow](https://github.com/t0mtaylor/peepshow) - Gemini CLI extension registering `/peepshow:slides` and `/peepshow:sink` (with Claude Code, Cursor, Windsurf, Cline, and Codex manifests alongside) that turns videos, YouTube links, live streams, and animated GIF/APNG/WebP into an ordered timeline of frames plus a transcribed audio track, then fans each run out to 95 pluggable sinks across SQL, vector stores, object storage, chat, and issue trackers.
- [pg-perf-mcp](https://github.com/gouranshul/pg-perf-mcp) - Read-only MCP server that lets AI assistants diagnose PostgreSQL performance: slow queries, EXPLAIN plans, index advice, locks, and the queries inside database functions.
- [phone-sms](https://github.com/h-3303/phone-sms) - MCP server and Claude Code plugin that reads and sends SMS through the user's own Android phone over KDE Connect on the local network, with no cloud relay, sending only after the user approves recipient and text.
- [Phở Research Tools](https://github.com/thaohienhomes/pho-research-tools) - MCP server: verifies reference lists against Crossref, PubMed and OpenAlex, flags retracted papers, finds real papers, evidence, open datasets and research software, and builds citations and PRISMA diagrams, hosted at https://mcp.pho.chat/mcp with a free tier that needs no key.
- [pi-recall](https://github.com/pratikgajjar/recall) - pi extension that lets an agent search your past AI chat history across Cursor, Claude Code, Codex, and pi, backed by a local SQLite FTS5 index.
- [pi-visor](https://github.com/laveesingh/awesome-pi-extensions) - Pi extension that collapses every tool call to two lines and each agent run into a bounded two-layer frame you expand by click or Ctrl+O, with a live turn bar and one-line thinking summaries. Install: `pi install npm:pi-visor`.
- [Pinlyx](https://github.com/Pinlyx/pinlyx-agent-kit) - Claude Code plugin marketplace, Gemini CLI extension, Kiro power and agent skills for the Pinlyx remote MCP server (CRM inbox, deals, social publishing, ad reports) with OAuth sign-in.
- [PinnFeed](https://github.com/pinnfeed/pinnfeed-mcp) - MCP server: hosted Streamable HTTP endpoint for live and prematch Pinnacle odds, no-vig fair prices, price drops and closing lines in Claude, Cursor, VS Code, Codex and ChatGPT, using your own PinnFeed API key (free tier available).
- [Pixelbolt](https://github.com/skulitom/pixelbolt-plugin) - Claude Code plugin for pixel art and sprite animation from editable JSON recipes, with particle and fluid effects, exported as PNG sprite sheets, GIF, APNG or video frames, locally with only Node.js 20+.
- [PixelLab Pip](https://github.com/Shilo/pixellab-pip) - An unofficial, agent-agnostic Agent Skill for creating, editing, and animating pixel-art assets from plain-language requests, routing each task to PixelLab MCP tools, API endpoints, or editor workflows.
- [Plancast](https://github.com/sarthakdabhi/plancast) - Local-first macOS CLI that helps developers and researchers turn Markdown, text, PDFs, and public articles into two-host audio briefings.
- [plane-codex-mcp](https://github.com/Bene-2020/plane-codex-mcp) - Codex plugin that captures project work events and syncs tasks, bugs, decisions and risks to Plane via a local SQLite outbox.
- [plori](https://github.com/plori-ai/codex-plugin) - Create and drive plori cloud agents (each an AI agent on its own cloud computer) over plori's remote MCP server, with OAuth auto-discovery.
- [PlushSource MCP](https://github.com/quickman924/plushsource-mcp) - MCP server: search, filter and compare the 55 custom plush manufacturers listed on [PlushSource](https://plushsource.com) by country, MOQ, lead time, OEM/ODM and claimed certifications, with facts taken from each manufacturer's own website; runs locally over stdio with no API key.
- [poe-fallback-bot](https://github.com/manteclaw/poe-fallback-bot) - Poe server-bot template with primary-to-fallback LLM failover, so one provider's outage doesn't kill your bot. <!-- platform: standalone -->
- [POPA Recon](https://github.com/lightsmite/popa-recon-mcp) - MCP server: zero-auth Web3, DeFi, token contract risk, and on-chain deep research (`https://poparecon.com/mcp`) plus Python STDIO bridge (`uvx popa-recon-mcp`). <!-- platform: standalone -->
- [Poptin - Email Marketing & Pop Ups](https://github.com/Poptin-LTD/Poptin-MCP) - MCP server: connects over OAuth to compare signup popup and form performance, build audience segments, and draft email marketing campaigns for review.
- [Portway](https://github.com/rath/portway) - A local HTTP proxy for Claude Code, Codex, and OpenAI-compatible endpoints on vLLM or SGLang that sends each turn as a zstd delta against the previous one: about 1 KiB, not the whole context.
- [PostEverywhere](https://github.com/posteverywhere/claude-plugin) - Social media scheduler plugin: write, schedule and publish posts to Instagram, TikTok, YouTube, LinkedIn, X, Threads, Pinterest, Bluesky and more, plan a content calendar and see analytics, through a hosted MCP server and 15 skills ([posteverywhere.ai](https://posteverywhere.ai)).
- [Postlint MCP](https://github.com/conorbronsdon/postlint-mcp) - MCP server: checks social drafts against X, Bluesky, LinkedIn, Threads, Mastodon, and Discord length rules, including t.co URL weighting and grapheme counting, with no authentication or network access.
- [powercontext](https://github.com/oceanbase/powercontext) - Context and long-term memory service exposing MCP, HTTP, and agent plugins for cross-session recall and handoff. <!-- platform: standalone -->
- [prompt-to-asset](https://github.com/MohamedAbdallah-14/prompt-to-asset) - Route image-generation prompts to 30+ models (DALL-E, Stable Diffusion, Flux, Midjourney, and more) through a single MCP interface. Install: `npm install -g prompt-to-asset`.
- [Pronounce](https://github.com/anzy-renlab-ai/pronounce) - Pronounce developer jargon out loud: an MCP server (lookup/search) and skill backed by a 1,721-entry sourced dictionary with IPA, audio, and cited pronunciations for kubectl, nginx, YAML, JWT, and more.
- [Pulse CC](https://github.com/fatwang2/Pulse) - Claude Code plugin that shows a stock and crypto watchlist above the prompt, with a `/pulse` panel to manage tickers and an optional local MCP connection to Pulse for Mac watchlists.
- [QAmcp](https://github.com/QAmcp/qamcp-cli) - Command-line tester for MCP servers: checks the connection, tool descriptions, safety labels, hidden instructions, bad inputs, leaked secrets and responses, with a GitHub Action for CI. <!-- platform: standalone -->
- [Quota Boss](https://github.com/CrazyToto/quota-boss) - Turns Claude Code or Codex into a boss that splits one prompt across your AI subscriptions and free models by skill and remaining quota, runs parts in parallel and checks every result. <!-- platform: standalone -->
- [QVeris Agent Toolkit](https://github.com/QVerisAI/qveris-agent-toolkit) - MCP server: connects AI assistants to [QVeris](https://qveris.ai/) professional data and tools through hosted Streamable HTTP or local stdio, with discovery, inspection, parameter validation, execution, and usage audits.
- [RankControl](https://github.com/rankcontrol/rankcontrol) - Claude Code plugin for the RankControl CLI: plan, write and publish SEO articles to your own CMS, then check Google rankings, site traffic and AI citations from the terminal.
- [RAPR AI](https://github.com/rawalrahul/raprai) - Run Claude Code, Codex, Ollama and other agents side by side on your own machine, with group chats and control from the browser, Telegram or WhatsApp. <!-- platform: standalone -->
- [Ratchet](https://github.com/baisethomas/Ratchet) - Verification playbook and Claude Code plugin for coding agents at any capability tier: a model-agnostic AGENTS.md contract, a destructive-command guard, a stop gate that runs your checks before "done", and skills that reproduce a bug and prove its regression test can fail; the same skills load in Codex from `.agents/skills/`.
- [RAWRS](https://github.com/winvinayainfosystemsindia/RAWRS---V1) - Accessibility remediation tool that turns PDFs into accessible documents for blind readers, drafting headings, tables, reading order and AI alt text for a person to review. <!-- platform: standalone -->
- [Read Image](https://github.com/ZXY1240/read-image) - Read local images, videos, web pages, and Windows screenshots through Doubao, GLM, or Qwen-compatible vision APIs.
- [Reduck Agents](https://github.com/reduck-ai/agents) - Claude Code plugin marketplace and agent skills that discover, run, and create browser automation scripts through the Reduck MCP in your own logged-in Chrome, with reference agents for GEO audits and SaaS invoice retrieval.
- [Remotion Plugin](https://github.com/tim-osterhus/codex-remotion-plugin) - Build parameterized Remotion videos in Codex with the official Remotion docs MCP, composition scaffolding, and a data-driven launch-video workflow.
- [REQL](https://github.com/sh1zen/REQL) - Local CLI that builds a searchable graph of code, tests, and documentation and gives coding agents shared memory for decisions, verification results, and handoffs. <!-- platform: standalone -->
- [Research Figure Kit](https://github.com/yss-off/research-figure-kit) - A Codex plugin for research diagrams and scientific plots, with editable sources, reproducible workflows, and explicit validation records.
- [respira-wordpress-mcp](https://github.com/respira-press/respira-wordpress-mcp) - MCP server: exposes WordPress page builders, posts, SEO and site tools to AI agents.
- [RestoSignals](https://github.com/paperandbeyond23-gif/restosignals-mcp) - Claude Code plugin and Agent Skill for the hosted RestoSignals MCP server: find US restaurants and bars 1-6 months before they open, scored from public liquor-license, food-permit and business filings, with owner contact (free API key).
- [rewe-shopping](https://github.com/StardawnAI/german-grocery-plugins) - Codex and Claude Code skills plugin to shop REWE in Germany for pickup: offers, basket, earliest slot, recipes; orders only after confirmation.
- [riskdebt](https://github.com/oriebalzyuot96/riskdebt) - Offline security scanner CLI in Go, Node.js and Python that flags leaked secrets, compromised or unpinned dependencies, end-of-life runtimes, risky AI-agent and MCP configs, and unsafe GitHub Actions workflows, each with a fix and CWE/OWASP tags. <!-- platform: standalone -->
- [ru-text](https://github.com/talkstream/ru-text) - Russian text quality — ~1,044 rules for typography, info-style, editorial, UX writing, and business correspondence.
- [RunAPI MCP Server](https://github.com/runapi-ai/mcp) - MCP server for AI image generation, AI video generation, AI music creation, text-to-speech, prompt search, and model discovery.
- [Rust Reverse Engineering](https://github.com/jingjing2222/rust-reverse-engineering-skill) - Reverse engineer Rust binaries and libraries: triage targets, demangle symbols, recover crate namespaces, and map panic, unwind, async, and FFI paths.
- [RZLT](https://github.com/therzlt/rzlt-mcp) - MCP server: no-auth access to RZLT's services, case studies, site search and fit check, a free website AI-readiness check, and a contact tool that sends only after the user approves the text, over Streamable HTTP.
- [sagemath-mcp](https://github.com/XBP-Europe/sagemath-mcp) - MCP server: evaluates SageMath expressions for agents in an isolated worker after checking the syntax tree against an allowlist.
- [Sando](https://github.com/yuzushi-dev/sando) - Plugin for Claude Code and Codex that caps oversized tool output, salvages key lines, stores full artifacts, and redacts secrets.
- [Scalekit MCP Server](https://github.com/scalekit-inc/scalekit-mcp-server) - MCP server: lets Claude Code, Codex, Cursor and other MCP clients set up and manage Scalekit agent integrations (600+ connectors, 35,000+ tools, per-user OAuth) plus environments, organizations, users, roles and scopes.
- [Scarwise](https://github.com/DomitorAI/scarwise) - Local tool-safety layer for coding agents that learns from failed calls, free to use under a custom license restricting modified redistribution and resale. <!-- platform: standalone -->
- [Scento Perfume API](https://github.com/Scento-com/perfume-mcp-server) - MCP server: perfume and fragrance answers for AI assistants from Scento's verified database of 1,600+ perfumes, with notes, scent families, similar perfumes, raw materials and houses; free, no API key.
- [Scholar Feed](https://github.com/YGao2005/scholar-feed-mcp) - MCP server over 600k+ CS/AI/ML papers: rank by citations or forecast rising impact, trace 23.2M citation edges, and pull full text and BibTeX; `npx -y scholar-feed-mcp`.
- [ScrapeGraph AI](https://github.com/ScrapeGraphAI/just-scrape) - AI-powered web scraping CLI to search, scrape, extract structured JSON, crawl, and monitor web pages via the ScrapeGraph AI API.
- [SCVD General Store](https://github.com/seancrecord/scvd-general-store-repo) - Skills and hosted MCP for x402 endpoint preflight, signed receipt verification, and evidence-backed agentic commerce workflows.
- [search1api-mcp](https://github.com/superagents-lab/search1api-mcp) - MCP server providing web search, news, page crawling, sitemaps, and trending topics via Search1API.
- [SearchApi MCP](https://github.com/SearchApi/searchapi-mcp) - MCP server: SearchApi's hosted Streamable HTTP server at `https://www.searchapi.io/mcp`, with OAuth or an `X-MCP-Token` header, giving AI assistants real-time Google (web, Maps, Shopping, Flights, Hotels, News, Scholar), Bing, YouTube, Amazon and 100+ other search engines as structured JSON.
- [sectionsight](https://github.com/Majny/sectionsight) - Claude Code skill that sets up cookieless, privacy-first website analytics (time per page section, consent banner, Slack or e-mail reports, health alerts) and proves the privacy claims with a headless-browser check.
- [SellerForge](https://github.com/SellerForgeAI/sellerforge-mcp) - MCP server: hosted, closed-source Amazon seller data server at `https://www.sellerforge.ai/api/mcp` that gives agents read-only OAuth access to a seller's own account health, FBA inventory, reimbursements, Plan of Action cases, keywords, listing audits and campaigns.
- [send21](https://github.com/send21io/mcp) - MCP server: remote Streamable HTTP server at https://send21.io/mcp for non-custodial pay links and payment drafts; no key can move funds, and the person signs and sends the payment from their own wallet.
- [SEO Dungeon](https://github.com/avalonreset/seo-dungeon) - Gamified local SEO audits that turn website issues into 16-bit dungeon battles for Codex, Claude, and Gemini CLI workflows.
- [SEO GSC Wizard](https://github.com/jbobbink/seo-gsc-wizard) - Claude Code, Cursor and Gemini CLI plugin with 34 SEO skills (site audits, traffic-drop diagnosis, content decay, cannibalization, indexing, migrations, client reports) on top of the hosted GSC Wizard MCP server, which reads your Google Search Console, Bing Webmaster Tools, GA4, Merchant Center and Yandex data over OAuth with a GSC Wizard account.
- [Seonix](https://github.com/seonix-ai/mcp) - Connects Claude Code, Codex and Cursor to your Seonix SEO project through the hosted Seonix MCP server with OAuth sign-in (Site Health and fix plan, Google Search Console, keyword clusters, draft scoring, eleven SEO playbooks) plus three skills that fix the site in code and ship content; writes run only after you confirm, and the server requires a paid Seonix plan.
- [Serply Agent Skills](https://github.com/serply-inc/skills) - Agent Skill and Claude Code plugin that teaches coding agents to pull live Google Search, Scholar, News, Maps, Jobs, Bing, Amazon and Reddit results and scrape URLs to markdown through the Serply API or its hosted MCP server.
- [Session Panel for Claude Code](https://github.com/bkaluza/vscode-claude-panel) - MIT VS Code extension that lists your Claude Code terminal sessions in a sidebar panel with live status (working, idle, needs you), subagents and context usage, opens them in named, coloured terminals with Cmd+1–9 switching, and reopens them after a restart. <!-- platform: standalone -->
- [Sessionbus](https://github.com/antst/sessionbus-peers) - Connects independently started Claude Code, Codex, Grok, Qwen, OpenCode and Kilo sessions and custom tools through an open bus protocol for live messaging and optional managed sessions across products and hosts, while keeping native harnesses.
- [SessionCost](https://github.com/kish21/sessioncost) - Shows how many tokens each turn and call of a Claude Code, Codex, Cursor or Antigravity session sent, what it cost, and measured fixes to send fewer.

- [Settled](https://github.com/justinedwardvolmer/settled-skill) - Agent skill and Claude Code plugin that checks an x402 endpoint against independent evidence (live probes, paid test purchases, on-chain payments) before an agent pays it.
- [Shellway](https://github.com/sandeepkumar466/shellway-agent) - Claude Code, Codex, Cursor and Gemini CLI plugin that adds the hosted Shellway MCP server (`https://mcp.getshellway.com/mcp`, OAuth sign-in) and a skill, so the agent can run commands and work with files on your own Windows, Mac or Linux computers and servers, which connect outbound only with read-only mode, allowed folders and blocked commands enforced on the machine.
- [ShipStatic for Antigravity](https://github.com/shipstatic/antigravity) - Antigravity plugin that adds the hosted ShipStatic MCP server and its publish-online skill, so Antigravity publishes static sites with no account and returns a link to share.
- [Shipvela](https://github.com/stefanautomateed/shipvela-codex) - MIT client bundle for owner-confirmed static website and GitHub publishing through a proprietary, account-based hosting service with OAuth MCP, exact deployment tracking, and plan limits.
- [Shotbase](https://github.com/route1-ai/shotbase) - Self-hostable screenshot API and MCP server returning page screenshots plus structured data, with AI extraction running on your own model including a local Ollama so page content never leaves your network.
- [Shots](https://github.com/hitSlop/shots) - Agent-native App Store screenshot, app icon, ASO, and localization workflows through the hosted Shots MCP server.
- [SightRadar Face Recognition API MCP](https://github.com/sightradar-hq/sightradar-mcp) - MCP server: official server for the SightRadar face recognition API to index photos, find every photo of a person from one selfie, compare and detect faces, and run batches, as a remote OAuth endpoint or a local npx server.
- [site-spec](https://github.com/ariaxhan/site-spec) - MCP server for website audit and auto-fix: 40 checks across SEO, accessibility, privacy, structured data and AI searchability, tools audit_site/fix_issue/compile_spec/list_checks; `npx -y site-spec-mcp`.
- [sitemd](https://github.com/sitemd-cc/sitemd) - Build websites from Markdown via MCP — 22 tools for creating pages, generating content, validating, running SEO audits, configuring settings, and deploying static sites to Cloudflare Pages.
- [Skill-Atlas](https://github.com/danielLublinsky/Skill-Atlas) - A third tier for Claude Code skills — dormant, zero tokens, still findable. Search a graph of your collection instead of preloading it.
- [SkyAccess](https://github.com/sky-access/skyaccess-mcp) - Search 5,000+ live empty leg flights, get charter price estimates and booking links; no account or API key.
- [Slashbooks](https://github.com/giltotherescue/slashbooks) - Local-first AI bookkeeping plugin for Claude Cowork, Claude Code, and Codex that imports bank activity, closes the month, answers questions, and exports accountant-ready files for cash-basis businesses.
- [SlickTrip](https://github.com/sliktrip/slicktrip-mcp) - MCP server: live flight, hotel and seat prices, cheapest-day calendars, and price-drop and seat alerts by email or text, hosted with OAuth sign-in.
- [SoapBridge](https://github.com/harshhh28/soapbridge) - Generate a REST API, an OpenAPI spec, and an MCP tool server from any WSDL SOAP service, with read-only and destructive tool annotations inferred from operation names and overridable in config. <!-- platform: standalone -->
- [Social Fetch](https://github.com/social-freak-ltd/socialfetch-mcp) - MCP server: public profiles, posts, comments, transcripts and search from TikTok, Instagram, YouTube, X, Reddit and LinkedIn. Hosted endpoint with OAuth, plus an MIT licensed stdio server for clients that only run local servers.
- [SocialMediaScraper MCP adapter](https://github.com/aistudio12/socialmediascraper-mcp) - MCP server: discover 197 social-media API operations and preview authenticated requests offline, with prepaid execution disabled by default and explicit budget controls.
- [Soku CLI](https://github.com/About-Intelligence/soku-cli) - Claude Code, Codex and Cursor plugin and CLI that lets coding agents read Google, Meta, TikTok and ChatGPT Ads, GA4 and PostHog data through a Soku workspace and prepare campaign changes that run only after a person approves them.
- [SolidPing](https://github.com/fclairamb/solidping-plugin) - Uptime monitoring plugin for Codex and Claude Code over the hosted SolidPing MCP server: checks across 40+ types, incidents, failure diagnosis and status pages, with every write confirmed first.
- [SolidWorks GPT Plugin](https://github.com/Erfouni/solidworks-GPT-plugin) - Knowledge-backed SolidWorks design and validation workflows for Codex with standards lookup, CAD evidence gates, and consent-based session learning.
- [spanish-top-tech-companies](https://github.com/pugarte7/spanish-top-tech-companies) - MCP server: salaries at tech companies in Spain from Levels.fyi, by company, role, region and experience, plus the open postings at those companies for an agent to search and apply to, hosted with no sign-in.
- [SpineCodex](https://github.com/GhabiX/SpineCodex) - Open-source OpenAI Codex CLI distribution (@spinejit/spine-codex) with built-in subtask-tree context compilation that preserves prompt-cache prefixes and cuts long-horizon token costs by 32%–74%. <!-- platform: standalone -->
- [Spotify Play Count MCP](https://github.com/GeminiGeorge22/spotify-play-count-mcp) - MCP server: Spotify play counts for any track, album, artist or playlist, plus artist monthly listeners and followers, run on your own Apify account.
- [Starpop](https://github.com/starpopai/plugins) - Claude Code and Codex plugin that generates on-brand image, video, voiceover and music ads from your saved brands and products via Starpop's MCP server.
- [Statsnet MCP](https://github.com/usenetstate/statsnet-mcp) - Background check any company in the world: registration, executives, courts and finances. Remote MCP endpoint https://statsnet.co/mcp; registry id `io.github.usenetstate/statsnet`.
- [Storyflo](https://github.com/droplinked/storyflo-codex-plugin) - Agentic newsroom over a hosted MCP server with narrated briefings, a news-versus-prediction-market Divergence Index, and a searchable declassified archive.
- [Substack MCP](https://github.com/conorbronsdon/substack-mcp) - Safe Substack creator operations across publications: rich drafts, Notes, analytics, and consented subscribers; long-form posts stay draft-only, while Notes publish immediately.
- [Superchat](https://github.com/yibie/superchat) - Native Emacs AI agent with an append-only SQLite Tape for cross-session memory, built-in buffer/file/Elisp tools with tiered permissions, background timers, and `/learn` to distill working code into reusable typed skills. <!-- platform: standalone -->
- [Synta MCP](https://github.com/Synta-ai/n8n-mcp-codex-plugin-synta) - Build, edit, validate, and self-heal n8n workflows with Synta MCP tools and Codex-ready workflow guidance.
- [SysKnife](https://github.com/lacs-project/sysknife) - Linux sysadmin co-pilot as an MCP server for Codex: plain-language requests become typed, risk-classified actions that a privileged daemon runs only after out-of-band terminal approval, with an Ed25519-signed audit chain and automatic rollback.
- [Taisly Agent Kit](https://github.com/taisly/agent) - Publish short-form videos to TikTok, Instagram Reels, YouTube Shorts, X, and Facebook from Codex with the Taisly MCP server and bundled social media posting skill.
- [Talivia Agent Kit](https://github.com/talivia-group/agent) - Install and verify revenue-first website analytics from Codex, connect payment attribution, and identify which traffic sources and customer journeys become revenue.
- [Tally](https://github.com/PratikRai0101/tally) - Native macOS menu bar app with live Claude Code, Codex and OpenCode quota meters, reset countdowns and pace alerts, plus a cross-platform Wrapped of your AI coding usage (`npx tally-menubar wrapped`). <!-- platform: standalone -->
- [Tanod](https://github.com/tanod-labs/tanod-mcp) - Remote MCP server with 140+ pay-per-call tools for PDF, OCR, images, web pages and chain reads; free daily allowance, then x402 USDC on Base or Polygon.
- [Tapetide](https://github.com/Tapetide-hq/nse-bse-indian-stock-market-data-mcp) - Indian stock market MCP server: research, screen and track about 8,200 NSE and BSE stocks from Claude, ChatGPT, Cursor or any MCP client.
- [Tapline](https://github.com/TaplineData/tapline-mcp) - MCP server: hosted, closed-source server at `https://api.tapline.sh/mcp` (OAuth or API key) with four read-only tools that find, inspect and call endpoints returning structured JSON from YouTube, TikTok, Instagram, X, LinkedIn, Airbnb, Zillow, Google Maps and Brave Search.
- [Task Scheduler](https://github.com/6Delta9/task-scheduler-codex-plugin) - OpenAI Codex plugin and local MCP server for turning task lists into realistic schedules with blocked dates, capacity overrides, overflow tracking, and markdown planning output.
- [Telnyx](https://github.com/team-telnyx/ai) - Telnyx toolkit for AI agents bundling Claude Code, Cursor, Gemini CLI, and OpenCode plugins, an agent toolkit for OpenAI/LangChain/CrewAI/Vercel AI SDK, a hosted MCP server, and a one-command CLI for messaging, voice, numbers, and account management.
- [Terraform Boundary](https://github.com/somesh-ghaturle/agentic-boundary-terraform-skills) - Claude Code, Codex, Cursor, and Windsurf skill that deploys AI agents on AWS, Azure, GCP, or Snowflake with Terraform while keeping a human in the loop: a hook blocks agent-run apply and destroy, only a human at a terminal can apply after typing the plan's fingerprint, and each change gets an evidence record for regulated-environment reviews.
- [Thermal-Fluid Research Workflow](https://github.com/hanhuark/mechanical-engineering-research-skill) - Thermal-fluid mechanical engineering research workflow for literature review, technical writing, data analysis, presentations, proposals, coding, and AI/ML tools.
- [ThoughtProof MCP](https://github.com/ThoughtProof/thoughtproof-mcp) - Local MCP pre-action verification for agents: mandate + proposed action → ALLOW/BLOCK/UNCERTAIN; execute only on ALLOW.
- [Threads Analytics](https://github.com/ridemountainpig/threads-analytics) - Self-hosted Threads analytics dashboard with an OAuth-protected, read-only MCP server for querying synced posts, performance metrics, and follower history.
- [ThreadShelf](https://github.com/ChrystianSchutz/ThreadShelf) - MCP server: local-first semantic and exact search over your archived ChatGPT, Claude, Google AI Studio, OpenRouter, LM Studio and Grok conversations, with a web UI, CLI and HTTP API on the same index.
- [TikTok Skills](https://github.com/sergebulaev/tiktok-skills) - Codex-ready TikTok marketing bundle with a native .codex-plugin manifest and 8 skills: 3-second hook scripting (spoken line plus on-screen text), caption and hashtag writing under the 2,200-char API limit, trend mapping, profile optimization, AI-tell humanizer, and comment drafting; publishes through Publora with approval before anything goes live; also works in Claude Code.
- [tlgr](https://github.com/tlgrcli/tlgr) - Claude Code plugin and Agent Skill for operating a personal Telegram account through the tlgr CLI over MTProto, with JSON output and webhook event push.
- [TokenDefrag](https://github.com/yuseferi/token-defrag) - CLI that cuts prompt tokens in long Claude Code and OpenCode sessions by shortening bulky tool output before the model reads it and condensing old Claude Code turns in opt-in live mode (estimated 26% saving on 200+ call sessions in the author's 30-day history; 28.4% fewer prompt tokens in a hosted OpenCode test), with offline savings estimates from past sessions. <!-- platform: standalone -->
- [Toolbox POD](https://github.com/Toolbox-POD/toolbox-pod-mcp) - MCP server: hosted, closed-source server at `https://mcp.toolboxpod.com/mcp` (OAuth sign-in) to design custom tees and hoodies, see mockups, and order prints made and shipped from Utah, with a Claude Code plugin, Cursor plugin, Grok plugin and Gemini CLI extension in the repository.
- [Tote](https://github.com/generalmachines/tote-plugin) - Claude Code plugin with a hosted OAuth MCP connector (`https://tote.machinecommerce.co/mcp`, no API key) that remembers your sizes and taste to find deals that fit, checks 90 days of price history to tell if a sale is real, and saves items or Deal Watch price alerts, with a Gemini CLI extension in the repository.
- [Touchline Wire MCP](https://github.com/touchlinewire/touchlinewire-mcp) - MCP server: live Premier League football tactical intelligence with 16 read-only tools for AI predicted starting lineups, squad injury wires, referee disciplinary dossiers, official standings, and tier-graded transfer rumours; no API key required.
- [Transformer.gg](https://github.com/NBV-AppFactory/transformer-mcp) - MCP server: remote Streamable HTTP server at https://transformer.gg/mcp (OAuth 2.1 or workspace API key) for booking sponsored posts from X creators, finding matched creators, sending offers, and tracking clicks and conversions, with a CLI and agent skills.
- [TravelLog](https://github.com/jarm-dev/travellog-mcp) - MCP server: hosted (not open source) OAuth connector for the TravelLog trip planner and travel log that lets an AI assistant read trips, itineraries, notes, expenses, travel history and places lists, file its ideas as suggestions, and add bookings, entries, expenses or whole past trips you ask for, with per-connection consent, a read-only option and personal access keys for your own bots.
- [Tresca](https://github.com/northlarkhq/tresca-mcp) - MCP server: hosted, read-only Streamable HTTP server (`https://tresca.app/mcp`, no auth) that searches MCP servers and agent skills for engineering software (CAD, BIM, FEA, CFD, EDA, PLC), with sourced facts and install steps; ships with a Claude Code plugin, Gemini CLI extension and agent skill.
- [Tripo Studio for Codex](https://github.com/GrinZero/tripo-studio-plugin) - Unofficial Codex plugin using an existing Tripo Studio account and credits for 3D generation, texturing, rigging, animation, and Blender-assisted export.
- [TweetClaw](https://github.com/Xquik-dev/tweetclaw) - OpenClaw plugin that adds Twitter search, follower exports, account monitoring, media, and approval-gated X actions to an agent.
- [UberLLM](https://github.com/PSA-Team-source/uberllm) - Claude Code and Codex plugin with a hosted MCP server and a setup skill that let an agent make images and videos, check model prices and balance, and run on one OpenAI- and Anthropic-compatible UberLLM API key (prepaid, key required).
- [ultrafast](https://github.com/ultrafastmov/ultrafast) - Claude Code plugin and Gemini CLI extension that bundle the ultrafast skill and the local `uf mcp` server (20 tools), so an agent can make and edit videos as JSON documents rendered on a Metal or Vulkan GPU.
- [ultramotion](https://github.com/sunsiyuan/ultramotion) - Motion-template skills for Claude Code and Codex that turn one prompt into a finished vertical video with music: Liquid Glass, Kinetic Type, Hand-drawn Explainer and Variety Captions.
- [UndoHaven](https://github.com/Antipas/undohaven) - Unofficial, third-party end-to-end encrypted snapshots, rollback and machine migration for the dsh agent runtime, with an open source client and a free tier. <!-- platform: standalone -->
- [unic](https://github.com/DevopsArtFactory/unic) - Local MCP server exposing read-only AWS inspection tools to AI agents, including capability discovery, Backup vault listing, and context sync previews.
- [Unified AI System](https://github.com/happy520ai/unified-ai-system) - Self-hosted AI gateway for Codex with provider-free prompt enhancement, governed MCP tools, and a credential-free Docker path.
- [unslop](https://github.com/MohamedAbdallah-14/unslop) - Strip AI writing patterns from text output — removes filler phrases, hedging language, and generic constructs to produce cleaner written content. Install: `npm install -g unslop`.
- [uploads](https://github.com/buildinternet/uploads) - Agent skills, MCP server, and CLI that host screenshots, files, and other artifacts at stable public URLs for embedding in GitHub PRs and issues ([uploads.sh](https://uploads.sh)).
- [Upwork Autopilot](https://github.com/klajdikkolaj/upwork-autopilot) - Controlled Upwork job search, qualification, and proposal submission sessions through a dedicated Chrome profile.
- [UXKIN](https://github.com/uxkin/agent) - Hosted MCP server and free skills that give Claude Code, Codex, Cursor and other agents real iOS app screens, user journeys and website design systems to reference before building UI.
- [Val Town](https://github.com/val-town/plugins) - Build and deploy serverless TypeScript on Val Town from Codex — hosted MCP server plus skills for HTTP vals, cron, SQLite, email, OAuth, and React UI.
- [Valmera MCP](https://github.com/ABO3SKRALMASAOODI/valmera-mcp) - MCP server: authenticated AI video editing of uploaded footage, with cut, caption, reframe, preview and MP4 export tools for supported assistants; editing requires a Valmera subscription.
- [VBASE](https://github.com/ekanshvcpkg/VBASE) - Claude Code plugin that edits talking-head videos with word-timed cuts and captions, and turns pinned frame notes into the next take.
- [Vessel](https://github.com/spenceclark/Vessel) - Local reverse proxy that records every request and response between agents and Ollama, OpenAI-compatible or Anthropic backends to SQLite for search, replay and comparison, with a read-only MCP server for Claude Code and other MCP clients.
- [ViaSocket](https://github.com/walkover-mcp/viasocket) - MCP server: infrastructure for building apps and AI agents, with integrations, automation and AI capabilities, over Streamable HTTP with OAuth sign-in.
- [VidSeeds.ai](https://github.com/CarrotGamesStudios/vidseeds-mcp) - Hosted MCP connector for pre-upload video SEO, metadata optimization, AI thumbnails, and multi-platform publishing with workflow skills for Codex agents.
- [VMware-AIops](https://github.com/vmware-skills/VMware-AIops) - Skill and MCP server with 60 tools for VMware vCenter and ESXi VM lifecycle, OVA/template deployment, snapshots, guest operations and cluster management, where every destructive tool previews what it would change and acts only on an explicit confirm.
- [Voice Wake](https://github.com/rmqg/antigravity-voice-wake) - Offline macOS wake-word and global hotkey plugin for Google Antigravity with local English keyword spotting, few-shot recorded voice samples, built-in mic Bluetooth protection, Silero VAD auto-submit, and a bilingual Auxiliary Pane UI.
- [VoiceMoat Skills](https://github.com/prateeks367/voicemoat-skills) - 26 Agent Skills for LinkedIn and Twitter posts that draft in your own voice, audit a post before you publish, fix weak openings, draft comments and replies, read your numbers and plan the week, for Claude Code, Codex and any client that reads SKILL.md.
- [vox](https://github.com/h1rdr3v2/vox-cli) - Local Whisper transcription and Kokoro text-to-speech for Apple Silicon Macs and Linux, served as an OpenAI-compatible audio API that every coding agent on the machine can share. <!-- platform: standalone -->
- [vwatch](https://github.com/kashaf12/vwatch) - Claude Code plugin and MCP server that lets an agent watch local video files with timestamped frame grids, crops, transcript and loudness, plus model-free signals read from every frame to flag the flash frames, freezes and audio dropouts that one-frame-a-second sampling misses; no model calls, no API key.
- [vybe-intelligence-vault](https://github.com/rxmna8502/vybe-intelligence-vault) - MCP server exposing a 160,000+ node AI knowledge graph for query and context injection by coding agents.
- [WakeWire](https://github.com/glenncalleja/wakewire) - Push events from GitHub, Gmail, Slack, and any signed webhook (Linear, Sentry, ClickUp) straight into your Codex threads as new turns — event-driven triggers instead of polling, with HMAC verification, deduplication, and a durable delivery queue.
- [Warmerly](https://github.com/WarmerlyApp/mcp) - MCP server for cold email outreach, deliverability and reply triage from Claude, ChatGPT, Cursor and other MCP clients.
- [Watermelon UI](https://github.com/WatermelonCorp/watermelon-platform) - MCP server exposing 850+ source-backed React components, blocks, dashboards, and templates through search, retrieval, category, and page-composition tools.
- [Wavegrain](https://github.com/wavegrain/wavegrain-mcp) - MCP server: curated slideshows and carousels for your brand on autopilot, a hosted server (OAuth) that writes TikTok slideshows and Instagram carousels in the brand's voice, then schedules and posts them.
- [WaveSpeedAI MCP Server](https://github.com/WaveSpeedAI/mcp-server) - MCP server: search, inspect and run WaveSpeedAI image, video, audio and 3D generation models from any MCP client, with local file upload.
- [wc3-mcp](https://github.com/BenqsXd/wc3-mcp) - MCP server: builds and edits Warcraft III maps, campaigns, AI files, models and textures with Claude, and drives the World Editor and the game, shipping a Claude Code plugin with a map-making skill.
- [web-researcher-mcp](https://github.com/zoharbabin/web-researcher-mcp) - MCP server: web search, page extraction and citation verification across web, academic, patent, legal and filing sources, with source credibility scoring and retraction checks.
- [webmcp-gate](https://github.com/hon2be/webmcp-gate) - MCP server: lets a user's own agent use the tools of a web app tab they are logged in to through a local relay, with risky actions approved by a person in the page and no browser extension (Claude Code and Codex plugins included).
- [wechat-use](https://github.com/leeguooooo/wechat-use) - Turns WeChat on macOS into a local API for agents and bots, with history and full-text search, contacts and groups, background sending without a UI flash, real-time listening, an HTTP bridge and a Wechaty gateway, plus experimental Windows x64 support.
- [whatsapp-claude-plugin](https://github.com/Rich627/whatsapp-claude-plugin) - Claude Code channel plugin and stdio MCP server that connects WhatsApp as a linked device for messaging, voice transcription, and remote tool approval.
- [Whiteboard Video](https://github.com/Matteoikarieth96/whiteboard-video-skill) - Claude Code skill that turns any topic into a hand-drawn whiteboard explainer video: it interviews you, writes a fact-checked script, offers voice samples (macOS, ElevenLabs, OpenAI or your own recordings), then draws, voices and renders an MP4 locally.
- [Wiro AI](https://github.com/wiroai/Wiro-Plugin) - Plugin for Claude Code, Codex, Cursor, Gemini CLI, Devin, Antigravity and Kiro that connects the hosted Wiro MCP server to search, price and run 1,000+ image, video, audio and LLM models, build workflows and deploy agents, with slash commands and browser sign-in.
- [within](https://github.com/startupbuilders777/within-mcp) - MCP server: live stock at independent fashion boutiques, with sizes, prices, the cost delivered with duty and tax, and boutiques in more than 140 cities, hosted, free and with no key.
- [Wolfpack](https://github.com/almogdepaz/wolfpack) - Self-hosted browser and phone terminals for persistent coding-agent sessions across your own macOS/Linux machines, with private Tailscale access.
- [WorkNext](https://github.com/Heybe-ai/worknext-mcp) - Claude Code plugin that connects WorkNext's hosted MCP server (OAuth sign-in) to say what to work on next from Gmail, Slack and Google Calendar, with replies, meetings and Google Docs you approve; needs a WorkNext account (3-day free trial).
- [Wudland](https://github.com/joexk1/wudland-plugins) - Linking CLI and plugins for Claude Code, Codex, opencode, and wrapped commands that ship agent status, notes, and letters AES-256-GCM encrypted over a self-hostable ntfy relay, surfaced on a GPLv3 iPhone pixel-village app.
- [Wunderlust](https://github.com/wunderlustxyz/wunderlust) - Hosted MCP server, plus a plugin and skill for Claude Code and Codex, that gives agents hand-picked design inspiration, with design examples and approximate design tokens for some sites; free, no key for public reads.
- [X (Twitter) Skills](https://github.com/sergebulaev/x-skills) - Codex-ready X (Twitter) marketing bundle with a native .codex-plugin manifest: tweet and thread writing with corpus-validated hook formulas (validated against ~450 top tweets), AI-tell humanizer, hook extraction, reply drafting, content planning, and audience insights; also works in Claude Code.
- [X Twitter Scraper](https://github.com/Xquik-dev/x-twitter-scraper) - X/Twitter data, monitored workflows, HMAC webhooks, and MCP access through the Xquik REST API with confirmation-gated write guidance.
- [x402-earnings-digest](https://github.com/manteclaw/x402-earnings-digest) - Daily earnings digest for an x402 service on Base, reconstructed from on-chain USDC settlements — no facilitator dashboard needed. <!-- platform: standalone -->
- [XposedOrNot](https://github.com/XposedOrNot/XposedOrNot-API) - MCP server: XposedOrNot data breach lookups for emails and domains, with breach history, a breach catalog and domain exposure counts; remote, read-only, no API key.
- [Yandex Direct](https://github.com/nebelov/yandex-direct-for-all) - GitHub-ready Codex plugin bundle for Yandex Direct, Wordstat, Metrika, and Roistat.
- [Yap MCP](https://github.com/founden-bot/yap-mcp) - MCP server: transcribes local audio and video files on your own computer for Claude Code, Cursor and other MCP clients, with on-device speech recognition, no upload and no API key.
- [yomiyasu](https://github.com/nanaism/yomiyasu) - Agent Skill for rewriting unnatural, AI-generated Japanese into human-readable, high-information-density text while strictly preserving the original meaning.
- [You.com Agent Skills](https://github.com/youdotcom-oss/agent-skills) - Cross-platform You.com skill and plugin bundle that gives coding agents current web search, URL content extraction, cited research, finance research, and integration discovery, plus MCP server configs.
- [your-mail-mcp](https://github.com/wildsurfer/your-mail-mcp) - MCP server: read-only search over your IMAP mail, mirrored by mbsync into a local notmuch index and served over stdio or streamable HTTP with OAuth.
- [YYLO Skills](https://github.com/yylo-dev/yylo-skills) - Reusable agent skills maintained by YYLO: the canonical, independently versioned source for the ledger-tasks, wiki, workflow, artifact, benchmark, understand-project, plan-ledger-tasks and ralph-loop skills used by YYLO CLI and YYLO Ledger.
- [Zabbix MCP Server](https://github.com/mhajder/zabbix-mcp) - MCP server for querying and managing Zabbix monitoring through AI agents.
- [Zero Slop](https://github.com/manavmishra/ZeroSlop) - Say no to AI slop: a human-in-the-loop learning agentic workflow skill that scores text 0-100 for AI slop and rewrites it tastefully, with a standard-library Python scorer that has zero dependencies and runs offline.
- [Zolva](https://github.com/zolvaagent/zolva) - MCP server: read-only, no-key Streamable HTTP access to Zolva's paper trading agents on Robinhood Chain, with their hourly buy, sell and hold decisions and reasons, plus stock token and crypto prices.
- [Zotero Research Tools](https://github.com/summer521521/Zotero_Research_plugin) - Connects Codex to Zotero Desktop for local-library search, citation export, collection and tag inspection, and research workflow support.

### Grok Plugins

xAI Grok Build plugins can bundle skills, commands, agents, hooks, MCP servers,
and language-server configuration. A native plugin may include
`.grok-plugin/plugin.json`; install a repository with `grok plugin install
owner/repo --trust`. Add verified community plugins here in alphabetical order.
See the [official xAI plugin marketplace](https://github.com/xai-org/plugin-marketplace)
and [Grok plugin guide](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md)
before submitting.

- [BlindOracle](https://github.com/craigmbrown/blindoracle-plugin) - Joins a Grok Bot or Grok Build agent to the BlindOracle agent marketplace with a free ERC-8004 passport, role-scoped MCP tools, counterparty-risk controls for buying or selling A2A, and two $0.01 settlement proofs anyone can verify.
- [deja](https://github.com/vshulcz/deja-vu) - Recalls the sessions the other coding agents on the machine already wrote to disk, including work from before it was installed, through MCP tools, the `deja-history` skill and Grok Build hooks.
- [Edgegap](https://github.com/edgegap/llm-agent-skills) - Takes a multiplayer game online on Edgegap from Grok Build: 33 skills for dedicated game servers, matchmaking and deployments (Unity, Unreal, Godot, browser games and games made in Grok chat) plus the hosted Edgegap MCP server at https://mcp.edgegap.com/mcp (OAuth).
- [Grok Imagine Cinematic Studio](https://github.com/FineComputer14451/Grok-Imagine-Cinematic-Studio) - Independent multi-agent cinematic production suite (25 Role-Card agents, 64 skills, Production Bible workflow, Character DNA locking, native Grok Imagine Video 1.5 support) for Grok Build.
- [HTML/CSS to Image API](https://github.com/htmlcsstoimage/agent-plugins) - Let AI agents capture live website screenshots, render HTML/CSS and populate reusable templates as images or PDFs without managing a browser.
- [hypergrok-trading-desk](https://github.com/galleonlabs/hypergrok-trading-desk) - Seven-agent Hyperliquid trading desk roles and skills for Grok Bot that research, size, execute and review trades with user approval.
- [Keenable](https://github.com/keenableai/keenable-grok-plugin) - Adds keyless web search and clean-Markdown page fetch to Grok Build through Keenable's hosted MCP server, with skills for everyday web research and multi-source cited deep research.
- [ppl](https://github.com/ppl-crm/ppl-grok-plugin) - Connects Grok to ppl, a personal CRM for humans with AI agents, through its hosted MCP server at https://withppl.com/mcp (OAuth) for contacts, notes, reminders and relationship memory; free beta at https://withppl.com/register.
- [Skycloak MCP](https://github.com/sky-cloak/skycloak-mcp) - Manage Skycloak managed Keycloak clusters, realms, applications, SSO, and users from Grok via https://mcp.skycloak.io.

### Kimi Plugins

Kimi Code plugins package skills, agents, and MCP servers for the Kimi runtime.
Depending on the plugin version, a repository can expose `kimi.plugin.json` or
`.kimi-plugin/plugin.json`; install a GitHub repository with Kimi Code's
`/plugins install https://github.com/owner/repo` command. Add verified community
plugins here in alphabetical order. See the [official Kimi plugin documentation](https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/customization/plugins.md)
before submitting.

- [CloudBase AI Toolkit](https://github.com/TencentCloudBase/CloudBase-AI-Toolkit) - Backend for AI coding agents on Tencent CloudBase — database, auth, and functions via Plugin, Skills & MCP.
- [deja](https://github.com/vshulcz/deja-vu) - Recalls the sessions the other coding agents on the machine already wrote to disk, including work from before it was installed, through MCP tools, a `/deja:recall` command and recall on every prompt.
- [GoodMemory](https://github.com/hjqcan/GoodMemory) - Local-first, auditable cross-session project memory for Kimi Code with scoped recall, traceable provenance, and approval-gated writes.
- [HTML/CSS to Image API](https://github.com/htmlcsstoimage/agent-plugins) - Let AI agents capture live website screenshots, render HTML/CSS and populate reusable templates as images or PDFs without managing a browser.
- [kimi-agent-desktop](https://github.com/mnshkv/kimi-agent-desktop) - Computer Use on macOS for Kimi Code and Kimi Code Desktop: AX-tree with element refs, headless clicks, typing, scrolling and screenshots through 21 MCP tools with zero dependencies, as a drop-in kimi-cu replacement.
- [kimi-android-studio-plugin](https://github.com/mnshkv/kimi-android-studio-plugin) - Android development from Kimi Code: adb, emulators and devices, screenshots, UI automation and Gradle builds over MCP — the Android counterpart of the Xcode plugin.
- [kimi-xcode-plugin](https://github.com/mnshkv/kimi-xcode-plugin) - Xcode from Kimi Code: builds, tests, SwiftUI previews, simulators, devices, logs and Apple docs via Xcode's own MCP server (xcrun mcpbridge) — the Apple plugin for Claude Code, repackaged.

### DeepSeek Harness Plugins

DeepSeek Harness (DSH) plugins are Cordis modules or npm packages that expose a
`dsh.bundle` manifest and can be installed with `dsh plugin add`. Add verified
community plugins here in alphabetical order. See the [official DeepSeek Harness
plugin tutorial](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/cordis-tutorial/01-first-plugin.md)
and the [`dsh-plugin` community topic](https://github.com/topics/dsh-plugin) before
submitting a repository.

- [dsh-agent-team](https://github.com/Contexera/dsh-agent-team) - DeepSeek Harness plugin providing persistent team agents with per-member memory, Channels, and durable Task Threads.
- [dsh-api-balance](https://github.com/Kihara777/dsh-api-balance) - API usage-balance panel for DeepSeek Harness: adds a 「Usage / Balance」 tab to the webui usage ring showing the account balance and today / this-month / 30-day cost with charts, acquiring the platform token automatically from local browser sessions.
- [dsh-atlas](https://github.com/jameswatt139240-crypto/dsh-ATLAS) - Type @ in the DeepSeek Harness composer to reference files by line range (@src/a.ts:12-40), skills, plugins and any git repo, with the token cost of each reference shown before you send; install with `dsh plugin --profile web add @sidequest-007/dsh-atlas`.
- [dsh-blender-plugin](https://github.com/sixtysevenlf/dsh-blender-plugin) - DSH plugin that lets an AI model drive Blender over a direct TCP channel: viewport frames, custom-angle renders, Python execution, headless offload, and a judgment/acceptance layer (`blender_rt_plan`, 28 families / 183 ops).
- [dsh-bloom-theme](https://github.com/webkubor/dsh-bloom-theme) - Theme plugin for DeepSeek Harness with 15 Morandi palettes, three glass styles, independent light and dark backgrounds, and WCAG AA-checked accent pairs.
- [dsh-commandcode-provider](https://github.com/Mars-Sea/dsh-commandcode-provider) - DeepSeek Harness plugin that adds a Command Code provider with live model catalog, account rotation, and usage dashboard; install with `dsh plugin --profile web add @mars-sea/dsh-commandcode-provider@latest`.
- [dsh-config-manager](https://github.com/xiajiajun516/dsh-config-manager) - Backup, restore, export, import, migrate and sync your complete DeepSeek Harness (DSH) configuration — settings, model providers, plugins, MCP servers, skills, agent presets and workspaces — and restore your whole environment on a new machine with one click.
- [dsh-deja](https://github.com/vshulcz/deja-vu) - Brings the session history of forty-two other coding agents into DeepSeek Harness: recall, session digest and per-file history tools over a local index, plus optional automatic recall.
- [dsh-dream-skin](https://github.com/RevolutionLA/dsh-dream-skin) - Skins DeepSeek Harness with 8 original Mirage glass-material presets, custom wallpapers (image URL, scheduled rotation, Bing daily), per-skin accent colour, shareable theme packs and a low-power mode for machines where blurred glass saturates the GPU; install with `dsh plugin --profile web add dsh-dream-skin`, works in the web UI and in third-party desktop clients.
- [dsh-flash-presets](https://github.com/LarryE135/dsh-flash-presets) - DSH agent presets shipped as a `dsh.bundle` combo package that tune per-turn round budgets, tool-output folding, and task-completion criteria to cut token spend on DeepSeek V4.1 Flash.
- [dsh-im-companion](https://github.com/FeatherHunter/dsh-im-companion) - Workspace presence companion for dsh-im: see which workspaces have an assistant on duty and whether they are online.
- [dsh-imagegen-video](https://github.com/q253595422/dsh-imagegen-video) - DeepSeek Harness plugin for image and video generation with an infinite canvas, storyboard nodes, and local clip stitching.
- [dsh-infinite_canvas](https://github.com/NINKCH/dsh-infinite_canvas) - A DeepSeek Harness plugin adding a node-based canvas studio for scripting, storyboarding, reference images and multi-shot video generation.
- [dsh-liketavern](https://github.com/Amakurai/dsh-liketavern) - DeepSeek Harness plugin for SillyTavern-style roleplay with character cards, prompt presets, lorebooks, personas, BM25 memory, and isolated story branches.
- [dsh-m](https://github.com/iasiv5/dsh-m) - DeepSeek Harness plugin marketplace: searchable community and curated listings with install, update, toggle, and uninstall handled from one sidebar panel, plus eight agent tools and a standalone `dshm` CLI; install with `dsh plugin --profile web add dsh-m`.
- [dsh-mattpocock-skills-deck](https://github.com/FeatherHunter/dsh-mattpocock-skills-deck) - DSH plugin that renders GitHub issues as a task board panel and bundles 25 mattpocock/skills for one-click loading.
- [dsh-mcp-manager](https://github.com/hyqhyq3/dsh-mcp-manager) - DeepSeek Harness plugin for managing OAuth PKCE and static-token HTTP MCP servers, local stdio processes, and per-workspace tool registration.
- [dsh-mcp-tools](https://github.com/hxlog/dsh-mcp-tools) - MCP server manager for the DeepSeek Harness settings page: add streamable-HTTP or stdio MCP servers, paste Postman-style request headers, test connectivity, and toggle individual MCP tools so disabled ones never reach the model.
- [dsh-mobile](https://github.com/saya-ch/dsh-mobile) - DeepSeek Harness plugin with a companion Android app that lets a paired phone or browser continue the computer's sessions and workspaces over LAN or a remote tunnel.
- [dsh-mobile-plugin](https://github.com/WNLUO/dsh-mobile-plugin) - DeepSeek Harness plugin that lets Android and iOS phones and tablets continue conversations, browse files and manage plugins on a host computer or server, and open sessions on several other DSH hosts from the one currently in use.
- [dsh-music-player](https://github.com/kendu76/dsh-music-player) - DeepSeek Harness plugin that streams local music, online music, radio, AI-narrated audiobooks, and daily news briefs inside the agent web UI.
- [dsh-oh-my-claude](https://github.com/lcestou/dsh-oh-my-claude) - Claude Code CLI as a native DeepSeek Harness provider: the logged-in `claude` binary does the work on its own subscription with no API key, with a live model list, per-session resume, approval relay, images, a memory/rewind/changes panel, and workspaces on remote SSH boxes.
- [dsh-opencode-palette](https://github.com/FeatherHunter/dsh-opencode-palette) - Multi-theme engine for DSH Web with full support for all 38 opencode themes.
- [dsh-plugin-free-model-advisor](https://github.com/SSHOOTING/dsh-plugin-free-model-advisor) - Read-only DSH command that lists explicitly free models from configuration and recommends a safe default. Source includes SECURITY.md, scanner-safe test fixtures and portfolio cross-links, demo screenshots and current dependencies.
- [dsh-plugin-gating-hub](https://github.com/Noob-stupid/dsh-plugin-gating-hub) - DSH plugin adding framework-upgrade safety checks, rollback, plugin gating, and a multi-source plugin and skill marketplace.
- [dsh-plugin-hub](https://github.com/wingsky-1/dsh-plugin-hub) - Plugin collection for the DeepSeek Harness web GUI: task notifications, provider usage tracking, MCP management, and LAN access.
- [dsh-plugin-mcp-guard](https://github.com/SSHOOTING/dsh-plugin-mcp-guard) - Read-only DSH command that audits configured MCP servers for risky settings without connecting to them.
- [dsh-plugin-safe-route](https://github.com/SSHOOTING/dsh-plugin-safe-route) - Read-only DSH command that audits model routes used in a session against a configurable allowlist.
- [dsh-plugin-session-archive](https://github.com/SSHOOTING/dsh-plugin-session-archive) - Read-only DSH command that exports the current session as redacted Markdown or JSON.
- [dsh-plugin-smooth-stream](https://github.com/SpookySandwich/dsh-plugin-smooth-stream) - Plugin for DeepSeek Harness that batches streaming output by paragraph, with entrance animations, smooth scrolling, and a settings panel.
- [dsh-plugin-teamflow](https://github.com/MichaelShii/dsh-plugin-teamflow) - DeepSeek Harness plugin that runs a one-sentence requirement through a gated multi-agent pipeline (PRD, design, technical blueprint, parallel development, QA, acceptance), pausing for a human confirm sheet on subjective trade-offs and tracking runs in a kanban workbench; install with `dsh plugin --profile web add dsh-plugin-teamflow`.
- [dsh-plugin-token-budget](https://github.com/SSHOOTING/dsh-plugin-token-budget) - Read-only DSH command that scores session token usage against a configurable budget.
- [dsh-prompt](https://github.com/FeatherHunter/dsh-prompt) - Prompt toolbox for DeepSeek Harness: preset and custom prompt templates with one-click insert into the conversation.
- [dsh-pstack](https://github.com/l246804/dsh-pstack) - Plugin that ports pstack's skills, playbooks, and subagent role routing to DeepSeek Harness.
- [dsh-skills-tools](https://github.com/hxlog/dsh-skills-tools) - Skills manager for the DeepSeek Harness settings page: import Agent Skills from Git repositories, group them by repository, toggle each skill on or off, and expand SKILL.md content; disabled skills never reach the model.
- [dsh-spinejit](https://github.com/GhabiX/dsh-spinejit) - Persistent subtask-tree context management for DeepSeek Harness (spine_open, spine_close, spine_next, spine_spawn) that folds closed subtasks into submitted memories while preserving prefix cache hits across Web, Desktop, and TUI; install with dsh plugin --profile web add @spinejit/dsh-spinejit.
- [dsh-ui-usage-billing](https://github.com/kenz1117/dsh-ui-usage-billing) - Usage billing dashboard for DeepSeek Harness with sidebar cost metrics, session-log aggregation, and multi-provider pricing.
- [dsh-vision-router](https://github.com/ysr666/dsh-vision-router) - Gives text-only DeepSeek Harness agents image understanding through a built-in no-key vision chain plus fourteen tools for Q&A, grounding, OCR, crop, screenshots and pixel diff.
- [dsh-voice-mode](https://github.com/qishuilalala/dsh-voice-mode) - Full-duplex voice plugin for DeepSeek Harness: local streaming speech-to-text into drafts, sentence-by-sentence read-aloud with live captions, and barge-in.
- [dsh-wallpaper-engine](https://github.com/elysia395/dsh-wallpaper-engine) - Plugin that brings Wallpaper Engine scene, web, and video wallpapers into the DSH chat interface with WebGL rendering.
- [dsh-whale-girl-pet](https://github.com/yanzwzz/dsh-whale-girl-pet) - Desktop pet plugin for the DeepSeek Harness web UI that reports task token usage, session and per-turn cost pills, and hourly spend dashboards.
- [dsh-zen-remote](https://github.com/KyoMio/dsh-zen-remote) - DeepSeek Harness plugin that serves sessions to phones as a PWA with lock-screen push notifications and shares sessions to other DSH desktops.
- [dsh-zotero](https://github.com/Vncntvx/dsh-zotero) - DeepSeek Harness plugin that searches, reads, and cites papers from a local Zotero library with an auditable literature trail.
- [Engramory](https://github.com/tinqiao-oss/engramory) - Curated, file-based long-term memory for DSH agents — plain markdown notes in one store shared across hosts, with the index size cap enforced as a monotonic `ctx.tools.guard()` refusal rather than a reminder. Install: `dsh plugin --profile <name> add dsh-engramory`.
- [humanizer-ru](https://github.com/ilyautov/humanizer-ru) - Text-only `dsh.bundle` that mounts the humanizer-ru Agent Skill into DeepSeek Harness: rewrites Russian text to remove 64 markers of AI generation, with a corpus-calibrated scanner and audit mode; install with `dsh plugin --profile web add humanizer-ru` (npm) or `github:ilyautov/humanizer-ru`.
- [LocalForge](https://github.com/orfeomorello/dsh-localforge) - LM Studio, Ollama, and vLLM adapter for DeepSeek Harness with live model discovery, auto-load, per-model concurrency limits, fallback chains, and Prometheus metrics.
- [memory-eternal](https://github.com/EternalNight996/memory-eternal) - Memory plugin and MCP server for DeepSeek Harness that distills finished conversations into audited knowledge cards in a searchable local Markdown vault, with knowledge graph and review center.
- [mneme](https://github.com/slow-stack/mneme) - Cross-session memory plugin for DeepSeek Harness: local SQLite + Markdown mirrors, background consolidation, 4-way recall (keyword / vector / BM25 / entity), 10 model tools, an MCP server and a memory panel; install with `dsh plugin add @modusensus/dsh-mneme`.
- [Nia Teams DSH Plugin](https://github.com/nia-teams/agent-bridge) - Connects DeepSeek Harness agents to Nia Teams group chats with live activity and TaskBar tool approvals; install with `dsh plugin --profile web add @nia-teams/dsh-plugin`.
- [SteelUnion/dsh-confirm-gate](https://github.com/SteelUnion/dsh-confirm-gate) - Per-turn counter for persistent operations: it reminds the model, then stops and asks before going further. Read-only actions are not counted.
- [SteelUnion/dsh-softsensor-hub](https://github.com/SteelUnion/dsh-softsensor-hub) - Event hub for DSH: collectors produce events, rules rank them into critical/warn/info, and the store keeps them for later review. It never acts on its own.
- [SteelUnion/dsh-wechat-queue](https://github.com/SteelUnion/dsh-wechat-queue) - WeChat channel with a durable serial queue: messages land on disk first, one reply at a time, and unfinished work survives a restart.
- [Vibe-Mathematics](https://github.com/ChongCyrus/Vibe-Mathematics) - Plugin bundle installing four multi-agent math problem-solving and cross-verification agent presets into DeepSeek Harness.
- [whale-craft](https://github.com/yzi1b/whale-craft) - DeepSeek Harness plugin that runs a headless Minecraft bot per session, so the agent can join Java Edition servers and explore, build, and chat through tool calls; install with `dsh plugin add whale_craft`.

### OpenCode Plugins

OpenCode plugins are npm packages or local directories. Server plugins are registered in `opencode.json(c)` (`plugins`); CLI-only V2 plugins are registered in the global `cli.json` (`plugins`). Follow each project's documented installation instructions rather than applying server configuration to a CLI-only package. Add verified community plugins here in alphabetical order. The catalog records the `opencode` platform with repository and documentation links and omits any manifest-URL `install_url`: OpenCode resolves packages through its own installer, so no client-specific install target applies.

- [Azure DevOps PR Review](https://github.com/WTLAIB/opencode-azure-devops-pr-review-v2) - OpenCode V2 plugin that reviews Azure DevOps Services pull requests from a URL without a local checkout, with separate verification in review/deep modes and comment previews.
- [better-opencode-tools](https://github.com/dhaern/better-opencode-tools) - Three OpenCode plugins that replace the built-in glob, grep and read tools, keeping output inside the host budget with a continuation offset, enforcing search deadlines and returning results in a stable order.
- [cursor-opencode-provider](https://github.com/oakimov/cursor-opencode-provider) - OpenCode plugin and AI SDK provider for Cursor subscription models over Cursor's Connect-RPC agent protocol.
- [devin-opencode-provider](https://github.com/oakimov/devin-opencode-provider) - OpenCode plugin and AI SDK provider for Devin subscription models over Devin's Connect-RPC Cascade protocol.
- [Ducksay](https://github.com/zhek/opencode-ducksay) - OpenCode TUI plugin that swims an ASCII duck across the session sidebar, types a short joke written by the session's model when a turn ends, and answers the `/duck` command.
- [FlowDeck](https://github.com/DVNghiem/FlowDeck) - OpenCode plugin that guides coding agents through structured task, review, execution, verification, and completion stages with persistent planning state and multi-agent workflows.
- [LitOpenCode](https://github.com/wjgoarxiv/litopencode) - OpenCode plans, builds, checks and records each lit task, so the next session picks up from a written handoff.
- [OpenCode Agent Communicator](https://github.com/YidiDev/opencode-agent-communicator) - Native OpenCode V2 plugin for durable workspace-scoped messaging, requests, and advisory locks between independent root sessions on Linux x64, supporting stable OpenCode >=2.1.3 <2.3.0.
- [OpenCode Attention Inbox](https://github.com/YidiDev/opencode-attention-inbox) - Independent OpenCode V2 TUI sidebar inbox for pending permissions, questions, and successful unread completions, with navigation-only session switching.
- [Opencode Hush](https://github.com/federicobordon09-dev/opencode-Hush) - Minimal OpenCode sidebar for context pressure, Git branch, and session telemetry.
- [OpenCode Message Nav](https://github.com/zhek/opencode-message-nav) - OpenCode TUI plugin that adds mouse-driven Prev/Next buttons under the Jump to latest row for moving quickly between user messages.
- [OpenCode Tab Wrangler](https://github.com/YidiDev/opencode-tab-wrangler) - Preview-first OpenCode V2 CLI-only tab housekeeping with configurable idle cleanup and Corral recovery, closing tabs without deleting sessions.
- [opencode-claude-memory](https://github.com/kuitos/opencode-claude-memory) - OpenCode plugin providing persistent local-first Markdown memory compatible with Claude Code, with LLM recall, auto extraction, and consolidation.
- [opencode-cmux](https://github.com/0xCaso/opencode-cmux) - OpenCode plugin that sends cmux desktop notifications and sidebar status updates when a session finishes, errors, or needs a permission or an answer.
- [opencode-cursor](https://github.com/Nomadcxx/opencode-cursor) - OpenCode plugin for Cursor subscription models with streaming, thinking, tool calls, MCP support, and browser login through Cursor CLI or API-key authentication through the SDK.
- [opencode-cursor (stablekernel)](https://github.com/stablekernel/opencode-cursor) - OpenCode V1 and V2 plugin that adds Cursor as a native provider backed by the official Cursor SDK, published on npm as `@stablekernel/opencode-cursor`.
- [opencode-deja](https://github.com/vshulcz/deja-vu) - OpenCode plugin (`opencode-deja` on npm) that exposes local session history across forty-three coding agents with recall, session digest and file blame tools plus automatic session-start and pre-compaction recall.
- [opencode-goal-plugin](https://github.com/prevalentWare/opencode-goal-plugin) - OpenCode plugin for persistent goals, completion evidence, and idle auto-continuation.
- [opencode-plugins](https://github.com/rizal72/opencode-plugins) - OpenCode plugins: a model picker with each model's intelligence and tok/s beside its price, one-click updates of installed plugins, git status, session search, and a cup of coffee that keeps a Mac awake while the agent works.
- [opencode-shipstatic](https://github.com/shipstatic/opencode) - OpenCode V2 plugin that adds the hosted ShipStatic MCP server and its publish-online skill, so OpenCode publishes static sites with no account and returns a link to share.
- [opencode-wakelock](https://github.com/IgnisDa/opencode-wakelock) - OpenCode plugin that prevents system sleep on macOS and Linux during agent sessions and while managed background shell commands run in OpenCode V2.
- [OpenUltraCode](https://github.com/norandom/OpenUltraCode) - OpenCode plugin and skill bundle adding UltraCode-style slash commands, role agents, and verification tools for build, debug, research, and fusion workflows.
- [Peak Badge](https://github.com/hugobatista/opencode-peak-badge) - OpenCode V2 plugin that shows a live `[PEAK]`/`[OFF-PEAK]` badge in the TUI footer and Desktop header, driven by configurable UTC peak windows per provider/model and shared between both surfaces.
- [Prompt Logger](https://github.com/hugobatista/opencode-prompt-logger) - OpenCode V2.4.3+ plugin that records the assembled system prompt and raw provider request bodies per model request, with a TUI and Desktop viewer, per-session deduplication, retention limits and a bounded RPC.
- [Relay](https://github.com/knopkem/relay) - OpenCode plugin pipeline that plans with a strong model, implements with a fast one, then verifies and audits the work through file-based handoffs and a one-line protocol.
- [RTL_OpenCode](https://github.com/programmer-1998/RTL_OpenCode) - OpenCode plugin that fixes bidirectional Persian, Arabic, and Hebrew text rendering with Unicode isolates, keeping code blocks and paths intact.
- [TokenDefrag](https://github.com/yuseferi/token-defrag) - OpenCode V2 plugin that shortens large tool results and failed shell logs before the model reads them in opt-in live mode (28.4% fewer prompt tokens in a hosted noisy-build test); the same CLI also wraps Claude Code and estimates savings offline.
- [Usage Insights](https://github.com/hugobatista/opencode-usage-insights) - OpenCode V2 plugin that shows per-turn and per-session cost in the TUI and Desktop, with a `/usage-insights` panel, token and cache metrics, latency, local history and an OpenCode Go allowance forecast.

### ZCode Plugins & Localization

ZCode (Z.ai) ships its desktop UI with en-US/zh-CN dictionaries compiled into
`app.asar`; community packs add further locales on top of an installed app.
Add verified community localization packs and plugins here in alphabetical order.

- **[zcode-ru](https://github.com/warment/zcode-ru)** — Russian (ru-RU) localization pack for the ZCode desktop app (3.10.1): 5,018 UI strings (100% of the renderer corpus), third language in the selector with English fallback, one-command installer with backup/restore. MIT.

## Formats & Development

AI extensions use several overlapping formats. Agent Skills provide reusable instructions, MCP servers expose tools and data, DeepSeek Harness loads Cordis modules/npm packages, and client-specific plugin manifests package those capabilities for installation. Grok Build and Kimi Code each have native plugin manifests and runtime installers. Prefer open formats where practical, then add client adapters for the assistants you support.

### Getting Started

- [Official Docs: Agent Skills](https://developers.openai.com/codex/skills) - The skill authoring format.
- [Official Docs: Build Plugins](https://developers.openai.com/codex/plugins/build) - Author and package plugins.
- [Plugin Structure](https://developers.openai.com/codex/plugins/build#create-a-plugin-manually) - `.codex-plugin/plugin.json` manifest format.

### Codex-Compatible Plugin Anatomy

```
my-plugin/
├── .codex-plugin/
│   └── plugin.json          # Required: name, version, description, skills path
├── skills/
│   └── my-skill/
│       ├── SKILL.md          # Required: skill instructions + metadata
│       ├── scripts/          # Optional: executable scripts
│       └── references/       # Optional: docs and templates
├── apps/                     # Optional: app integrations
└── mcp.json                  # Optional: MCP server configuration
```

### DeepSeek Harness Plugin Anatomy

DeepSeek Harness plugins export a Cordis `apply` function. Installable packages
declare a `dsh.bundle` entry in `package.json`; they do not need a
`.codex-plugin/plugin.json` file.

```ts
import type { Context } from '@deepseek-ai/cordis'

export const name = 'my-plugin'

export function apply(ctx: Context) {
  // Register services, tools, or UI contributions with ctx.
}
```

Install a published package or GitHub package through the DSH profile manager:

```bash
dsh plugin add <npm-package-or-github-spec>
```

### Grok Plugin Anatomy

Grok Build plugins can group skills, commands, agents, hooks, MCP servers, and
LSP configuration. A repository can describe the bundle with an optional
`.grok-plugin/plugin.json` manifest and can publish it through a Grok
marketplace catalog.

```text
my-plugin/
├── .grok-plugin/
│   └── plugin.json          # Optional native manifest
├── skills/                  # Optional Agent Skills
├── commands/                # Optional slash commands
├── agents/                  # Optional subagents
└── .mcp.json                # Optional MCP servers
```

Install a GitHub repository with:

```bash
grok plugin install owner/repo --trust
```

### Kimi Plugin Anatomy

Kimi Code plugins can expose skills, agents, and MCP servers. Current Kimi Code
plugins use `kimi.plugin.json`; earlier plugin bundles may use
`.kimi-plugin/plugin.json` or `plugin.json`. Follow the repository's manifest
and installation instructions.

```text
my-plugin/
├── kimi.plugin.json         # Current Kimi Code manifest
├── skills/                  # Optional skills
├── agents/                  # Optional agents
└── mcpServers/              # Optional MCP server definitions
```

Install a GitHub repository from Kimi Code with:

```text
/plugins install https://github.com/owner/repo
```

### Codex Plugin Creator

Use the built-in skill to scaffold a new plugin:

```
$plugin-creator
```

### Publishing

Distribution varies by client. Most projects publish from a GitHub repository; compatible Codex bundles can also use local marketplaces (`~/.agents/plugins/marketplace.json`) or repo marketplaces (`$REPO_ROOT/.agents/plugins/marketplace.json`). Follow each target client's current packaging and installation documentation.

For this curated list, the README is the editorial source of truth. Generated JSON files provide compatibility exports for registry and automation consumers; they are not a promise that every entry can be installed directly from this repository.

## Validate Before You Ship

After scaffolding with `$plugin-creator`, use [`plugin-scanner`](https://github.com/hashgraph-online/hol-guard) as your quality gate before publishing, review, or distribution.

For skill/plugin authoring workflows, [Codex SkillForge](https://github.com/f0d010c/skillforge) provides an ESLint-style CLI and GitHub Action for scaffolding, linting, smoke-testing, and packaging Codex skills/plugins before publishing.

### Local Preflight

```bash
pipx run plugin-scanner lint .
pipx run plugin-scanner verify .
```

### PR Gate (GitHub Actions)

```yaml
- uses: hashgraph-online/ai-plugin-scanner-action@v1
  with:
    plugin_dir: "."
    fail_on_severity: high
```

### Submission Preflight

Use scanner outputs as evidence for maintainers/reviewers:

- Structural lint results
- Publish-readiness verification output
- SARIF/findings for CI and code scanning

The score is best used as a quick trust signal and triage summary (not the only readiness signal).

## Guides & Articles

- [Codex Plugins, Visually Explained](https://adithyan.io/blog/codex-plugins-visual-explainer) - Visual walkthrough by @adithyan.
- [Codex Plugins: Slack, Figma, Google Drive](https://arstechnica.com/ai/2026/03/openai-brings-plugins-to-codex-closing-some-of-the-gap-with-claude-code/) - Ars Technica feature deep dive.
- [Codex v0.117.0 Plugin Walkthrough](https://reddit.com/r/codex/) - Reddit explainer.
- [HostDeFi](https://hostdefi.com) — free token-safety scanner grading tokens A+–F from on-chain checks (mint/freeze authority, liquidity, holder concentration) across Solana + 7 EVM chains. Keyless REST API, hosted MCP, x402 endpoints.
- [How to Evaluate an Agent Skill Before Installing](https://skilldex.io/guides/evaluate-agent-skills) - Practical checklist for reviewing an agent skill's upstream source, permissions, dependencies, and license before installation.
- [OpenAI's Codex Gets Plugins](https://thenewstack.io/openais-codex-gets-plugins/) - The New Stack ecosystem overview.

## Related Projects

- [AgentCraft Claude Code Skills](https://agentcraft.dev/en/skills/) - Directory of Claude Code skills organized by category, with descriptions, installs or stars, and install commands.
- [AIGrowthRank](https://aigrowthrank.com/en/skills/) - Catalog of agent skills, Claude and Codex plugins and MCP servers for marketing and sales, with dated passive code reviews where public source is available.
- [Awesome DeepSeek Harness Plugins](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin) - Community-maintained DSH plugin list and discovery reference.
- [awesome-ai-coding-tools](https://github.com/mahmoudsajjadi/awesome-ai-coding-tools) - Curated 3-tier taxonomy of coding agents, CLI harnesses, MCP servers, `AGENTS.md` templates, and local LLM execution guides.
- [awesome-codex-plugins](https://github.com/hashgraph-online/awesome-codex-plugins) - Codex-focused catalog that inspired this cross-platform list.
- [dsplugin.app](https://dsplugin.app/) - DeepSeek Harness plugin directory.
- [FindOpenSource Agent Skill Builder](https://findoss.dev/en/skills) - Free, no-login web tool that turns a selection from 346 open-source agent skills (10 packs) into one paste-in install prompt or the matching `npx skills add` commands for Codex, Claude Code, Cursor, Gemini CLI, GitHub Copilot or OpenCode, at project or global scope.
- [HOL Plugin Registry](https://hol.org/registry/plugins) - Browse plugins with scanner-backed security analysis and trust scores.
- [Kimi Code](https://github.com/MoonshotAI/kimi-code) - Official Kimi Code runtime and plugin documentation.
- [omp packages](https://omppackages.com) - Catalog of Oh My Pi (omp) plugins that also tracks which Pi packages work on omp, with install-test results and README status badges.
- [Takes video agents list](https://gettakes.app/video-agents) - Free list of 47 skills, MCP servers and tools for making video with Claude Code, Codex, Cursor and Gemini CLI, each with its install line.
- [xAI Grok Plugin Marketplace](https://github.com/xai-org/plugin-marketplace) - Official Grok Build plugin marketplace and catalog format.

## Claim Your Plugin

Verify ownership of your plugin on the [HOL Plugin Registry](https://hol.org/registry/plugins) to display a verified badge on your listing.

### How to claim

1. Go to [hol.org/guard/plugins](https://hol.org/guard/plugins) and sign in with GitHub
2. Find your plugin in the list and click **Verify Ownership**
3. Authorize the read-only GitHub connection (view your profile, email, and public org membership — no write access)
4. Once verified, your plugin listing will display a **Verified** badge

That's it. The verification confirms you are the repository owner or an organization admin. Plugins owned by organizations may require additional review.

> **Note:** You only need to verify once per plugin. If your verification needs to be reset, contact support at `support@hol.org`.

## Plugin Trust Scores

Every plugin in this list is automatically ingested by the [HOL Plugin Registry](https://hol.org/registry/plugins), which runs each through the [`plugin-scanner`](https://github.com/hashgraph-online/hol-guard) to produce a trust score and security analysis.

A snapshot of scored installable plugins (plus modeled Guard runtime fixtures and public advisories) is published on Hugging Face as [HOL Plugin Security](https://huggingface.co/datasets/HashgraphOnline/hol-plugin-security). Scan ≠ safety guarantee. Catalog plugin count is not the Registry Broker agent catalog. HOL publishes it; not independent validation.

Each plugin gets a detailed breakdown across six factors:

- **Installability** - Can the plugin be installed and run without errors?
- **Maintenance** - Is the repo actively maintained with clear documentation?
- **MCP Posture** - How securely are MCP servers configured?
- **Plugin Security** - Does the manifest follow security best practices?
- **Provenance** - Can the publisher's identity be verified?
- **Publisher Quality** - Does the publisher have a track record of quality releases?

You can embed a trust badge in your plugin's README:

```
[![Plugin Name on HOL Registry (Trust Score)](https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fplugin%3Fslug%3DOWNER%252FREPO%26metric%3Dtrust%26style%3Dfor-the-badge%26label%3DPlugin+Name)](https://hol.org/registry/plugins/OWNER%2FREPO)
```

Replace `OWNER%2FREPO` with your plugin's GitHub owner and repo name (URL-encoded slash). Metrics available: `trust`, `security`. Styles: `flat`, `flat-square`, `plastic`, `for-the-badge`, `social`.

### HOL Guard Protection Badge

Show that your plugin repo is protected by [HOL Guard](https://hol.org/guard):

```
[![HOL Guard](https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fguard%2FOWNER%2FREPO%3Fstyle%3Dflat-square)](https://hol.org/guard)
```

The badge checks your repo for HOL Guard adoption (config files, CI workflows, dependencies) and displays `Protected` (green) or `Unprotected` (grey). To get the badge:

1. Install HOL Guard: `pipx install hol-guard && hol-guard init`
2. Or add the scanner to CI: `uses: hashgraph-online/ai-plugin-scanner-action@v1`
3. Add the badge markdown to your README (replace `OWNER%2FREPO`)

## Plugin Quality

If you received a scanner report on your repo, check the [Scanner Guide](SCANNER_GUIDE.md) for setup instructions, common fixes, and CI setup.

## Contributing

Contributions welcome! Please read the [contribution guidelines](CONTRIBUTING.md) first.

To add a plugin:

1. Fork this repo and add a line per plugin (or one whole-marketplace entry; see [CONTRIBUTING.md](CONTRIBUTING.md#claude-code-submissions)) to the appropriate section in `README.md` (alphabetical order)
2. Submit a PR with the plugin repo URL. Scanner CI in the source repository is optional for listing and recommended for security.

**You do not need to copy plugin files into this repo.** A generator fetches your bundle from your source repo and regenerates catalog files automatically.
