# The 131-Style UI & Design Catalog (v4, 2026)

Companion to `ui-design-styles-guide.md` (v1). v1 has the deep dives, lineage map, and CSS recipes for the core styles. **This file widens coverage to 131 styles** across 11 categories, adds confidence tags, and records review passes. v3 merged in the Kittl "design styles name" guide (Section 10b); **v4 follows Kittl's sub-articles, adds a structured debate (Section 12b), a style-"kind" taxonomy, and UI-relevance tiers (Section 11b).**

---

## 0. Read this first: method and honesty notes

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

## 1. Category A: Foundations & historical movements (1–10)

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

## 2. Category B: UI eras & design systems (11–20)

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

## 3. Category C: Depth & material (21–30)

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

## 4. Category D: Raw, anti-polish & OS-native (31–40)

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

## 5. Category E: Retro, nostalgia & futurism (41–50)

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

## 6. Category F: Color-led styles (51–60)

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

## 7. Category G: Layout & structure (61–70)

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

## 8. Category H: Typography-led (71–80)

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

## 9. Category I: Illustration & imagery (81–90)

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

## 10. Category J: Organic, cultural & mood (91–100)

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

## 10b. Category K: Ornament, historical decoration & illustrated subcultures (101–131)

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

## 11. Cross-cutting guides

### Style confusions to avoid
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

### Accessibility risk by family
| Family | Risk | Note |
|---|---|---|
| Glass, Liquid Glass, Glowmorphism | High | Text over variable backgrounds; provide solid fallback |
| Neumorphism | High | Low-contrast boundaries and states |
| Aurora, Mesh gradients, Holographic | Medium | Keep text on calm, solid zones |
| Acid, Cyberpunk, Neon on dark | Medium–High | Glare, flashing, distorted type |
| Kinetic type, Scrollytelling | Medium | Honor `prefers-reduced-motion` |
| Neo-Brutalism, Flat, Editorial | Low | Naturally high contrast; check focus states |

### Quick chooser
- **Readability first:** Swiss, Flat, Editorial Minimal, Neo-Brutalism
- **Premium / AI mood:** Aurora + solid content zones, Liquid Glass (Apple)
- **Playful:** Claymorphism, Neo-Brutalism, Kawaii, Memphis
- **Stand out from templates:** Neo-Brutalism, Minimal Brutalism, Collage, Grain/Riso
- **Lots of information:** Bento, Modular Grid, Flat/Material
- **Luxury / heritage feel:** Art Deco, Neoclassical, Victorian, Filigree, Luxury Typography (use ornament as accents around a clean core)
- **Handmade / human voice:** Naive, Doodle, Risograph, Punk Grunge, Collage
- **Story-driven fantasy:** Steampunk, Romantasy, Future Medieval, Mystical Western
- **Nostalgia accent (use sparingly):** Y2K, Vaporwave, Frutiger Aero, Pixel

### Interaction paradigms (not counted as styles)
Agentic UX, generative/adaptive interfaces, multimodal interaction, graphical-first controls, accessibility-first design, purposeful motion, spatial interfaces. These shape *how* interfaces behave and pair with any visual style above.

---

## 11b. Structure fixes from the v4 debate

### "Kind" taxonomy (what type of thing is each entry?)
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

### UI relevance tiers (how useful for screens?)
| Tier | Meaning | Which entries |
|---|---|---|
| **High** | Directly usable in app/web UI | Categories B, C, G; #6, #31–38, #51–58, #71–77, #91, #100; Bento, Aurora |
| **Medium** | Usable as accents, illustration, branding around UI | Categories A (other than #6), E, F (rest), H (rest), I, J (rest); #101 Cybercore, #127 Luxury Typography, #128 Type-Collage, #130 3×3 Grid |
| **Low** | Mainly print, packaging, merch, or illustration | Most of Category K (#102–126, #129, #131) |

---

## 12. Council review log (simulated)

**Format:** one model, five reviewer roles, three candidate structures. Not independent judges.

### Candidate structures considered
| Candidate | Description | Verdict |
|---|---|---|
| A. Chronological timeline | Styles ordered by era | Good for history, poor for choosing a style. Kept only as v1's lineage map |
| **B. Functional catalog (chosen)** | 10 categories by what the style *does* (depth, color, layout, type…) | Easiest to scan and pick from; separates layouts from skins |
| C. By industry | Styles listed per sector | Too many duplicates; brand claims hard to verify |

### Reviewer findings and fixes applied
| Role | Finding | Fix applied |
|---|---|---|
| **Skeptic / fact-checker** | Many "aesthetics" come from wiki-style or trend-blog sources; one aggregated list is even nominated for deletion | Added 🟢/🟡/🔴 confidence tags; flagged thin entries; avoided brand claims I couldn't source |
| **Design historian** | Neo-Brutalism must not be credited straight to Bauhaus; Y2K and Frutiger Aero are different eras | Kept lineage as Brutalist architecture → Web Brutalism → Neo-Brutalism; separated Y2K from Frutiger Aero (~2004–2013) |
| **Accessibility advocate** | Glass, Neumorphism and neon families need explicit risk notes | Added the accessibility risk table |
| **Front-end engineer** | Bento, cards, grids are layout patterns, not skins; agentic/generative UI isn't a visual style | Moved layouts into their own category with a warning; listed interaction paradigms separately |
| **Editor** | Duplicates (pixel art vs lo-fi pixel; duotone appearing twice) inflate the count | Removed duplicates, merged overlaps, kept notes on remaining overlaps |

### Addendum: v3 review of the Kittl merge (same simulated format)
| Role | Finding | Fix applied |
|---|---|---|
| **Skeptic** | Kittl is vendor content; the title claims "60+" but the TOC lists 49; some terms are self-coined | Reported the real count; tagged Kittl-coined terms 🔴; kept all Kittl date claims attributed ("per Kittl") |
| **Historian** | Kittl's Bauhaus line reads "form over function", which inverts the movement's usual "form follows function" | Kept this catalog's own Bauhaus entry (function over ornament) and did not import the phrase |
| **Editor** | ~19 Kittl styles duplicate existing entries | Merged instead of re-adding; split only where definitions genuinely differ (Cybercore, Gothic) |
| **Engineer** | Many Kittl styles are print/branding looks with little UI relevance | Kept them (you asked for maximum coverage) but noted best-use cases; UI-relevant ones (Aurora, Bento, Biomorphic) stay in earlier categories |

### Known weaknesses the council could not resolve
- Roughly a third of entries (🟡/🔴) rest on informal trend writing, not scholarly history.
- Some catalog items are near-synonyms (Retro-futurism / Synthwave / Cyberpunk); the "100" count is partly a naming choice.
- I did not verify live brand implementations for the new 60 entries. v1 verified a few for the core styles only.

---

## 12b. Debate transcript (v4, simulated)

**Format:** six roles argued five motions, using the sources gathered (including Kittl's own sub-articles on biomorphic, coquette, future medieval and naive design). It is one model playing all six roles, so the arguments are only as good as the evidence I could find. Its value is forcing each claim to face an objection.

**Roles:** *Prosecutor* (attacks Kittl's claims), *Defender* (argues for Kittl and for broad coverage), *Historian*, *UI Practitioner*, *Trend Analyst*, *Chair* (rules on each motion).

### Motion 1: "Everything on Kittl's list is a design *style*."
- **Prosecutor:** Pointillism is a technique, Coquette started as a fashion aesthetic, the 3×3 grid is a layout, and Kittl says it coined "Mystical Western" and "3×3 grid" itself. One flat list hides those differences.
- **Defender:** Kittl's stated goal is naming looks so people can search Pinterest and Dribbble. For that purpose, aesthetics and techniques belong on the list.
- **UI Practitioner:** For product design, mixing layouts and skins in one list causes real mistakes, such as picking "Bento" as if it excluded "Glass."
- **Chair's ruling:** Both are right. Keep the entries, but add a **Kind** taxonomy (Section 11b) so movements, techniques, layouts and aesthetics stay distinguishable.

### Motion 2: "Future Medieval is a 2026 trend."
- **Trend Analyst:** Kittl's article says it is "taking over 2026." But It's Nice That ran a column on it in August 2024, so the label predates Kittl's framing by about two years.
- **Defender:** Kittl does cite a broader 2026 shift toward anti-AI, tactile, human-crafted design, and other 2026 sources connect blackletter and heraldry to that mood.
- **Historian:** The medieval and Gothic Revival roots are much older; the digital remix is what's new.
- **Chair's ruling:** Upgrade from 🔴 to 🟡, cite the 2024 coverage, and describe it as a **continuing trend**, not a 2026 debut.

### Motion 3: "Coquette is a graphic design style."
- **Prosecutor:** Every non-Kittl source I found treats it as a fashion aesthetic. Sources place its popularity around TikTok in 2022, with lineage to Rococo and Marie Antoinette.
- **Defender:** Kittl's coquette article gives design-specific traits (pastel palettes, lace, vintage type, diary-like imagery) and applies it to beauty and packaging, so it does show up in graphic design.
- **Historian:** The lineage matters: Rococo (missing from the catalog) is the ancestor.
- **Chair's ruling:** Keep it as an **Aesthetic** kind, note its fashion-first origin, and add Rococo as #131.

### Motion 4: "Biomorphic design is new and calming by nature."
- **Historian:** Biomorphism has mid-century art and architecture roots (Arp, Eames, Saarinen). It is not a fresh graphic-design invention.
- **Prosecutor:** The "reduces stress, boosts cognition" claims I found come from interior-design and biophilic-product vendors, not screen-UI research. Do not transfer them to interfaces.
- **UI Practitioner:** As a screen style it works mainly as backgrounds and hero shapes, where it overlaps with Aurora and Organic Modernism.
- **Chair's ruling:** Keep #92 and add the lineage. **Do not repeat the wellness claims** as facts about UI.

### Motion 5: "131 styles is a useful catalog, not padding."
- **Prosecutor:** About 30 of the additions are print, merch or illustration looks with little UI relevance. The count inflates apparent coverage.
- **Defender:** You asked for maximum coverage, and print and branding styles still influence UI illustration and marketing pages.
- **Trend Analyst:** Sources warn that flashy styles cycle faster than foundational ones, so a flat list overweights fads.
- **Chair's ruling:** Keep everything, but add **UI relevance tiers** (Section 11b) so readers can filter by usefulness. State plainly that "131" is a naming count, not 131 equally important styles.

### Unresolved
- I could not verify Kittl's origin dates for most styles from independent sources. They stay attributed to Kittl.
- Kittl's claim that Bento "gained traction in the late 2010s" is not corroborated by the other sources I found, which point to Apple's keynote and product pages.
- Kittl's Bauhaus line ("form over function") still conflicts with the usual "form follows function," so I did not import it.

---

## 13. Sources (new in v2, in addition to v1)

- Graphic style overviews: The Noun Project blog, Wix, ManyPixels, Looka, Webflow (graphic design styles), Magier, Fireart (web design styles)
- Glossaries: We and the Color design-terms lexicon, NN/G visual design glossary
- Aesthetics and 2026 trends: Medium/Design Bootcamp "Aesthetics in the AI era", aigoodies (Beehiiv), Aesthetics Wiki (Frutiger Aero), Userology (neo-skeuomorphism), MockFlow (2026 UI trends), Tenet, Bookmarkify
- Wikipedia "List of internet aesthetics" was seen but **not relied on** (flagged as nominated for deletion)
- **Kittl Blog, "Detailed visual guide: 60+ Graphic design styles, names & descriptions"** (kittl.com/blogs/design-styles-name-stl/), used for Category K and cross-checks
- **v4 additions:** Kittl sub-articles on biomorphic design, coquette, future medieval design and naive design; It's Nice That (Elizabeth Goodspeed on Future Medieval, Aug 2024); Bettina Tan on biomorphism (Medium); acubi.blog, vibesabi and Brewtiful on coquette origins; Zeka Design on modern medieval; biophilic-design vendor blogs (used only to flag claims not to transfer to UI)
- Historical movements (Bauhaus, De Stijl, Constructivism, Art Nouveau, Mid-Century Modern, Solarpunk, Cottagecore, Dark Academia, Corporate Memphis): drawn mainly from background knowledge; verify before citing publicly.
