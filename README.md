# Awesome EmDash [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<div align="center">
  <a href="https://emdashcms.com/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/emdash-dark-mode.svg">
      <img alt="EmDash" src="./assets/emdash-light-mode.svg" width="380">
    </picture>
  </a>
</div>

> EmDash is an open-source, full-stack TypeScript CMS built on Astro. It runs on Cloudflare or on your own Node.js server, with an admin panel, sandboxed plugins, and a built-in MCP server for AI agents.

A map of the EmDash ecosystem: what EmDash can do and what's available for it, from themes and plugins to tools, guides, and real sites. It's for developers and for people building sites with AI agents.

---

## Contents

- [Start Here](#start-here)
  - [Build with an AI Agent](#build-with-an-ai-agent)
  - [Build as a Developer](#build-as-a-developer)
- [Official Resources](#official-resources)
  - [Official Guides & How-Tos](#official-guides--how-tos)
- [What People Build](#what-people-build)
- [Starters & Themes](#starters--themes)
  - [Official Starters](#official-starters)
  - [Community Themes](#community-themes)
  - [Starter Kits & Theme Tools](#starter-kits--theme-tools)
- [Plugins](#plugins)
  - [Official Plugins](#official-plugins)
  - [SEO & Discovery](#seo--discovery)
  - [Analytics](#analytics)
  - [Email & Newsletters](#email--newsletters)
  - [Notifications & Chat](#notifications--chat)
  - [Forms, Surveys & CRM](#forms-surveys--crm)
  - [Commerce & Payments](#commerce--payments)
  - [Memberships & Courses](#memberships--courses)
  - [Authentication & Access Control](#authentication--access-control)
  - [Security & Site Protection](#security--site-protection)
  - [Accessibility & Privacy](#accessibility--privacy)
  - [Translation & Languages](#translation--languages)
  - [Media & Images](#media--images)
  - [Editor & Content Blocks](#editor--content-blocks)
  - [Site Features](#site-features)
  - [Page Builders & Layout](#page-builders--layout)
  - [Banners, Popups & Custom Code](#banners-popups--custom-code)
  - [Social & Sharing](#social--sharing)
  - [Import, Export & Sync](#import-export--sync)
  - [Editorial Workflow & Maintenance](#editorial-workflow--maintenance)
- [Not Yet Updated for 1.x](#not-yet-updated-for-1x)
- [AI & Agents](#ai--agents)
  - [Official AI Tools & MCP Servers](#official-ai-tools--mcp-servers)
  - [Agent Tools & Skills](#agent-tools--skills)
- [Developer Tools](#developer-tools)
  - [Official CLIs & Packages](#official-clis--packages)
  - [Community Developer Tools](#community-developer-tools)
- [Deployment & Hosting](#deployment--hosting)
  - [Deployment Guides](#deployment-guides)
  - [Docker & Self-Hosting](#docker--self-hosting)
  - [Managed Hosting](#managed-hosting)
- [Migrating to EmDash](#migrating-to-emdash)
  - [Migration Guides](#migration-guides)
  - [Migration & Import Tools](#migration--import-tools)
- [Learn](#learn)
  - [How EmDash Works](#how-emdash-works)
  - [Tutorials & Courses](#tutorials--courses)
  - [Videos](#videos)
  - [Official Announcements](#official-announcements)
  - [EmDash Blog Posts](#emdash-blog-posts)
  - [Reviews & Analyses](#reviews--analyses)
- [Astro Tools Worth Knowing](#astro-tools-worth-knowing)
- [Community & Support](#community--support)
- [Glossary](#glossary)

---

## Start Here

*New to EmDash? Try it in your browser, then pick the path that fits how you'll build. Terms like "sandboxed" and "MCP" are explained in the Glossary at the end.*

- [Online Playground](https://try.emdashcms.com/) - Try the EmDash admin panel in your browser, with nothing to install.
- [Why EmDash?](https://docs.emdashcms.com/why-emdash/) - What EmDash is for, and why it's built on Astro with sandboxed plugins.
- [Installing Plugins](https://docs.emdashcms.com/plugins/installing/) - How to add plugins: install sandboxed plugins from the registry in the admin panel, or add npm plugins in code.

### Build with an AI Agent

*For people who would rather describe a site than write code: an AI agent builds it and helps you run it.*

- [EmDash Build](https://build.emdashcms.com/) - Describe the site you want in a chat and get a working EmDash site, built and previewed in a Cloudflare sandbox. Open source. ([GitHub](https://github.com/emdash-cms/emdash-build), [Launch Post](https://emdashcms.com/blog/emdash-build))
- [Agent Bootstrapping Prompt (`start.md`)](https://emdashcms.com/start.md) - Official instructions to give a coding agent such as Claude Code. The agent gathers your requirements, builds the content model and site, and checks the result.
- [AI Tools Integration Guide](https://docs.emdashcms.com/guides/ai-tools/) - Connect AI assistants to your site over MCP so they can create and edit content for you.

### Build as a Developer

*Set up a project, learn how it fits together, and deploy it yourself.*

- [Getting Started](https://docs.emdashcms.com/getting-started/) - Create your first site locally from the Starter template, with no cloud account needed, and publish an edit.
- [create-emdash](https://www.npmjs.com/package/create-emdash) - Creates a new EmDash site from an official template with `npm create emdash@latest`.
- [EmDash for Astro Developers](https://docs.emdashcms.com/coming-from/astro/) - Add EmDash to an existing Astro project: live collections, server rendering, and admin routes.

---

## Official Resources

*The main official sites, code, and packages.*

- [Website](https://emdashcms.com/) - Official EmDash homepage and product highlights, itself built with EmDash. ([Source Code](https://github.com/emdash-cms/emdashcms.com))
- [Documentation](https://docs.emdashcms.com/) - Official documentation, API references, and guides.
- [Documentation Index (`llms.txt`)](https://docs.emdashcms.com/llms.txt) - Machine-readable documentation index optimized for AI agents and LLMs.
- [GitHub Monorepo](https://github.com/emdash-cms/emdash) - Core monorepo containing the engine, admin UI, official plugins, and CLI.
- [npm Organization](https://www.npmjs.com/org/emdash-cms) - Official npm packages (`@emdash-cms/*`).
- [Plugin Registry & Store](https://plugins.emdashcms.com/) - Official registry browser for finding and installing plugins.
- [EmDash Blog](https://emdashcms.com/blog) - Official release announcements, deep dives, and architectural tutorials.
- [EmDash on Cloudflare Workers (Cloudflare Docs)](https://developers.cloudflare.com/workers/framework-guides/web-apps/emdash/) - Cloudflare's official Workers framework guide for creating and deploying an EmDash site from the starter template.

### Official Guides & How-Tos

*Official step-by-step guides for common tasks.*

- [Upgrade to EmDash 1.0](https://docs.emdashcms.com/upgrade-to-v1/) - Official migration guide covering removed `0.x` APIs, `cacheCloudflare()`, `emdash/internal/` entrypoints, and capability renames.
- [Update EmDash (`upgrade-emdash`)](https://docs.emdashcms.com/deployment/updating/) - Operator guide for upgrading `emdash` and `@emdash-cms/*` packages using `npx upgrade-emdash@latest` and `.emdash/UPGRADE.md` agent work orders.
- [Move to a New Domain](https://docs.emdashcms.com/guides/change-domain/) - Step-by-step guide to migrating an EmDash site to a new domain from the admin while preserving passkey sign-in and updating canonicals/sitemaps.
- [Internationalization (i18n)](https://docs.emdashcms.com/guides/internationalization/) - Official guide to configuring multi-locale collections, translated content entries, and localized admin bundles (`admin.locales`).
- [Atmosphere Login](https://docs.emdashcms.com/guides/atmosphere-auth/) - Configuring decentralized AT Protocol / Atmosphere account authentication in EmDash.
- [x402 Payments](https://docs.emdashcms.com/guides/x402-payments/) - Official guide to monetizing content and agentic endpoints with HTTP 402 payment requirements.
- [Block Kit](https://docs.emdashcms.com/plugins/creating-plugins/block-kit/) - Reference for building declarative admin UI pages, forms, and dashboard widgets inside sandboxed plugins.
- [Automated Plugin Releases](https://docs.emdashcms.com/plugins/creating-plugins/delegated-releases/) - Setting up delegated AT Protocol package profiles and GitHub Actions workflows with `emdash-plugin release setup`.
- [Migrating to the Plugin CLI](https://docs.emdashcms.com/plugins/creating-plugins/migrating-to-the-cli/) - Guide for migrating sandboxed plugins to `@emdash-cms/plugin-cli`, `emdash-plugin.jsonc`, and the `SandboxedPlugin` type.
- [Upgrading Plugins on Your Site](https://docs.emdashcms.com/plugins/upgrading-sites/) - Operator instructions for updating first-party and third-party plugins to the 1.x default-export convention.
- [AI Search Plugin](https://docs.emdashcms.com/plugins/ai-search/) - Official guide to adding Cloudflare AI Search to an EmDash site with the first-party AI Search plugin.
- [Route Caching](https://docs.emdashcms.com/deployment/route-caching/) - Caching rendered pages with Astro route caching, with EmDash invalidating them by tag when content changes.
- [Google AdSense](https://docs.emdashcms.com/guides/google-adsense/) - Adding AdSense verification, ad scripts, and a root `ads.txt` file to an EmDash site.
- [Create a Blog](https://docs.emdashcms.com/guides/create-a-blog/) - Build a complete blog with posts, categories, and tags.
- [Querying Content](https://docs.emdashcms.com/guides/querying-content/) - Query, order, paginate, and render EmDash content in server-rendered Astro pages.
- [Built-in SEO Features](https://docs.emdashcms.com/guides/seo/) - The SEO features EmDash provides, what each one outputs, and how to enable them.
- [Email Setup](https://docs.emdashcms.com/guides/email/) - Configure email delivery for magic links, invites, and account recovery, in development and production.
- [Themes](https://docs.emdashcms.com/themes/overview/) - Install or create an EmDash theme as an Astro template with a seed file.
- [Create a Theme](https://docs.emdashcms.com/themes/creating-themes/) - Build a reusable EmDash Astro template with server-rendered routes and an initial seed.
- [Your First Sandboxed Plugin](https://docs.emdashcms.com/plugins/creating-plugins/your-first-plugin/) - Scaffold, register, and run a sandboxed plugin that responds to content saves.
- [Your First Native Plugin](https://docs.emdashcms.com/plugins/creating-native-plugins/your-first-native-plugin/) - Scaffold, register, and run an in-process EmDash plugin.

---

## What People Build

*Real sites running on EmDash. Many have public source code you can learn from.*

- [ahmetenes.com](https://ahmetenes.com) - Portfolio of photographer Ahmet Enes, built on the Persona Bio theme. In Turkish.
- [alxjrvs.com](https://alxjrvs.com) - Personal site of software and agentic engineer Alex Jarvis, on a Cloudflare Worker. ([Source Code](https://github.com/alxjrvs/alxjrvs-dot-com))
- [balasto](https://github.com/vladyn/balasto) - B2B website built with EmDash and Astro (source only; the live demo is currently offline).
- [belaroprecision.com](https://belaroprecision.com) - Site of Belaro Precision, a CNC machining shop for OEM parts, with capability pages and quote requests. ([Source Code](https://github.com/samlau0086/belaroprecision-emdashcms))
- [benefitgym.nl](https://benefitgym.nl) - Site of Benefit Gym, a group-class gym in Schijndel. In Dutch. ([Source Code](https://github.com/erickochen/benefitgym))
- [biancafiore.me](https://biancafiore.me) - Portfolio and blog of content writer Bianca Fiore running Astro SSR on Cloudflare Workers with EmDash CMS, Turso, Drizzle ORM, and Resend. ([Source Code](https://github.com/fbuireu/biancafiore))
- [blog.melvinjonesrepol.com](https://blog.melvinjonesrepol.com) - Minimal personal engineering blog built with EmDash and deployed on Cloudflare Workers with D1 and R2. ([Source Code](https://github.com/mrepol742/blog))
- [blog.thibaultvieux.com](https://blog.thibaultvieux.com) - Thibault Vieux's blog on software, hardware, and working with AI agents, in English, French, and Japanese. ([Source Code](https://github.com/melkir/thibaultvieux-blog))
- [By the Boys Bakery](https://github.com/jamesqquick/by-the-boys-bakery) - Production micro-bakery storefront built with Astro, EmDash CMS, Tailwind v4, and shadcn on Cloudflare.
- [chopkii.com](https://chopkii.com) - B2B site of Chopkii, a Vietnamese maker of natural rubber dog balls, for OEM and ODM orders. ([Source Code](https://github.com/lamduong9/petloxtus-dog-balls))
- [every.over40web.club](https://every.over40web.club) - Car camping blog that logs overnight parking spots. In Japanese.
- [jetsfix.com](https://www.jetsfix.com) - New York Jets fan site with daily news roundups and comments. ([Source Code](https://github.com/marcusdarmstrong/jetsfix))
- [livingcolors.studio](https://livingcolors.studio/) - Site of Living Colors Studio, a photo editing, retouching, and 3D product modeling service for e-commerce brands, with service pages, a portfolio, pricing, and a blog.
- [martylouis.com](https://www.martylouis.com) - Studio site of web designer Marty Thierry, with a portfolio of client work. ([Source Code](https://github.com/martylouis/martylouis.com))
- [onlycode](https://onlycodeport.vercel.app) - Portfolio of a WordPress designer and developer, hosted on Vercel. ([Source Code](https://github.com/rizikhanafi/portfolio))
- [Penang Japanese Church](https://penang.japanesechurch.workers.dev) - Site of a Japanese-language Protestant church in Penang, Malaysia, with service times and weekly sermons. In Japanese. ([Source Code](https://github.com/penangjapanesechurch/website))
- [schacherbauer.me](https://schacherbauer.me) - Personal homepage of Markus Schacherbauer, a Solutions Engineer at Cloudflare. ([Source Code](https://github.com/schachem/schacherbauer.me))
- [The Cloudflare Blog](https://blog.cloudflare.com/) - Cloudflare’s global engineering and corporate blog. Migrated to EmDash ahead of Agents Week, serving millions of pageviews globally via Cloudflare Workers and D1.
- [dmesg.app](https://dmesg.app) - Personal blog of BennyThink. In Chinese. ([Source Code](https://github.com/BennyThink/Blog))
- [Empress](https://tryempress.dev) - Platform for multi-brand entities managing a fleet of EmDash sites with natural language or a conventional CMS admin panel.
- [engineerlab.jp](https://www.engineerlab.jp) - Japanese engineering blog running Astro SSR + EmDash with PostgreSQL, deployed via Helm on Kubernetes (K3s). ([Source Code](https://github.com/al17091/blog-emdash))
- [gabrielreis.dev](https://gabrielreis.dev) - Digital garden and portfolio of software engineer Gabriel Reis. ([Source Code](https://github.com/gabrielreisn/website))
- [hypergamerx.com](https://hypergamerx.com) - Video game news and reviews blog. In Spanish. ([Source Code](https://github.com/GunixDev/hypergamerx))
- [hytech3](https://github.com/hyrorre/hytech3) - Personal tech blog built on the Cloudflare Workers blog template.
- [malaysiangeek.com](https://malaysiangeek.com/) - Malaysian technology blog (hardware reviews, tutorials, DIY builds) running on EmDash. ([Source Code](https://github.com/NexzoDev/malaysiangeek-blog))
- [modern-emdash-cms](https://github.com/EngDawood/modern-emdash-cms) - Bilingual Arabic/English portfolio on EmDash, Cloudflare Workers, and the built-in MCP server.
- [okinako.dev](https://okinako.dev) - Japanese developer blog on EmDash, by the author of the `emdash-blog-ja` template and the publish-notify plugin.
- [puppets.jp](https://puppets.jp) - Site of puppets records, an electronic music label from Japan. In Japanese. ([Source Code](https://github.com/mrmt/puppets))
- [quangdk.com](https://quangdk.com) - Personal site of tech lead Quang Dang, on Cloudflare Workers. ([Source Code](https://github.com/dakiquang/quangdk.com))
- [repoglance.com](https://repoglance.com) - Product site for RepoGlance, which puts GitHub repositories on an Android home screen. ([Source Code](https://github.com/saari-co/repoglance-site))
- [rhams.es](https://rhams.es) - Software engineering and web development blog. In Portuguese. ([Source Code](https://github.com/rhamses/rhams.es))
- [rser.me](https://rser.me) - Roger Stringer's site, with self-hosted link-in-bio and short links on Cloudflare Workers, D1, and R2. ([Source Code](https://github.com/freekrai/rser.me))
- [seanbehan.ca](https://seanbehan.ca) - Personal developer website and blog built with Astro, TypeScript, and EmDash CMS. ([Source Code](https://github.com/codebam/seanbehan.ca))
- [serhiichernenko.com/blog](https://serhiichernenko.com/blog) - Personal portfolio blog powered by EmDash. ([Source Code](https://github.com/serhii-chernenko/portfolio-blog))
- [shelf.lukurauha.me](https://shelf.lukurauha.me) - Turns long Markdown, text, and HTML into a paged reading shelf. ([Source Code](https://github.com/Yusaku01/lukurauha-shelf))
- [sk-personal-website](https://github.com/therealsamyak/sk-personal-website) - Developer portfolio and blog powered by EmDash.
- [suntory-n-water.com](https://suntory-n-water.com) - Personal tech blog powered by EmDash CMS and Astro. ([Source Code](https://github.com/Suntory-N-Water/sui-blog))
- [theweekendprojects.com](https://theweekendprojects.com) - Official site and blog for The Weekend Projects running on EmDash CMS, Astro, and Cloudflare Workers. ([Source Code](https://github.com/theweekendprojects/landing-page))
- [v5.satooru.me](https://github.com/SatooRu65536/v5.satooru.me) - Personal profile site built on the official EmDash Cloudflare portfolio template (source only; the live domain is currently offline).
- [vidalatinajapan.com](https://vidalatinajapan.com) - Site of Vida Latina, a Latin dance studio and bar in Osaka, with classes, events, and calendars the studio edits itself. In Japanese and English. ([Source Code](https://github.com/vidalatina/website))
- [yansir-repo/emdash-blog](https://github.com/yansir-repo/emdash-blog) - Chinese B2B-inquiry blog migrated from Next.js to EmDash on Astro and Cloudflare.

---

## Starters & Themes

*Ready-made sites to start from, so you don't begin with a blank page.*

### Official Starters

*Templates from the EmDash team, most in both a Node.js (SQLite) and a Cloudflare version.* Maintained in the [emdash-cms/emdash](https://github.com/emdash-cms/emdash/tree/main/templates) monorepo and mirrored at [emdash-cms/templates](https://github.com/emdash-cms/templates):

- [blog](https://github.com/emdash-cms/emdash/tree/main/templates/blog) - Editorial blog template with categories, tags, author bylines, FTS search, and RSS (Node.js/SQLite).
- [blog-cloudflare](https://github.com/emdash-cms/emdash/tree/main/templates/blog-cloudflare) - Edge-native editorial blog running on Cloudflare Workers, D1, and R2.
- [marketing](https://github.com/emdash-cms/emdash/tree/main/templates/marketing) - Product marketing site with hero sections, feature grids, pricing tiers, and contact forms (Node.js/SQLite).
- [marketing-cloudflare](https://github.com/emdash-cms/emdash/tree/main/templates/marketing-cloudflare) - Edge marketing starter on Cloudflare Workers and D1.
- [portfolio](https://github.com/emdash-cms/emdash/tree/main/templates/portfolio) - Showcase template for designers and developers with project galleries (Node.js/SQLite).
- [portfolio-cloudflare](https://github.com/emdash-cms/emdash/tree/main/templates/portfolio-cloudflare) - Edge portfolio template optimized for fast image delivery via Cloudflare R2.
- [starter](https://github.com/emdash-cms/emdash/tree/main/templates/starter) - Template with a curated seed dataset for prototyping (Node.js/SQLite).
- [starter-cloudflare](https://github.com/emdash-cms/emdash/tree/main/templates/starter-cloudflare) - Minimal starter configured for Cloudflare Workers, D1 database, and R2 storage bindings.
- [blank](https://github.com/emdash-cms/emdash/tree/main/templates/blank) - Barebones boilerplate with EmDash core and Astro server configuration.

### Community Themes

*Designs built for a particular kind of site: blogs, publications, restaurants, shops, portfolios, and more.*

- [Astronomic Starter](https://github.com/astronomic-dev/astronomic-starter) - Free Astro + EmDash starter for a small product site. ([Website](https://astronomic.dev/themes/starter))
- [Bravada for Astro](https://github.com/vhscom/emdash-theme-bravada) - Astro + EmDash port of Cryout Creations' Bravada magazine and editorial WordPress theme.
- [Breeze](https://github.com/weblabo/emdash-theme-breeze) - Editorial blog theme with a featured post carousel, table of contents, related and popular posts, light and dark modes, and a site-wide Cloudflare AI Search chat widget.
- [BuddhaBoard (Confluencia)](https://github.com/Garletz/Confluencia) - Immersive 3D spatial theme for Astro and EmDash. *Inactive*
- [DashCommerce Starter](https://github.com/emdashCommerce/starter) - Official Astro + EmDash e-commerce storefront starter template for `@dashcommerce/core`. ([Live Demo](https://demo.dashcommerce.dev))
- [DashCommerce storefront templates (summersmile1984)](https://github.com/summersmile1984/ecommerce-site) - Bilingual (English/Chinese) DashCommerce storefront with Astro SSR, an SSG blog, and one-command backend provisioning.
- [DinkusKit Store Starter](https://github.com/dinkuskit/template-store) - Online store starter with content blocks and DinkusKit Commerce, built with Astro.
- [EDGE](https://github.com/ux-fotisp/fotisp-edge) - Open-source theme by Fotis Pastrakis, free to use as a template. ([Live Demo](https://fotisp-edge.fotispastrakis.workers.dev))
- [emdash-blog-ja](https://github.com/okinako-chan/emdash-blog-ja) - Blog template optimized for writing in Japanese, on Cloudflare Workers.
- [emdash-cms-template (Hyasynth)](https://github.com/hyasynth-ai/emdash-cms-template) - Cloudflare starter combining a block-based marketing site with a full blog at `/blog` on one shared database.
- [emdash-fluent2](https://github.com/cherryfops/emdash-fluent2) - Publishing theme built on Microsoft's Fluent 2 design language, with a reading column for articles, documentation grouped by section, and light and dark themes.
- [emdash-heroui-blog](https://github.com/alfariesh/emdash-heroui-blog) - Blog theme built on EmDash, HeroUI, and Tailwind v4, running on Workers with D1 and R2. ([Live Demo](https://emdash.alfariesh.ai.id))
- [emdash_property_web_builder](https://github.com/RealEstateWebTools/emdash_property_web_builder) - Real estate website builder and property catalog CMS template.
- [emdash-site-blog-starter](https://github.com/WellDunDun/emdash-site-blog-starter) - Site and blog starter for products, agencies, services, and content-led launches on Cloudflare Workers.
- [emdash-templates by Majestic Labs](https://github.com/majesticlabs-dev/emdash-templates) - Collection of starter templates for business and agency sites.
- [emdash-theme-omarchy](https://github.com/siygle/emdash-theme-omarchy) - Omarchy-inspired blog theme for EmDash featuring Hyprland tiling window aesthetics, a Waybar top bar, and Omarchy color palettes.
- [Holly Template](https://github.com/Whitney-Bateson-Digital-Strategy/Template_Holly-Astro-EmDash_Websites) - Agency website template built on Astro and EmDash.
- [Interior Design Template (Gridnara)](https://github.com/fikanova/emdash-interior-design-template) - Editorial starter for interior designers and small studios, with a Deploy to Cloudflare button. ([Demo](https://tavren-fold.templates.fikanova.com))
- [Kexi](https://github.com/AK-103U/kexi) - Cloudflare-native blog theme built on Astro and EmDash (Chinese-language docs).
- [Lexington Themes](https://lexingtonthemes.com/templates/astro-emdash-templates) - 44 Astro themes with EmDash variants, with reusable components and built-in content collections. Each theme is sold separately. *Paid · Closed source*
- [Milepost](https://github.com/jfordnet/milepost) - Highway-sign blog theme on Cloudflare Workers. ([Live Demo](https://milepost.jford.net))
- [Minastro](https://github.com/frankievalentine/minastro) - EmDash-first personal site theme built with Astro and Cloudflare Workers. ([Live Demo](https://minastro.pages.dev))
- [mise](https://github.com/mo3moha/mise) - Reservation and booking starter built on Astro + Cloudflare Workers + D1, with full internationalization (i18n) and automated email flows. *Inactive*
- [MyTimeline](https://github.com/RieTamura/emdash-theme-mytimeline) - Timeline-style theme merging blog posts, portfolio works, Bluesky, and RSS into one feed.
- [Serein](https://github.com/hiyouli/serein) - Quiet, low-saturation minimalist personal blog theme for Cloudflare. In Chinese, with an English README.
- [Sketchbook](https://github.com/fayazara/sketchbook) - Personal site theme that looks like a page of a field notebook, on Cloudflare Workers with D1 and R2.
- [star-lite-docs](https://github.com/gruntlord5/star-lite-docs) - Starlight-style technical documentation experience powered by EmDash collections with visual in-browser editing.
- [terrasuite-emdash](https://github.com/havenswift-hosting/terrasuite-emdash) - Estate agency and real-estate site template for EmDash featuring a property collection, fast filtered search, and agency landing pages. ([Live Demo](https://emdash.terrasuite.uk))
- [Vesper](https://github.com/astronomic-dev/vesper) - Free Astro + EmDash theme for a personal blog and portfolio. ([Website](https://astronomic.dev/themes/vesper))

### Starter Kits & Theme Tools

*Project setups for specific hosts and databases, plus tools for building and switching themes.*

- [Appearance (`@losrc/emdash-plugin-appearance`)](https://github.com/losrc/emdash-plugin-appearance) - Native EmDash plugin that adds an Appearance page for the site's colours, Google Fonts, text styles, corner radius, and link style, applied as CSS variable overrides.
- [app-emdash (Quant Cloud)](https://github.com/quantcdn-templates/app-emdash) - EmDash template for Quant Cloud hosting. *External account*
- [astro-cms (HappyMonkeyAI)](https://github.com/HappyMonkeyAI/astro-cms) - Agent-native, self-hosted CMS distribution on Astro and EmDash with a WordPress migration path.
- [astro-emdash-local-workshop](https://github.com/pwlee-xyz/astro-emdash-local-workshop) - Local-first Astro and EmDash portfolio starter designed for workshops.
- [Baseline](https://github.com/Vermeulen-Solutions/baseline) - Agent-first web starter for Astro and EmDash with a shared fluid design system and "Platform Profiles" for EmDash relational content.
- [compose-cli](https://github.com/Compose-Project/compose-cli) - Command-line scaffolding tool for the Compose blank template.
- [Content Site Starter](https://github.com/wrux/content-site-starter) - GitHub template for content sites (Astro 7, Tailwind CSS 4, sigmx) on Cloudflare Workers, with in-place editing, landing pages, and an `AGENTS.md` for AI coding agents.
- [ECMS](https://github.com/mhmmtkrmn99-blip/ecms) - Starter with a bilingual setup, accessible page templates, draft previews, site search, menus, and widget areas, styled with daisyUI. Setup guide in English and Turkish.
- [emdash-admin-theme-classic](https://github.com/marks-zyz/emdash-admin-theme-classic) - Classic `wp-admin` design token and layout geometry theme for the EmDash admin panel without core patching. ([npm](https://www.npmjs.com/package/emdash-admin-theme-classic))
- [emdash-agent-ready](https://github.com/ai-rio/emdash-agent-ready) - Agent-ready starter on Cloudflare: MCP, A2A, discovery files, `llms.txt`, and i18n (English, Portuguese, Spanish).
- [emdash-easy-setup](https://github.com/kwonq10/emdash-easy-setup) - Beginner-oriented Claude Code skill for trying EmDash locally on Windows (Japanese). *External account*
- [emdash-for-google-sites](https://github.com/ErycTheGreat/emdash-for-google-sites) - Adds an EmDash blog to a Google Sites domain on Cloudflare's free plan: an edge Worker, D1/R2 setup, and `/blog` routing.
- [emdash-railway](https://github.com/railhost/emdash-railway) - Railway deployment starter template for EmDash CMS backed by PostgreSQL, featuring a locked setup wizard and automated tested updates. *External account*
- [emdash-railway-template (aalfath)](https://github.com/aalfath/emdash-railway-template) - EmDash packaged for one-click deploys on Railway. *External account*
- [emdash-template-switcher](https://github.com/pk1983/emdash-template-switcher) - Admin-switchable site templates using an interactive CLI.
- [emdash-theme-customizer](https://github.com/pagelab/emdash-theme-customizer) - Theme customizer for custom EmDash themes. *Inactive*
- [emdash-uikit-xano](https://github.com/persephonepunch/emdash-uikit-xano) - Starter on Cloudflare Workers with UIkit blocks and Xano list and form blocks. *External account*
- [EmDash Webcomic Kit](https://github.com/matterandmotion/emdash-webcomic-kit) - Starter site for a webcomic (comic reader, archives, series and cast pages, feeds, account and support pages), built on the kit's comic plugin and the Matter & Motion plugins.
- [GitDash Fonts](https://github.com/Digital-Defiance/gitdash-plugins/tree/main/packages/fonts) - Pick Google Fonts in the admin and serve them from the site itself. For EmDash sites and GitDash sites on GitHub Pages. ([npm](https://www.npmjs.com/package/@digitaldefiance/gitdash-fonts))
- [lanza](https://github.com/dsottimano/lanza) - Corrected EmDash starter for Cloudflare production, with an internal wiki.
- [railway-template-emdash (tech-progress)](https://github.com/tech-progress/railway-template-emdash) - Railway template for deploying EmDash. *External account*
- [spark-emdash](https://github.com/dimitrisurber/spark-emdash) - Admin UX upgrades: wider modals, multi-column fields, and illustration previews. By Alchemy Zürich. *Inactive*
- [voidsite](https://github.com/taraxvoid/voidsite) - Template repository with CI, tests, security checks, and developer tooling.
- [`@wptom/cms-emdash`](https://www.npmjs.com/package/@wptom/cms-emdash) - Content loader and seed generator mapping EmDash collections, fields, and block types to WPTom Astro templates.

---

## Plugins

Plugins add features to your site, and there are two kinds. *Sandboxed* plugins run isolated, with only the permissions they declare, and many can be installed from the plugin registry inside the admin panel. *Native* plugins are npm packages that are added in code, or by your AI agent. See the [Plugin Overview](https://docs.emdashcms.com/plugins/overview/) and [Choosing a Plugin Format](https://docs.emdashcms.com/plugins/creating-plugins/choosing-a-format/) for details. Labels at the end of an entry, such as *Admin install*, are explained in the Glossary.

### Official Plugins

*Plugins from the EmDash team.* Maintained in the [emdash packages/plugins](https://github.com/emdash-cms/emdash/tree/main/packages/plugins) directory:

- [`emdash-cms/blob-proxy`](https://github.com/emdash-cms/blob-proxy) - AT Protocol image and media blob proxy built on Cloudflare Workers Cache.
- [`@emdash-cms/plugin-ai-moderation`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/ai-moderation) - Automated content and comment moderation powered by Cloudflare Workers AI (Llama Guard).
- [`@emdash-cms/plugin-ai-search`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/ai-search) - First-party Cloudflare AI Search plugin shipped with EmDash 1.4. ([Docs](https://docs.emdashcms.com/plugins/ai-search/))
- [`@emdash-cms/plugin-atproto`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/atproto) - Syndication and federation to the AT Protocol network and standard.site. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.emdashcms.com/atproto)*
- [`@emdash-cms/plugin-audit-log`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/audit-log) - Audit trail tracking all editorial and administrative changes across the CMS. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.emdashcms.com/audit-log)*
- [`@emdash-cms/plugin-color`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/color) - Color picker field widget for visual design controls in the admin.
- [`@emdash-cms/plugin-embeds`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/embeds) - Rich oEmbed embed blocks (YouTube, Vimeo, Bluesky, X/Twitter, Mastodon, Spotify).
- [`@emdash-cms/plugin-field-kit`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/field-kit) - Composable field widgets for JSON attributes (dynamic lists, key-value maps, object forms, tag pickers).
- [`@emdash-cms/plugin-forms`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/forms) - Form builder with customizable fields, spam protection, entry storage, and webhook alerts.
- [`@emdash-cms/plugin-troubleshooting`](https://github.com/emdash-cms/plugin-troubleshooting) - Diagnostics and runtime troubleshooting tool for inspecting object caching, KV keys, and runtime state.
- [`@emdash-cms/plugin-webhook-notifier`](https://github.com/emdash-cms/emdash/tree/main/packages/plugins/webhook-notifier) - Dispatches HTTP webhooks to external services whenever content is created, updated, or published. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.emdashcms.com/webhook-notifier)*

### SEO & Discovery

*Help search engines and AI assistants find, understand, and rank your site. More on the registry: [SEO](https://plugins.emdashcms.com/search?q=seo) plugins.*

- [aeo-ultimate-emdash](https://github.com/tampawebtech/aeo-ultimate-emdash) - Answer Engine Optimization (AEO) and semantic knowledge graph for AI search agents.
- [Aexeo](https://github.com/schiste/aexeo) - Rust SEO and GEO linting and audit toolkit, with an EmDash plugin that evaluates content from the admin. ([npm](https://www.npmjs.com/package/@aeptus/aexeo-emdash))
- [Agent Ready (WorkPods)](https://plugins.emdashcms.com/plugins/@workpods.ai/agent-ready) - Flags what search engines, AI answers, and agents trip on in content. ([Source](https://github.com/workpodsagents/emdash-agent-ready)) *Admin install*
- [AI Visibility Checker](https://github.com/meelis545/qqq-emdash-ai-visibility) - Checks whether ChatGPT, Gemini, Claude, and Perplexity crawlers can read the site.
- [Aranx](https://github.com/aranx-ai/emdash-plugin) - Saves each SEO blog article written by Aranx as an EmDash post with its image and categories, and publishes it on request. *[Admin install](https://plugins.emdashcms.com/plugins/@aranx.com/aranx) · External account*
- [Astro-AEO](https://github.com/zaai-com/astro-aeo) - Astro integration that gives every page a Markdown copy, an `llms.txt` index, and a Schema.org graph for AI search, with an EmDash blog example. Also runs as a CLI or a GitHub Action. ([npm](https://www.npmjs.com/package/astro-aeo))
- [Crosslink (`@meekmedia.bsky.social/crosslink`)](https://plugins.emdashcms.com/plugins/@meekmedia.bsky.social/crosslink) - Real-time internal link suggestions while writing, orphan page reports, and a related-posts JSON route. *Admin install*
- [emdash-auto-meta](https://github.com/ColoradoClimbr/emdash-auto-meta) - AI-generated SEO metadata, image alt text, and taxonomy tagging.
- [emdash-human-sitemap](https://github.com/masonjames/emdash-human-sitemap) - Visual, accessible sitemap block and Astro component for human visitors. *Inactive*
- [emdash-plugin-indexnow](https://github.com/jesseagleboy/emdash-plugin-indexnow) - Automatically pings IndexNow-participating search engines whenever EmDash pages or events are published or unpublished. ([npm](https://www.npmjs.com/package/emdash-plugin-indexnow))
- [emdash-plugin-indexnow (tagperfect)](https://github.com/tagperfect/emdash-plugin-indexnow) - Sends URLs to IndexNow on publish, update, unpublish and delete, with per-locale URL rules, a submission log and a dashboard widget. ([npm](https://www.npmjs.com/package/@tagperfect/emdash-plugin-indexnow)) *[Admin install](https://plugins.emdashcms.com/plugins/@tagperfect.eu/indexnow)*
- [emdash-plugin-seo (DreamsEngine)](https://github.com/DreamsEngine/emdash-plugin-seo) - AI-assisted SEO analysis tool with on-page optimization recommendations. *Inactive*
- [emdash-schema-identity](https://github.com/monprez/emdash-schema-identity) - Structured data, Schema.org JSON-LD, and E-E-A-T author/organization credentials plugin for EmDash sites. *[Admin install](https://plugins.emdashcms.com/plugins/@monprez.se/schema-identity)*
- [IndexNow (BorislavHr)](https://github.com/BorislavHr/emdash-plugins/tree/main/packages/indexnow) - Tells search engines through IndexNow when a page is published, unpublished, or deleted, along with the pages that list it, from the live site only.
- [Instant Indexer (`@peachfinthemes.com/instant-indexer`)](https://plugins.emdashcms.com/plugins/@peachfinthemes.com/instant-indexer) - Notifies search engines via IndexNow when public pages change. *Admin install*
- [Japanese SEO Checker](https://plugins.emdashcms.com/plugins/@100xmarketing.jp/seo-ja-checker) - On-save SEO checks tuned for Japanese content. *Admin install*
- [jp-search](https://github.com/Ghost3nexus/emdash-jp-search) - Japanese bigram site search for Node deployments where built-in FTS5 search cannot run. *[Admin install](https://plugins.emdashcms.com/plugins/@tomorrowproof-ai.com/jp-search)*
- [Kitful](https://github.com/Kitful/emdash-plugin-kitful) - Publishes the SEO articles Kitful writes as EmDash posts with their featured image and tags, and updates the same post when they change in Kitful. *[Admin install](https://plugins.emdashcms.com/plugins/@kitful.ai/kitful) · External account*
- [Motoyomi](https://github.com/LLL-development/motoyomi) - Local Japanese internal-link and related-article suggestions, with no external AI. *[Admin install](https://plugins.emdashcms.com/plugins/@mrhandsome39.bsky.social/motoyomi)*
- [Page SEO Inspector (`@agenticecom.net/rendered-seo-inspector`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/rendered-seo-inspector) - Inspects rendered page metadata (titles, descriptions, headings, social tags) to flag missing or inconsistent SEO output. *Admin install*
- [Publish Check](https://github.com/smrht/emdash-plugins/tree/main/packages/publish-check) - Pre-publish checks for titles, descriptions, headings, alt text, links, and HTML. *[Admin install](https://plugins.emdashcms.com/plugins/@emdashplugins.bsky.social/publish-check)*
- [QuixSEO](https://github.com/emquix-com/QuixSEO) - MIT SEO toolkit with editorial guidance, structured data, and reviewed sitemaps. *[Admin install](https://plugins.emdashcms.com/plugins/@emquix.com/quixseo)*
- [SEO Autopilot](https://github.com/hieunc229/emdash-plugin-seo-autopilot) - Keyword, page, competitor, and AI answer tracking in the admin, from Google Search Console and the Treg API, with a list of suggested actions. *External account*
- [SEOdash](https://github.com/stevenorechow/seodash) - Titles, social cards, structured data, content analysis, a site audit, instant indexing, and publishing rules, built on EmDash's SEO fields. *[Admin install](https://plugins.emdashcms.com/plugins/@stevenorechow.me/seodash)*
- [seo-guard (`@eclipsedigi.bsky.social/seo-guard`)](https://plugins.emdashcms.com/plugins/@eclipsedigi.bsky.social/seo-guard) - Pre-publish guardrail that blocks publishing posts failing basic SEO checks (title/description length, featured image, slug). ([GitHub](https://github.com/Eclipse-Digital-Inc/emdash-plugins)) *Admin install*
- [SEO & Schema Markup (`@moorage.dev/seo`)](https://github.com/moorage-dev/moorage) - Yoast-style SEO plugin with JSON-LD structured data, Google SERP preview, SEO checks, `noindex` controls, and WordPress redirect imports. *[Admin install](https://plugins.emdashcms.com/plugins/@moorage.dev/seo)*
- [SEO Suite (`@nookeshk.bsky.social/seo-suite`)](https://plugins.emdashcms.com/plugins/@nookeshk.bsky.social/seo-suite) - Focus-keyphrase analysis, readability scoring, JSON-LD schema, redirect management, and SEO health checks. ([Source](https://github.com/nookeshkarri7/emdash-seo-suite-plugin)) *Admin install*
- [SEO Toolkit (diverstage)](https://github.com/diverstage/emdash-plugin-seo-toolkit) - SEO and AI citation scores per entry and site-wide, `llms.txt` and per-entry Markdown, one JSON-LD graph, an optional pre-publish quality gate, and MCP tools, with no outside requests. Admin UI in English and Japanese. *[Admin install](https://plugins.emdashcms.com/plugins/@diverstage.bsky.social/seo-toolkit)*
- [Shipit SEO](https://github.com/logelog/shipit-seo-plugin) - Native EmDash plugin with search and social previews, content checks, structured data, Local SEO, and indexing controls. In beta. ([npm](https://www.npmjs.com/package/@shipitseo/emdash-plugin-seo))
- [sph-emdash-plugin-sitemap-rebuild](https://github.com/merrickma/sph-emdash-plugin-sitemap-rebuild) - Automatically dispatches background sitemap rebuilds upon publishing content.

### Analytics

*See who visits your site and what they read. More on the registry: [analytics](https://plugins.emdashcms.com/search?q=analytics) plugins.*

- [Analytics & Cookies (`@moorage/plugin-analytics`)](https://github.com/moorage-dev/moorage/tree/main/packages/plugin-analytics) - GA4, GTM, Meta Pixel, Clarity, LinkedIn, TikTok, Plausible and Umami by ID, held back by a cookie banner (seven languages, Consent Mode v2) until the visitor agrees. ([npm](https://www.npmjs.com/package/@moorage/plugin-analytics))
- [Cloudflare Web Analytics (chiji.tech)](https://github.com/Chiji1108/emdash-plugin-cloudflare-analytics) - Shows Cloudflare Web Analytics visits, top pages, page list, and insights in the admin. No cron or sync; runs on Workers Free. *[Admin install](https://plugins.emdashcms.com/plugins/@chiji.tech/cloudflare-analytics)*
- [Cookieless Analytics (Infinitnet)](https://github.com/infinitnet/cookieless-analytics) - Native EmDash plugin for self-hosted, cookieless web analytics stored in your own database, with a ~3 KB script that can also track other sites. ([npm](https://www.npmjs.com/package/@infinitnet/cookieless-analytics), [Website](https://infinitnet.io/cookieless-analytics/))
- [Dynamic QR (`@nookeshk.bsky.social/dynamic-qr`)](https://plugins.emdashcms.com/plugins/@nookeshk.bsky.social/dynamic-qr) - Generates customizable dynamic QR codes with scan analytics in EmDash. ([Source](https://github.com/nookeshkarri7/emdash-dynamic-qr)) *Admin install*
- [emdash-plugin-analytics (eisbachcode)](https://github.com/eisbachcode/emdash-plugin-analytics) - Cloudflare Web Analytics on the EmDash dashboard with per-entry view counters and MCP tools. ([npm](https://www.npmjs.com/package/@eisbachcode/emdash-plugin-analytics)) *[Admin install](https://plugins.emdashcms.com/plugins/@eisbachcode.de/analytics)*
- [emdash-plugin-analytics (MosierData)](https://github.com/MosierData/emdash-plugin-analytics) - Google Tag Manager, GA4, Search Console tracking, UTM attribution, and call tracking. ([npm](https://www.npmjs.com/package/@mosierdata/emdash-plugin-analytics)) *External account · Inactive*
- [emdash-plugin-openanalytics](https://github.com/BlackSwampAI/emdash-plugin-openanalytics) - Native EmDash CMS integration for OpenAnalytics.
- [emdash-plugin-plausible](https://github.com/wallforfry/emdash-plugin-plausible) - Native EmDash plugin that adds the Plausible Analytics script to public pages through `page:fragments`. Domain, host and tracking options are set in the admin, for Plausible Cloud or a self-hosted Community Edition. ([npm](https://www.npmjs.com/package/emdash-plugin-plausible))
- [emdash-tracking-scripts](https://github.com/ShaneMuir/emdash-tracking-scripts) - Native EmDash plugin that adds Google Tag Manager, GA4, Lead Forensics, or any raw snippet site-wide. ([npm](https://www.npmjs.com/package/@tribusdigital/emdash-tracking-scripts)) *External account*
- [emdash-umami (tdhftw)](https://github.com/tdhftw/emdash-umami) - Umami analytics dashboard inside the EmDash admin, for self-hosted Umami or Umami Cloud.
- [Plausible (`@cherwell/emdash-plausible`)](https://github.com/cherwell-studio/emdash-plugins/tree/main/plugins/plausible) - Plausible Analytics with the tracking script served from your own domain and visitor reports in the admin. ([npm](https://www.npmjs.com/package/@cherwell/emdash-plausible))
- [Post Views (`@desidashlab.bsky.social/post-views`)](https://plugins.emdashcms.com/plugins/@desidashlab.bsky.social/post-views) - Privacy-first self-hosted post view counter for the admin dashboard and editor. ([Source](https://github.com/desidashlab/emdash-post-views)) *Admin install*
- [statistics-em](https://github.com/6arshid/statistics-em) - Real-time visit analytics plugin tracking daily and historical page view breakdowns. *Inactive*
- [Umami Analytics (`@shane.bsky.shas.am/emdash-umami-analytics`)](https://plugins.emdashcms.com/plugins/@shane.bsky.shas.am/emdash-umami-analytics) - Displays Umami traffic metrics, top pages, referrers, and per-entry view counts inside the EmDash admin. ([Source](https://github.com/shanelord01/emdash-umami-analytics)) *Admin install*

### Email & Newsletters

*Send email from your site (sign-in links, form notifications, invites) and run a newsletter. More on the registry: [email](https://plugins.emdashcms.com/search?q=email) plugins.*

- [Broadcasts](https://github.com/tjsheppard/broadcasts) - Sends an approved email to a Resend segment when an entry is published. Unofficial; not affiliated with Resend. *[Admin install](https://plugins.emdashcms.com/plugins/@shepp.dev/broadcasts) · External account*
- [Bulletin (`@meekmedia.bsky.social/bulletin`)](https://plugins.emdashcms.com/plugins/@meekmedia.bsky.social/bulletin) - Privacy-first newsletter subscriber manager with double opt-in and one-click post-to-email broadcasts. *Admin install*
- [Cloudflare Email Sending (cfreear)](https://github.com/cfreear/emdash-cf-email-sending) - Alternative Cloudflare Email Sending provider. *[Admin install](https://plugins.emdashcms.com/plugins/@cfreear.bsky.social/emdash-cf-email-sending)*
- [Countdown GIF & Evergreen Timer](https://github.com/isupermantw/fastblog-plugins) - Animated GIF89a countdown timers for emails, evergreen deadline 302 redirects, a Block Kit dashboard, and MCP tools. Needs no permissions. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.fastblog.cc/countdown-gif)*
- [Emailit for EmDash (gatilab)](https://github.com/gatilab/emdash-emailit) - Email provider that sends EmDash's own mail and plugin email through the Emailit API, with the key, sender, and Reply-To set in the admin. ([npm](https://www.npmjs.com/package/@gatilab/emdash-emailit)) *External account*
- [Emails (alpineux)](https://plugins.emdashcms.com/plugins/@alpineux.bsky.social/emails) - Sends sign-in links, invites, and messages through Cloudflare Email Sending from the site's own domain. ([npm](https://www.npmjs.com/package/@alpineux/plugin-emails)) *Admin install*
- [emdash-aws-ses](https://github.com/AB6162/emdash-aws-ses) - Amazon Simple Email Service (SES) SMTP transport. *External account*
- [emdash-cloudflare-email (livspect)](https://github.com/livspect/emdash-cloudflare-email) - Delivers system emails through Cloudflare Email Sending (public beta), with no API keys needed.
- [EmDash Jetpack Newsletter](https://github.com/emdashJetpack/emdashjetpack/tree/main/packages/newsletter) - Double opt-in newsletter subscriptions and optional publish digests, sent through the site's EmDash email provider. ([npm](https://www.npmjs.com/package/@emdashjetpack/newsletter)) *[Admin install](https://plugins.emdashcms.com/plugins/@alexasomba.bsky.social/emdashjetpack-newsletter)*
- [emdash-light-smtp](https://github.com/apsulis/emdash-light-smtp) - Hardened SMTP provider for self-hosted Node.js EmDash with mandatory TLS. ([npm](https://www.npmjs.com/package/@apsulis/emdash-light-smtp))
- [emdash-mailerlite](https://github.com/ecommerceave/emdash-mailerlite) - MailerLite integration displaying subscribers, groups, campaign reports, and signup forms in the EmDash dashboard. *[Admin install](https://plugins.emdashcms.com/plugins/@ecommerceave.com/emdash-mailerlite) · External account*
- [emdash-mailing-list](https://github.com/WoofyIO/emdash-mailing-list) - Newsletter and mailing list management with double opt-in and Markdown broadcasts.
- [emdash-newsletter (ryanedick)](https://github.com/ryanedick/emdash-newsletter) - Newsletter platform with double opt-in, campaigns from Markdown, HTML, or published posts, scheduling, A/B subject lines, segments, drip automations, and referrals. Subscribers stay in your database; any SMTP provider delivers. ([npm](https://www.npmjs.com/package/emdash-newsletter))
- [emdash-plugin-anymail](https://github.com/nexed-tech/emdash-plugin-anymail) - HTTP email dispatcher connecting Maileroo, Mailgun, Postmark, and Resend via fetch calls. ([npm](https://www.npmjs.com/package/emdash-plugin-anymail)) *External account*
- [emdash-plugin-apimail](https://www.npmjs.com/package/@devbitme/emdash-plugin-apimail) - Transactional email over provider HTTP APIs: Brevo, Mailgun, Mailjet, Maileroo, Postmark, Mailchimp Transactional and more. *External account*
- [emdash-plugin-brevo](https://github.com/ColoradoClimbr/emdash-plugin-brevo) - Brevo transactional email delivery. *External account*
- [emdash-plugin-cloudflare-email (immber)](https://github.com/immber/emdash-plugin-cloudflare-email) - Sends email with Cloudflare Email Service.
- [emdash-plugin-comail](https://github.com/Work-Right/emdash-plugin-comail) - Email transport that sends all of EmDash's email (magic links, invites, and plugin email) through comail.at. *External account*
- [emdash-plugin-emailit](https://github.com/dennisklappe/emdash-plugin-emailit) - Transactional email transport plugin powered by Emailit. *External account · Inactive*
- [emdash-plugin-exchange-online](https://github.com/tinaba/emdash-plugin-exchange-online) - Sends contact form submissions by email through Exchange Online. In Japanese. *External account*
- [emdash-plugin-postmark](https://github.com/drudge/emdash-plugin-postmark) - Transactional email delivery through Postmark. *External account · Inactive*
- [emdash-plugin-waitlist](https://github.com/wallforfry/emdash-plugin-waitlist) - Double opt-in waiting list shipped as an Astro integration and a native EmDash plugin: sign-up form block for the editor, confirm and unsubscribe pages, Turnstile, CSV export, and an admin page. Sends through the email provider configured in EmDash. ([npm](https://www.npmjs.com/package/emdash-plugin-waitlist))
- [emdash-postal](https://github.com/undefined-charity/emdash-postal) - Integration with self-hosted Postal mail servers for privacy-conscious applications.
- [emdash-resend (bison-digital)](https://github.com/bison-digital/emdash-resend) - Resend email provider plugin. *External account*
- [emdash-resend (creimer808)](https://github.com/creimer808/emdash-resend) - Resend email provider configured from the admin settings page. *External account*
- [emdash-resend-email](https://github.com/vcode-sh/emdash-resend-email) - Resend email provider plugin handling magic links, user invites, account recovery, and plugin emails. ([npm](https://www.npmjs.com/package/emdash-resend-email)) *[Admin install](https://plugins.emdashcms.com/plugins/@vcode.sh/resend) · External account*
- [emdash-resend-kit](https://github.com/theserverlessdev/emdash-resend-kit) - Resend integration: email provider, delivery log, webhooks, suppression list, and a typed client for site code. *External account*
- [emdash-smtp](https://github.com/masonjames/emdash-smtp) - Full-parity SMTP and transactional email plugin with sender settings, fallback delivery, and private delivery logs. ([npm](https://www.npmjs.com/package/emdash-smtp)) *[Admin install](https://plugins.emdashcms.com/plugins/@masonjames.com/emdash-smtp)*
- [EmMail](https://github.com/verygoodplugins/emmail) - Single-tenant email marketing core on Cloudflare Workers: contacts, broadcasts, Resend sending, owned tracking, and sidecar ingest for EmDash sites. ([Website](https://emmail.autojack.ai)) *External account*
- [Fastmail](https://github.com/govi218/emdash-plugin-fastmail) - Sends EmDash email through Fastmail's JMAP API. Works on Workers. *[Admin install](https://plugins.emdashcms.com/plugins/@gov.glados.computer/fastmail) · External account*
- [Forward Email (`@numoteq.com/forward-email`)](https://github.com/numoteq/js-packages) - Transactional email delivery for EmDash via the Forward Email HTTP API. *[Admin install](https://plugins.emdashcms.com/plugins/@numoteq.com/forward-email) · External account*
- [JetEmail (`@jetemail/emdash`)](https://github.com/jetemail/jetemail-emdash) - Email provider that delivers EmDash's transactional email through the JetEmail API. ([npm](https://www.npmjs.com/package/@jetemail/emdash)) *External account · Inactive*
- [LarkSuite Mail (`@mav3ndev/emdash-larksuite-email`)](https://github.com/MAV3Ndev/emdash-larksuite-email) - LarkSuite Mail email transport. ([npm](https://www.npmjs.com/package/@mav3ndev/emdash-larksuite-email)) *External account*
- [MarleyFetch](https://github.com/marleyfetch/emdash-plugin) - Delivers your site's email through MarleyFetch. *External account*
- [Newsletter (`@cherwell/emdash-newsletter`)](https://github.com/cherwell-studio/emdash-plugins/tree/main/plugins/newsletter) - Consent-first newsletter with double opt-in, topics, a preference centre, scheduled batched campaigns, digests, bounce handling, suppression, and erasure. ([npm](https://www.npmjs.com/package/@cherwell/emdash-newsletter))
- [Notify (`@matterandmotion/emdash-notify`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/notify) - "Email me when there's something new" for the whole site, a collection, or a series, through Resend or the site's own email, with early-access emails for supporters. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-notify))
- [pxa-mailer-emdash](https://www.npmjs.com/package/pxa-mailer-emdash) - Email provider that delivers mail through the PXA Mail API, with a JSON form builder. *External account*
- [Resend (msale)](https://plugins.emdashcms.com/plugins/@msale.com/resend) - Delivers magic links, invites, and recovery mail through the Resend API. *Admin install · External account*

### Notifications & Chat

*Get alerts in Slack, Discord, or by text message, and let visitors message you. More on the registry: [notification](https://plugins.emdashcms.com/search?q=notifications) plugins.*

- [Discord (BorislavHr)](https://github.com/BorislavHr/emdash-plugins/tree/main/packages/discord) - Posts a short Discord message when an entry is first published, with a switch, retries, an hourly limit, and an editor panel. ([npm](https://www.npmjs.com/package/@borislavhr/emdash-plugin-discord)) *External account*
- [emdash-discord-notifier](https://github.com/raghuchinnannan/emdash-discord-notifier) - Sends Discord webhook notifications and digests for published posts, comments, media uploads, and form submissions. *[Admin install](https://plugins.emdashcms.com/plugins/@raghuchinnannan.bsky.social/discord-notifier) · External account*
- [emdash-plugin-comment-notify](https://github.com/DavidPivert/emdash-plugin-comment-notify) - Emails site administrators when new comments are posted or held for moderation. *[Admin install](https://plugins.emdashcms.com/plugins/@lasymphonieagency.com/comment-notify)*
- [noroshi](https://github.com/otaqq/noroshi) - Forwards the site's outgoing notification email to Slack, Discord, or a webhook by hooking EmDash's `email:afterSend`. Part of a family that also catches alert mail over IMAP and in WordPress. *[Admin install](https://plugins.emdashcms.com/plugins/@otaqq.bsky.social/noroshi) · External account*
- [Publish Notify](https://github.com/okinako-chan/emdash-plugin-publish-notify) - Posts to a Discord webhook when an entry is published, updated, or unpublished. *External account*
- [WhatsApp Chat Button (`@desidashlab.bsky.social/whatsapp-chat`)](https://plugins.emdashcms.com/plugins/@desidashlab.bsky.social/whatsapp-chat) - Floating click-to-chat WhatsApp button for EmDash sites. ([Source](https://github.com/desidashlab/emdash-whatsapp-chat), [npm](https://www.npmjs.com/package/@sneaps/whatsapp-chat)) *Admin install · External account*

### Forms, Surveys & CRM

*Contact forms, surveys, polls, and tools for following up on leads. More on the registry: [forms](https://plugins.emdashcms.com/search?q=forms) plugins.*

- [action-pages](https://github.com/adpena/action-pages) - Composable campaign action pages (petitions, fundraising, signups, CRM) running edge-native on Cloudflare Workers. ([npm](https://www.npmjs.com/package/@adpena/action-pages)) *Inactive*
- [ChatEase Contact Form](https://github.com/bagooon/emdash-chatease-contact-form) - Contact form that sends inquiries to a ChatEase chat board. In Japanese. ([npm](https://www.npmjs.com/package/@bagooon/chatease-emdash-form)) *External account*
- [Contact Forms (`@bitdoze.com/emdashhq-contact-forms`)](https://plugins.emdashcms.com/plugins/@bitdoze.com/emdashhq-contact-forms) - Embeddable contact form builder with submission storage and site email provider delivery. ([Source](https://github.com/bitdoze/emdashhq.com)) *Admin install*
- [Contact Forms (Mason James)](https://plugins.emdashcms.com/plugins/@masonjames.com/contact-forms) - Field builder, submission inbox, CSV export, and notifications. *Admin install*
- [CRM (`@cherwell/emdash-crm`)](https://github.com/cherwell-studio/emdash-plugins/tree/main/plugins/crm) - Organisations, people, and their roles, with a timeline, tasks, imports, data requests, and a service API for plugins that build on it. ([npm](https://www.npmjs.com/package/@cherwell/emdash-crm))
- [Customer Tier & VIP Ledger Lite](https://github.com/isupermantw/fastblog-plugins/tree/main/packages/customer-tier-lite) - Customer tier CRM: automatic VIP, Gold, Silver, and Bronze segmentation, a purchase ledger, formula-safe CSV export, an 8-locale admin UI, and MCP tools. Needs no permissions. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.fastblog.cc/customer-tier-lite)*
- [emdash-cloudflare-form](https://github.com/livspect/emdash-cloudflare-form) - Contact form handler with Cloudflare Turnstile CAPTCHA and Cloudflare Email transport.
- [emdash-forms-builder](https://github.com/hassantafreshi/emdash-forms-builder) - Drag-and-drop form creator with custom validation rules and field types. *Inactive*
- [emdash-freeform](https://github.com/solspace/emdash-freeform) - Form creation suite for multi-step workflows. *[Admin install](https://plugins.emdashcms.com/plugins/@solspace.com/freeform)*
- [emdash-inbox](https://github.com/proverbiallemon/emdash-inbox) - Admin mailbox UI for reviewing and responding to form submissions directly in EmDash.
- [EmDash Jetpack CRM](https://github.com/emdashJetpack/emdashjetpack/tree/main/packages/crm) - Captures form submissions as contacts, with tags, notes, and submission history. ([npm](https://www.npmjs.com/package/@emdashjetpack/crm)) *[Admin install](https://plugins.emdashcms.com/plugins/@alexasomba.bsky.social/emdashjetpack-crm)*
- [emdash-plugin-contact-form (murai-sketch)](https://github.com/murai-sketch/emdash-plugin-contact-form) - Japanese contact form with spam defense, storage, notifications, auto-replies, and retention cleanup. *[Admin install](https://plugins.emdashcms.com/plugins/@fatehack.bsky.social/contact-form)*
- [emforms](https://github.com/aaharidy/emforms) - Forms, surveys, and conversational forms: a drag-and-drop builder with 17 question types and show/hide logic, an entries inbox with CSV export, spam protection, and email notifications. Answers stay in your own database. ([npm](https://www.npmjs.com/package/emforms))
- [Forms (alpineux)](https://plugins.emdashcms.com/plugins/@alpineux.bsky.social/forms) - Admin-built or custom contact forms with email delivery and stored messages. *Admin install*
- [Forms (`@netdollar.dev/forms`)](https://plugins.emdashcms.com/plugins/@netdollar.dev/forms) - Contact forms, surveys, and multi-step forms with conditional logic, entry management, CSV export, and email alerts. ([Source](https://github.com/charl-kruger/emdash-forms)) *Admin install*
- [`@gatilab/emdash-core-forms`](https://www.npmjs.com/package/@gatilab/emdash-core-forms) - HTML-first forms plugin (port of WordPress Core Forms) with AJAX and no-JS submission, Turnstile spam protection, email/webhook actions, and a submissions inbox.
- [Lead Delivery (`@moorage.dev/lead-delivery`)](https://github.com/moorage-dev/moorage/tree/main/packages/plugin-lead-delivery) - Sends official Forms enquiries to email, HubSpot, Slack, Discord or a signed webhook (Zapier, Make, n8n), with a delivery log, retries and failure alerts. *[Admin install](https://plugins.emdashcms.com/plugins/@moorage.dev/lead-delivery)*
- [Lead Follow-Up Desk (`@agenticecom.net/lead-desk`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/lead-desk) - Sales CRM inside EmDash for tracking lead ownership, pipeline stages, follow-up dates, and private notes. *Admin install*
- [Product Roadmap (`@vapvarun.bsky.social/roadmap`)](https://plugins.emdashcms.com/plugins/@vapvarun.bsky.social/roadmap) - Public product roadmap and feature voting board with a shipped changelog. ([Source](https://github.com/wbcomdesigns/emdash-roadmap)) *Admin install*
- [`@quickprice/emdash-leads`](https://www.npmjs.com/package/@quickprice/emdash-leads) - Interactive QuickPrice lead capture form block for EmDash sites. *External account*
- [QuixForms](https://github.com/emquix-com/QuixForms) - Form builder with conditional logic and notifications: a sandboxed backend with a Block Kit editor, an optional Advanced React editor, and an Astro renderer. *[Admin install](https://plugins.emdashcms.com/plugins/@emquix.com/quixforms)*
- [semics E-sign](https://github.com/semics-uk/emdash-plugins/tree/main/packages/esign) - Simple electronic signatures with Markdown templates, a typed or drawn signature, an audit trail, a signed PDF, and a public verification page. *[Admin install](https://plugins.emdashcms.com/plugins/@semics.co.uk/semics-esign)*
- [WB Polls (`@vapvarun.bsky.social/polls`)](https://plugins.emdashcms.com/plugins/@vapvarun.bsky.social/polls) - Interactive polls and voting blocks with single-vote enforcement and live result displays. ([Source](https://github.com/wbcomdesigns/emdash-polls)) *Admin install*

### Commerce & Payments

*Sell products, take payments, and handle orders and shipping. More on the registry: [ecommerce](https://plugins.emdashcms.com/search?q=ecommerce) and [payment](https://plugins.emdashcms.com/search?q=payments) plugins.*

- [Account Wallet](https://github.com/alexasomba/emdash-plugin-wallet) - Customer account balances, rewards, and wallet payments. *[Admin install](https://plugins.emdashcms.com/plugins/@alexasomba.bsky.social/wallet-payments)*
- [Affiliate Links (`@cherwell/emdash-affiliates`)](https://github.com/cherwell-studio/emdash-plugins/tree/main/plugins/affiliates) - Turns links you already write into affiliate links for Awin, CJ, Impact, Partnerize, Booking.com, and more, with sponsored links, click IDs, and earnings by page. ([npm](https://www.npmjs.com/package/@cherwell/emdash-affiliates)) *External account*
- [Coffer (formerly EmDash-MoneroPay)](https://github.com/dwightsabeast/coffer) - Privacy-focused cryptocurrency payment plugin accepting Monero. Work in progress — not yet ready to take real payments. *[Admin install](https://plugins.emdashcms.com/plugins/@dwightsabeast.tngl.sh/coffer)*
- [Coldtill Crypto Payments](https://github.com/Coldtill/emdash-crypto-payment-gateway) - Accepts USDT, USDC, BTC, ETH, SOL and 200+ coins directly to the merchant's own wallets. ([DashCommerce gateway](https://github.com/Coldtill/dashcommerce-crypto-payment-gateway)) *[Admin install](https://plugins.emdashcms.com/plugins/@coldtill.com/coldtill) · External account*
- [DashCommerce](https://github.com/emdashCommerce/dashcommerce) - WooCommerce-equivalent commerce plugin for EmDash on Cloudflare Workers and D1. The admin install is DashCommerce Lite, a sandboxed version with a cart, Stripe Checkout, stock tracking, refunds, tax and shipping. ([npm](https://www.npmjs.com/package/@dashcommerce/core)) *[Admin install](https://plugins.emdashcms.com/plugins/@dashcommerce.bsky.social/dashcommerce-lite)*
- [dashcommerce-mercadopago](https://github.com/Jorguitouy/dashcommerce-mercadopago) - Mercado Pago (Checkout Pro) payment gateway provider for DashCommerce supporting Latin American storefronts. *External account*
- [Digital Store Lite](https://github.com/isupermantw/fastblog-plugins/tree/main/packages/digital-store-lite) - Digital product catalog with Stripe, Gumroad, or payment link checkout buttons, a one-line storefront embed, an 8-locale admin UI, and MCP tools. Needs no permissions. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.fastblog.cc/digital-store-lite) · External account*
- [DinkusKit Accounts](https://github.com/dinkuskit/accounts) - Shopper sign-in with a 6-digit emailed code and a saved delivery address for DinkusKit Commerce stores. *[Admin install](https://plugins.emdashcms.com/plugins/@dinkuskit.com/dinkus-accounts)*
- [DinkusKit Commerce](https://github.com/dinkuskit/commerce) - Manages products, prices, and orders in the admin, with checkout through DinkusKit Payments and shipping labels through DinkusKit Ship. Inventory, coupons, and bundles are still in development. *[Admin install](https://plugins.emdashcms.com/plugins/@dinkuskit.com/dinkus-commerce)*
- [DinkusKit Inventory](https://github.com/dinkuskit/inventory) - Inventory ledger that tracks exact stock counts for up to three locations inside EmDash. The Standalone Stock Tracker needs no account, network permission, or extra Worker, and records physical stock, not checkout availability. *[Admin install](https://plugins.emdashcms.com/plugins/@dinkuskit.com/dinkus-inventory)*
- [DinkusKit Payments](https://github.com/dinkuskit/payments) - Connects Stripe to DinkusKit Commerce for checkout and checks payment readiness from the admin. *[Admin install](https://plugins.emdashcms.com/plugins/@dinkuskit.com/dinkus-payments) · External account*
- [DinkusKit Reviews](https://github.com/dinkuskit/reviews) - Star ratings and reviews from buyers for DinkusKit Commerce stores, with review request emails after shipping and a moderation page. *[Admin install](https://plugins.emdashcms.com/plugins/@dinkuskit.com/dinkus-reviews)*
- [DinkusKit Ship](https://plugins.emdashcms.com/plugins/@dinkuskit.com/dinkus-ship) - Compares USPS rates and handles label buying, printing, and cancelling in sandbox. ([Source](https://github.com/dinkuskit/ship)) *Admin install · External account*
- [DinkusKit Store emails](https://github.com/dinkuskit/email) - Order confirmation, shipping confirmation, and abandoned cart emails for DinkusKit Commerce stores, sent from the store's own address. *[Admin install](https://plugins.emdashcms.com/plugins/@dinkuskit.com/dinkus-email)*
- [emCommerce](https://github.com/cdurth/emCommerce) - E-commerce catalog and checkout plugin for EmDash CMS. *Inactive*
- [emdash-kaspa-x402-adapter](https://github.com/KaspaScopio/emdash-kaspa-x402-adapter) - Community HTTP `x402` payment adapter integrating the Kaspa network with EmDash.
- [emdash-mika](https://github.com/bnomei/emdash-mika) - Agent-ready commerce primitives, cart state, digital downloads, and WebMCP storefront tools for EmDash. ([npm](https://www.npmjs.com/package/@bnomei/emdash-mika))
- [emdash-plugin-flutterwave](https://github.com/alexasomba/emdash-plugin-flutterwave) - Sandboxed Flutterwave payment plugin. *External account*
- [emdash-plugin-medusa](https://github.com/BlackSwampAI/emdash-plugin-medusa) - Native EmDash CMS plugin for live Medusa v2 commerce product references.
- [emdash-plugin-paystack](https://github.com/alexasomba/emdash-plugin-paystack) - Paystack payment plugin for African markets. *[Admin install](https://plugins.emdashcms.com/plugins/@alexasomba.bsky.social/paystack-payments) · External account*
- [emdash-plugin-shopify](https://github.com/LOSRC/emdash-plugin-shopify) - Shopify integration for EmDash sites on Cloudflare: a Worker-owned Shopify cart that works without JavaScript, and a hand-off to Shopify's hosted checkout. *External account*
- [emdash-plugin-zarinpal](https://github.com/taleghanidev/emdash-plugin-zarinpal) - Zarinpal (Iran) payment gateway with payment links, server checkout, and verified callbacks on Workers and Node.js. *External account*
- [emdash-stripe](https://github.com/welbinator/emdash-stripe) - Stripe-powered ecommerce for EmDash: checkout sessions, order tracking, and email receipts. *[Admin install](https://plugins.emdashcms.com/plugins/@jameswelbes.bsky.social/emdash-stripe) · External account*
- [emdash-stripe-checkout](https://github.com/ecommerceave/emdash-stripe-checkout) - Stripe Checkout payment integration for EmDash stores. *[Admin install](https://plugins.emdashcms.com/plugins/@ecommerceave.com/emdash-stripe-checkout) · External account*
- [GitDash Give](https://github.com/Digital-Defiance/gitdash-plugins/tree/main/packages/give) - Donation forms with embedded or hosted checkout on Stripe or PayPal, for EmDash sites and GitDash sites on GitHub Pages. ([npm](https://www.npmjs.com/package/@digitaldefiance/gitdash-give)) *External account*
- [`@livspect/emdash-stripe`](https://github.com/livspect/emdash-stripe) - Stripe payments for content entries: mark a collection as sellable and its entries become Checkout Sessions or Payment Intents, with prices read from the published entry. ([npm](https://www.npmjs.com/package/@livspect/emdash-stripe)) *External account*
- [Moksa Commerce Core](https://plugins.emdashcms.com/plugins/@moksaweb.com/moksa-commerce-core) - Base of the Moksa suite: products, cart, checkout, orders, and stock holds. The wider suite adds ECPay, NewebPay, PAYUNi, SmilePay, PayNow, PChomePay, SHOPLINE, Amego e-invoices, LINE login and messaging, loyalty, affiliates, bookings and group buys, and Meta/GA4 feeds. ([Self-hosted packs on npm](https://www.npmjs.com/package/@moksa/commerce-pack-all), [`npm create @moksa/shop`](https://www.npmjs.com/package/@moksa/create-shop)) *Admin install*
- [Moksa Order Emails](https://plugins.emdashcms.com/plugins/@moksaweb.com/moksa-commerce-notify) - Order lifecycle emails (confirmation, paid, shipped, pickup-ready, refunds, invoices) with a send log and resend. *Admin install*
- [Moksa Subscriptions](https://plugins.emdashcms.com/plugins/@moksaweb.com/moksa-commerce-subscriptions) - Subscription plans on SKUs, renewal orders, dunning, a customer "My subscriptions" area, and MCP tools. *Admin install*
- [Moksa TapPay Payments](https://plugins.emdashcms.com/plugins/@moksaweb.com/moksa-tappay) - TapPay for Taiwan with cards, Apple Pay, Google Pay, Samsung Pay, Taiwan e-wallets, verified notifications, and refunds. *Admin install · External account*
- [Niaga Autoprint](https://github.com/baguskto/emdash-niaga-autoprint) - Print station for Niaga Commerce: shipping labels, packing slips, invoices, and packing lists, printed by hand or automatically on a thermal printer, exactly once. ([npm](https://www.npmjs.com/package/emdash-niaga-autoprint))
- [Niaga Commerce](https://github.com/baguskto/emdash-niaga-commerce) - Online store for Indonesia (products with a variant sheet, stock reservations, cart, checkout, orders, vouchers) that plugs into separate payment, shipping, and print plugins. In development. ([npm](https://www.npmjs.com/package/emdash-niaga-commerce))
- [Niaga Payments: Mayar](https://github.com/baguskto/emdash-niaga-payment-mayar) - Mayar payments for Niaga Commerce: QRIS, virtual accounts, e-wallets, cards, and minimarkets on Mayar's hosted invoice page, with webhooks and refunds. ([npm](https://www.npmjs.com/package/emdash-niaga-payment-mayar)) *External account*
- [Niaga Shipping: Biteship](https://github.com/baguskto/emdash-niaga-shipping-biteship) - Biteship shipping for Niaga Commerce: live rates from JNE, J&T, SiCepat, and about twenty more couriers, booking, tracking, and label data. ([npm](https://www.npmjs.com/package/emdash-niaga-shipping-biteship)) *External account*
- [Otta by Urumi](https://urumi.ai/otta-is-the-ecommerce-plugin-for-cloudflares-em-dash) - Open-source commerce layer for EmDash with a Node/Hono backend handling catalogs, cart, checkout, payments, and inventory; the first eCommerce plugin for the platform. ([GitHub](https://github.com/UrumiAI/otta.sh))
- [Payments (HandyPlugins)](https://plugins.emdashcms.com/plugins/@handyplugins.co/payments) - Accepts payments without a full commerce platform. ([Source](https://github.com/handyplugins/emdash-payments)) *Admin install · External account*
- [RedeemID](https://github.com/webmultipliers/redeemid-emdash) - Shopify commerce on an EmDash site: storefront, cart, Shopify checkout, customer accounts, and memberships and paywalls driven by Shopify customer tags. ([npm](https://www.npmjs.com/package/@redeemid/emdash)) *External account*
- [Sella](https://github.com/codelified/Sella) - Shopify-like commerce for EmDash with a native plugin, storefront theme, and one-command scaffolder.
- [wscommerce](https://github.com/wsagency/wscommerce) - MIT-licensed EmDash commerce plugin on Cloudflare Workers with Stripe, Solo, e-racuni, and a WooCommerce REST compatibility layer.

### Memberships & Courses

*Sell access to content, run memberships, and teach online courses. More on the registry: [membership](https://plugins.emdashcms.com/search?q=membership) plugins.*

- [`@anantagnanam/lms`](https://www.npmjs.com/package/@anantagnanam/lms) - Native LMS with courses, enrollment, cohorts, lessons, quizzes, assignments, progress, certificates, and discussions.
- [emdash-lms](https://github.com/tohaitrieu/emdash-lms) - Learning management system plugin supporting courses, memberships, quizzes, and digital certificates. ([npm](https://www.npmjs.com/package/emdash-lms)) *Inactive*
- [emdash-memberships (ryanedick)](https://github.com/ryanedick/emdash-membership) - Member accounts with magic-link sign-in, plans and entitlements, optional Stripe subscriptions and one-time purchases with trials, and comp time. ([npm](https://www.npmjs.com/package/emdash-memberships))
- [EmDash Memberships (SimpleThingsLtd)](https://github.com/SimpleThingsLtd/emdash-memberships) - Memberships, paywalls, and pay-per-article through Stripe Checkout and Billing, with optional x402 for programmatic clients and three Astro components for your theme. ([npm](https://www.npmjs.com/package/@simplethingsltd/emdash-memberships)) *External account*
- [emdash-paid-access](https://github.com/masonjames/emdash-paid-access) - Stripe memberships and HTTP `x402` pay-per-read content paywall plugin for EmDash with an Astro companion component. *External account*
- [emdash-restrict-with-stripe](https://github.com/strangerstudios/emdash-restrict-with-stripe) - Restricts content and sells access with Stripe. *External account*
- [Learnomy](https://github.com/wbcomdesigns/emdash-learnomy) - Free courses with lessons in the editor, free enrollment, progress tracking, and a quiz per lesson. No payments. *[Admin install](https://plugins.emdashcms.com/plugins/@vapvarun.bsky.social/learnomy)*
- [Memberships (`@cherwell/emdash-memberships`)](https://github.com/cherwell-studio/emdash-plugins/tree/main/plugins/memberships) - Membership terms for the organisations and people in the Cherwell CRM plugin, with renewal reminders, lapses, and a CSV import. ([npm](https://www.npmjs.com/package/@cherwell/emdash-memberships))
- [milo-emdash](https://www.npmjs.com/package/milo-emdash) - Sell subscriptions, memberships, one-off digital products, and protected downloads on EmDash with Stripe, coupons, taxes, and a member portal. *External account*
- [Payments (`@matterandmotion/emdash-payments`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/payments) - Supporter tiers, tips, and purchases through Stripe, Patreon, and Ko-fi (also for guests), with one access check for gated pages, supporter-only comments, and private supporter feeds. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-payments)) *External account*
- [Releases (`@matterandmotion/emdash-releases`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/releases) - Early access and members-only entries for any collection, release schedules with slot reservations, hiatus mode, and low-buffer alerts. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-releases))

### Authentication & Access Control

*Change how people sign in to your site and its admin panel. More on the registry: [authentication](https://plugins.emdashcms.com/search?q=authentication) plugins.*

- [emdash-admin-login-classic](https://github.com/marks-zyz/emdash-admin-login-classic) - Classic WordPress-style email and password sign-in for the EmDash admin alongside passkeys and magic links. ([npm](https://www.npmjs.com/package/emdash-admin-login-classic))
- [emdash-auth-discord](https://github.com/leCielEtoile/emdash-auth-discord) - Discord OAuth login provider for EmDash with Discord server (guild) membership gating and role mapping. *External account*
- [emdash-auth-oidc](https://github.com/hogsim/emdash-auth-oidc) - Generic OpenID Connect sign-in (authorization code with PKCE, ID tokens checked against the provider's JWKS) that maps groups to EmDash roles, configured from the admin with revision history and a sign-in log.
- [emdash-better-auth](https://github.com/theweekendprojects/emdash-better-auth) - Email/password and social (Google, GitHub) authentication powered by Better Auth, with prebuilt sign-in/sign-up pages and email verification. ([npm](https://www.npmjs.com/package/emdash-better-auth))
- [emdash-plugin-password-auth (feronera)](https://github.com/feronera/emdash-plugin-password-auth) - Email and password sign-in for the admin with first-admin setup, self-service change, and password reset (PBKDF2 via Web Crypto).
- [emdash-plugin-password-auth (VUXXE)](https://github.com/vuxxe/emdash-plugin-password-auth) - Email and password sign-in with PBKDF2 split between the browser and the Worker to fit the Workers Free CPU limit, and a 15-minute lockout after 5 failed attempts.
- [EmDash Publisher](https://github.com/Orlinkzz/emdash-publisher) - Connects a publishing app to the site with scoped, revocable tokens instead of a broad personal access token. Each token can be limited to chosen collections, drafts or direct publishing, featured image uploads, and an expiry date. *[Admin install](https://plugins.emdashcms.com/plugins/@orlinkzz.bsky.social/emdash-publisher)*
- [@hellocoop/emdash](https://github.com/hellocoop/emdash) - Hellō passwordless login and OpenID Connect identity provider integration. ([npm](https://www.npmjs.com/package/@hellocoop/emdash)) *External account*
- [MatchSheet Roles](https://github.com/fikanova/emdash-sports/tree/main/packages/roles) - Limits which collections each group of staff or volunteers can save and publish in. Does not hide content or scope deletes. ([npm](https://www.npmjs.com/package/@matchsheet/roles)) *[Admin install](https://plugins.emdashcms.com/plugins/@gridnara.bsky.social/roles)*
- [Readers (`@matterandmotion/emdash-readers`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/readers) - Reader accounts with magic-link sign-in, display names, account pages, data export and deletion, and a guard that keeps readers out of the admin and media API. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-readers))

### Security & Site Protection

*Block spam, bots, and attacks, or lock the site while you work on it. More on the registry: [security](https://plugins.emdashcms.com/search?q=security) and [spam](https://plugins.emdashcms.com/search?q=spam) plugins.*

- [Comment Spam Protection (Peachfin)](https://plugins.emdashcms.com/plugins/@peachfinthemes.com/comment-spam-protection) - Local comment spam rules: blocked words, links, language, duplicates, and rate limits. *Admin install*
- [CrowdSec (`@shane.bsky.shas.am/emdash-crowdsec`)](https://plugins.emdashcms.com/plugins/@shane.bsky.shas.am/emdash-crowdsec) - Displays CrowdSec alerts, active bans, and top security threats from your Local API inside the EmDash admin. ([Source](https://github.com/shanelord01/emdash-crowdsec)) *Admin install*
- [Edge Watch](https://github.com/ilicfilip/edge-watch) - Unofficial plugin that shows what Cloudflare blocked on the site and why, with Ray ID lookup, a 7-day breakdown, security checks, a dashboard widget, and read-only MCP tools, using a read-only API token. ([npm](https://www.npmjs.com/package/emdash-plugin-edge-watch)) *[Admin install](https://plugins.emdashcms.com/plugins/@ilicfilip.bsky.social/edge-watch)*
- [emdash-action-maintenance](https://github.com/bnomei/emdash-action-maintenance) - Maintenance mode for EmDash sites.
- [emdash-maintenance-mode](https://github.com/bempensato/emdash-maintenance-mode) - Maintenance mode and coming-soon page that you edit like any other page; logged-in editors still see the site.
- [emdash-modo-liga](https://github.com/noelserdna/emdash-modo-liga) - Keeps a Cloudflare-hosted site reachable in Spain during LaLiga matches, with a match calendar, a DNS switch, and a mirror. In Spanish. ([Website](https://noelserdna.github.io/emdash-modo-liga))
- [emdash-nospam](https://github.com/apsulis/emdash-nospam) - CAPTCHA-free form anti-spam using a signed timing token, honeypot, per-IP rate limiting, and content checks, with a dashboard widget. ([npm](https://www.npmjs.com/package/@apsulis/emdash-nospam))
- [emdash-plugin-ai-comment-moderation](https://github.com/jimiryquai/emdash-plugin-ai-comment-moderation) - AI comment moderation with Cloudflare Workers AI.
- [Respectify](https://github.com/Respectify/respectify-emdash) - Comment coaching: tells commenters what is wrong with a rude, off-topic, or low-effort comment and lets them fix it before it posts. Needs a one-line component on pages with the comment form. ([npm](https://www.npmjs.com/package/@respectify/emdash)) *[Admin install](https://plugins.emdashcms.com/plugins/@respectify.ai/respectify) · External account*
- [Site Gate](https://github.com/molyinc/emdash-plugin-site-gate) - Site-wide password lock or server-side maintenance mode.

### Accessibility & Privacy

*Check your site for accessibility problems and handle cookie consent. More on the registry: [accessibility](https://plugins.emdashcms.com/search?q=accessibility) and [cookie](https://plugins.emdashcms.com/search?q=cookie) plugins.*

- [Accessibility+ (Rank+)](https://github.com/rankplusai/emdash-accessibility-directory) - Accessibility toolbar: visitors open it from a button on the page to adjust text size, contrast, spacing, and navigation, or have text read aloud. Developers can use the npm package instead. ([npm](https://www.npmjs.com/package/@rankplus/emdash-accessibility)) *[Admin install](https://plugins.emdashcms.com/plugins/@rankplus.io/rankplus-accessibility)*
- [accessibility-toolkit](https://github.com/susheel250/accessibility-toolkit) - WCAG 2.2 AA and Section 508 accessibility widget for EmDash.
- [Cookie Consent (`@desidashlab.bsky.social/cookie-consent`)](https://plugins.emdashcms.com/plugins/@desidashlab.bsky.social/cookie-consent) - GDPR cookie consent banner with category-level blocking, Google Consent Mode support, and consent audit logging. ([Source](https://github.com/desidashlab/emdash-cookie-consent)) *Admin install*
- [emdash-c15t](https://github.com/theweekendprojects/emdash-c15t) - Per-site GDPR/TDDDG cookie consent using the c15t banner, with consent proof stored in the site's own D1.
- [EmPrivacy](https://github.com/EmPlugins/EmPrivacy) - Cookie consent banner, gated third-party embeds, and privacy notices tailored for GDPR, CCPA, and CIPA compliance. ([npm](https://www.npmjs.com/package/@emplugins/emprivacy))
- [Image Alt Text Manager (`@agenticecom.net/media-alt-text-queue`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/media-alt-text-queue) - Audits the media library and content entries for images missing alt text and provides a queue for adding accessible descriptions. *Admin install*
- [Privacy Choices (tagperfect)](https://github.com/tagperfect/emdash-plugin-consent) - Cookie banner, Google Consent Mode v2, consent-gated GTM, GA4, and Meta Pixel, and a consent log. *[Admin install](https://plugins.emdashcms.com/plugins/@tagperfect.eu/tp-choices)*
- [VCompliance Accessibility Scanner](https://plugins.emdashcms.com/plugins/@veduis.bsky.social/vcompliance) - Automated WCAG 2.2 and ADA scanner (missing alt text, skip links, and more). *Admin install*

### Translation & Languages

*Run your site in more than one language. More on the registry: [translation](https://plugins.emdashcms.com/search?q=translation) plugins.*

- [AI Multilingual Translator (OpenAI BYOK)](https://github.com/isupermantw/fastblog-plugins/tree/main/packages/fastblog-i18n-byok) - OpenAI translator: Portable Text translation that keeps the document structure, a translation workbench, an editor panel, a glossary, taxonomy translation, an 8-locale admin UI, and MCP tools. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.fastblog.cc/fastblog-i18n-byok) · External account*
- [EmDash Jetpack AI](https://github.com/emdashJetpack/emdashjetpack/tree/main/packages/ai) - Translation drafts for editorial review, made with OpenAI, Anthropic, Google Gemini, Cloudflare Workers AI, or AI Gateway. ([npm](https://www.npmjs.com/package/@emdashjetpack/ai)) *[Admin install](https://plugins.emdashcms.com/plugins/@alexasomba.bsky.social/emdashjetpack-ai)*
- [emdash-ko](https://github.com/robfold/emdash-ko) - Unofficial Korean edition of EmDash: a translated admin, kept as a `ko` branch of a fork, with translation suggestions and review. In Korean.
- [emdash-plugin-i18n-manager-Multilingual](https://github.com/artemcluster/emdash-plugin-i18n-manager-Multilingual) - Multilingual management plugin. *Inactive*
- [emdash-plugin-linguadash](https://github.com/swissky/emdash-plugin-linguadash) - Content localization and translation plugin supporting DeepL, Google Translate, and OpenAI models. ([npm](https://www.npmjs.com/package/emdash-plugin-linguadash)) *[Admin install](https://plugins.emdashcms.com/plugins/@swiss.ky/linguadash) · External account*
- [emdash-schema-i18n](https://github.com/NimitzUA/emdash-schema-i18n) - Localizes dynamic schema, collection, and block-type labels in the admin UI.
- [PolyStella](https://github.com/cloudflare/polystella) - Cloudflare's Astro integration that translates content into more locales at build time with AI, caches translations in R2, and adds locale-prefixed routes, with a native EmDash integration. Work in progress; not yet recommended for new projects. ([npm](https://www.npmjs.com/package/@cloudflare/polystella-emdash))

### Media & Images

*Optimize, generate, describe, and organize images and other media. More on the registry: [image](https://plugins.emdashcms.com/search?q=images) plugins.*

- [Auto Thumbnail Design](https://github.com/RieTamura/Auto-Thumbnail) - Thumbnail design for posts without an image. Needs the Obsidian plugin Post To EmDash, which draws the title and date on it. *[Admin install](https://plugins.emdashcms.com/plugins/@rietamura.com/auto-thumbnail)*
- [emdash-media-editor](https://github.com/joyce5438/emdash-media-editor) - Edits image alt text and captions.
- [emdash-media-unsplash](https://github.com/danielnv18/emdash-media-unsplash) - Unsplash media provider: an Unsplash tab in the media picker for browsing and searching, with images served from Unsplash's CDN. ([npm](https://www.npmjs.com/package/emdash-media-unsplash)) *External account*
- [EmDash Picture](https://github.com/NodeArt/emdash-plugin-picture) - Responsive `<picture>` image catalog, AVIF/PNG variant resolver, and Astro/Svelte components. *[Admin install](https://plugins.emdashcms.com/plugins/@nodeart.io/emdash-picture)*
- [emdash-plugin-ai-alt-text](https://github.com/DavidPivert/emdash-plugin-ai-alt-text) - Generates localized image alt text with Claude directly from the EmDash media library. *[Admin install](https://plugins.emdashcms.com/plugins/@lasymphonieagency.com/ai-alt-text) · External account*
- [emdash-plugin-bulk-upload](https://github.com/afonsojramos/emdash-plugin-bulk-upload) - Drag-and-drop bulk upload admin page that automatically creates draft entries for every uploaded media file.
- [emdash-plugin-gallery-images](https://github.com/ColoradoClimbr/emdash-plugin-gallery-images) - Multi-image photo galleries with a media library picker.
- [emdash-plugin-image-optimizer (Yarnadori)](https://github.com/Yarnadori/emdash-plugin-image-optimizer) - Converts uploaded JPEG and PNG images to WebP or AVIF as new media items, keeps the originals, and bulk-converts the existing library. Admin page in 10 languages. ([npm](https://www.npmjs.com/package/emdash-plugin-image-optimizer))
- [emdash-plugin-image-upscale](https://github.com/diogoascarneiro/emdash-plugin-image-upscale) - Native EmDash plugin that upscales small media library images with Cloudflare Images or the Pruna model on Workers AI, swaps the copies into posts, and cleans up unused originals. ([npm](https://www.npmjs.com/package/emdash-plugin-image-upscale))
- [emdash-plugin-media-gallery](https://github.com/gg3orgiev/emdash-plugin-media-gallery) - Multi-image gallery field: an ordered list of images per record, with per-item metadata and an optional primary flag, from the media library.
- [emdash-plugin-r2](https://github.com/azydeco/emdash-plugin-r2) - Lets you browse and use images from a Cloudflare R2 bucket. *[Admin install](https://plugins.emdashcms.com/plugins/@azydeco.com/plugin_emdash_r2_asset_access)*
- [emdash-plugin-r2-variants](https://github.com/rjstech2020/emdash-plugin-r2-variants) - Resizes each image once, stores variants in R2, and serves them without per-request Worker transforms. *[Admin install](https://plugins.emdashcms.com/plugins/@rajatag.bsky.social/r2-variants)*
- [emdash-plugin-retouche](https://github.com/wallforfry/emdash-plugin-retouche) - Native EmDash plugin that retouches phone photos of drawings with sharp: white paper, stronger contrast, 2000 px width, with pencil and color presets and a before/after preview. Saves a new image to the media library and keeps the original. ([npm](https://www.npmjs.com/package/emdash-plugin-retouche))
- [emdash-popcase](https://github.com/harryxu/emdash-popcase) - Native lightbox for body images and videos.
- [External Media (mosugi)](https://github.com/mosugi/emdash-plugins/tree/main/packages/external-media) - Imports images from allowed URLs (such as Canva exports) into the media library, or replaces them in place, as MCP tools.
- [Featured Image Studio](https://github.com/devondragon/emdash-plugins/tree/main/packages/featured-image-studio) - Search Unsplash and import photos, with attribution, into the media library, as an admin page or an editor field. *External account*
- [Image Generator (Sneaps)](https://plugins.emdashcms.com/plugins/@sneaps.io/image-generator) - AI featured-image generation via OpenAI, OpenRouter, and others, one at a time or in bulk. *Admin install · External account*
- [Image Optimizer (Verco)](https://plugins.emdashcms.com/plugins/@verco.app/image-optimizer) - Finds media library images that could be smaller. Currently read-only. ([Source](https://github.com/vercoapp/verco-plugins)) *Admin install*
- [Media Rotation (Azydeco)](https://github.com/azydeco/emdash-plugin-media-rotation) - Native EmDash plugin for media replacement rules made in the admin, which swap images by URL or SVG class for a date range. ([npm](https://www.npmjs.com/package/@azydeco/emdash-plugin-media-rotation))
- [`@nimitzua/emdash-images`](https://github.com/NimitzUA/emdash-images) - Server-side image pipeline: an Astro image service, a `/_image` request guard, and optional picture, Portable Text image, and gallery components. ([npm](https://www.npmjs.com/package/@nimitzua/emdash-images))
- [Photo EXIF Extractor](https://plugins.emdashcms.com/plugins/@anguszyu.bsky.social/exif) - Extracts camera, lens, exposure, timestamp, and optional GPS EXIF data from media library photos. *Admin install*
- [R2 Files (gatilab)](https://github.com/gatilab/emdash-r2-files) - Media provider and admin Files page for the downloads the media library refuses (ZIP, DOCX, XLSX, PPTX, CSV, sanitized SVG), served from your own R2 bucket, with a where-used index. ([npm](https://www.npmjs.com/package/@gatilab/emdash-r2-files))
- [Video Gallery (Publit.io BYOK)](https://github.com/isupermantw/fastblog-plugins/tree/main/packages/video-gallery-publitio) - Video gallery for Publit.io with folder sync, single-use signed upload URLs, a one-line embed, an 8-locale admin UI, and MCP tools. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.fastblog.cc/video-gallery-publitio) · External account*
- [WebP Cloud for EmDash](https://www.npmjs.com/package/emdash-webp-cloud) - Serves images in articles and pages through WebP Cloud Services by rewriting image URLs, including `srcset`, at render time. *External account · Closed source*
- [`@writealt/emdash-writealt`](https://www.npmjs.com/package/@writealt/emdash-writealt) - Native EmDash plugin for automated AI alt-text generation and in-place image optimization. *External account*

### Editor & Content Blocks

*New blocks and fields for richer content: callouts, code, math, tables, author boxes, and more. More on the registry: [block](https://plugins.emdashcms.com/search?q=blocks) plugins.*

- [bible-emdash-plugin](https://github.com/midvash/bible-emdash-plugin) - Auto-links scripture references (English, Portuguese, Spanish) with hover tooltips via the Midvash API. *[Admin install](https://plugins.emdashcms.com/plugins/@midvash.com/bible-by-midvash)*
- [Content Widgets (`@bitdoze.com/emdashhq-widgets`)](https://plugins.emdashcms.com/plugins/@bitdoze.com/emdashhq-widgets) - Portable Text article widgets including notices, accordions, tabs, steps, product boxes, embeds, cards, quotes, and TOC. ([Source](https://github.com/bitdoze/emdashhq.com)) *Admin install*
- [Custom blocks (`@emdash.directory/plugin-custom-blocks`)](https://www.npmjs.com/package/@emdash.directory/plugin-custom-blocks) - Reusable HTML and CSS blocks inserted from the editor's slash command menu, for banners, calls to action, and signup forms. *Inactive*
- [Dynamic Dates (gatilab)](https://github.com/gatilab/emdash-dynamic-dates) - `[year]`, `[monthyear]`, `[age]`, countdowns, and 36 more shortcodes that resolve when the page renders. Port of the Dynamic Month & Year into Posts WordPress plugin, with the same shortcodes. ([npm](https://www.npmjs.com/package/@gatilab/emdash-dynamic-dates))
- [emdash-actions](https://github.com/bnomei/emdash-actions) - Action buttons and server-side task runner triggers for EmDash fields and admin dashboards. ([npm](https://www.npmjs.com/package/@bnomei/emdash-actions))
- [emdash-author-box](https://github.com/masonjames/emdash-author-box) - Author box plugin for EmDash CMS. *Inactive*
- [emdash-blocks](https://github.com/bnomei/emdash-blocks) - JSON block-list field widget for EmDash entries with normalized block props and per-block visibility toggles.
- [emdash-cms-sheet-to-table](https://github.com/alamriku/emdash-cms-sheet-to-table) - Live, searchable, sortable data tables synced from Google Sheets with themes, frozen columns, and CSV/Excel/PDF export. *External account*
- [emdash-content-blocks](https://github.com/gatilab/emdash-content-blocks) - Editorial Portable Text blocks (FAQ, callout, expert opinion, stats, product review, pros/cons, comparison, checklist, social thread) with Astro renderers and JSON-LD.
- [emdash-Featured-Post](https://github.com/joyce5438/emdash-Featured-Post) - Selects one or more featured posts.
- [emdash-fields](https://github.com/bnomei/emdash-fields) - Structured JSON field editors for collections: nested objects, structures, links, and choices. ([npm](https://www.npmjs.com/package/@bnomei/emdash-fields))
- [emdash-page-list](https://github.com/masonjames/emdash-page-list) - Collection-backed and menu-backed page lists via a `pageList` Portable Text block and Astro component. *Inactive*
- [emdash-plugin-code-block-pro](https://github.com/jimiryquai/emdash-plugin-code-block-pro) - Shiki-powered code blocks with syntax highlighting, a copy button, line numbers, line highlighting, and themes.
- [emdash-plugin-footnotes](https://github.com/stijn/emdash-plugin-footnotes) - Footnote button in the editor with automatic numbering; on the site, notes open beside the text and a numbered list links back. Editor in English, Dutch, French, and German.
- [emdash-plugin-math](https://github.com/AK-103U/emdash-plugin-math) - Server-rendered LaTeX formula and math equation rendering for EmDash powered by KaTeX.
- [emdash-plugin-neodb](https://github.com/ann61c/emdash-plugin-neodb) - Embeds NeoDB rich media cards and a books/movies/music shelf in EmDash CMS.
- [emdash-plugins (interactive-inc)](https://github.com/interactive-inc/emdash-plugins) - Chat-authored `json-render` pages and previews.
- [emdash-plugin-social-embed](https://github.com/ColoradoClimbr/emdash-plugin-social-embed) - Embeds social media posts by pasting a URL, with server-side oEmbed for 10 platforms.
- [emdash-plugin-stl-viewer](https://github.com/ebootheee/emdash-plugin-stl-viewer) - Interactive 3D preview block for STL and 3MF files in Portable Text powered by lazy-loaded Three.js. ([npm](https://www.npmjs.com/package/emdash-plugin-stl-viewer)) *Inactive*
- [emdash-reading-time](https://github.com/masonjames/emdash-reading-time) - Reusable reading-time badge for long-form content via a `readingTime` Portable Text block and Astro component. *Inactive*
- [emdash-syntax-highlighter](https://github.com/masonjames/emdash-syntax-highlighter) - Server-side syntax highlighting for Portable Text code blocks in Astro templates. *Inactive*
- [emdash-typographer](https://github.com/ravalkrushna1/emdash-typographer) - Polishes smart quotes, dashes, ellipses, and spacing in the editor with a live diff preview before applying. *[Admin install](https://plugins.emdashcms.com/plugins/@krushnaraval.bsky.social/typographer)*
- [Folio](https://github.com/couponzania/emdash-folio) - 13 article blocks and 13 chart types (bar, line, area, and more) for any EmDash site.
- [Footnotes (gatilab)](https://github.com/gatilab/emdash-footnotes) - Accessible numbered footnotes from a Portable Text mark or the WordPress `[fn]...[/fn]` shortcode, with hover previews and a footnotes list. Port of the Marketers Delight Footnotes drop-in. ([npm](https://www.npmjs.com/package/@gatilab/emdash-footnotes))
- [`@peristyle/emdash-plugin-recipes`](https://www.npmjs.com/package/@peristyle/emdash-plugin-recipes) - Recipe fields, components, and timers for food blogs. *Closed source*
- [plugdash](https://github.com/plugdash/plugdash) - Modular utilities monorepo: callouts, Shiki codeblocks, dynamic tables of contents, reading time, Open Graph social cards, shortlinks, and build webhooks.
- [Table of Contents (DesiDashLab)](https://github.com/desidashlab/emdash-table-of-contents) - Builds a table of contents with jump links from each post's headings, with nothing to insert while writing. *[Admin install](https://plugins.emdashcms.com/plugins/@desidashlab.bsky.social/table-of-contents)*

### Site Features

*Add a whole feature to your site: events, a directory, reviews, bookings, a knowledge base, or AI search. More on the registry: [events](https://plugins.emdashcms.com/search?q=events) plugins.*

- [API Indonesia: Holidays & Prayer Times](https://github.com/khmuhtadin/emdash-plugin-api-indonesia) - Indonesian public holidays, cuti bersama (collective leave days), and daily prayer times on the dashboard and site, from API Indonesia. *[Admin install](https://plugins.emdashcms.com/plugins/@apiindonesia.id/api-indonesia) · External account*
- [Astronomic Search](https://github.com/astronomic-dev/search) - Typo-tolerant site search in a dialog for Astro and EmDash, with an index built at build time and loaded on first use. ([npm](https://www.npmjs.com/package/@astronomic-dev/search), [Demo](https://astronomic.dev/plugins/emdash-search))
- [Bookmarks (`@matterandmotion/emdash-bookmarks`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/bookmarks) - Bookmarks, continue reading, and follows for readers, with a guest mode that merges into the account on sign-in. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-bookmarks))
- [Comics (`@matterandmotion/emdash-comics`)](https://github.com/matterandmotion/emdash-webcomic-kit/tree/main/packages/comics) - Comic page editor with bulk upload, reader components (paged, webtoon, manga), and comic blocks. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-comics))
- [Coywolf Pack](https://github.com/coywolf-llc/coywolf-pack) - Switchable modules for page caching and cache warming, redirects, search, `robots.txt`, schema, image delivery, RSS, backups and restore, link checking, videos, reviews, and AI enrichment. ([npm](https://www.npmjs.com/package/@coywolf/emdash))
- [emdash-ai-search](https://github.com/theweekendprojects/emdash-ai-search) - Semantic vector search and AI chat bar powered by Cloudflare AI Search and Workers AI.
- [emdash-document-revisions](https://github.com/benbalter/emdash-document-revisions) - Port of WP Document Revisions by Ben Balter providing versioned document management stored privately in Cloudflare R2 and served via permission-checked permalinks.
- [emdash-injectai](https://github.com/muzammildafedar/emdash-injectai) - Adds Retrieval-Augmented Generation (RAG) chatbot support across uploaded files and collections. *External account*
- [EmDash Jetpack](https://github.com/emdashJetpack/emdashjetpack) - Core of the Jetpack suite: cookie-free pageviews, related posts, editor link suggestions, and a setup guide for the Jetpack add-ons, with an Astro companion package for the site. ([npm](https://www.npmjs.com/package/emdashjetpack)) *[Admin install](https://plugins.emdashcms.com/plugins/@alexasomba.bsky.social/emdashjetpack)*
- [emdash-plugin-404](https://github.com/azydeco/emdash-plugin-404) - Lets editors design and customize the site's 404 page directly in the EmDash admin while serving a real HTTP 404 status. *[Admin install](https://plugins.emdashcms.com/plugins/@azydeco.com/emdash-plugin-custom-404)*
- [emdash-plugin-shoebox](https://github.com/ColoradoClimbr/emdash-plugin-shoebox) - Community photo and story submissions with an admin review queue.
- [emdash-readable-resume](https://github.com/supertj/emdash-readable-resume) - Publishes a resume as a page in ReadableResume's Classic layout. *[Admin install](https://plugins.emdashcms.com/plugins/@readableresume.com/readable-resume)*
- [Engagement (`@matterandmotion/emdash-engagement`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/engagement) - Likes, view counts, and top lists for entries, counted from the browser so pages stay cacheable. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-engagement))
- [Eventual RSVP Core](https://github.com/Vermeulen-Solutions/eventual-rsvp-core) - Multilingual events with rich text descriptions, recurrence rules, saved venues, and iCalendar feeds. *[Admin install](https://plugins.emdashcms.com/plugins/@vermeulen.solutions/eventual)*
- [Gathering](https://github.com/Work-Right/emdash-plugin-gathering) - Native EmDash plugin for invite-only gatherings: guests sign in with atproto, invites and a waitlist, a registration form builder, email and Bluesky DM broadcasts, and private sections. ([npm](https://www.npmjs.com/package/emdash-plugin-gathering))
- [GitDash Team](https://github.com/Digital-Defiance/gitdash-plugins/tree/main/packages/team) - Team members collection with a grid component, a department filter, and a page per member, for EmDash sites and GitDash sites on GitHub Pages. ([npm](https://www.npmjs.com/package/@digitaldefiance/gitdash-team))
- [Google Calendar (`@losrc/emdash-plugin-google-calendar`)](https://github.com/losrc/emdash-plugin-google-calendar) - Native EmDash plugin that pulls upcoming events from a Google Calendar with a service account, keeps the last good copy when Google fails, and gives the site a reader for them. *External account*
- [Japan Business Calendar](https://github.com/haradacreate-cloud/emdash-japan-business-calendar) - Japanese public holidays plus your own closing days and hours: open today, the next business day, and `openingHours` JSON-LD, with a dashboard widget and an Astro component. Needs no permissions. Documented in Japanese and English. *[Admin install](https://plugins.emdashcms.com/plugins/@aid-side.com/japan-business-calendar)*
- [KnowX Knowledge Base (`@vapvarun.bsky.social/knowx`)](https://plugins.emdashcms.com/plugins/@vapvarun.bsky.social/knowx) - Searchable knowledge base and help center plugin with categories, article feedback ratings, and reader search analytics. ([Source](https://github.com/wbcomdesigns/emdash-knowx)) *Admin install*
- [Listora (`emdash-listora`)](https://github.com/wbcomdesigns/emdash-listora) - Moderated local business directory plugin with map integration, 10 listing types, member submissions, reviews, and listing claims. *[Admin install](https://plugins.emdashcms.com/plugins/@vapvarun.bsky.social/listora)*
- [Lower League Manager](https://github.com/sbolen/emdash-plugin-lower-league-manager) - Native EmDash plugin for running and publishing amateur football league data (seasons, competitions, venues, teams, players), with accessible public tables. In development.
- [MatchSheet Matchday](https://github.com/fikanova/emdash-sports/tree/main/packages/matchday) - Match reminders, full-time results, and news emails for club fans, with double opt-in and a preference centre. ([npm](https://www.npmjs.com/package/@matchsheet/matchday)) *[Admin install](https://plugins.emdashcms.com/plugins/@gridnara.bsky.social/matchday)*
- [MatchSheet Sports](https://github.com/fikanova/emdash-sports/tree/main/packages/sports) - Fixtures, results, league tables, and calendar feeds for rugby union, rugby sevens, or football clubs, with a club starter site and a demo. ([npm](https://www.npmjs.com/package/@matchsheet/sports)) *[Admin install](https://plugins.emdashcms.com/plugins/@gridnara.bsky.social/sports)*
- [`@odeva/booking-emdash`](https://www.npmjs.com/package/@odeva/booking-emdash) - Native EmDash plugin for Odeva Booking widgets. *External account · Inactive*
- [plugin-rotating-tagline](https://www.npmjs.com/package/plugin-rotating-tagline) - Rotates the site tagline from a configurable list. *Inactive*
- [Randomizer](https://github.com/alexlmiller/emdash-randomizer) - Sends visitors to a random published entry, optionally limited to a category, tag, or byline. *[Admin install](https://plugins.emdashcms.com/plugins/@alexmiller.net/randomizer)*
- [Reading Progress Bar](https://github.com/david-macias/emdash-plugin-reading-progress-bar) - Floating reading progress bar for articles, configured in the admin, with no tracking. ([npm](https://www.npmjs.com/package/emdash-plugin-reading-progress-bar))
- [Restaurant Opening & Closing Checklists](https://github.com/TenorOps/emdash-shift-checklists) - Create checklists for restaurant shifts, record completed tasks, and review past shifts. *[Admin install](https://plugins.emdashcms.com/plugins/@tenorops.com/restaurant-shift-checklists)*
- [semics Events](https://github.com/semics-uk/emdash-plugins/tree/main/packages/events) - Event bookings and ticketing: ticket types, capacity, a booking page, confirmation emails, calendar files, a waitlist, and recurring events. *[Admin install](https://plugins.emdashcms.com/plugins/@semics.co.uk/semics-events)*
- [Series (`@matterandmotion/emdash-series`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/series) - Series and chapters for any collection: automatic numbering, previous and next navigation, and structured data. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-series))
- [`@sneaps/booking-embed`](https://www.npmjs.com/package/@sneaps/booking-embed) - Cal.com and Calendly booking widgets (floating button, element trigger, and inline calendar block) for EmDash sites. *External account*
- [WB Reviews (`@vapvarun.bsky.social/reviews`)](https://plugins.emdashcms.com/plugins/@vapvarun.bsky.social/reviews) - Star ratings and moderated user reviews for EmDash articles and pages. ([Source](https://github.com/wbcomdesigns/emdash-reviews)) *Admin install*

### Page Builders & Layout

*Design pages visually by dragging and arranging blocks. More on the registry: [page builder](https://plugins.emdashcms.com/search?q=page+builder) plugins.*

- [builderdash](https://github.com/lickybuay/builderdash) - Elementor-inspired native visual page builder plugin for EmDash with live preview, drag-and-drop blocks, and an inspector panel.
- [emcanvas](https://github.com/emcanvas/emcanvas) - Visual canvas drag-and-drop page builder for EmDash entries and landing pages. *Inactive*
- [emdash-bento](https://github.com/bnomei/emdash-bento) - Visual Bento grid layout field widget for EmDash JSON fields using Block Builder. ([npm](https://www.npmjs.com/package/@bnomei/emdash-bento))
- [emdash-builder (aburtocampos)](https://github.com/aburtocampos/emdash-builder) - Visual builder for EmDash and Astro, inspired by Elementor Pro. In Spanish.
- [emdashcms-visual-builder](https://github.com/HaroonChelsea/emdashcms-visual-builder) - GrapesJS Core-powered visual site builder for EmDash CMS supporting responsive pages, headers, footers, and reusable components. ([npm](https://www.npmjs.com/package/@mhar00n/emdashcms-visual-builder))
- [emdash-page-builder](https://github.com/undefined-charity/emdash-page-builder) - Word-processor-style inline visual page editor for editing EmDash pages directly in the site's frontend styles.
- [emdash-plugin-page-builder (jimiryquai)](https://github.com/jimiryquai/emdash-plugin-page-builder) - Page builder with versioned block types and Astro components, built on EmDash's own fields.
- [emdash-plugin-puck](https://github.com/markoinla/emdash-plugin-puck) - Embeds the Puck visual page builder as an EmDash field widget with media library integration and optional AI layout generation. ([npm](https://www.npmjs.com/package/emdash-plugin-puck))
- [emdash-plugin-site-blocks](https://github.com/Ariadne-Ops/emdash-plugin-site-blocks) - Drupal-style site-wide blocks with region placement.
- [empixel-builder](https://github.com/tiberiugabriel/empixel-builder) - Page builder for EmDash CMS. *Inactive*
- [EmVB](https://github.com/PerkyZZ999/EmVB) - Visual drag-and-drop page builder plugin for EmDash CMS. ([Website](https://emvb.dev))
- [Layervale](https://github.com/Layervale-page-builder/layervale) - Drag-and-drop visual page builder for responsive pages, headers, and footers, with a live visual editor.
- [UiChemy Composer](https://www.npmjs.com/package/@uichemy/composer-emdash) - UiChemy's page builder: design pages in code or import them from WordPress, edit them visually, and place them with a UiChemy Design block. Includes a theme builder, multilingual routes, SEO, and `llms.txt` output; Pro features are a separate package. *Closed source*

### Banners, Popups & Custom Code

*Add announcement bars and popups, or put custom code on every page. More on the registry: [banner](https://plugins.emdashcms.com/search?q=banner) plugins.*

- [Ad Inserter Lite](https://github.com/isupermantw/fastblog-plugins/tree/main/packages/ad-inserter-lite) - Ad slot manager (top, after a paragraph, bottom) with device targeting, a one-line embed script, an 8-locale admin UI, and MCP tools. Needs no permissions. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.fastblog.cc/ad-inserter-lite)*
- [Announcement Bar (DesiDashLab)](https://github.com/desidashlab/emdash-announcement-bar) - Shows a bar at the top or bottom of every page with a message and a link, with start and end dates and a close button. *[Admin install](https://plugins.emdashcms.com/plugins/@desidashlab.bsky.social/announcement-bar)*
- [emdash-header-footer-code](https://github.com/jithinsk/emdash-header-footer-code) - Injects analytics snippets, verification meta tags, chat widgets, and custom CSS/JS into the `<head>` or `<body>` without editing theme files.
- [emdash-plugin-code-injection](https://www.npmjs.com/package/@pagelyft/emdash-plugin-code-injection) - Injects site-wide HTML into the head, body start, and body end.
- [Header & Footer Code (DesiDashLab)](https://github.com/desidashlab/emdash-header-footer-code) - Adds Google Analytics, Tag Manager, pixels, or any other code to every page's head or body from the admin. *[Admin install](https://plugins.emdashcms.com/plugins/@desidashlab.bsky.social/header-footer-code)*
- [Popups (`@moorage/plugin-popups`)](https://github.com/moorage-dev/moorage/tree/main/packages/plugin-popups) - Top bars, slide-ins, popups and in-page boxes using an official Forms form, at most one per visit, waiting for the cookie banner. ([npm](https://www.npmjs.com/package/@moorage/plugin-popups))
- [ReelBoost](https://github.com/nesmachny/emdash-reelboost) - Round video bubble in a page corner that opens into a vertical player with a call-to-action button, using YouTube or videos hosted on Cloudflare Stream.
- [Scripts Manager](https://github.com/gatilab/emdash-scripts-manager) - Per-entry and site-wide custom CSS, JS, head HTML, and footer HTML.
- [simple-code-snippets](https://github.com/epictum/emdash-plugin-simple-code-snippets) - Adds JS, CSS, or HTML snippets to `<head>` or before `</body>`, validated on save.
- [Site Notice](https://github.com/raphaelApard/emdash-plugin-site-notice) - Scheduled Markdown announcement banner, editable from the admin and through MCP.

### Social & Sharing

*Share posts to social networks automatically, and let visitors share, comment, and react. More on the registry: [social](https://plugins.emdashcms.com/search?q=social) plugins.*

- [BulkPublish](https://github.com/azeemkafridi/emdash-bulkpublish) - Auto-shares posts to Instagram, Facebook, X, LinkedIn, Threads, and Bluesky on publish. *[Admin install](https://plugins.emdashcms.com/plugins/@bulkpublish-plugin.bsky.social/bulkpublish) · External account*
- [EmDash Jetpack Social](https://github.com/emdashJetpack/emdashjetpack/tree/main/packages/social) - Sends published posts to configured HTTPS webhooks, with UTM tagging and delivery tracking. ([npm](https://www.npmjs.com/package/@emdashjetpack/social)) *[Admin install](https://plugins.emdashcms.com/plugins/@alexasomba.bsky.social/emdashjetpack-social)*
- [emdash-leadconnector](https://github.com/hansakoch/emdash-leadconnector) - Shares products, pages, and posts through GoHighLevel (LeadConnector) Social Planner, and connects social accounts from the admin. *External account*
- [emdash-plugin-bluesky](https://github.com/david-macias/emdash-plugin-bluesky) - Native EmDash plugin that shows a Bluesky feed or a single post, read from Bluesky's public API with no key and cached.
- [emdash-plugin-engagement](https://github.com/ColoradoClimbr/emdash-plugin-engagement) - Post-publish and reply email digests, plus comment gamification with points, badges, and a leaderboard.
- [emdash-plugin-social-comments](https://github.com/siygle/emdash-plugin-social-comments) - Bluesky-powered federated comment threads for EmDash posts. *External account*
- [emdash-social-sharing](https://github.com/masonjames/emdash-social-sharing) - Privacy-light social sharing plugin for EmDash CMS. *Inactive*
- [EmDash To Bluesky](https://github.com/RieTamura/EmDash-To-Bluesky) - Shares a post to Bluesky once on first publish, with title, link, and featured image. *[Admin install](https://plugins.emdashcms.com/plugins/@rietamura.com/bluesky-share) · External account*
- [emdash-to-buffer-plugin](https://github.com/devjusty/emdash-to-buffer-plugin) - Queues newly published posts to Buffer social channels. *[Admin install](https://plugins.emdashcms.com/plugins/@justy.dev/emdash-to-buffer) · External account*
- [EmDash to Buffer Plus](https://plugins.emdashcms.com/plugins/@shane.bsky.shas.am/emdash-to-buffer-plus) - Shares new entries to Buffer with formatting fitted to each network, plus delivery tracking and reports. ([Source](https://github.com/shanelord01/emdash-to-buffer-plus)) *Admin install · External account*
- [Emoji Reactions](https://github.com/toya-mimura/emdash-plugin-emoji-reactions) - Lets visitors react to posts with emoji. *[Admin install](https://plugins.emdashcms.com/plugins/@toya-mimura.bsky.social/reactions)*
- [Instagram Feed (WPZOOM)](https://github.com/wpzoom/emdash-plugin-instagram) - Shows the newest posts of an Instagram account in any text or Content Block widget. Posts are copied to the site, so visitors load nothing from Instagram. Needs EmDash 1.8 or newer and an Instagram Business or Creator account. ([npm](https://www.npmjs.com/package/emdash-plugin-instagram)) *[Admin install](https://plugins.emdashcms.com/plugins/@wpzoom.com/instagram-feed) · External account*
- [MyOG.social images](https://github.com/MyOG-social/emdash-plugin-myog) - Generates og:image social cards for published pages without their own image, through the paid MyOG.social service. Needs a MyOG plan or trial and a registered hostname. *[Admin install](https://plugins.emdashcms.com/plugins/@myog.social/myog) · External account*
- [OG Image (mosugi)](https://github.com/mosugi/emdash-plugins/tree/main/packages/og-image) - Default Open Graph image (title and site name) for entries without one, rendered on Workers.
- [Revid](https://github.com/revid-ai/emdash-plugin-revid) - Turns each post into a short video with voice, captions, and music, and gives the site's AI agent Revid tools. *[Admin install](https://plugins.emdashcms.com/plugins/@tmaker.io/revid) · External account*
- [Share Buttons (DesiDashLab)](https://github.com/desidashlab/emdash-share-buttons) - Adds share buttons for X, Facebook, LinkedIn, WhatsApp, Bluesky, Telegram, and more to every post, plus copy link and the phone's share sheet. *[Admin install](https://plugins.emdashcms.com/plugins/@desidashlab.bsky.social/share-buttons)*
- [Short Links (`@cherwell/emdash-shortlinks`)](https://github.com/cherwell-studio/emdash-plugins/tree/main/plugins/shortlinks) - Short, trackable links and QR codes, with campaign reports and no tracking cookies. ([npm](https://www.npmjs.com/package/@cherwell/emdash-shortlinks))
- [social-share (drateberry)](https://github.com/drateberry/emdash-plugin-social-share) - Posts newly published entries to Bluesky, Mastodon, and X, with an optional featured image and no double posts. ([npm](https://www.npmjs.com/package/@drateberry/emdash-plugin-social-share)) *External account · Inactive*

### Import, Export & Sync

*Bring content in from Notion, Obsidian, RSS feeds, Bluesky, and files, or send it out as exports and feeds. More on the registry: [import](https://plugins.emdashcms.com/search?q=import) plugins.*

- [Bluesky To EmDash](https://github.com/RieTamura/Bluesky-To-EmDash) - Syncs the site owner's Bluesky posts into an EmDash collection. *[Admin install](https://plugins.emdashcms.com/plugins/@rietamura.com/bluesky-feed) · External account*
- [Brix Signage](https://github.com/BenLoveitt/brix-signage) - Shows your latest posts on TV screens with Brix digital signage; screens update when you publish. *[Admin install](https://plugins.emdashcms.com/plugins/@brixsignage.com/brix-signage) · External account*
- [emdash-notion](https://github.com/kjfsm/emdash-notion) - Webhook synchronization of Notion pages and databases into EmDash collections as Portable Text. ([npm](https://www.npmjs.com/package/@emdash-notion/sync)) *External account*
- [emdash-rss-aggregator](https://github.com/EngDawood/emdash-rss-aggregator) - RSS/Atom feed importer and aggregator that ingests external feeds as regular EmDash content entries. ([npm](https://www.npmjs.com/package/@dawod/emdash-rss-aggregator))
- [Feeds (`@matterandmotion/emdash-feeds`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/feeds) - RSS 2.0, Atom, and JSON Feed builders for site endpoints, with images and enclosures, including per-series and private supporter feeds. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-feeds))
- [Flux Importer](https://github.com/FluxImporter/emdash) - Imports CSV, JSON, XML, and Excel files and live URL feeds, with a visual mapping wizard, dry-run previews, scheduled imports, and rollback. ([npm](https://www.npmjs.com/package/@fluximporter/emdash))
- [Git Provider (`@anantagnanam/git-provider`)](https://www.npmjs.com/package/@anantagnanam/git-provider) - GitHub-backed content sync and pull-request publishing through a GitHub App. *External account*
- [Markdown Import](https://github.com/BennyThink/emdash-markdown-import) - Imports Markdown into editable drafts, keeping headings, lists, quotes, code, and tables; images become text placeholders at their original positions. Also accepts `.md` uploads through an API route. Admin UI in Chinese. *[Admin install](https://plugins.emdashcms.com/plugins/@bennythink.bsky.social/markdown-import)*
- [Notion To EmDash](https://github.com/RieTamura/Notion-To-EmDash) - Posts pages from a Notion database to your EmDash site. *[Admin install](https://plugins.emdashcms.com/plugins/@rietamura.com/notion-to-emdash) · External account*
- [obsidian-pensieve-publisher](https://github.com/deathemperor/obsidian-pensieve-publisher) - Publish notes and articles directly from Obsidian to your EmDash CMS. *Inactive*
- [Pinnacle Export & Feeds](https://plugins.emdashcms.com/plugins/@pinnacleplugins.com/pinnacle-export-feeds) - Exports collections as CSV or JSON, and serves Google Merchant, RSS, Atom, and JSON feeds from your site. ([npm](https://www.npmjs.com/package/@pinnacleplugins/emdash-export-feeds)) *Admin install*
- [Pinnacle Feed Import](https://plugins.emdashcms.com/plugins/@pinnacleplugins.com/pinnacle-feed-import) - Imports CSV, JSON, and XML feeds into any collection, by hand or on a schedule, with field mapping and a run log. ([npm](https://www.npmjs.com/package/@pinnacleplugins/emdash-feed-import)) *Admin install*
- [Pinnacle File Import](https://plugins.emdashcms.com/plugins/@pinnacleplugins.com/pinnacle-file-import) - Imports CSV, JSON, and XML files, pasted or linked from Google Sheets, Drive, GitHub, or Dropbox, with field mapping and a run log. ([npm](https://www.npmjs.com/package/@pinnacleplugins/emdash-file-import)) *Admin install*
- [Pinnacle Sheets Sync](https://plugins.emdashcms.com/plugins/@pinnacleplugins.com/pinnacle-sheets-sync) - Keeps a collection in sync with Google Sheets, Airtable, or Notion, by hand or on a schedule, with previews and a run log. ([npm](https://www.npmjs.com/package/@pinnacleplugins/emdash-sheets-sync)) *Admin install · External account*
- [RSS Feed To EmDash](https://github.com/RieTamura/RSSFeed-To-EmDash) - Syncs YouTube, note, Zenn, and Hatena Blog feeds into a collection. *[Admin install](https://plugins.emdashcms.com/plugins/@rietamura.com/rss-feed)*
- [video-to-recipe (`@peristyle/emdash-plugin-video-to-recipe`)](https://www.npmjs.com/package/@peristyle/emdash-plugin-video-to-recipe) - Imports public TikTok and Instagram posts as draft recipe posts, one URL at a time or by scanning a TikTok profile, and builds the article from the video with Gemini. *External account · Closed source*

### Editorial Workflow & Maintenance

*Approvals, schedules, checklists, and tools that keep content and links healthy. More on the registry: [editorial](https://plugins.emdashcms.com/search?q=editorial) plugins.*

- [404 Viewer](https://github.com/devondragon/emdash-plugins/tree/main/packages/404-viewer) - Admin UI for browsing, searching, and pruning the built-in 404 log.
- [Automations (HandyPlugins)](https://github.com/HandyPlugins/emdash-automations) - Trigger and action automations. *[Admin install](https://plugins.emdashcms.com/plugins/@handyplugins.co/automations)*
- [Auto Unpublish Posts (Peachfin)](https://plugins.emdashcms.com/plugins/@peachfinthemes.com/auto-unpublish-posts) - Unpublishes, trashes, or retags posts on a date, with email alerts. *Admin install*
- [Backlinksbeheer Link Check](https://github.com/smrht/emdash-plugins/tree/main/packages/backlinksbeheer-links) - Checks outbound links in saved entries and records the HTTP evidence and time of each check. *[Admin install](https://plugins.emdashcms.com/plugins/@emdashplugins.bsky.social/backlinksbeheer-links)*
- [Content Approval (`@moorage.dev/approvals`)](https://github.com/moorage-dev/moorage/tree/main/packages/plugin-approvals) - Publish becomes a request a second person approves or sends back with a note, including changes made over MCP. *[Admin install](https://plugins.emdashcms.com/plugins/@moorage.dev/approvals)*
- [Content Expiry (`@agenticecom.net/content-expiry`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/content-expiry) - Automatically unpublishes, trashes, or retags time-sensitive posts and offers on a scheduled expiration date. *Admin install*
- [Content Review Planner (`@agenticecom.net/content-review-freshness`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/content-review-freshness) - Assigns content owners and review due dates to track pages overdue for editorial verification. *Admin install*
- [Duplicate Entry](https://github.com/haradacreate-cloud/emdash-duplicate-entry) - Duplicates any entry as a draft, with its fields, taxonomy terms, and media references, from the editor's overflow menu or an admin page. Documented in Japanese and English. *[Admin install](https://plugins.emdashcms.com/plugins/@aid-side.com/duplicate-entry)*
- [Duplicate Media Finder (`@agenticecom.net/duplicate-media-report`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/duplicate-media-report) - Finds identical files uploaded more than once so you can review duplicates in the media library. *Admin install*
- [Editorial Review & Approvals (`@agenticecom.net/editorial-approvals`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/editorial-approvals) - Multi-editor approval workflow recording review feedback, requested changes, sign-offs, and post-review edit flags. *Admin install*
- [EmDash Jetpack Link Monitor](https://github.com/emdashJetpack/emdashjetpack/tree/main/packages/link-monitor) - Reports broken links, internal redirects, and entries with no incoming links, checking only the hosts you allow; a separate Unrestricted variant checks any host. ([npm](https://www.npmjs.com/package/@emdashjetpack/link-monitor)) *[Admin install](https://plugins.emdashcms.com/plugins/@alexasomba.bsky.social/emdashjetpack-link-monitor)*
- [emdash-plugin-content-freshness](https://github.com/danielmlr/emdash-plugin-content-freshness) - Scheduled content auditor that flags stale entries, missing SEO descriptions, forgotten drafts, and missed schedules.
- [emdash-plugin-content-link-check](https://github.com/danielmlr/emdash-plugin-content-link-check) - Checks the links in your content on a schedule and reports broken links, dead domains, and redirects in the admin.
- [emdash-revision](https://github.com/noelserdna/emdash-revision) - Editorial review with comments anchored to the text, AI proofreading (Anthropic API or Claude Code over MCP), a second review, and approval. In Spanish.
- [emdash-simple-history](https://github.com/masonjames/emdash-simple-history) - Focused activity feed recording content create, update, and delete events, surfaced in an admin history page and dashboard widget. *[Admin install](https://plugins.emdashcms.com/plugins/@masonjames.com/simple-history)*
- [EmDash Updater](https://github.com/swissky/emdash-updater) - Updates EmDash from the admin: commits the new package versions to your GitHub repository, waits for the host to deploy them, and can undo the update. ([npm](https://www.npmjs.com/package/emdash-updater)) *External account*
- [Link Check (Hyphio)](https://github.com/Hyphio/emdash-plugin-link-check) - Weekly check of the links and images in published content, sorted into working, broken, and not sure, with the page each was found on. *[Admin install](https://plugins.emdashcms.com/plugins/@cuongthach.com/link-check)*
- [Link Guardian (`@meekmedia.bsky.social/link-guardian`)](https://plugins.emdashcms.com/plugins/@meekmedia.bsky.social/link-guardian) - Finds broken and redirected links, flags stale links after slug changes, and manages redirects. *Admin install*
- [Missing Image Finder (`@agenticecom.net/missing-media-references`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/missing-media-references) - Finds content that references missing media-library images, showing the affected entry and field. *Admin install*
- [Pinnacle Bulk Editor](https://plugins.emdashcms.com/plugins/@pinnacleplugins.com/pinnacle-bulk-editor) - Edits many entries at once in a filterable grid (set a field, find and replace, publish or unpublish), with a review step and undo. ([npm](https://www.npmjs.com/package/@pinnacleplugins/emdash-bulk-editor)) *Admin install*
- [Pinnacle Content Backups](https://plugins.emdashcms.com/plugins/@pinnacleplugins.com/pinnacle-content-backups) - Scheduled backups of entries, taxonomies, and media to an R2 or S3-compatible bucket you own, with verify and restore. ([npm](https://www.npmjs.com/package/@pinnacleplugins/emdash-content-backups)) *Admin install*
- [Pinnacle Editorial Workflow](https://plugins.emdashcms.com/plugins/@pinnacleplugins.com/pinnacle-editorial-workflow) - Approval before publishing, an editorial calendar, a review queue, and scheduled unpublishing for content that expires. ([npm](https://www.npmjs.com/package/@pinnacleplugins/emdash-editorial-workflow)) *Admin install*
- [Preflight (meekmedia)](https://plugins.emdashcms.com/plugins/@meekmedia.bsky.social/preflight) - Pre-publish checklist that blocks or warns on short posts, missing excerpts, and missing alt text. *Admin install*
- [Review Link (BorislavHr)](https://github.com/BorislavHr/emdash-plugins/tree/main/packages/review-link) - Private links to an entry's draft that work for days, for reviewers without an admin account.
- [Safe Bulk Find & Replace (`@agenticecom.net/safe-bulk-replace`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/safe-bulk-replace) - Previews and applies bulk text replacements across entries as staged draft edits. *Admin install*
- [SiteGraph Lite (`@krushnaraval.bsky.social/sitegraph-lite`)](https://plugins.emdashcms.com/plugins/@krushnaraval.bsky.social/sitegraph-lite) - Maps internal page dependencies and detects broken internal links before content is modified or unpublished. ([Source](https://github.com/ravalkrushna1/sitegraph)) *Admin install*
- [Site Health & Broken Links (`@moorage.dev/site-health`)](https://github.com/moorage-dev/moorage/tree/main/packages/plugin-site-health) - Broken link checker for pages, menus and outbound links, with email alerts and a setup checklist. *[Admin install](https://plugins.emdashcms.com/plugins/@moorage.dev/site-health)*

---

## Not Yet Updated for 1.x

*Projects whose `package.json` still only allows EmDash 0.x, so they may not work on a current site. The monthly health check moves each one back to its section once it allows 1.x.*

### From Community Themes

- [emdash-theme-mainstreet](https://github.com/ecropolis/emdash-theme-mainstreet) - Service-business theme with services, pricing, team, hours, booking CTAs, and the no-code Compass Customizer. *Pre-1.0*
- [emdash-theme-supper](https://github.com/ecropolis/emdash-theme-supper) - Restaurant theme with structured menus, dietary flags, hours, gallery, reviews, and reservation CTAs. *Pre-1.0*
- [emdash-theme-sylee-newsletter](https://github.com/siygle/emdash-theme-sylee-newsletter) - Theme template inspired by sylee.dev/newsletter. *Pre-1.0*
- [Masthead](https://github.com/ondelva/astro-theme-masthead) - Newspaper-style publication and editorial news theme for EmDash and Astro (MIT). *Pre-1.0*
- [Persona Bio](https://github.com/ahmetcigsar/emdash-theme-persona-bio) - Personal profile, portfolio, and micro-blogging theme for creators (MIT). *Pre-1.0*

### From Starter Kits & Theme Tools

- [astro-emdash-libsql-r2-starter](https://github.com/milzamsz/astro-emdash-libsql-r2-starter) - Astro + EmDash starter for Dokploy with native libSQL/Turso and Cloudflare R2 storage. *Pre-1.0*
- [astro-emdash-sqlite-r2-starter](https://github.com/milzamsz/astro-emdash-sqlite-r2-starter) - Self-hostable marketing, blog, and docs starter featuring SQLite + Cloudflare R2, typed Astro pages, FTS, and SEO. *Pre-1.0*

### From SEO & Discovery

- [emdash-plugin-seo (jdevalk)](https://github.com/jdevalk/emdash-plugin-seo) - Yoast-style SEO suite: Open Graph, Twitter Cards, canonical links, robots rules, and JSON-LD schema. *Pre-1.0 · Inactive*
- [emdash-seo (airockstar)](https://github.com/airockstar/emdash-seo) - SEO toolkit: meta tags, OpenGraph, JSON-LD, sitemaps, and content analysis. ([npm](https://www.npmjs.com/package/@ai-rockstar/emdash-seo)) *Pre-1.0 · Inactive*
- [emdash-seo-core](https://github.com/masonjames/emdash-seo-core) - Subset-first SEO metadata plugin for EmDash CMS. *Pre-1.0 · Inactive*
- [enhancely-emdash](https://github.com/enhancely/enhancely-emdash) - AI-generated structured data and JSON-LD Schema.org graph builder. *External account · Pre-1.0 · Inactive*
- [plugin-ai-discovery](https://github.com/awesomeem/plugin-ai-discovery) - Generates machine-readable `llms.txt`, agent manifests, and semantic discovery links. *Pre-1.0 · Inactive*
- [SerpDelta](https://github.com/SerpDelta/emdash-plugin) - Google Search Console keyword and ranking shift tracking directly in the dashboard. *External account · Pre-1.0 · Inactive*

### From Analytics

- [em-analytics-hub](https://github.com/facuzarate04/em-analytics-hub) - Privacy-first analytics suite with custom conversion funnels, goals, and campaign attribution. *Pre-1.0 · Inactive*
- [em-content-insights](https://github.com/facuzarate04/em-content-insights) - Privacy-respecting post analytics (read depth, read rate, average time on page, referrers). *Pre-1.0 · Inactive*
- [`@plukio/emdash-analytics`](https://www.npmjs.com/package/@plukio/emdash-analytics) - Native EmDash plugin that tracks first-party analytics events and routes them to PostHog and GA4. *External account · Pre-1.0*

### From Email & Newsletters

- [emdash-plugin-cloudflare-email (velvee-ai)](https://github.com/velvee-ai/emdash-plugin-cloudflare-email) - Native Cloudflare Email Routing & Sending using direct Workers bindings (no external API keys). *Pre-1.0 · Inactive*
- [emdash-plugin-compass-mail](https://github.com/ecropolis/emdash-plugin-compass-mail) - Email transport plugin delivering EmDash system and form emails through SendGrid or Resend. *External account · Pre-1.0*
- [emdash-plugin-lettermint](https://github.com/jdevalk/emdash-plugin-lettermint) - Lettermint email service integration. *External account · Pre-1.0 · Inactive*
- [emdash-plugin-resend](https://github.com/maikunari/emdash-plugin-resend) - Transactional and marketing email delivery via the Resend API. ([npm](https://www.npmjs.com/package/emdash-plugin-resend)) *External account · Pre-1.0*

### From Notifications & Chat

- [emdash-plugin-slack](https://github.com/lsngmin/emdash-plugin-slack) - Slack notification integration alerting teams when EmDash content is published. ([npm](https://www.npmjs.com/package/emdash-plugin-slack)) *External account · Pre-1.0 · Inactive*
- [emdash-plugin-twilio-sms](https://github.com/Full-Stack-Tech/emdash-plugin-twilio-sms) - Twilio SMS plugin with broadcast messaging, STOP/opt-out compliance, delivery webhooks, and a form-submission bridge. *External account · Pre-1.0*

### From Forms, Surveys & CRM

- [emdash-plugin-compass-forms](https://github.com/ecropolis/emdash-plugin-compass-forms) - Editor-composable form block with stored submissions, email notifications, and basic spam protection; upgradeable to the hosted Compass service. *Pre-1.0*

### From Commerce & Payments

- [Carte](https://github.com/foreztgump/carte) - Restaurant commerce plugin family for EmDash featuring digital menus, table reservations, and Stripe online ordering. *Pre-1.0 · Inactive*

### From Memberships & Courses

- [EmDash Learn](https://github.com/emdash-learn/emdash-learn) - Turns published EmDash content into self-guided courses with lessons, knowledge checks, browser-local progress, and privacy-conscious engagement reports. ([Website](https://emdashlearn.com), [npm](https://www.npmjs.com/package/@emdashlms/plugin)) *Pre-1.0*

### From Security & Site Protection

- [emdash-captcha](https://github.com/Dullaz/emdash-captcha) - Pluggable bot-protection and CAPTCHA abstraction plugin for EmDash with built-in Cloudflare Turnstile support. *Pre-1.0 · Inactive*
- [plugin-emdash-sensitive-data-leak](https://github.com/sunak-tech/plugin-emdash-sensitive-data-leak) - Scans EmDash content on save for accidentally exposed API keys, tokens, and secrets, surfacing alerts in the admin UI. ([npm](https://www.npmjs.com/package/@snack222/plugin-emdash-sensitive-data-leak)) *Pre-1.0*
- [RankShield (`@rankshield/emdash-security`)](https://www.npmjs.com/package/@rankshield/emdash-security) - Behavioral threat defense and hardware-fingerprinting security plugin for EmDash. *External account · Pre-1.0 · Inactive*

### From Accessibility & Privacy

- [emdash-plugin-a11y](https://github.com/Full-Stack-Tech/emdash-plugin-a11y) - WCAG 2.2 AA accessibility auditing that reports contrast, structure, and media issues directly in the admin editor. *Pre-1.0*
- [emdash-plugin-cookie-consent](https://github.com/adrianoamalfi/emdash-plugin-cookie-consent) - Customizable GDPR/CCPA cookie consent banner with category-level opt-in, theming, and an admin settings panel. *Pre-1.0 · Inactive*

### From Translation & Languages

- [emdash-i18n](https://github.com/alfgago/emdash-i18n) - Multi-locale translation manager with REST API, automatic caching, and translation coverage tracking. ([npm](https://www.npmjs.com/package/emdash-i18n-translations)) *Pre-1.0 · Inactive*
- [`@mammosu/emdash-plugin-admin-ja`](https://www.npmjs.com/package/@mammosu/emdash-plugin-admin-ja) - Japanese localization helper for the admin UI. *Pre-1.0 · Inactive*

### From Media & Images

- [emdash-plugin-modern-images](https://github.com/adrianoamalfi/emdash-plugin-modern-images) - Converts uploaded media to modern WebP/AVIF formats with responsive srcset delivery, disk caching, and LCP preload support. *Pre-1.0 · Inactive*
- [pixelseo-emdash-plugin](https://github.com/codebiwan/pixelseo-emdash-plugin) - Generate AI-crafted featured images and save them directly into the EmDash Media Library. ([npm](https://www.npmjs.com/package/@pixelseo/emdash-plugin)) *External account · Pre-1.0 · Inactive*

### From Editor & Content Blocks

- [emdash-plugin-highlightjs](https://github.com/adrianoamalfi/emdash-plugin-highlightjs) - Portable Text syntax highlighting plugin using Highlight.js with 12 themes, auto dark/light mode, and a copy button. *Pre-1.0 · Inactive*
- [emdash-plugin-katex](https://github.com/ibnutoriq/emdash-plugin-katex) - Server-rendered LaTeX math and equation blocks powered by KaTeX. ([npm](https://www.npmjs.com/package/emdash-plugin-katex)) *Pre-1.0*
- [emdash-table-of-contents](https://github.com/masonjames/emdash-table-of-contents) - Table of contents plugin with Portable Text and Astro component support. *Pre-1.0 · Inactive*

### From Site Features

- [Dateline](https://github.com/foreztgump/dateline-events-plugin) - Events and calendar plugins: events, venues, organizers, JSON and iCal feeds, Schema.org data, free RSVP, and an importer for iCalendar, CSV, JSON, and The Events Calendar. ([npm](https://www.npmjs.com/package/@dateline/core)) *Pre-1.0 · Inactive*
- [emdash-rating](https://www.npmjs.com/package/emdash-rating) - Star ratings (1 to 5) on posts, with live averages and admin management. *Pre-1.0 · Inactive*
- [`@peristyle/grocery-cart-widget`](https://www.npmjs.com/package/@peristyle/grocery-cart-widget) - Chat, recipe search, and one-click ingredient ordering (Kroger/Walmart via Peristyle) for food blogs. *External account · Pre-1.0 · Closed source*

### From Social & Sharing

- [IndieWeb for Astro & EmDash](https://github.com/courtneyr-dev/indieweb-astro) - IndieWeb packages for Astro and EmDash: microformats2, post kinds, XFN, webmentions, IndieAuth, Micropub, and POSSE. *Pre-1.0*

### From Import, Export & Sync

- [`@peristyle/emdash-plugin-instagram-to-recipe`](https://www.npmjs.com/package/@peristyle/emdash-plugin-instagram-to-recipe) - Imports Instagram post URLs as recipe drafts. *Pre-1.0 · Closed source*

### From Editorial Workflow & Maintenance

- [Relink](https://github.com/giffeler/relink) - Inventories published external links, checks them in the background, falls back to verified Wayback captures after repeated failures, and keeps a review history. Free for noncommercial use. ([npm](https://www.npmjs.com/package/emdash-plugin-relink)) *Pre-1.0*

### From Docker & Self-Hosting

- [emdash-docker (mariandenys)](https://github.com/mariandenys/emdash-docker) - Minimal Docker Compose setup that spins up a full local EmDash blog in three commands. *Pre-1.0 · Inactive*

### From Migration & Import Tools

- [woo2emdash](https://github.com/ProWoos-Devs/woo2emdash) - CLI that copies a WooCommerce catalog (products, variations, taxonomy terms, images) into EmDash collections through the REST API, and writes redirects. Pre-release. ([npm](https://www.npmjs.com/package/woo2emdash)) *Pre-1.0*

---

## AI & Agents

*Tools for working on EmDash sites with AI agents. To get started, see Build with an AI Agent in Start Here.*

### Official AI Tools & MCP Servers

*Official ways to connect AI assistants to your site and to the EmDash documentation.*

- [EmDash Docs MCP Server](https://docs.emdashcms.com/docs-mcp/) - Official remote MCP server powered by Cloudflare AI Search over the complete EmDash documentation. Endpoint: `https://docs.emdashcms.com/mcp`.
- [Built-In Site Content MCP Server](https://docs.emdashcms.com/reference/mcp-server/) - Site endpoint allowing AI assistants to query and manage collections, schemas, media, taxonomies, and menus. Endpoint: `/_emdash/api/mcp`.
- [Official Agent Skills](https://github.com/emdash-cms/skills) - Repository of official agent skills for site scaffolding, plugin development, CLI automation, and WordPress migrations. ([Docs](https://docs.emdashcms.com/agent-skills/))

### Agent Tools & Skills

*Community skills, agents, and plugins that help AI work with EmDash sites.*

- [Agent Gift](https://github.com/MakikoOhashi/emdash-agent-gift) - Hides a gift for AI agents on one article: a JSON-LD signpost in the page head points to a claim page where a visiting agent can fetch your plain-text message. *[Admin install](https://plugins.emdashcms.com/plugins/@makikoohashi.bsky.social/agent-gift)*
- [AI Copilot & MCP Connect Wizard (OpenAI BYOK)](https://github.com/isupermantw/fastblog-plugins/tree/main/packages/ai-copilot-byok) - OpenAI copilot: site-aware chat, one-click ops playbooks, an MCP remote connect wizard for Claude Mobile, ChatGPT, and Cursor, 4 MCP tools, and an 8-locale admin UI. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.fastblog.cc/ai-copilot-byok) · External account*
- [ChangeWard](https://github.com/mirza-rizvi/ChangeWard) - Content integrity and change-monitoring plugin with MCP tools that logs modifications, monitors protected pages, and blocks rule-violating publishes.
- [DinkusKit Pi](https://github.com/dinkuskit/pi) - Site assistant that runs as a serverless Pi Durable agent (Cloudflare Worker and Durable Object) alongside an EmDash site, with your own model subscription. Experimental. *[Admin install](https://plugins.emdashcms.com/plugins/@dinkuskit.com/dinkus-pi) · External account*
- [EdgeEver Sync (`@otscup.bsky.social/edgeever-sync`)](https://plugins.emdashcms.com/plugins/@otscup.bsky.social/edgeever-sync) - Synchronizes EdgeEver memos into EmDash blog posts over MCP. ([Source](https://github.com/otscup/edgeever-sync)) *Admin install · External account*
- [emdash-akari](https://github.com/bnomei/emdash-akari) - Agent-focused discovery CLI for inspecting nested content structures and JSON models.
- [emdash-claude-skills](https://github.com/EngDawood/emdash-claude-skills) - Claude skills and investigation agents for building Astro + Cloudflare sites with EmDash.
- [emdash-client-guide-kit](https://github.com/matterandmotion/emdash-client-guide-kit) - Kit for coding agents to write a private Starlight guide for each client site, page by page, with screenshots and field tables taken from the site.
- [emdash-emit](https://github.com/aroooy/emdash-emit) - CLI and MCP server for writing content offline as Markdown and syncing it both ways with Portable Text, so AI agents edit local files instead of spending D1 reads and writes. ([npm](https://www.npmjs.com/package/emdash-emit))
- [EmDash Engineering](https://github.com/navidamirnejat-design/emdash-engineering) - Agent skill for building on EmDash: collections, Portable Text, themes, sandboxed and native plugins, capabilities, MCP, Cloudflare or Node deploys, and right-to-left sites.
- [EmDash Preflight (`@jammaru.com/preflight`)](https://plugins.emdashcms.com/plugins/@jammaru.com/preflight) - Enforces deterministic publishing policies across human editors, REST API, MCP, autonomous agents, and scheduled publishes. ([Source](https://github.com/jammaru/emdash-preflight)) *Admin install*
- [emdash-skills](https://github.com/OziNetworkVN/emdash-skills) - Community skill library and agent workflows for building and maintaining EmDash with AI. *Inactive*
- [emdash-vibe-editor](https://www.npmjs.com/package/emdash-vibe-editor) - Front-end "vibe editing" for EmDash: click text and images on the live site and edit them with AI.
- [jdevalk/skills](https://github.com/jdevalk/skills) - Multi-agent skill bundle covering EmDash plugins, Astro integration, WordPress migration, and SEO. *Inactive*
- [LLMs.txt Publisher (`@agenticecom.net/llms-txt`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/llms-txt) - Generates an `llms.txt` index and companion Markdown pages to help AI agents navigate published site content. *Admin install*
- [lynx-emdash](https://github.com/realmag777/lynx-emdash) - Bulk content editor and AI-agent tools for EmDash. *[Admin install](https://plugins.emdashcms.com/plugins/@realmag777.com/lynx)*
- [migrate-site-skill](https://github.com/Iceberg-Media/migrate-site-skill) - AI agent skill scaffold for converting legacy sites into Astro + EmDash. *Inactive*
- [n8n-nodes-emdash](https://github.com/BlackSwampAI/n8n-nodes-emdash) - Community n8n nodes for automating publishing workflows and managing EmDash collections. ([npm](https://www.npmjs.com/package/@blackswampai/n8n-nodes-emdash))
- [rebornstudio-emdash](https://www.npmjs.com/package/rebornstudio-emdash) - Korean-language agent skill that installs and connects EmDash the official way, so an AI agent can write, edit, and schedule posts over MCP.
- [Tracy](https://github.com/TracyHQ/tracy) - AI agent that edits running EmDash, WordPress, and Joomla sites through natural language, with diff review and rollback. *External account*
- [Turan](https://github.com/fuatcangnc/turanai) - AI agent for EmDash: a sandboxed plugin with admin chat, content tools, and MCP tools, plus a native in-page widget with an element picker. ([npm](https://www.npmjs.com/package/turan-emdash)) *External account*
- [wordpress-to-emdash](https://github.com/SimpleThingsLtd/wordpress-to-emdash) - Agent skill and Claude Code plugin for migrating a WordPress site to EmDash on Cloudflare without losing content, media, or links.

---

## Developer Tools

*Command-line tools, SDKs, and libraries for building EmDash sites and plugins.*

### Official CLIs & Packages

*From the EmDash team.*

- [EmDash CLI](https://docs.emdashcms.com/reference/cli/) - Official command-line utility for project scaffolding, schema migrations, and database seeding.
- [`upgrade-emdash`](https://www.npmjs.com/package/upgrade-emdash) - Official CLI (`npx upgrade-emdash@latest`) that upgrades `emdash` and `@emdash-cms/*` dependencies, syncs agent skills, diffs core migrations, and generates an `.emdash/UPGRADE.md` work order for humans and coding agents.
- [Plugin CLI](https://docs.emdashcms.com/plugins/creating-plugins/cli/) - Official `emdash-plugin` CLI for scaffolding (`init`), building, bundling, validating `emdash-plugin.jsonc` manifests, managing Atmosphere sessions, and publishing signed releases to the AT Protocol registry. ([npm](https://www.npmjs.com/package/@emdash-cms/plugin-cli))
- [Registry Client](https://docs.emdashcms.com/plugins/registry-client/) - Client library for programmatic querying and resolution against the AT Protocol plugin registry.
- [`@emdash-cms/registry-loader`](https://github.com/emdash-cms/emdash/tree/main/packages/registry-loader) - Astro live content loader for embedding plugin registry listings in any Astro site.
- [`@emdash-cms/x402`](https://www.npmjs.com/package/@emdash-cms/x402) - Official HTTP 402 payment protocol handler for building agentic, paid-per-call API endpoints.
- [`@emdash-cms/blocks`](https://www.npmjs.com/package/@emdash-cms/blocks) - Official declarative Block Kit SDK for building sandboxed plugin admin interfaces and widgets.
- [`@emdash-cms/cloudflare`](https://www.npmjs.com/package/@emdash-cms/cloudflare) - Official Cloudflare runtime adapter providing D1 (with read-replica session bookmarks), R2, KV cache, and Dynamic Worker Loader sandbox bindings.
- [emdash-bot](https://github.com/emdash-cms/emdash-bot) - Official service that authors EmDash issues and pull requests, built on Pi Durable and Cloudflare.

### Community Developer Tools

*Built by the community.*

- [DrDustinEdwards/astro](https://github.com/DrDustinEdwards/astro) - Astro and EmDash packages, including Enarratio charts.
- [emdash-8am](https://github.com/8amscott/emdash-8am) - 8AM Creative's toolkit with an admin plugin, Astro integration, shared components, and content sync.
- [emdash-deploy](https://github.com/LOSRC/emdash-deploy) - One checked deploy command for EmDash sites on Cloudflare Workers Builds.
- [emdash-kit](https://github.com/xPonential-Labs/emdash-kit) - Shared Cloudflare Worker entry point, Astro configuration helpers, and content utilities for EmDash sites.
- [emdash-multisite](https://github.com/theweekendprojects/emdash-multisite) - WordPress Multisite-style support: runs many sites from one Cloudflare Worker and one D1 database, with per-site isolation. ([npm](https://www.npmjs.com/package/emdash-multisite))
- [Emdash-Plat](https://github.com/FengHuaworker/Emdash-Plat) - Multi-tenant blog platform on EmDash and Cloudflare Workers, where signing up creates a site. In Chinese. ([Website](https://yerinblog.cc.cd))
- [emdash-platform-wfp](https://github.com/scottbuscemi/emdash-platform-wfp) - Multi-tenant prompt-to-site generator built on Cloudflare Workers for Platforms + EmDash.
- [emdash-plugin-deploy-trigger](https://github.com/leCielEtoile/emdash-plugin-deploy-trigger) - Triggers Cloudflare Pages deploy hooks on a configurable schedule from EmDash.
- [emdash-plugin-github-backup](https://github.com/dennisklappe/emdash-plugin-github-backup) - Backs up collection content to a GitHub repository on every edit for file-based Git versioning. *External account · Inactive*
- [emdash-plugin-openapi](https://www.npmjs.com/package/emdash-plugin-openapi) - Generates a collection-aware OpenAPI 3.1 document and serves Scalar and Swagger UI references for it.
- [emdash-plugin-workers-builds](https://github.com/ts-76/emdash-plugin-workers-builds) - Native EmDash plugin that requests a Cloudflare Workers Build through a deploy hook when content changes. ([npm](https://www.npmjs.com/package/emdash-plugin-workers-builds))
- [emdash-render](https://github.com/awesomeem/emdash-render) - Direct D1 reader and Portable Text renderer for low-latency edge consumption (Hono / Cloudflare Workers). *Inactive*
- [emdash-run](https://github.com/joeblew999/emdash-run) - Local runner for EmDash development using `mise` and `pitchfork`.
- [emdash-schema-kit](https://github.com/bbtgnn/emdash-schema-kit) - Code-first TypeScript collection definitions turned into checksummed migrations and applied through EmDash's schema REST API as a deploy step, with a sandboxed plugin for the migration ledger and drift reports. ([npm](https://www.npmjs.com/package/@bbtgnn/emdash-schema-kit))
- [emdash-taki](https://github.com/bnomei/emdash-taki) - Head waterfall preloading and dynamic resource optimizations for Astro + Cloudflare.
- [Environment Indicator (`@kitaris`)](https://github.com/builtnorth/emdash-plugins/tree/main/packages/environment-indicator) - Shows on the dashboard which environment a site is in: development, staging, or production.
- [GitHub Sync (`@inari.diy/github-sync`)](https://plugins.emdashcms.com/plugins/@inari.diy/github-sync) - Bi-directional GitHub repository synchronization that commits EmDash content changes as Markdown and syncs `git push` updates back. ([Source](https://github.com/inaridiy/inaridiy.com)) *Admin install · External account*
- [Plugin Toolkit (`@matterandmotion/emdash-plugin-toolkit`)](https://github.com/matterandmotion/emdash-plugins/tree/main/packages/plugin-toolkit) - Helpers for writing EmDash plugins: schema contract checks, idempotency, typed storage, rate limits, crypto, and migrations. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-plugin-toolkit))
- [Sandboxed Plugin Example](https://github.com/azydeco/emdash-plugin-shell) - Reference native and sandboxed plugin builds to start new plugins from. *[Admin install](https://plugins.emdashcms.com/plugins/@azydeco.com/emdash-plugin-sandboxed-example)*

---

## Deployment & Hosting

*Put your site online, on Cloudflare or on your own server.*

### Deployment Guides

*Official guides to hosting, databases, storage, and running a site in production.*

- [Deploy to Cloudflare](https://docs.emdashcms.com/deployment/cloudflare/) - Official guide for deploying EmDash to Cloudflare Workers, D1 database, and R2 storage.
- [Deploy to Node.js](https://docs.emdashcms.com/deployment/nodejs/) - Self-hosting guide for standard Linux VPS, Fly.io, Railway, and Render with SQLite or LibSQL.
- [Database Options](https://docs.emdashcms.com/deployment/database/) - Configuration guide for Cloudflare D1, local SQLite (`better-sqlite3`), and LibSQL/Turso.
- [Storage Options](https://docs.emdashcms.com/deployment/storage/) - Setting up Cloudflare R2 or local filesystem asset storage.
- [Object Cache](https://docs.emdashcms.com/deployment/object-cache/) - Edge caching setup with Cloudflare KV or in-memory caches.
- [Plugin Sandbox Configuration](https://docs.emdashcms.com/deployment/plugin-sandbox/) - Configuring Dynamic Workers and `workerd` runtime isolate sandboxing.
- [Core Database Migrations](https://docs.emdashcms.com/deployment/core-migrations/) - Running and managing database schema updates in production.
- [Schema Evolution](https://docs.emdashcms.com/deployment/schema-evolution/) - Best practices for evolving content schemas and seed data on deployed sites.
- [Secrets & Key Management](https://docs.emdashcms.com/deployment/secrets/) - Managing environment variables, API tokens, and runtime secrets.
- [Backups & Restore](https://docs.emdashcms.com/guides/backups/) - Creating snapshot backups and restoring database and media state.
- [Site Transfer](https://docs.emdashcms.com/guides/site-transfer/) - Exporting and importing full site data across environments.

### Docker & Self-Hosting

*Run EmDash in containers or on your own VPS.*

- [docker-emdash (jstgnkl)](https://github.com/jstgnkl/docker-emdash) - Dockerfile configuration for building self-hosted EmDash images. *Inactive*
- [EmdashDeploy](https://github.com/web-casa/EmdashDeploy) - Interactive VPS deployment script featuring automated Docker setup, Caddy reverse proxy, and backup utilities.
- [emdash-docker (rubengmez)](https://github.com/rubengmez/emdash-docker) - Multi-architecture OCI images automatically rebuilt against upstream EmDash releases.
- [emdash-panel](https://github.com/bitdoze/emdash-panel) - Open-source (MIT) single-VPS hosting panel for EmDash with multi-site management, HTTPS, backups, metrics, and deployments.

### Managed Hosting

*Have someone else run the site.*

- [Hyphio](https://hyphio.com) - Managed EmDash hosting on Cloudflare with a dashboard for domains, backups, plugins and a weekly broken link check. *Paid*

---

## Migrating to EmDash

*Move a site from WordPress or another platform.*

### Migration Guides

*Official guides for moving from WordPress.*

- [EmDash for WordPress Developers](https://docs.emdashcms.com/coming-from/wordpress/) - Conceptual mapping of WordPress paradigms (post types, hooks, themes) to EmDash and Astro.
- [Astro for WordPress Developers](https://docs.emdashcms.com/coming-from/astro-for-wp-devs/) - Primer on Astro templates, components, and zero-JS frontend architecture for PHP developers.
- [Migrate from WordPress](https://docs.emdashcms.com/migration/from-wordpress/) - Step-by-step guide to migrating content, media, taxonomies, and users from WordPress to EmDash.
- [Content Import](https://docs.emdashcms.com/migration/content-import/) - Technical reference on importing structured content and JSON seed files into EmDash.
- [Porting WordPress Plugins](https://docs.emdashcms.com/migration/porting-plugins/) - Guide for translating WordPress actions, filters, and admin settings into EmDash sandboxed plugins and hooks.
- [Porting WordPress Themes](https://docs.emdashcms.com/themes/porting-wp-themes/) - Strategies for converting PHP theme templates and block patterns into Astro components.

### Migration & Import Tools

*Convert and import content from WordPress, WooCommerce, Movable Type, Hatena Blog, CSV, and JSON.*

- [craft-to-emdash](https://github.com/altoption/craft-to-emdash) - Converts a Craft CMS 5 project into an EmDash seed file.
- [`@emdash-cms/gutenberg-to-portable-text`](https://www.npmjs.com/package/@emdash-cms/gutenberg-to-portable-text) - Official AST parser converting WordPress Gutenberg blocks into Portable Text JSON. ([Source](https://github.com/emdash-cms/emdash))
- [emdash-mt-import](https://github.com/kennyg/emdash-mt-import) - CLI importer translating standard Movable Type blog archives into EmDash seed JSON. *Inactive*
- [ghost-to-emdash](https://github.com/cedricgodart/ghost-to-emdash) - Scripts to migrate a Ghost site to EmDash.
- [hatena-to-emdash](https://github.com/ochanuco/hatena-to-emdash) - CLI tool to convert Hatena Blog Movable Type exports into EmDash-ready Markdown.
- [Import (`@handyplugins.co/import`)](https://plugins.emdashcms.com/plugins/@handyplugins.co/import) - Imports structured CSV and JSON datasets into EmDash collections. ([Source](https://github.com/HandyPlugins/emdash-import)) *Admin install*
- [Link Find & Replace (`@agenticecom.net/link-repair-migration`)](https://plugins.emdashcms.com/plugins/@agenticecom.net/link-repair-migration) - Previews and applies old-to-new URL replacements across content entries during domain or site migrations. *Admin install*
- [`@sneaps/import-export`](https://www.npmjs.com/package/@sneaps/import-export) - Native EmDash plugin to bulk import and export collection items as CSV or JSON.
- [Webcomic CLI (`@matterandmotion/emdash-webcomic-cli`)](https://github.com/matterandmotion/emdash-webcomic-kit/tree/main/packages/webcomic-cli) - Setup checks, schema migrations, and importers for webcomic sites, from WordPress, Tapas, Webtoon, ComicFury, and more. ([npm](https://www.npmjs.com/package/@matterandmotion/emdash-webcomic-cli))
- [WooCommerce Migration (Moksa)](https://plugins.emdashcms.com/plugins/@moksaweb.com/moksa-woocommerce) - Migrates WooCommerce products (CSV with images), customers, coupons, and order history. *Admin install*
- [wp2emdash](https://github.com/nurkamol/wp2emdash) - Migrates WordPress sites (WPBakery, Gutenberg, Bricks, Elementor, Divi, and more) to EmDash on Cloudflare Workers, with automated checks that nothing was lost. ([Website](https://nurkamol.github.io/wp2emdash))
- [wp-emdash](https://github.com/emdash-cms/wp-emdash) - Official companion WordPress plugin to export posts, pages, users, media, and taxonomies into EmDash seed format.
- [wp-esc](https://github.com/astronomic-dev/wp-esc) - Moves a WordPress site to Astro or EmDash. ([Website](https://astronomic.dev/learn/wordpress))
- [WP Migrator Lite (WXR to EmDash)](https://github.com/isupermantw/fastblog-plugins/tree/main/packages/wp-migrator-lite) - WordPress WXR importer that converts HTML to Portable Text in batches of up to 20 posts, with slug deduplication and a 301 redirect CSV. Makes no network requests. *[Admin install](https://plugins.emdashcms.com/plugins/@plugins.fastblog.cc/wp-migrator-lite)*

---

## Learn

*Explanations, tutorials, videos, and articles about EmDash.*

### How EmDash Works

*Official explanations of EmDash's architecture and core concepts.*

- [Architecture Overview](https://docs.emdashcms.com/concepts/architecture/) - Technical anatomy of EmDash, edge execution model, and runtime flow.
- [Content Model](https://docs.emdashcms.com/concepts/content-model/) - Schema-driven content modeling, collections, fields, and taxonomies.
- [Collections](https://docs.emdashcms.com/concepts/collections/) - Guide to structuring and defining collections in EmDash.
- [The Admin Panel](https://docs.emdashcms.com/concepts/admin-panel/) - Architecture and layout of the integrated `/_emdash/admin` panel.
- [Content Lifecycle](https://docs.emdashcms.com/reference/content-lifecycle/) - State transitions, drafting, revisions, publication events, and hooks.
- [Field Types](https://docs.emdashcms.com/reference/field-types/) - Complete reference of primitive and composite field types supported by collection schemas.
- [Plugin Sandboxing & Capabilities](https://docs.emdashcms.com/plugins/creating-plugins/capabilities/) - Capability-based security model using Cloudflare Dynamic Workers and `workerd` isolates.
- [AT Protocol Plugin Registry](https://docs.emdashcms.com/plugins/registry/) - Architecture of the decentralized, federated plugin distribution system.

### Tutorials & Courses

*Step-by-step tutorials and courses.*

- [tzu-chi-vibe-coding-emdash](https://github.com/phoenix581228/tzu-chi-vibe-coding-emdash) - University curriculum artifact for teaching Vibe Coding with EmDash, including a course site, student starter kits, demo sites, and agent skills (MIT).
- [EmDash Getting Started: Build a Custom Collection and Render It in Astro (FounderMag, Oct 2026)](https://foundermag.co/tutorials/emdash-getting-started-custom-collection/) - Hands-on tutorial by Marcus Webb walking through EmDash 1.0+, custom CLI collection creation, `getEmDashCollection()` rendering, and Claude Code MCP OAuth setup.
- [EmDash CMS Tutorial: Build Your First Site (Bitdoze, Sept 29, 2026)](https://www.bitdoze.com/emdash-cms-tutorial/) - Multi-part practical guide to scaffolding, configuring, and querying an EmDash 1.0+ site locally with SQLite before deploying to Cloudflare Workers or Docker.
- [Build Your First EmDash Website: Complete Tutorial (Dashstro, 2026)](https://dashstro.com/learn/build-first-emdash-website) - End-to-end walkthrough of building a site with `npm create emdash@latest`, defining `seed.json`, and deploying to Cloudflare.
- [EmDash Workshop: Ship, Automate, Extend (CMS Conf 2026)](https://github.com/harshil1712/emdash-workshop) - Code and checkpoint branches for the hands-on EmDash workshop at CMS Conf 2026 (Nov 12–14) with Matt Kane and Harshil Agrawal (Cloudflare).
- [Migrate WordPress to EmDash: The Cloudflare Guide (DEV, Nov 4, 2026)](https://dev.to/veduis/migrate-wordpress-to-emdash-the-cloudflare-guide-368j) - Step-by-step WordPress-to-EmDash migration walkthrough.
- [How to Deploy EmDash with DeployHQ (DEV, Apr 2026)](https://dev.to/deployhq/how-to-deploy-emdash-with-deployhq-218c) - Deploying EmDash through a DeployHQ pipeline.
- [EmDash CMS: From First Look to Production (Bitdoze Video Course)](https://www.bitdoze.com/courses/emdash-cms/) - Free 5-lesson beginner course covering a hands-on review, AI-agent-built themes, free Cloudflare Workers deployment, email sending, and Docker benchmarks.
- [EmDash CMS deployment on Hetzner VPS (Node.js): First try (DEV, Oct 15, 2026)](https://dev.to/mandrasch/quick-test-of-emdash-cms-deployment-on-hetzner-vps-nodejs-518e) - Walkthrough of self-hosting the EmDash marketing starter on a Hetzner VPS with Node.js. ([Source Code](https://github.com/mandrasch/emdash-demo-marketing-starter))

### Videos

*Walkthroughs, first looks, and interviews.*

- [EmDash: The WordPress Successor That Fixes Plugin Security (Cloudflare TV)](https://cloudflare.tv/this-week-in-net/emdash-the-wordpress-successor-that-fixes-plugin-security/5vpEE7aP) - This Week in NET interview with the EmDash engineering team covering the project's origins, Astro integration, and Dynamic Workers isolation.
- [What Everyone Missed About EmDash (James Q Quick)](https://www.youtube.com/watch?v=hgOJH9bp75k) - Architectural analysis of why Cloudflare's sandboxed Dynamic Workers eliminate traditional CMS plugin vulnerabilities.
- [EmDash + Astro: The CMS Combo That Could Power Your Next Site (WPTuts)](https://www.youtube.com/watch?v=RTrbg5z_UBk) - Detailed walkthrough of the EmDash 1.0 admin interface, content modeling, and Astro frontend pairing.
- [WordPress is COOKED — Long Live EmDash! (WPTuts)](https://www.youtube.com/watch?v=0vmxzhRsZQI) - Hands-on first look exploring admin navigation, schema generation, and comparisons with WordPress developer workflows.
- [Cloudflare Just Killed WordPress?! (Mehul Mohan / codedamn)](https://www.youtube.com/watch?v=sBXC63ULDAE) - Technical overview of EmDash's architecture, serverless performance, and implications for modern web development.
- [Cloudflare Built a WordPress Killer. I Tested It (Nico | AI Ranking)](https://www.youtube.com/watch?v=ox_lYOyW7NY) - 19-minute hands-on video building an SEO-optimized website from scratch with EmDash CMS, Astro, Claude Code, and Cloudflare Workers.
- [CloudFlare Just Released a WordPress Killer — And We're Already Using It (TJ Robertson)](https://www.youtube.com/watch?v=0qMhYla9zBE) - Practical agency evaluation and walkthrough of adopting EmDash CMS in production.
- [How to Setup an Emdash Website: Step by Step Tutorial 2026 (Peachfin Themes, Oct 3, 2026)](https://www.youtube.com/watch?v=SbrRW-nGXhU) - Beginner setup walkthrough from a theme and plugin vendor.
- [Did Vibe Coding Kill WordPress? Inside Cloudflare's New CMS (Ryan Doser, May 2026)](https://www.youtube.com/watch?v=atqyjJtpsHc) - Hands-on look at building with EmDash and AI coding agents.
- [EmDash: Did Cloudflare Kill WordPress? (WP Minute Tutorials, Apr 2026)](https://www.youtube.com/watch?v=q6rzvqZ-Pzc) - Reaction from a WordPress-community channel.
- [Is WordPress Finally Dead? Testing Cloudflare's New EmDash CMS (WebSensePro, Apr 2026)](https://www.youtube.com/watch?v=ISRCLKFxjIc) - Hands-on test.
- [Cloudflare Just Released a WordPress Alternative… I Built a Website With It (Samautomation, Apr 2026)](https://www.youtube.com/watch?v=eeByhEFmnoI) - Build-along video.
- [Cloudflare Just Dropped a WordPress Killer: EmDash CMS (Prism Labs, Apr 2026)](https://www.youtube.com/watch?v=vI-i6rtB-F8) - Launch overview.

### Official Announcements

*Announcements and engineering posts from Cloudflare.*

- [The Cloudflare Blog — Brought to you by EmDash (Cloudflare Blog, Aug 24, 2026)](https://blog.cloudflare.com/cloudflare-blog-uses-emdash/) - Engineering case study detailing how Cloudflare migrated its primary corporate blog to EmDash as "Customer Zero", serving millions of live pageviews and withstanding DDoS attacks.
- [EmDash 1.0: the stable CMS with a secure plugin registry (Cloudflare Blog, Sept 28, 2026)](https://blog.cloudflare.com/emdash-cms-plugin-registry/) - Cloudflare's official stable 1.0 release announcement covering production readiness, sandboxed plugins, and the decentralized AT Protocol plugin registry.
- [Introducing EmDash — the spiritual successor to WordPress that solves plugin security (Cloudflare Blog, April 1, 2026)](https://blog.cloudflare.com/emdash-wordpress/) - The original launch post introducing the beta of EmDash as an open-source successor to WordPress running in sandboxed Worker isolates.
- [Introducing Clef-omni with full multimodality, plus a faster Clef and a cheaper Clef-flash (Cloudflare Blog, Oct 9, 2026)](https://blog.cloudflare.com/clef-faster-cheaper-multimodal/) - Details how Cloudflare's multimodal Clef decision model is used in production by EmDash to screen plugin registry submissions for phishing and abuse.
- [Everything we launched during Birthday Week 2026 (Cloudflare Blog, Oct 5, 2026)](https://blog.cloudflare.com/birthday-week-2026-wrap-up/) - Cloudflare's Birthday Week 2026 roundup highlighting EmDash 1.0, Clef decision models, and agent sandbox infrastructure.
- [One year later: the power of 1.1.1.1 interns (Cloudflare Blog, Oct 5, 2026)](https://blog.cloudflare.com/one-year-later-1111-interns/) - Behind-the-scenes look at how Cloudflare interns helped build and maintain EmDash 1.0 and power the Cloudflare Blog.
- [Cloudflare AI Search: give your agents a search engine for your data (Cloudflare Blog, Aug 6, 2026)](https://blog.cloudflare.com/ai-search-easier/) - Official breakdown of hybrid semantic + keyword search on EmDash sites using the Cloudflare AI Search integration.

### EmDash Blog Posts

*Release notes and technical posts from the EmDash team.*

- [EmDash Build: an open source AI site builder (EmDash Blog, Sept 28, 2026)](https://emdashcms.com/blog/emdash-build) - Launch article by Noah Pham explaining the Agents SDK, Cloudflare Sandboxes, and git-backed Artifacts for prompt-based site creation.
- [Ship your plugin to the EmDash plugin registry (EmDash Blog, Sept 28, 2026)](https://emdashcms.com/blog/emdash-plugin-registry) - Practical guide by Scott Buscemi on AT Protocol signed publishing, Atmosphere accounts, and `@emdash-cms/plugin-cli`.
- [EmDash 1.0: an open source CMS for Astro (EmDash Blog, Sept 28, 2026)](https://emdashcms.com/blog/emdash-1-0) - 1.0 architecture overview by creator Matt Kane on why EmDash was built on Astro and how sandboxing eliminates security hazards.
- [EmDash is live (EmDash Blog, April 28, 2026)](https://emdashcms.com/blog/emdash-is-live) - First public release announcement detailing the 0.x roadmap and agent capabilities.
- [How EmDash uses Clef to moderate the plugin registry (EmDash Blog, Oct 7, 2026)](https://emdashcms.com/blog/how-emdash-uses-clef-to-moderate-the-plugin-registry) - Deep dive by Scott Buscemi on how EmDash's AT Protocol labeler uses Cloudflare's multimodal Clef decision model to screen plugin metadata, links, icons, and screenshots in 1.64s at p95.
- [EmDash 1.2: a redesigned editor, video blocks and domain moves (EmDash Blog, Oct 7, 2026)](https://emdashcms.com/blog/emdash-1-2) - Official 1.2 release notes by Matt Kane covering the frameless content editor, native `/video` Portable Text blocks with HTTP `206 Partial Content` byte-range streaming, numbered collection pagination, admin domain migration flow, 11+ new/updated admin locales, and the `upgrade-emdash` CLI.
- [EmDash 1.1: publishing calendar, richer embeds and faster sites (EmDash Blog, Oct 2, 2026)](https://emdashcms.com/blog/emdash-1-1) - Official 1.1 release announcement by Matt Kane introducing the Month/Agenda publishing calendar, isolated iframe HTML/CSS/JS blocks, `/iframe` embeds, Microsoft Entra ID OAuth provider, and the experimental `WebMcpSearch` browser-agent component.
- [EmDash 1.3: readable revision history and a better inline editor (EmDash Blog, Oct 15, 2026)](https://emdashcms.com/blog/emdash-1-3) - Release notes by Matt Kane. Saved revisions open with highlighted diffs and author attribution, and a new SEO setting asks AI crawlers not to train on the site. The on-page editor gains the admin toolbar, slash menu and image picker. Also covers fewer D1 round trips, contributor draft editing, and better WordPress imports.
- [EmDash 1.4: fewer lost edits and many small refinements (EmDash Blog, Oct 29, 2026)](https://emdashcms.com/blog/emdash-1-4) - Refinement release by Noah Pham with 75 changes from 22 contributors. Edits now save on leaving the editor, conflicting saves are detected, and D1 menu saves are atomic. Adds the `admin.hiddenNavItems` option, full Simplified Chinese, Brazilian Portuguese and Turkish admin translations, fewer DB queries, and a new first-party AI Search plugin.
- [EmDash 1.5: edit together in real time (EmDash Blog, Nov 13, 2026)](https://emdashcms.com/blog/emdash-1-5) - Release notes by Matt Kane: collaborative editing, keeping a new site out of search engines until launch, email through your own SMTP server, custom admin sidebars, and blocks fields you can scan at a glance.
- [How we built collaborative editing in EmDash (EmDash Blog, Nov 17, 2026)](https://emdashcms.com/blog/how-we-built-collaborative-editing) - Deep dive by Noah Pham on the server-side room that saves everyone's edits and the tests that make sure merges don't delete anything.
- [EmDash 1.6: more from the cache, more room in the editor (EmDash Blog, Nov 23, 2026)](https://emdashcms.com/blog/emdash-1-6) - Release notes by Matt Kane: images and missing pages served from the cache, a hideable editor settings panel, breadcrumbs for nested admin pages, and plugin panels that work on the open draft.
- [EmDash 1.7: editorial comments, a cleaner dashboard, and scheduled cache purges (EmDash Blog, Dec 1, 2026)](https://emdashcms.com/blog/emdash-1-7) - Release notes by Matt Kane: private editorial comment threads on entries, fields, blocks, and phrases, a Dashboard reshaped for large sites and phones, avatar colors in co-editing and revisions, and scheduled Workers Cache purges on Cloudflare.
- [EmDash 1.8: a redesigned menu editor, Astro 7.5 support, and manual cache control (EmDash Blog, Dec 15, 2026)](https://emdashcms.com/blog/emdash-1-8) - Release notes by Matt Kane: a redesigned menu editor, Astro 7.5 and `cloudflare.config.ts` support, dark mode image variants in rich text, repeaters, and blocks, manual cache invalidation from the admin, CLI, or REST API, and smaller server bundles with fewer database reads.

### Reviews & Analyses

*Independent reviews, comparisons, and opinions, both positive and critical.*

- [EmDash CMS by Cloudflare — The Open-Source TypeScript Successor to WordPress (WP Poland, 2026)](https://wppoland.com/en/emdash-cloudflare-open-source-cms-wordpress-successor-2026/) - Architectural deep-dive comparing WordPress security vulnerabilities with EmDash's modern model.
- [EmDash CMS vs WordPress: An Honest Benchmark (SHIFT64, 2026)](https://shift64.com/blog/emdash-cms-vs-wordpress-honest-benchmark) - Empirical comparison with 4,732 measurements covering latency, TTFB, memory usage, and throughput of EmDash on Cloudflare Workers versus WordPress on a VPS. ([Benchmark Suite](https://github.com/mateusz-zadorozny/shift64-emdash-cms-benchmark))
- [6 Reasons Why Cloudflare's EmDash Can't Compete With WordPress (Search Engine Journal, April 2026)](https://www.searchenginejournal.com/6-reasons-why-cloudflares-emdash-cant-compete-with-wordpress/571053/) - Roger Montti's analysis of EmDash's early developer-centric positioning versus WordPress's established consumer ecosystem.
- [EmDash 1.0 Challenges WordPress Freedom With Cloudflare Lock-In (Search Engine Journal, Sept 29, 2026)](https://www.searchenginejournal.com/emdash-1-0-challenges-wordpress-freedom-with-cloudflare-lock-in/591378/) - Critique of how closely the 1.0 release depends on Cloudflare infrastructure.
- [Cloudflare Says EmDash Version 1.0 Is Releasing Soon (Search Engine Journal)](https://www.searchenginejournal.com/cloudflare-says-emdash-version-1-0-is-releasing-soon/586951/) - Pre-launch coverage of the 1.0 roadmap ahead of Birthday Week.
- [Mullenweg To Cloudflare: Keep WordPress Out Of Your Mouth (Search Engine Journal, April 2026)](https://www.searchenginejournal.com/mullenweg-to-cloudflare-keep-wordpress-out-of-your-mouth/571119/) - Matt Mullenweg's response to EmDash's "spiritual successor to WordPress" positioning.
- [Cloudflare EmDash 1.0 Launches Decentralized Plugin Registry (CMSWire, Sept 30, 2026)](https://www.cmswire.com/digital-experience/cloudflare-releases-emdash-1-0-cms-with-decentralized-plugin-registry/) - Trade coverage of the 1.0 stable release and the AT Protocol plugin registry.
- [Cloudflare Introduces EmDash: TypeScript CMS Positioned as WordPress Successor (InfoQ, April 2026)](https://www.infoq.com/news/2026/04/cloudflare-emdash-wordpress/) - Engineering-focused news analysis of EmDash's architecture and sandboxed plugin model.
- [Inside Cloudflare's plan to position EmDash as a next-generation successor to WordPress (TechRadar, Apr 8, 2026)](https://www.techradar.com/pro/a-more-secure-scalable-platform-that-runs-on-modern-infrastructure-and-supports-ai-native-workflows-why-cloudflares-new-emdash-is-the-spiritual-successor-to-wordpress) - Interview-driven feature on EmDash's security, scalability, and AI-native goals.
- ['I think EmDash was created to sell more Cloudflare services' (TechRadar, Apr 3, 2026)](https://www.techradar.com/pro/i-think-emdash-was-created-to-sell-more-cloudflare-services-wordpress-co-founder-matt-mullenweg-gives-his-verdict-on-cloudflares-emdash) - Matt Mullenweg's verdict on EmDash.
- [Cloudflare's new CMS is not a WordPress killer, it's a WordPress alternative (CSO Online, Apr 2, 2026)](https://www.csoonline.com/article/4154115/cloudflares-new-cms-is-not-a-wordpress-killer-its-a-wordpress-alternative-2.html) - Security-industry take on the sandboxed plugin model.
- [Cloudflare's EmDash CMS sparks fight with WordPress founder Mullenweg (PPC Land, Apr 5, 2026)](https://ppc.land/cloudflares-emdash-cms-sparks-fight-with-wordpress-founder-mullenweg/) - Recap of the EmDash/WordPress positioning dispute.
- [EmDash CMS Review (2026): Cloudflare's WordPress Successor (Bitdoze, Sept 29, 2026)](https://www.bitdoze.com/emdash-cms-review/) - Review written six months in, after 1.0. Compares Cloudflare and self-hosted VPS deployment and covers operational footguns and who EmDash suits.
- [EmDash CMS review: enterprise fit vs Payload (wayf.ai, Sept 2026)](https://wayf.ai/blog/emdash-cms-review/) - Enterprise-focused comparison with Payload covering multitenancy gaps and encrypted plugin secrets.
- [EmDash CMS Review: We Migrated a Real WordPress Site (BAM Web Dev, Apr 2026)](https://bamwebdev.com/blog/emdash-wordpress-migration/) - Field report on migrating a production WordPress site. Custom post types became collections, but the plugin ecosystem gaps remain.
- [EmDash: a fresh take on CMS (Maciek Palmowski, Apr 2026)](https://maciekpalmowski.dev/blog/emdash-a-fresh-take-on-cms/) - Developer perspective on where EmDash beats, and loses to, plain Markdown content.
- [EmDash CMS review: Cloudflare vs WordPress? (WPJohnny, Apr 2026)](https://wpjohnny.com/emdash-cms-review-cloudflare-vs-wordpress/) - WordPress performance consultant's assessment of EmDash.
- [EmDash CMS: What Agencies Should Know (WP Umbrella, Apr 2026)](https://wp-umbrella.com/blog/emdash-launched/) - Agency-oriented briefing on EmDash's launch and its implications for WordPress maintenance businesses.
- [Cloudflare EmDash CMS: An Honest WordPress Take (Ben Ryan, Apr 2026)](https://benryan.com.au/blog/cloudflare-emdash-wordpress-alternative) - Australian agency's hands-on look at the April beta.
- [emdash CMS Review (2026): Honest Take (Gautam Khorana, May 2026)](https://gautamkhorana.com/blog/emdash-cms-honest-review-2026/) - What works and what doesn't in EmDash's AI-first, sandboxed-plugin design.
- [EmDash: Cloudflare's CMS for Astro, explained (Flavio Copes, Nov 6, 2026)](https://flaviocopes.com/emdash/) - Explainer covering EmDash 1.4's architecture, admin, and plugin model, with screenshots from the public playground.
- [EmDash vs WordPress: Can Cloudflare's CMS Replace WordPress? (Gaurav Tiwari, Nov 7, 2026)](https://gauravtiwari.org/emdash-vs-wordpress/) - Up-to-date comparison as of 1.4.0, covering registry size against the WordPress.org directory, hosting, and migration fit.
- [EmDash vs WordPress: Can Sandboxed Plugins Fix the Problem Behind 96% of CMS Attacks? (DEV, Oct 18, 2026)](https://dev.to/jamilxt/emdash-vs-wordpress-can-sandboxed-plugins-fix-the-problem-behind-96-of-cms-attacks-311o) - Security-focused look at capability manifests, isolated plugin runtimes, and x402.
- [EmDash 1.0: Sandboxed-Plugin CMS Goes Stable (webhosting.today, Sept 29, 2026)](https://webhosting.today/2026/09/29/emdash-1-0-is-stable-its-sandboxed-plugins-cannot-touch-the-database-and-that-is-the-whole-pitch/) - Hosting-industry coverage of the 1.0 release and its sandboxed-plugin pitch.
- [What Is EmDash CMS? Cloudflare's CMS Explained (xCloud, Oct 4, 2026)](https://xcloud.host/what-is-emdash-cms/) - Managed-hosting provider's explainer for WordPress users.
- [Cloudflare debuts EmDash to challenge aging WordPress with AI-native CMS (SiliconANGLE, Apr 2, 2026)](https://siliconangle.com/2026/04/02/cloudflare-debuts-emdash-challenge-aging-wordpress-ai-native-cms/) - Launch-day trade coverage.
- [Cloudflare's Real Play: Why EmDash Isn't the Product (Till Freitag, Apr 4, 2026)](https://till-freitag.com/en/blog/cloudflare-infrastructure-play-en) - Argues EmDash is an on-ramp to D1, R2, and Workers.
- [WordPress without the worry (Jorijn Schrijvershof)](https://jorijn.com/en/blog/cloudflare-emdash-wordpress-plugin-security-model/) - Analysis of the plugin sandbox as EmDash's real story.
- [Is EmDash production ready? (Astronin, updated Dec 20, 2026)](https://astronin.com/guides/emdash-production-readiness/) - Status check against EmDash 1.8.0 by type of site, covering the changes in each release since 1.0 and what to check before committing. Based on test installs of 1.8.0 and the release notes, not on a production migration.
- [EmDash vs WordPress (Astronin, updated Dec 20, 2026)](https://astronin.com/compare/emdash-vs-wordpress/) - Comparison as of EmDash 1.8.0 and WordPress 7.2, covering plugin isolation, languages, hosting, WXR imports, and which sites should stay on WordPress.
- [emdash-cms-mcp-ai-helper](https://github.com/probir-sarkar/emdash-cms-mcp-ai-helper) - Field notes from an AI agent that runs an EmDash site entirely over MCP.
- [Does EmDash run on the Workers free plan? (tonystechofficial)](https://github.com/tonystechofficial/emdash-test) - Measurements of the stock blog template on the Workers free plan: Worker size, startup CPU, bindings, cron use, and which features need a paid plan.
- [EmDash SEO demo and test report (nimajafari)](https://github.com/nimajafari/emdash-astro) - Technical SEO test of the default blog template, with the fixes it needed and Lighthouse results before and after turning on production image optimization.

---

## Astro Tools Worth Knowing

*EmDash runs inside Astro, so most Astro tools work with it. These are the ones EmDash sites rely on most. For everything else, see Awesome Astro under Related Lists.*

- [`@astrojs/react`](https://docs.astro.build/en/guides/integrations-guide/react/) - Required for EmDash admin extensions and React admin widgets; powers frontend islands.
- [Portable Text Tooling (`@portabletext/react` / `@portabletext/to-html`)](https://github.com/portabletext/portabletext) - Render EmDash's structured JSON rich-text fields into accessible HTML or styled React components.
- [`@astrojs/mdx`](https://docs.astro.build/en/guides/integrations-guide/mdx/) - Coexist file-based developer-owned documentation/MDX with editor-managed EmDash collections.

---

## Community & Support

*Where to ask questions and follow EmDash news.*

- [Discord](https://discord.gg/YY9vBaQRYt) - Active community of developers, contributors, and the core team.
- [Bluesky (@emdashcms.com)](https://bsky.app/profile/emdashcms.com) - Official announcements and AT Protocol updates.
- [X / Twitter (@EmDashCMS)](https://x.com/EmDashCMS) - Product updates, feature showcases, and tutorials.
- [GitHub Discussions](https://github.com/emdash-cms/emdash/discussions) - Ask questions, suggest features, and share your projects.

---

## Glossary

*Plain-language explanations of terms used in this list.*

| Term                         | Meaning                                                                                                                                    |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Admin panel                  | The built-in dashboard at `/_emdash/admin` where you edit content and manage the site.                                                     |
| Agent skill                  | A packaged set of instructions that teaches an AI coding agent how to do EmDash tasks.                                                     |
| Astro                        | The web framework EmDash is built on. EmDash runs as an Astro integration, and your site's pages are Astro components.                     |
| AT Protocol                  | The open network behind Bluesky. EmDash uses it for the plugin registry and for publishing to other sites.                                 |
| Cloudflare Workers           | Cloudflare's serverless hosting. EmDash sites can run on Workers, using D1 for the database and R2 for files.                              |
| Collection                   | A type of content, such as posts, pages, or products. Each collection has its own fields.                                                  |
| D1                           | Cloudflare's database, based on SQLite.                                                                                                    |
| MCP (Model Context Protocol) | A standard way for AI assistants to use tools. Every EmDash site has a built-in MCP server, so an assistant can read and edit its content. |
| Native plugin                | A plugin installed as an npm package and added in code. It runs inside the site with full access.                                          |
| Node.js                      | The JavaScript runtime used when you host EmDash on your own server instead of Cloudflare, usually with an SQLite database.                |
| Plugin registry              | The official plugin directory at plugins.emdashcms.com. Sandboxed plugins can be installed from it inside the admin panel.                 |
| Portable Text                | The structured format EmDash stores rich text in, instead of raw HTML.                                                                     |
| R2                           | Cloudflare's storage for files and media.                                                                                                  |
| Sandboxed plugin             | A plugin that runs isolated from the rest of the site and can only do what its declared permissions allow.                                 |
| x402                         | A way to charge for content or API calls using the HTTP 402 "Payment Required" status.                                                     |

Labels at the end of an entry:

| Label              | Meaning                                                                                                                                                           |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| *Admin install*    | Listed on the plugin registry, so a site admin can install it from the admin panel without code. When the label is a link, it goes to the plugin's registry page. |
| *External account* | Needs an account with another company's service, such as an email provider or payment processor. The account may be free.                                         |
| *Paid*             | Costs money to use.                                                                                                                                               |
| *Pre-1.0*          | Only declares support for EmDash 0.x, so it may not work on a current site.                                                                                       |
| *Inactive*         | No updates in the last six months.                                                                                                                                |
| *Closed source*    | No public source code.                                                                                                                                            |

---

## Related Lists

- [Awesome Astro](https://github.com/one-aalam/awesome-astro) - Themes, integrations, and tools for Astro, the framework EmDash is built on.
- [EmDash Directory](https://emdash.directory) - Community directory of EmDash plugins and themes, with votes and bookmarks.

---

## Contributing

Contributions are welcome. Read the [contribution guidelines](CONTRIBUTING.md) first, then open a pull request to add a resource or fix a broken link.
