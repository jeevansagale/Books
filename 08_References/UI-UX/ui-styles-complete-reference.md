# UI & Design Styles: The Complete Reference (single file)

One file that merges the copy-paste recipes, accessibility checklist, 131-style catalog, and history deep dives. Written September 2026.

## Contents
1. [How to use this file](#1-how-to-use-this-file)
2. [Copy-paste recipes (10 styles)](#2-copy-paste-recipes-10-styles)
3. [Accessibility checklist](#3-accessibility-checklist)
4. [The 131-style catalog](#4-the-131-style-catalog)
5. [Deep dives and lineage](#5-deep-dives-and-lineage)
6. [How to test this resource with real people](#6-how-to-test-this-resource-with-real-people)

---
## 1. How to use this file
- **Need a name for a look?** Go to Part 4 and search the catalog tables (Ctrl/Cmd+F). Each entry has a formula, key traits, best use, and a confidence tag (🟢 solid, 🟡 trend-level, 🔴 thin).
- **Need working code?** Part 2 has ten recipes. Each is a small HTML skeleton plus scoped-free CSS you can paste in and edit.
- **Choosing between two styles?** Use the confusion-pair tables and the accessibility notes.
- **Want to see them rendered?** The companion page *UI Style Lab* draws the same ten recipes live: https://claude.ai/artifact/9gqzZQ5aAPicvHfBQqoSBF (private to the account that published it until shared).

**Honest limits.** About a third of catalog entries rest on trend blogs or on my background knowledge, not primary sources. Brand examples are verified only for a few core styles. The "council" and "debate" sections were one model playing several roles, not independent reviewers. No real users have tested this resource yet (see Part 6).

---
## 2. Copy-paste recipes (10 styles)
Each recipe uses three class names: `.stage` (the backdrop), `.card`, and `.btn`. Paste the HTML, paste the CSS, then change one value at a time to see what it controls. To use several styles on one page, prefix each rule with its own wrapper class (for example `.neo .card`).

**Shared base (paste once, above any recipe):**
```css
.stage { padding: 20px; border-radius: 10px; min-height: 170px; display: flex; align-items: center; justify-content: center; }
.card h4 { margin: 0 0 4px; font-size: 1rem; }
.card p  { margin: 0 0 12px; font-size: .85rem; }
.btn { cursor: pointer; font: inherit; font-size: .85rem; transition: transform .1s, box-shadow .1s; }
.btn:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
```

### Neo-brutalism
**Formula:** Web brutalism + pop color + flat UI  
**Best for:** Creator tools, consumer brands  
**Contrast risk:** Low. Keep radius under about 8px; too round reads as generic.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:#fffdf5
}
.card {
  border:4px solid #000;
  box-shadow:6px 6px 0 #000;
  border-radius:6px;
  background:#ffde59;
  color:#000;
  padding:16px
}
.btn {
  border:3px solid #000;
  box-shadow:4px 4px 0 #000;
  background:#ff90e8;
  color:#000;
  font-weight:800;
  padding:8px 14px;
  border-radius:4px
}
.btn:hover {
  transform:translate(2px,2px);
  box-shadow:2px 2px 0 #000
}
```

### Glassmorphism
**Formula:** Frosted UI + flat design  
**Best for:** Hero cards, overlays, sidebars  
**Contrast risk:** High. Text contrast drops on bright or busy backdrops. Add a solid fallback.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:linear-gradient(135deg,#7c3aed,#06b6d4 55%,#f472b6)
}
.card {
  background:rgba(255,255,255,.18);
  backdrop-filter:blur(14px) saturate(140%);
  -webkit-backdrop-filter:blur(14px) saturate(140%);
  border:1px solid rgba(255,255,255,.4);
  border-radius:16px;
  box-shadow:0 8px 32px rgba(0,0,0,.2);
  color:#fff;
  padding:16px
}
.btn {
  background:rgba(255,255,255,.25);
  border:1px solid rgba(255,255,255,.5);
  color:#fff;
  border-radius:10px;
  padding:8px 14px
}
```

### Neumorphism
**Formula:** Skeuomorphism + flat design  
**Best for:** Single-layer dials and toggles  
**Contrast risk:** High. Edges nearly vanish. Buttons are hard to tell from the page.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:#e0e5ec
}
.card {
  background:#e0e5ec;
  border-radius:20px;
  box-shadow:9px 9px 16px #a3b1c6,-9px -9px 16px #fff;
  color:#44546a;
  padding:16px
}
.btn {
  background:#e0e5ec;
  border:0;
  border-radius:12px;
  box-shadow:5px 5px 10px #a3b1c6,-5px -5px 10px #fff;
  color:#44546a;
  padding:8px 14px
}
.btn:active {
  box-shadow:inset 4px 4px 8px #a3b1c6,inset -4px -4px 8px #fff
}
```

### Claymorphism
**Formula:** Neumorphism shadows + 3D toy form + pastels  
**Best for:** Playful apps, onboarding, wellness  
**Contrast risk:** Medium. Pastel text on pastel fills fails contrast easily. Use dark text.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:#fdf2f8
}
.card {
  background:#ffb5d0;
  border-radius:28px;
  box-shadow:10px 10px 20px rgba(0,0,0,.15),inset -6px -6px 12px rgba(0,0,0,.1),inset 6px 6px 12px rgba(255,255,255,.6);
  color:#4a1d35;
  padding:16px
}
.btn {
  background:#a5b4fc;
  border:0;
  border-radius:999px;
  box-shadow:6px 6px 12px rgba(0,0,0,.15),inset -4px -4px 8px rgba(0,0,0,.1),inset 4px 4px 8px rgba(255,255,255,.6);
  color:#1e1b4b;
  font-weight:700;
  padding:8px 16px
}
```

### Aurora UI
**Formula:** Mesh gradient + dark base + soft glow  
**Best for:** AI and SaaS hero sections  
**Contrast risk:** Medium. Keep text on calm, solid zones, not on the glow itself.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:#0b0b14;
  position:relative;
  overflow:hidden
}
.stage::before {
  content:"";
  position:absolute;
  inset:-30%;
  background:radial-gradient(40% 40% at 25% 30%,#7c3aed99,transparent),radial-gradient(35% 35% at 80% 20%,#06b6d499,transparent),radial-gradient(40% 40% at 60% 85%,#f472b699,transparent);
  filter:blur(50px)
}
.card {
  background:rgba(11,11,20,.6);
  border:1px solid rgba(255,255,255,.14);
  border-radius:16px;
  color:#fff;
  padding:16px
}
.btn {
  background:#fff;
  color:#0b0b14;
  border:0;
  border-radius:999px;
  padding:8px 16px;
  font-weight:600
}
```

### Minimal brutalism
**Formula:** Web brutalism + Swiss grid  
**Best for:** Portfolios, studio sites  
**Contrast risk:** Low. Raw can read as unfinished. Keep spacing and hierarchy deliberate.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:#fff
}
.card {
  border:1px solid #000;
  padding:16px;
  color:#000;
  font-family:ui-monospace,Menlo,monospace;
  border-radius:0;
  background:#fff
}
.btn {
  border:1px solid #000;
  background:#fff;
  color:#000;
  font-family:inherit;
  padding:6px 12px;
  border-radius:0;
  text-decoration:underline
}
.btn:hover {
  background:#000;
  color:#fff
}
```

### Flat 2.0
**Formula:** Flat design + subtle affordance  
**Best for:** Dense product UI, dashboards  
**Contrast risk:** Low. Easy to look generic. Use one strong accent to give it identity.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:#f5f7fa
}
.card {
  background:#fff;
  border-radius:8px;
  box-shadow:0 1px 3px rgba(0,0,0,.12);
  color:#1f2937;
  padding:16px
}
.btn {
  background:#2563eb;
  color:#fff;
  border:0;
  border-radius:6px;
  padding:8px 14px;
  font-weight:600;
  box-shadow:0 1px 2px rgba(0,0,0,.2)
}
```

### Bento grid
**Formula:** Swiss grid + bento compartments  
**Best for:** Feature sections, dashboards  
**Contrast risk:** Low. This is a layout, not a skin. Pair it with any style above.

```html
<div class="stage"><div class="grid">
  <div class="a"></div><div class="b2"></div><div></div><div></div>
</div></div>
```
```css
.stage {
  background:#f4f4f5
}
.grid {
  display:grid;
  grid-template-columns:repeat(4,1fr);
  grid-auto-rows:44px;
  gap:8px
}
.grid div {
  background:#fff;
  border-radius:12px;
  border:1px solid #d4d4d8
}
.grid .a {
  grid-column:span 2;
  grid-row:span 2;
  background:#dbeafe
}
.grid .b2 {
  grid-column:span 2;
  background:#fef3c7
}
```

### Frutiger Aero gloss
**Formula:** Aero glass + skeuomorphic gloss + nature blues  
**Best for:** Nostalgic revivals, playful brands  
**Contrast risk:** Medium. Gradients on text-bearing buttons need a strong text shadow or dark label.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:linear-gradient(#bfe6ff,#e8f7ff)
}
.card {
  background:linear-gradient(#ffffffcc,#ffffff66);
  border:1px solid #ffffffaa;
  border-radius:14px;
  box-shadow:0 4px 14px rgba(0,90,160,.25),inset 0 1px 0 #fff;
  color:#0b3d66;
  padding:16px
}
.btn {
  background:linear-gradient(#7fd3ff,#1e90ff 50%,#0b6fd6 51%,#37a2ff);
  color:#fff;
  text-shadow:0 -1px 0 rgba(0,0,0,.4);
  border:1px solid #0b5cad;
  border-radius:999px;
  padding:8px 18px;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 2px 4px rgba(0,0,0,.25)
}
```

### Editorial minimal
**Formula:** Swiss style + magazine layout  
**Best for:** Publishing, luxury, storytelling  
**Contrast risk:** Low. Depends on strong type and real content; weak copy shows immediately.

```html
<div class="stage"><div class="card"><h4>Weekly report</h4><p>12 tasks done, 3 open.</p><button class="btn">Open report</button></div></div>
```
```css
.stage {
  background:#faf8f4
}
.card {
  color:#1a1a1a;
  padding:14px 0;
  border-top:2px solid #1a1a1a;
  border-bottom:1px solid #1a1a1a;
  font-family:Georgia,"Times New Roman",serif
}
.card h4 {
  font-size:1.25rem;
  font-weight:400
}
.btn {
  background:none;
  border:0;
  border-bottom:1px solid #1a1a1a;
  color:#1a1a1a;
  font-family:inherit;
  font-style:italic;
  padding:2px 0
}
```

---

## 3. Accessibility checklist
| Check | Target | Notes |
|---|---|---|
| Body text contrast | 4.5:1 or more (WCAG AA) | Large text needs 3:1 |
| Non-text UI (borders, icons) | 3:1 or more | Neumorphism often fails here |
| Focus state | Visible on every control | Do not remove outlines without a replacement |
| Transparency and blur | Solid fallback | Provide one for glass styles and for browsers without `backdrop-filter` |
| Motion | Respect `prefers-reduced-motion` | Especially for kinetic type and animated gradients |
| Color alone | Never the only signal | Add icons, text or shape changes |

**Contrast formula (WCAG 2.x):** convert each 8-bit sRGB channel c to c/255, linearize with `c <= 0.03928 ? c/12.92 : ((c+0.055)/1.055)^2.4`, then `L = 0.2126R + 0.7152G + 0.0722B`. Ratio = `(Lhigher + 0.05) / (Llower + 0.05)`.

**Risk by style family:** High for glass and neumorphism; medium for aurora, clay, and Aero gloss; low for flat, editorial, minimal brutalism, bento, and neo-brutalism (typical pairings are high-contrast).

---

## 4. The 131-style catalog


### 0. Read this first: method and honesty notes

**What "100 agents + council" actually was.** I can't run 100 parallel agents, and no council tool exists in this environment. What I did instead:

1. Ran additional web research (about 10 new source pages on top of v1's ~50), plus my own background knowledge for historical movements.
2. Split the first 100 styles into **10 category "workstreams" of 10 styles each**, and drafted each one separately. In v3, a further **31 styles** (30 from the Kittl guide, plus Rococo) were added as Category K.
3. Ran a **simulated council review**: one model playing five reviewer roles (Section 12). It is *not* five independent judges, so treat it as a structured self-critique, not independent validation.

**Confidence tags** (use these to decide how much to trust an entry):

| Tag | Meaning |
|---|---|
| 🟢 | Well-documented movement or system; multiple solid sources |
| 🟡 | Real and widely discussed trend, but boundaries are informal or sourcing is trend-blog level |
| 🔴 | Loosely defined internet/aesthetic label; thin sourcing; treat as a descriptive tag, not canon |

**Count integrity.** "131" is a catalog target, not a claim that design has exactly 100 styles. Some entries overlap heavily (e.g. Vaporwave / Synthwave / Retro-futurism). Overlaps are noted rather than hidden.

**Kittl integration (v3).** The Kittl article (published April 2026, updated June 2026) is a design-tool vendor's SEO content, so I treated it as 🟡 at best. Its title says "60+" styles, but its table of contents lists **49**. Of those, about 19 were already in this catalog (Art Deco, Art Nouveau, Aurora, Bauhaus, Bento, Biomorphic, Brutalism, Japandi, Kawaii, Memphis, Mixed Media, Pixel art, Pop Art, Punk Grunge, Risograph, Synthwave, Vaporwave, Y2K, Farmhouse/Cottagecore) and **30 were added** as Category K, plus Rococo (#131), which Kittl names only in passing. Terms Kittl says it coined itself ("Mystical Western", "3×3 grid design") are tagged 🔴.

**Not counted:** interaction paradigms such as agentic UX, generative/adaptive interfaces, multimodal interaction, and purposeful motion. 2026 trend sources list these, but they describe *behavior*, not *visual style* (see Section 10).

---

### 1. Category A: Foundations & historical movements (1–10)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 1 | Bauhaus | Art + Craft + Industry | Geometric forms, function over ornament, primary colors, sans type | Timeless, structured brands | 🟢 |
| 2 | De Stijl | Geometry + Primary color + Grid | Orthogonal lines, primaries with black/white | Abstract layouts, posters | 🟢 |
| 3 | Russian Constructivism | Geometry + Propaganda posters | Diagonals, bold type, red/black | Statement graphics | 🟢 |
| 4 | Art Nouveau | Nature + Ornament | Flowing organic lines, floral motifs | Craft, boutique, heritage | 🟢 |
| 5 | Art Deco | Geometry + Luxury + Symmetry | Sharp lines, sunburst/zigzag, metallics, dark palettes | Luxury, events, fashion | 🟢 |
| 6 | Swiss / International Typographic Style | Bauhaus rationality + Grids | Strict grid, sans-serif, neutral, asymmetric balance | Information-heavy UI, corporate | 🟢 |
| 7 | Mid-Century Modern | Modernism + Warm optimism | Organic-geometric shapes, muted warm palettes | Lifestyle, retro-modern brands | 🟢 |
| 8 | Pop Art | Mass media + Bold color | Halftones, flat bold color, comic outlines | Playful campaigns | 🟢 |
| 9 | Psychedelic | Counterculture + Swirl | Warped type, saturated clashing color, flowing forms | Music, festivals | 🟢 |
| 10 | Postmodern / New Wave typography | Anti-Swiss + Layering | Rule-breaking type, collage, expressive layout | Editorial, experimental | 🟢 |

---

### 2. Category B: UI eras & design systems (11–20)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 11 | Skeuomorphism | Real objects + GUI | Textures, gloss, realistic shadows | AR/VR, nostalgic, educational | 🟢 |
| 12 | Flat Design | Swiss + Minimalism − depth | Solid color, 2D shapes, no shadows | Dense UIs, fast load | 🟢 |
| 13 | Flat 2.0 | Flat + subtle affordance | Light shadows/color shifts on interactive elements | Product UI | 🟢 |
| 14 | Material Design | Flat + layered "paper" + motion | Elevation, grid, responsive animation | Cross-platform apps | 🟢 |
| 15 | Material You (M3) | Material + Dynamic color | Personalized tonal palettes, rounder shapes | Android/web apps | 🟢 |
| 16 | Material 3 Expressive | M3 + Emotion | Variable fonts, expressive shape and motion | Brand-forward apps | 🟢 |
| 17 | Neo-Skeuomorphism | Flat + Purposeful depth | Subtle elevation, soft shadows, micro-motion for cause/effect | AI-driven, spatial-ready UI | 🟡 |
| 18 | Frutiger Aero / Web 2.0 Gloss | Aero glass + Nature + Optimism | Gloss, bubbles, bokeh, blue-green, glass; ~2004–2013 | Nostalgic revivals ("Neo-Aero") | 🟡 |
| 19 | Dark Aero | Frutiger Aero + Skeuomorphic dark palette | Dark glossy surfaces, blue accents; tech/enterprise feel | Retro-tech looks | 🔴 |
| 20 | Fluent / Acrylic-style translucency ⚠️ | Flat + Material + Blur | Translucent "acrylic" surfaces, depth via light | Desktop OS-style apps | 🟡 |

---

### 3. Category C: Depth & material (21–30)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 21 | Glassmorphism | Frosted UI + Flat | Blur, translucent fill, light border | Marketing cards, overlays | 🟢 |
| 22 | Liquid Glass | Glass + Optics | Refraction, adaptive highlights | Apple-platform apps | 🟢 |
| 23 | Frosted UI | Native blur chrome | Blurred sidebars/title bars | OS-level chrome | 🟢 |
| 24 | Neumorphism | Skeuo + Flat | Same-color extrusion, dual shadows | Single-layer controls | 🟢 |
| 25 | Claymorphism | Neumorphism + 3D toy | Puffy forms, inner shadows, pastels | Playful/wellness | 🟢 |
| 26 | Aurora UI | Mesh gradient + Dark base | Blurred multi-color glow behind calm content | AI/SaaS heroes | 🟡 |
| 27 | Mesh / Noisy Gradient | Gradient + Grain | Multi-point blends, film-grain noise | Backgrounds, brand art | 🟡 |
| 28 | Spatial UI | 2D panels + 3D environment | Floating windows, depth, glass panels in space | Spatial/AR-VR products | 🟡 |
| 29 | Hyperrealism / Photorealism | Render + Detail | Extreme detail, realistic lighting | Product showcases | 🟢 |
| 30 | Glowmorphism ⚠️ | Glass + Neon glow | Luminous edges/backlight on dark | Dark dashboards, gaming | 🔴 |

---

### 4. Category D: Raw, anti-polish & OS-native (31–40)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 31 | Web Brutalism | Brutalist attitude + Raw HTML | Default fonts, exposed structure (~2014 onward) | Statements, portfolios | 🟢 |
| 32 | Anti-design | Brutalism + Disorientation | Deliberately ugly/complex, odd cursors | Art, experimental | 🟢 |
| 33 | Neo-Brutalism | Web Brutalism + Memphis color + Flat | Thick borders, 0-blur offset shadows, flat fills | Creator tools, consumer brands | 🟢 |
| 34 | Minimal Brutalism | Brutalism + Swiss grid | Mono type, hairlines, no shadow | Studios, portfolios | 🟡 |
| 35 | Technical Mono / Code Brutalism | Dev culture + Brutalism | Monospace, terminal-like, mechanical-chaotic | Dev tools, experimental sites | 🟡 |
| 36 | Web 1.0 Revival | Early web + Nostalgia | Bare layouts, tables, default blue links | Personal sites, irony | 🟡 |
| 37 | Desktop Core | Native OS chrome as motif | Pop-ups, message bubbles, browser bars as decoration | Nostalgic/meta interfaces | 🟡 |
| 38 | Terminal / TUI | CLI + Text grid | Monospace grid, box-drawing, prompt cues | Dev/hacker brands | 🟡 |
| 39 | Zine / Punk / Xerox | DIY print + Photocopy | Cut-and-paste, high-contrast grain | Music, indie brands | 🟢 |
| 40 | Grunge | Punk + Distress | Rough textures, torn edges, gothic/punk pairings | Music, streetwear | 🟢 |

---

### 5. Category E: Retro, nostalgia & futurism (41–50)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 41 | Y2K Futurism | Late-90s optimism + Early CGI | Glossy/metallic, blobs, candy-bright | Fashion, campaigns | 🟡 |
| 42 | Neo-Y2K / Cyber Y2K | Y2K + Modern rendering | Chrome, pixel fonts, glitch | Youth brands | 🟡 |
| 43 | Vaporwave | 80s/90s pop + Glitch + Melancholy | Pink-purple gradients, statues/grids, pixel art | Music, art projects | 🟡 |
| 44 | Synthwave / Outrun | Cyberpunk + Music video | Sunset gradients, grid horizon, neon | Gaming, music | 🟡 |
| 45 | Cyberpunk | Neon + Dystopia | Neon on dark, glitch, gritty tech | Games, events | 🟡 |
| 46 | Retro-futurism (umbrella) | Past visions of the future | Chrome, neon, pixel, sci-fi gradients | Entertainment, tech | 🟡 |
| 47 | Y3K Hyperfuturism | Y2K chrome + Extra realism | Liquid chrome, blobs, hovering UI, holographic renders | Experimental tech | 🔴 |
| 48 | Acid Graphics | Y2K/Cyber + Rave + Brutalist type | Distorted/chrome type, neon on black (Cybercore is now its own entry, #101) | Fashion, music, events | 🔴 |
| 49 | Lo-fi Pixel / 8-bit / Dither | Old-tech limits as style | Big pixels, limited palettes | Games, indie | 🟡 |
| 50 | Heisei Retro | '90s Japanese tech nostalgia | Retro Japanese web/tech ephemera | Niche nostalgia | 🔴 |

---

### 6. Category F: Color-led styles (51–60)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 51 | Dopamine Color | Fashion "dopamine dressing" + Saturation | Bold, high-energy palettes; one charged accent | Consumer brands | 🟡 |
| 52 | Monochrome | One hue + Tints | Single-hue systems | Cohesive, calm brands | 🟢 |
| 53 | Duotone | Two colors + Image | Two-tone image treatment | Editorial, music | 🟢 |
| 54 | Pastel / Soft Palette | Low saturation + High lightness | Calm, friendly, approachable | Wellness, kids | 🟢 |
| 55 | Neon on Dark | Dark base + Vivid accents | High-glow accents | Gaming, nightlife | 🟡 |
| 56 | Minimalism | Reduction | Low density, bare essentials, whitespace | Focus-first products | 🟢 |
| 57 | Earthy / Muted Natural | Nature palette | Clay, sage, sand, warm neutrals | Sustainability, craft | 🟡 |
| 58 | Maximalism | More of everything | Rich color, overlapping visuals, dense composition | Brand expression | 🟢 |
| 59 | Holographic / Iridescent | Foil + Gradient | Shifting pearlescent gradients | Beauty, Web3-style, youth | 🟡 |
| 60 | Chrome / Metallic | Liquid metal + Gloss | Reflective metallic type/objects | Futuristic, streetwear | 🟡 |

---

### 7. Category G: Layout & structure (61–70)

> These are *structures*, not skins. They can wear any style from other categories.

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 61 | Bento Grid | Swiss grid + Bento compartments | Varied-size rounded cards, even gutters | Dashboards, features, pricing | 🟢 |
| 62 | Modular Grid | Swiss grid | Strict columns and rows | Content sites | 🟢 |
| 63 | Asymmetric / Broken Grid | Grid + Rule-breaking | Off-axis layout, overlaps | Portfolios, editorial | 🟡 |
| 64 | Card-based UI | Containers + Hierarchy | Self-contained content blocks | Feeds, apps | 🟢 |
| 65 | Split-screen | Two-panel layout | Two halves with contrasting content | Landing pages, comparisons | 🟢 |
| 66 | Editorial Layout | Print magazine + Web | Column structure, pull quotes, big images | Publishing | 🟢 |
| 67 | Scrollytelling | Narrative + Scroll | Scroll-triggered reveals and sequences | Storytelling, campaigns | 🟡 |
| 68 | Experimental Navigation | Non-standard nav | Horizontal scroll, radial or hidden menus | Portfolios, art | 🟡 |
| 69 | Masonry | Grid + Variable height | Staggered image walls | Galleries, inspiration boards | 🟢 |
| 70 | Memphis Design | 80s Italian design + Pop | Squiggles, clashing colors, bold shapes | Playful brands (ingredient of Neo-Brutalism) | 🟢 |

---

### 8. Category H: Typography-led (71–80)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 71 | Editorial Minimal | Swiss + Magazine + Minimalism | Large headlines, whitespace, narrow measure | Publishing, luxury | 🟡 |
| 72 | Typographic Maximalism | Type as hero | Stacked, stretched, rotated letters | Brand identity, campaigns | 🟡 |
| 73 | Kinetic Typography | Type + Motion with meaning | Animated letterforms tied to message | Hero sections, brand | 🟡 |
| 74 | Variable-Font Expressive | One family × many axes | Weight/width shifts as design and motion | Modern product UI | 🟡 |
| 75 | High-Contrast Serif Revival | Editorial serif + Confidence | Expressive display serifs | Editorial, brand, product | 🟡 |
| 76 | Monospace-Forward | Code culture + Type | Mono body or headings | Dev, technical, art | 🟡 |
| 77 | Oversized Display / Big-Type Hero | Scale as drama | Extreme headline scale | Landing pages | 🟡 |
| 78 | Handwritten / Script | Human touch + Type | Hand-drawn lettering | Craft, food, personal | 🟢 |
| 79 | Blackletter (type only) | Historic gothic lettering + Modern | Heavy old-style letterforms; the broader Gothic *style* is #113 | Streetwear, music | 🟢 |
| 80 | 70s Groovy / Retro Serif | 1970s American graphics | Warm palettes, chunky rounded serifs | Food, lifestyle, nostalgia | 🟢 |

---

### 9. Category I: Illustration & imagery (81–90)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 81 | Corporate Memphis ⚠️ | Flat vector + Exaggerated figures | Simplified people, bright flat color | SaaS explainers | 🟡 |
| 82 | Isometric Illustration | Geometry + 3D angle | Isometric projection | Infographics, tech | 🟢 |
| 83 | Line Art / Outline | Minimal strokes | Consistent stroke icons and drawings | UI icons, editorial | 🟢 |
| 84 | Hand-drawn / Sketch | Human imperfection | Visible pencil/ink lines | Personal, indie brands | 🟢 |
| 85 | Collage / Mixed Media | Cutouts + Layers | Overlaps, weird crops, mixed textures | Editorial, culture brands | 🟡 |
| 86 | 3D Illustration / 3D Surrealism | Render + Surreal | Soft 3D objects, unusual scenes | Landing pages, social | 🟡 |
| 87 | Grain / Risograph Texture | Print texture + Digital | Grain, misregistration, limited inks | Indie, DTC, editorial | 🟡 |
| 88 | Sticker / Cutout | Die-cut + Playful | Outlined cutout shapes, white borders | Social, youth brands | 🟡 |
| 89 | Abstract / Geometric Shapes | Shapes as imagery | Geometry replaces photography | Tech, fintech | 🟢 |
| 90 | Cinematic Photo-Forward | Film + Full-bleed imagery | Big photography/video, dramatic light | Luxury, automotive, hospitality | 🟡 |

---

### 10. Category J: Organic, cultural & mood (91–100)

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 91 | Organic Modernism | Clean lines + Natural curves | Warm, softened geometry | Wellness, sustainability | 🟡 |
| 92 | Biomorphism / Liquid Design | Living forms + Fluid | Blobs, cell-like shapes. Art-history lineage is mid-century (e.g. Jean Arp 1953, Eames 1948, Saarinen's TWA terminal 1962); Kittl presents it as a graphic style | Creative, health-tech | 🟡 |
| 93 | Tech-Organic Fusion | Nature + Futurism | Botanical/animal art beside high-tech visuals | Sustainable tech | 🟡 |
| 94 | Solarpunk ⚠️ | Eco-optimism + Tech | Greens, sunlight, plants and clean tech | Climate, civic tech | 🔴 |
| 95 | Cottagecore | Rural nostalgia | Soft florals, handmade textures | Craft, lifestyle | 🔴 |
| 96 | Dark Academia | Classic scholarship + Moody | Serifs, dark browns/greens, bookish imagery | Education, publishing, lifestyle | 🔴 |
| 97 | Scandinavian / Japandi Minimal | Nordic + Japanese calm | Neutral, natural materials, generous space | Home, wellness | 🟡 |
| 98 | Wabi-sabi / Imperfect Craft | Beauty in imperfection | Uneven textures, muted, handmade | Artisan brands | 🟡 |
| 99 | Kawaii / Playful Cute | Japanese cute culture | Round characters, pastels | Youth, apps, gaming | 🟡 |
| 100 | Calm / Quiet Design | Restraint + Softness | Low stimulation, soft contrast | Health, focus tools | 🟡 |

---

### 10b. Category K: Ornament, historical decoration & illustrated subcultures (101–131)

Added from the Kittl guide, with dates and origin claims taken from that source (verify before citing). Where the catalog already had an entry, Kittl's overlap is noted in Section 11.

| # | Style | Formula | Signature traits | Best for | Conf. |
|---|---|---|---|---|---|
| 101 | Cybercore | 80s cyberpunk + Early-internet UI | Neon, circuit-board motifs, metallic finishes, harsh drop shadows, pop-up windows; recently revived under the "iOS core" keyword (per Kittl) | Gaming, festival posters, edgy branding | 🟡 |
| 102 | Baroque | Drama + Ornament + Contrast | Swirling ornament, intense light/dark, theatrical richness; ~17th to mid-18th century | Lavish, theatrical branding | 🟢 |
| 103 | Neoclassical | Greek/Roman antiquity + Restraint | Symmetry, proportion, controlled grandeur; earthy palettes with red accents (per Kittl) | Formal print, editorial, dignified brands | 🟢 |
| 104 | Victorian | Ornament + Floral + Engraving | Frames, flourishes, damask, jewel tones, crests and monograms | Vintage branding, invitations, distilleries/barbers | 🟢 |
| 105 | Acanthus | Classical leaf ornament | Curled, deeply cut leaf forms, mirrored flourishes, borders | Accent detailing on stationery, packaging | 🟢 |
| 106 | Filigree | Fine metalwork lace | Lacy swirls and thread-like flourishes | Premium packaging, wedding invitations | 🟢 |
| 107 | Chinoiserie | East Asian motifs + Western ornament | Cranes, peonies, pagodas, lattice frames, porcelain blues | Wallpaper/textile-style patterns, premium packaging | 🟡 |
| 108 | Bohemian (Boho) | Global influences + Earthy color | Layered textures, earthy-yet-vibrant palettes | Wellness, yoga, natural brands | 🟡 |
| 109 | Shabby Chic | Vintage romance + Distress | Faded florals, soft pastels, worn textures | Weddings, cozy packaging | 🟡 |
| 110 | Steampunk | Victorian + Imagined steam tech | Gears, brass, leather, exposed mechanisms | Fantasy branding, book covers | 🟢 |
| 111 | Rocketpunk (Atomic-age retrofuturism) | 1950s space optimism | Rockets, atomic symbols, mid-century curves, bold signage type | Posters, merch, sci-fi branding | 🟡 |
| 112 | Future Medieval | Medieval iconography + Digital | Blackletter, heraldry, sigils, gold on dark, scan noise. Covered by It's Nice That in Aug 2024, so Kittl's "taking over 2026" framing is a continuation, not a debut | Dramatic, ceremonial branding | 🟡 |
| 113 | Gothic (style) | Dark grandeur + Ornament | Eerie and ornate elements; from 12th-century architecture; can be minimal or ornate | Band merch, logos, fashion | 🟢 |
| 114 | Tenebrism | Baroque chiaroscuro | Extreme light/dark, spotlight effect (Caravaggio lineage) | Atmospheric posters, packaging | 🟢 |
| 115 | Pointillism | Dots as image | Tiny dots blending optically (Seurat/Signac) | Specialty illustration, packaging | 🟢 |
| 116 | Graffiti | Street art + Hip hop | Spray-style lettering, vivid color, gritty texture | Streetwear, festival posters | 🟢 |
| 117 | Rubberhose | 1920s–30s animation | Noodle limbs, thick outlines, exaggerated poses | Retro mascots, cafe/bar branding, stickers | 🟡 |
| 118 | Anthropomorphic | Animals/objects + Human traits | Expressive faces, personality, story-driven visuals | Mascots, kids' publishing, playful branding | 🟢 |
| 119 | Kidcore | Childhood visuals | Crayons, stickers, bold color, naive drawing | Youth brands, expressive campaigns | 🟡 |
| 120 | Naive | Childlike + Visible imperfection | Uneven shapes, jittery outlines, messy fills | Human, unpolished brand voice | 🟡 |
| 121 | Doodle / Conceptual Sketch | Spontaneous line art | Freeform shapes, unpolished energy; popular online since the 2000s (per Kittl) | Creative agencies, youth products, editorial | 🟡 |
| 122 | Kitsch | Irony + Pop culture | Bright color, exaggerated imagery, embraced tackiness | Novelty products, satirical branding | 🟢 |
| 123 | Coquette | Romance + Pastels + Diary intimacy | Bows, lace, blush pinks, handwritten/vintage type. Fashion-first aesthetic (TikTok-driven ~2022 per fashion sources); lineage traced to Rococo/Marie Antoinette | Beauty, fashion, packaging | 🟡 |
| 124 | Ethereal | Soft focus + Dream glow | Soft hues, airy layering, blurred imagery with gentle glow | Fashion lookbooks, hero images | 🟡 |
| 125 | Romantasy | Romance + Fantasy | Ornate type, medieval symbols, florals, moons, dramatic light | Book-adjacent and narrative brands | 🔴 |
| 126 | Mystical Western | Cowboy + Celestial | Desert, moonlit skies, cosmic symbols | Festival posters, indie apparel | 🔴 (Kittl-coined term) |
| 127 | Luxury Typography | Calligraphy + Custom type | Refined custom faces, elegant scripts, ligatures | Premium packaging, high-end invitations | 🟡 |
| 128 | Type-Collage | Type as the composition | Mixed fonts/weights/scales, overlap, grain, intentional grid breaks | Posters, editorial, expressive brands | 🟡 |
| 129 | Trinket | Archive/specimen sheets + Nostalgia | Flat-lay object catalogs, cutout silhouettes, tiny labels | Personal, collectible-themed brands | 🔴 |
| 130 | 3×3 Grid Design | Nine-box grid | Equal-weight visuals in a 3×3 layout (social feeds, mood boards) | Instagram grids, portfolios | 🔴 (Kittl-coined term) |
| 131 | Rococo | Baroque + Pastel lightness + Ornament | 18th-century European exuberance: pastel palettes, ornate detail (Kittl mentions it as the "playful excess" preceding Neoclassical) | Romantic, decorative branding; ancestor of Coquette | 🟢 |

---

### 11. Cross-cutting guides

#### Style confusions to avoid
| Pair | Rule |
|---|---|
| Neumorphism vs Claymorphism | Same color as background = Neumorphism; distinct puffy colored object = Clay |
| Glassmorphism vs Liquid Glass | Blur = Glass; refraction and adaptive light = Liquid Glass |
| Glass vs Aurora | Glass is a surface; Aurora is a backdrop |
| Web Brutalism vs Neo-Brutalism | Raw and anti-system vs polished and systematized |
| Y2K vs Frutiger Aero | Y2K = late-90s chrome/CGI futurism; Frutiger Aero ≈ 2004–2013 gloss, glass, nature |
| Vaporwave vs Synthwave vs Cyberpunk | Vaporwave: absurdist/melancholic, 80s–90s pop; Synthwave: sunset grid neon; Cyberpunk: gritty dystopia |
| Bento vs any "style" | Bento is layout; it stacks with any skin |
| Gothic vs Blackletter | Blackletter is a lettering style (#79); Gothic (#113) is the broader visual style |
| Cybercore vs Acid Graphics | Kittl's Cybercore = neon, circuit motifs, pop-up windows (#101); Acid Graphics = distorted/chrome type on black (#48). Sources use both names loosely |
| Baroque vs Neoclassical vs Victorian | Baroque = theatrical drama; Neoclassical = restraint and symmetry; Victorian = dense floral ornament |
| Naive vs Kidcore vs Doodle | Naive = deliberate imperfection; Kidcore = childhood objects and colors; Doodle = spontaneous line drawing |
| Future Medieval vs Gothic | Gothic is the historical dark-and-ornate style; Future Medieval remixes medieval visuals with modern layouts, textures and digital workflows (Kittl's FAQ draws the same line) |
| Coquette vs Rococo | Rococo is the 18th-century source; Coquette is a 2020s fashion/social-media aesthetic that borrows from it |
| Kitsch vs Pop Art | Pop Art comments on consumer culture; Kitsch embraces and celebrates the tacky |
| Minimalism vs Minimal Brutalism | Polished reduction vs raw, exposed reduction |

#### Accessibility risk by family
| Family | Risk | Note |
|---|---|---|
| Glass, Liquid Glass, Glowmorphism | High | Text over variable backgrounds; provide solid fallback |
| Neumorphism | High | Low-contrast boundaries and states |
| Aurora, Mesh gradients, Holographic | Medium | Keep text on calm, solid zones |
| Acid, Cyberpunk, Neon on dark | Medium–High | Glare, flashing, distorted type |
| Kinetic type, Scrollytelling | Medium | Honor `prefers-reduced-motion` |
| Neo-Brutalism, Flat, Editorial | Low | Naturally high contrast; check focus states |

#### Quick chooser
- **Readability first:** Swiss, Flat, Editorial Minimal, Neo-Brutalism
- **Premium / AI mood:** Aurora + solid content zones, Liquid Glass (Apple)
- **Playful:** Claymorphism, Neo-Brutalism, Kawaii, Memphis
- **Stand out from templates:** Neo-Brutalism, Minimal Brutalism, Collage, Grain/Riso
- **Lots of information:** Bento, Modular Grid, Flat/Material
- **Luxury / heritage feel:** Art Deco, Neoclassical, Victorian, Filigree, Luxury Typography (use ornament as accents around a clean core)
- **Handmade / human voice:** Naive, Doodle, Risograph, Punk Grunge, Collage
- **Story-driven fantasy:** Steampunk, Romantasy, Future Medieval, Mystical Western
- **Nostalgia accent (use sparingly):** Y2K, Vaporwave, Frutiger Aero, Pixel

#### Interaction paradigms (not counted as styles)
Agentic UX, generative/adaptive interfaces, multimodal interaction, graphical-first controls, accessibility-first design, purposeful motion, spatial interfaces. These shape *how* interfaces behave and pair with any visual style above.

---

### 11b. Structure fixes from the v4 debate

#### "Kind" taxonomy (what type of thing is each entry?)
Kittl and many trend lists treat everything as a "style", which mixes different kinds of thing. Use this when comparing entries:

| Kind | Meaning | Examples from this catalog |
|---|---|---|
| **Movement** | Historically bounded art/design movement | Bauhaus, De Stijl, Art Nouveau, Art Deco, Swiss, Baroque, Rococo, Neoclassical, Victorian, Memphis, Pop Art |
| **System** | A platform's official design language | Material, Material You, M3 Expressive, Fluent |
| **UI material** | Interface surface treatment | Glassmorphism, Liquid Glass, Neumorphism, Claymorphism, Skeuomorphism, Flat |
| **Technique** | A way of making images | Pointillism, Risograph, Duotone, Collage, Grain, Isometric, Line art |
| **Layout** | Structure, not skin | Bento, Modular Grid, Masonry, Split-screen, 3×3 Grid |
| **Aesthetic** | Culture- or mood-defined look, often from social media | Vaporwave, Coquette, Cottagecore, Dark Academia, Cybercore, Romantasy, Mystical Western, Kidcore, Solarpunk |
| **Type treatment** | Lettering-led looks | Blackletter, Kinetic Type, Type-Collage, Luxury Typography |

#### UI relevance tiers (how useful for screens?)
| Tier | Meaning | Which entries |
|---|---|---|
| **High** | Directly usable in app/web UI | Categories B, C, G; #6, #31–38, #51–58, #71–77, #91, #100; Bento, Aurora |
| **Medium** | Usable as accents, illustration, branding around UI | Categories A (other than #6), E, F (rest), H (rest), I, J (rest); #101 Cybercore, #127 Luxury Typography, #128 Type-Collage, #130 3×3 Grid |
| **Low** | Mainly print, packaging, merch, or illustration | Most of Category K (#102–126, #129, #131) |

---

### 12. Council review log (simulated)

**Format:** one model, five reviewer roles, three candidate structures. Not independent judges.

#### Candidate structures considered
| Candidate | Description | Verdict |
|---|---|---|
| A. Chronological timeline | Styles ordered by era | Good for history, poor for choosing a style. Kept only as v1's lineage map |
| **B. Functional catalog (chosen)** | 10 categories by what the style *does* (depth, color, layout, type…) | Easiest to scan and pick from; separates layouts from skins |
| C. By industry | Styles listed per sector | Too many duplicates; brand claims hard to verify |

#### Reviewer findings and fixes applied
| Role | Finding | Fix applied |
|---|---|---|
| **Skeptic / fact-checker** | Many "aesthetics" come from wiki-style or trend-blog sources; one aggregated list is even nominated for deletion | Added 🟢/🟡/🔴 confidence tags; flagged thin entries; avoided brand claims I couldn't source |
| **Design historian** | Neo-Brutalism must not be credited straight to Bauhaus; Y2K and Frutiger Aero are different eras | Kept lineage as Brutalist architecture → Web Brutalism → Neo-Brutalism; separated Y2K from Frutiger Aero (~2004–2013) |
| **Accessibility advocate** | Glass, Neumorphism and neon families need explicit risk notes | Added the accessibility risk table |
| **Front-end engineer** | Bento, cards, grids are layout patterns, not skins; agentic/generative UI isn't a visual style | Moved layouts into their own category with a warning; listed interaction paradigms separately |
| **Editor** | Duplicates (pixel art vs lo-fi pixel; duotone appearing twice) inflate the count | Removed duplicates, merged overlaps, kept notes on remaining overlaps |

#### Addendum: v3 review of the Kittl merge (same simulated format)
| Role | Finding | Fix applied |
|---|---|---|
| **Skeptic** | Kittl is vendor content; the title claims "60+" but the TOC lists 49; some terms are self-coined | Reported the real count; tagged Kittl-coined terms 🔴; kept all Kittl date claims attributed ("per Kittl") |
| **Historian** | Kittl's Bauhaus line reads "form over function", which inverts the movement's usual "form follows function" | Kept this catalog's own Bauhaus entry (function over ornament) and did not import the phrase |
| **Editor** | ~19 Kittl styles duplicate existing entries | Merged instead of re-adding; split only where definitions genuinely differ (Cybercore, Gothic) |
| **Engineer** | Many Kittl styles are print/branding looks with little UI relevance | Kept them (you asked for maximum coverage) but noted best-use cases; UI-relevant ones (Aurora, Bento, Biomorphic) stay in earlier categories |

#### Known weaknesses the council could not resolve
- Roughly a third of entries (🟡/🔴) rest on informal trend writing, not scholarly history.
- Some catalog items are near-synonyms (Retro-futurism / Synthwave / Cyberpunk); the "100" count is partly a naming choice.
- I did not verify live brand implementations for the new 60 entries. v1 verified a few for the core styles only.

---

### 12b. Debate transcript (v4, simulated)

**Format:** six roles argued five motions, using the sources gathered (including Kittl's own sub-articles on biomorphic, coquette, future medieval and naive design). It is one model playing all six roles, so the arguments are only as good as the evidence I could find. Its value is forcing each claim to face an objection.

**Roles:** *Prosecutor* (attacks Kittl's claims), *Defender* (argues for Kittl and for broad coverage), *Historian*, *UI Practitioner*, *Trend Analyst*, *Chair* (rules on each motion).

#### Motion 1: "Everything on Kittl's list is a design *style*."
- **Prosecutor:** Pointillism is a technique, Coquette started as a fashion aesthetic, the 3×3 grid is a layout, and Kittl says it coined "Mystical Western" and "3×3 grid" itself. One flat list hides those differences.
- **Defender:** Kittl's stated goal is naming looks so people can search Pinterest and Dribbble. For that purpose, aesthetics and techniques belong on the list.
- **UI Practitioner:** For product design, mixing layouts and skins in one list causes real mistakes, such as picking "Bento" as if it excluded "Glass."
- **Chair's ruling:** Both are right. Keep the entries, but add a **Kind** taxonomy (Section 11b) so movements, techniques, layouts and aesthetics stay distinguishable.

#### Motion 2: "Future Medieval is a 2026 trend."
- **Trend Analyst:** Kittl's article says it is "taking over 2026." But It's Nice That ran a column on it in August 2024, so the label predates Kittl's framing by about two years.
- **Defender:** Kittl does cite a broader 2026 shift toward anti-AI, tactile, human-crafted design, and other 2026 sources connect blackletter and heraldry to that mood.
- **Historian:** The medieval and Gothic Revival roots are much older; the digital remix is what's new.
- **Chair's ruling:** Upgrade from 🔴 to 🟡, cite the 2024 coverage, and describe it as a **continuing trend**, not a 2026 debut.

#### Motion 3: "Coquette is a graphic design style."
- **Prosecutor:** Every non-Kittl source I found treats it as a fashion aesthetic. Sources place its popularity around TikTok in 2022, with lineage to Rococo and Marie Antoinette.
- **Defender:** Kittl's coquette article gives design-specific traits (pastel palettes, lace, vintage type, diary-like imagery) and applies it to beauty and packaging, so it does show up in graphic design.
- **Historian:** The lineage matters: Rococo (missing from the catalog) is the ancestor.
- **Chair's ruling:** Keep it as an **Aesthetic** kind, note its fashion-first origin, and add Rococo as #131.

#### Motion 4: "Biomorphic design is new and calming by nature."
- **Historian:** Biomorphism has mid-century art and architecture roots (Arp, Eames, Saarinen). It is not a fresh graphic-design invention.
- **Prosecutor:** The "reduces stress, boosts cognition" claims I found come from interior-design and biophilic-product vendors, not screen-UI research. Do not transfer them to interfaces.
- **UI Practitioner:** As a screen style it works mainly as backgrounds and hero shapes, where it overlaps with Aurora and Organic Modernism.
- **Chair's ruling:** Keep #92 and add the lineage. **Do not repeat the wellness claims** as facts about UI.

#### Motion 5: "131 styles is a useful catalog, not padding."
- **Prosecutor:** About 30 of the additions are print, merch or illustration looks with little UI relevance. The count inflates apparent coverage.
- **Defender:** You asked for maximum coverage, and print and branding styles still influence UI illustration and marketing pages.
- **Trend Analyst:** Sources warn that flashy styles cycle faster than foundational ones, so a flat list overweights fads.
- **Chair's ruling:** Keep everything, but add **UI relevance tiers** (Section 11b) so readers can filter by usefulness. State plainly that "131" is a naming count, not 131 equally important styles.

#### Unresolved
- I could not verify Kittl's origin dates for most styles from independent sources. They stay attributed to Kittl.
- Kittl's claim that Bento "gained traction in the late 2010s" is not corroborated by the other sources I found, which point to Apple's keynote and product pages.
- Kittl's Bauhaus line ("form over function") still conflicts with the usual "form follows function," so I did not import it.

---

### 13. Sources (new in v2, in addition to v1)

- Graphic style overviews: The Noun Project blog, Wix, ManyPixels, Looka, Webflow (graphic design styles), Magier, Fireart (web design styles)
- Glossaries: We and the Color design-terms lexicon, NN/G visual design glossary
- Aesthetics and 2026 trends: Medium/Design Bootcamp "Aesthetics in the AI era", aigoodies (Beehiiv), Aesthetics Wiki (Frutiger Aero), Userology (neo-skeuomorphism), MockFlow (2026 UI trends), Tenet, Bookmarkify
- Wikipedia "List of internet aesthetics" was seen but **not relied on** (flagged as nominated for deletion)
- **Kittl Blog, "Detailed visual guide: 60+ Graphic design styles, names & descriptions"** (kittl.com/blogs/design-styles-name-stl/), used for Category K and cross-checks
- **v4 additions:** Kittl sub-articles on biomorphic design, coquette, future medieval design and naive design; It's Nice That (Elizabeth Goodspeed on Future Medieval, Aug 2024); Bettina Tan on biomorphism (Medium); acubi.blog, vibesabi and Brewtiful on coquette origins; Zeka Design on modern medieval; biophilic-design vendor blogs (used only to flag claims not to transfer to UI)
- Historical movements (Bauhaus, De Stijl, Constructivism, Art Nouveau, Mid-Century Modern, Solarpunk, Cottagecore, Dark Academia, Corporate Memphis): drawn mainly from background knowledge; verify before citing publicly.

---

## 5. Deep dives and lineage

### 1. Lineage map

```
Bauhaus (1919)
  └─ Swiss / International Typographic Style (1950s–60s)
        ├─ Flat Design ─┬─ Flat 2.0 ── Material Design ── Material 3 ── M3 Expressive
        │               └─ Minimalism ── Editorial Minimal
        └─ Grid systems ── Bento Grid (layout layer)

Skeuomorphism (early GUIs → iOS pre-7)
  ├─ + Flat ──────────── Neumorphism ──► Claymorphism
  └─ + Frosted UI ────── Glassmorphism ─► Liquid Glass

Brutalist architecture (1950s) ─► Web Brutalism (~2014) ─► Anti-design
                                        └─ + Pop/Memphis color + Flat ─► Neo-Brutalism (2020s)
                                        └─ + Swiss grid ─────────────► Minimal Brutalism

Memphis (1980s) ─┐
Y2K / Cyber ─────┼─► Retro-futurism family (Vaporwave, Synthwave, Cyberpunk, Acid Graphics)
Rave/acid posters┘

Mesh gradients ─► Aurora UI (backdrop treatment, often paired with Glass)
```

---

### 2. Foundations: the root movements

These are the parents that most modern UI styles descend from.

#### Bauhaus (1919, Germany)
- **Idea:** function over ornament; unify art, craft, and industry.
- **Legacy in UI:** whitespace, reduced ornament, geometric type, "form follows function."

#### Swiss / International Typographic Style (1950s–60s)
- **Idea:** clarity, objectivity, and grids; design as problem-solving, not personal expression. Grew from Bauhaus rationality plus broader modernism, with De Stijl and Russian Constructivism as influences.
- **Key traits:** strict grids, sans-serif type, asymmetric balance, generous whitespace.
- **Legacy in UI:** widely credited as the strongest influence on flat design, and the modular thinking behind web grid systems like the 12-column layout.
- **Counter-reaction:** Wolfgang Weingart and the New Wave pushed back in the 1970s, reintroducing expressive, rule-breaking typography. That impulse echoes in today's anti-design and expressive type.

#### Brutalist architecture (1950s)
- **Idea:** "béton brut," meaning raw concrete. Structure and materials shown honestly, no decoration.
- **Legacy in UI:** the *attitude* (exposed structure, rejecting polish), not the look.

#### Memphis Design (1980s, Italy)
- **Idea:** bold shapes, clashing colors, squiggles, playful rule-breaking.
- **Legacy in UI:** the palette and shape-language behind Neo-Brutalism and Maximalism.

---

### 3. UI eras: realism → flat → expressive

#### Skeuomorphism
**Formula:** `Real-world objects + Digital interface = Skeuomorphism`
- **Look:** digital elements imitate physical counterparts: leather, wood, glossy buttons, notepad textures.
- **Why it existed:** it made early GUIs intuitive by bridging physical and digital.
- **Era:** dominant from the early GUI days through the early 2010s (Apple's pre-iOS 7 look is the classic example).
- **Today:** niche, but resurging in AR/VR, nostalgic apps, and educational interfaces.

#### Flat Design
**Formula:** `Swiss Style + Minimalism − Skeuomorphic detail = Flat Design`
- **Look:** 2D shapes, bold solid colors, no shadows or decorative effects.
- **Why it won:** speed, consistency, scalability, and it read as a reaction against skeuomorphism's clutter. iOS 7 was a major turning point.
- **Weakness:** buttons don't always look pressable.
- **Flat 2.0:** the fix, adding subtle shadows or color variation to signal interactivity.

#### Material Design
**Formula:** `Flat Design + Layered "paper" physics + Motion = Material Design`
- **Look:** surfaces with elevation, edges, shadows, meaningful motion.
- **Timeline:** launched by Google in 2014; **Material You / M3** in 2021; **Material 3 Expressive** in 2025.
- **M3 Expressive:** bolder, more emotional. Variable fonts, expressive shape and motion, and stronger brand personality.

#### Trend context (2026)
Sources describe a split: Apple leaning toward quiet, glass-like restraint while Google leans toward bold, springy expression.

---

### 4. Depth & material styles

#### Glassmorphism
**Formula:** `Frosted UI (Aqua/Aero) + Flat/Material = Glassmorphism`
- **Look:** translucent panels, background blur, thin light border, soft shadow, layered over a colorful backdrop.
- **Origin:** term credited to Michał Malewicz; popularized by Apple's macOS Big Sur (2020). Ancestors: Windows Aero, Apple's frosted sidebars, iOS 7 blur.
- **Strengths:** creates a clear layer hierarchy; feels premium.
- **Risks:** text contrast drops over bright or busy backgrounds; blur costs GPU on weaker devices.
- **2026 status:** not dead, but its role shrank to accents. Use it selectively (sidebars, title bars, hero cards), not everywhere.

#### Liquid Glass
**Formula:** `Glassmorphism + Real-time optics (refraction) = Liquid Glass`
- **Look:** translucent surfaces that bend and refract content behind them, with highlights that respond to motion and lighting.
- **Origin:** Apple, announced at WWDC 2025 (iOS/iPadOS/macOS 26).
- **Reception:** praised as striking, criticized for legibility and contrast issues.
- **Best for:** Apple-platform native apps. On the web, treat it as glassmorphism with extra polish.

#### Neumorphism (Soft UI)
**Formula:** `Skeuomorphism + Flat Design = Neumorphism`
- **Look:** the element is the *same color as its background*, "extruded" via a light shadow on one side and a dark shadow on the other. Monochrome or pastel, low contrast.
- **Origin:** emerged around 2019 ("new skeuomorphism").
- **Problem:** low contrast makes affordances unclear. It fails accessibility checks easily.
- **2026 status:** declining; survives as a *texture* inside larger systems, or as dials/toggles in single-layer layouts.

#### Claymorphism
**Formula:** `Neumorphism's dual shadows + 3D toy/clay form + Saturated pastels = Claymorphism`
- **Look:** puffy, heavily rounded, "inflated" objects with inner shadows, inner highlights, and a drop shadow. Distinct colored fills.
- **Key difference from Neumorphism:** clay objects *pop off* the page in their own color; neumorphic objects blend into the background.
- **Best for:** playful products (kids, wellness, onboarding illustration).
- **Note:** some 2026 sources describe modern neumorphism drifting toward a "claymorphic" hybrid, so definitions are blurring. ⚠️

---

### 5. Raw & bold styles

#### Web Brutalism
**Formula:** `Brutalist architecture attitude + Raw HTML = Web Brutalism`
- **Look:** default fonts, exposed structure, stark contrast, deliberately unpolished layouts, minimal imagery.
- **Origin:** the term was adopted for the web around 2014, largely via Pascal Deville's *Brutalist Websites* archive. Craigslist is often cited as an accidental early example.
- **Spirit:** youthful rebellion against soft, corporate flat and material design.

#### Anti-design
**Formula:** `Brutalism + Deliberate disorientation = Anti-design`
- **Distinction (Nielsen Norman Group):** brutalism strips things *raw*; anti-design deliberately makes things ugly, disorienting, or complex (harsh colors, odd cursors, distracting animation).
- **Risk:** "raw" can slide into "careless," causing real UX problems.

#### Neo-Brutalism (Neubrutalism)
**Formula:** `Web Brutalism + Pop/Memphis color + Flat UI = Neo-Brutalism`
- **Look:**
  - Thick black borders (~2–5px)
  - Hard offset shadows with **zero blur** (e.g. `6px 6px 0 #000`)
  - Flat, saturated single-color fills (yellow, hot pink, lime, cyan)
  - Small radius (0–8px; beyond ~12px it reads as generic "playful startup")
  - Big, bold type; buttons still look like buttons
- **How it differs from web brutalism:** it turns rebellious energy into a *repeatable, commercially usable design-system grammar*.
- **Real examples:**
  - **Feastables:** hard-offset shadows confirmed in live CSS.
  - **neobrutalism.dev / RetroUI:** component libraries built for the style.
  - **Gumroad:** its 2021 rebrand (pink, black borders, offset-shadow buttons) is the style's famous origin story, but a September 2026 CSS audit found no box shadows on its current homepage. Treat as a *historical pioneer*, not a confirmed current example. ⚠️
  - **Lemon Squeezy, Figma community UI kits:** cited in trend coverage.
- **Accessibility:** typical pairings score very high contrast (e.g. black on hot pink ≈ 7.9:1; black on white 21:1).

#### Minimal Brutalism
**Formula:** `Web Brutalism + Swiss/International grid = Minimal Brutalism`
- **Look:** strict or deliberately asymmetric grid, hairline or thick rules, monospace or stark grotesque type, no shadows, no radius, one accent color.
- **Where it lives:** portfolio builders (e.g. Cargo, Format) and independent studio sites. Chosen so "the site doesn't outshine the work." ⚠️ (label is informal, not a formal movement)

---

### 6. Color & atmosphere

#### Aurora UI / Mesh Gradient
**Formula:** `Mesh gradient + Dark base + Soft glow = Aurora UI`
- **Look:** large blurred, multi-point color fields (like northern lights) behind calm content zones. Sometimes slowly animated.
- **Origin:** ⚠️ "Aurora UI" is a descriptive label, not a documented movement with one origin. Tooling for multi-point gradients matured around 2017, and AI/SaaS branding adopted it heavily from the early 2020s.
- **Layout rule:** anchor content in calm solid or lightly translucent zones while one large aurora field sets the hero or transition.
- **Seen on:** the gradient look associated with Stripe, Linear, and Vercel; countless AI-product landing pages.
- **Risk:** it has become shorthand for "AI product" and can feel generic.
- **Vs. Glassmorphism:** glass is a *surface* treatment; aurora is a *backdrop* treatment. They pair well.

#### Dopamine Color
- **Look:** bold, saturated, high-energy palettes; often one charged accent against a calm background.
- **Driver:** crossed over from "dopamine dressing" in fashion; also fed by Y2K nostalgia.
- **Tip:** a single accent works even for serious brands.

#### Dark Mode
- Treated in 2026 trend lists as a default expectation rather than an option. Pairs naturally with Aurora, Cyberpunk, and Glass styles.

---

### 7. Retro & nostalgic styles

> Trend sources note that flashier styles here (Y2K, vaporwave, chrome) cycle faster than foundational styles like flat design or grids. Use them as accents, not as your whole identity.

#### Y2K Futurism
**Formula:** `Late-90s tech optimism + Early CGI + Glossy/metallic = Y2K`
- **Look:** shiny, liquid-like metallic textures, blobby shapes ("blobitecture"), candy-bright synthetic palettes, clean vector icons.
- **Note:** the term "Y2K aesthetic" was coined in 2016 (Evan Collins); the look was later succeeded by Frutiger Aero in the mid-to-late 2000s.

#### Vaporwave
- **Look:** pink-purple gradients, glitch art, 80s/90s mall and computer iconography, pixel art, grids.
- **Vibe:** lighthearted, melancholic, absurdist. A branch of retro-futurism.

#### Synthwave
- Cyberpunk's music-video cousin: sunset gradients, grid horizons, neon.

#### Cyberpunk
- **Look:** neon on dark, glitch effects, gritty digital feel, dystopian tech mood.

#### Retro-futurism (umbrella)
- How the past imagined the future. Cyberpunk and vaporwave are branches; sites often blend both. Expect neon accents, chrome textures, pixel art, sci-fi-inspired gradients.

#### Acid Graphics / Cybercore ⚠️
**Formula:** `Y2K/Cyber + Rave-poster culture + Brutalist type = Acid Graphics`
- **Look:** distorted or chrome type, neon on black, glitch, overlapping chaos.
- **Note:** an informal, loosely bounded family; sources are thin and the boundary with cyberpunk is fuzzy.
- **Use:** fashion, music, events, experimental portfolios. Poor fit where readability is critical.

#### Lo-fi Pixel / Dither
- Turns old-tech limits (big pixels, limited palettes) into a deliberate style.

#### Heisei Retro
- '90s Japanese tech nostalgia; a niche 2026 trend.

#### Memphis (revival)
- 80s Italian design: bold geometric shapes, clashing colors, squiggles. A direct ingredient in Neo-Brutalism and Maximalism.

---

### 8. Layout & typography styles

#### Bento Grid *(a layout layer, not a visual skin)*
**Formula:** `Swiss modular grid + Japanese bento-box compartments = Bento Grid`
- **Look:** a screen divided into rounded blocks of different sizes: one large block for the main idea, smaller blocks for supporting details, even gutters.
- **Popularized by:** Apple keynote and product pages.
- **Why it works:** big cards pull the eye first, small cards fill in the story; lots of info without overload; simple to build with CSS Grid.
- **Best for:** dashboards, feature sections, pricing pages, portfolios.
- **Important:** it can wear any skin (Glass, Clay, Neo-Brutalist). It is a *structure*, not an aesthetic on its own.

#### Editorial Minimal ⚠️
**Formula:** `Swiss Style + Print magazine + Minimalism = Editorial Minimal`
- **Look:** big serif or grotesque headlines, generous leading, ample whitespace, narrow reading measure, restrained palette, full-bleed photography.
- **Vibe:** refined, credible, calm.
- **Best for:** publishing, luxury and lifestyle, storytelling. (Informal label; no single canonical definition.)

#### Minimalism
- Hyper-simplified UI, maximum focus. Foundational and slow-moving; it "barely moves year to year," unlike trend styles.

#### Maximalism
- **Look:** rich color, overlapping visuals, bold fonts, dense compositions.
- **Related:** *minimalist maximalism* blends a simple structure with a few loud elements; *typographic maximalism* makes letters the hero.

#### Expressive / Kinetic Typography
- **Trend:** in 2026, type often *is* the design: oversized headlines, stretched or stacked letters, variable fonts (one family across many weights/widths), high-contrast serifs, serif-plus-monospace pairings.
- **Kinetic type** works best when the motion carries meaning, not decoration.
- **Rule of thumb:** anchor expressive type in the brand's actual voice.

#### Collage / Mixed-Media
- Overlapping cutouts, weird crops, sketchy lines, and messy type. Often used to look deliberately hand-made against a backdrop of AI-polished visuals.

---

### 9. Organic & tactile styles

#### Organic Shapes / Fluid Design
- Smooth curves, blobs, asymmetric layouts. Warm and approachable; fits wellness, sustainability, and creative brands.

#### Biomorphism / Liquid Design
- Shapes inspired by living organisms: cell-like forms, flowing liquids.

#### Tech-Organic Fusion
- Botanical or animal illustration alongside futuristic visuals; generative graphics mimicking wood grain, marble, or foliage.

#### Tactile Texture ("human-made" backlash)
- Grain overlays, paper backgrounds, fabric weaves, scanned elements, noisy gradients.
- **Driver:** a reaction to overly polished, machine-made visuals. Many brands now use AI for raw material, then deliberately roughen it.
- **Good for:** direct-to-consumer brands communicating craftsmanship where the product can't be touched.

---


---

## 6. How to test this resource with real people
Use five students or developers. Five is enough to expose the biggest problems.

| Task | What you measure |
|---|---|
| 1. Show a screenshot and ask them to name the style using this file | Time to find it; did they find the right entry? |
| 2. Ask them to copy a recipe from Part 2 and apply it to their own button | Did it work first try? What did they have to guess? |
| 3. Give a screen brief (e.g. "a student event app") and ask them to pick a style and name one accessibility risk | Quality of the choice; whether they used the risk notes |

Then ask: what was missing, what was confusing, what would you never use? Fix the top three problems and retest with a fresh group.

---

## Sources
Full source lists are inside Part 4 (catalog) and Part 5 (deep dives). Key groups: CSS-behavior and brand audit of neo-brutalism (theplusaddons.com); glass, neumorphism and liquid-glass comparisons (setproduct.com, IxDF, Wikipedia); Swiss, Bauhaus and brutalism history (Wikipedia, 99designs, LogRocket); 2026 trends (Figma, Wavespace, Pixso, Fontfabric); Kittl's design-styles guide and sub-articles; It's Nice That on Future Medieval.
