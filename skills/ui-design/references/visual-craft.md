# Visual Craft & Aesthetic Direction

Use this reference alongside [layout-patterns.md](layout-patterns.md) so every
UI proposal pairs a clear spatial structure with intentional visual craft—never
generic boxed templates.

## Aesthetic Archetypes (Pick One Explicit Tone)

| Archetype | Visual Signature | Best For |
| --- | --- | --- |
| **Precision Tooling** (e.g., Linear, Raycast) | Crisp neutral canvas, hairline borders (`1px` low-opacity), tight typographic hierarchy, `tabular-nums`, muted chrome with 1 sharp accent | High-frequency workflows, developer/ops tools, keyboards-first workspaces |
| **Editorial / Content-First** (e.g., Notion, Medium, Apple) | Generous whitespace, borderless grouping via background shifts and alignment, expressive display-to-body scale, warm or pure paper canvas | Reading, writing, onboarding, marketing/landing, focused single-item views |
| **Calm Consumer / Soft Utility** | Soft tonal surfaces, subtle elevation instead of harsh lines, friendly proportions, generous touch/click breathing room | Personal productivity, consumer apps, settings, light dashboards |
| **Dense Operational** | Compact row rhythm, subtle zebra or hairline dividers, high signal-to-noise ratio, status encoded via restrained semantic pills/dots | Monitoring, triage queues, multi-column financial/data comparison |

## Core Visual Craft Rules

1. **Typography carries 70% of hierarchy:**
   - Establish at least 3 distinct levels: Display/Page Title (strong weight/size), Primary Content/Value (crisp contrast), Metadata/Secondary (smaller + muted opacity/color).
   - Use `tabular-nums` for metrics, timestamps, prices, and table columns.
   - Constrain prose/form reading width (e.g. `55ch–70ch`) even on wide screens.
2. **Spacing and surface over borders:**
   - Group related items with **proximity and whitespace first**, subtle surface tone shifts (`bg-subtle` vs `bg-canvas`) second, and `1px` borders last.
   - Never nest bordered cards inside bordered cards inside bordered cards.
3. **Color & accent discipline:**
   - Build on a neutral ladder (canvas, elevated surface, subtle surface, primary text, muted text, hairline border).
   - Reserve **one primary accent** for the main action and active focus; keep semantic colors (success/warn/error) desaturated and purposeful, not decorative.
4. **Focal-flow sketches instead of rigid ASCII boxes:**
   - When sketching options in chat, show **visual weight, reading order, and whitespace** using indentation, headings, and minimal markers rather than drawing `+---+` boxes around every section.

## Anti-Slop Checklist (Reject Before Presenting)

- [ ] **No "boxed-everything" syndrome:** Remove redundant card borders, heavy drop shadows, and unnecessary dividers.
- [ ] **No flat hierarchy:** Primary metric/title and secondary metadata must not share the same size, weight, and color.
- [ ] **No equal-emphasis button soup:** At most one filled primary CTA per focal region; demote secondary actions to ghost/text/outline.
- [ ] **No generic AI tropes:** Avoid unrequested purple/neon gradients, decorative glow effects, meaningless icon-in-every-pill clutter, and forced 3-column equal-height card grids.
- [ ] **No DB-column-order forms:** Group fields by human decision order, not schema order.

## Visual Spec Minimum (For Step 3 Delivery)

When delivering the refined UI & Visual Spec (or static preview), explicitly state:
- **Tone & Palette:** Canvas, surface, text-primary/muted, hairline, primary accent.
- **Type Scale & Rhythm:** Page title, section header, body, caption/meta, numeric style.
- **Surface & Spacing Rules:** Base spacing unit, container padding, border/shadow policy, max reading width.
- **Interactive & Edge States:** Hover/focus/active cues, empty/loading/error/overflow treatment.
