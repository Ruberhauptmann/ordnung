# Template: Design section (UI projects only)

Compose into a governed project's AGENTS.md only when it has a user
interface. The design law of the project: tokens are the only source of
visual decisions. Adapt the block below and verify every claim against the
repository's real token file; an example command or path that does not exist
is a ghost doc.

```markdown
## Design

### Tokens are the law

- All colors, spacing, typography, radii, and shadows come from
  <token file: Tailwind/DaisyUI config, CSS variables, theme>.
- Never hardcode raw values (hex colors, px/rem literals) in components.
  Need a new value? Add a named token with a reason, then use the name.
- Spacing follows the scale the tokens define (typically the 4/8px grid).

### Reuse before create

- Check existing components before building new UI. A sixth button variant is
  slop, not a feature.
- A new component is justified only when nothing existing fits; name the
  existing ones you considered.

### Exemplars

- New <pages/components> match the structure and density of <exemplar file
  or route>. Agents mimic; this is what worth mimicking looks like here.

### States and interaction

- Every interactive element has hover, focus-visible, active, and disabled
  states. A missing focus state is a defect, not a style choice.
- Transitions are subtle and consistent; motion values come from tokens.

### Accessibility floor

- Semantic HTML first: a real button, not a clickable div. Contrast meets
  WCAG AA. Visible focus. Alt text on new images. Hit targets >= 44px.
- No decorative gradients, glows, or emoji-as-icons unless the task asks.

### Principles

- <3-5 lines, each with its rejected alternative, e.g. "Flat surfaces;
  shadows only on overlays; no skeuomorphism here.">
```

