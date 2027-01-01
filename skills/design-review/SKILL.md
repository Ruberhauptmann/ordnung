---
name: design-review
description: Review UI changes for design drift. Token discipline (no raw hex or px literals), complete interaction states, spacing and typography on scale, reuse before create, accessibility floor, and consistency with the project's exemplars. Reports findings; never auto-fixes.
user-invocable: true
allowed-tools:
  - bash
  - read_file
  - glob
  - grep
---

# Design review

Review UI changes against the project's design section (composed from
templates/design.md). The system enforces the floor; aesthetic judgment
stays with the human reviewing the rendered result.

## Procedure

1. Get the diff (working tree, or against the task's base branch) and
   restrict to UI surfaces: markup, styles, component code.
2. **Token discipline**: grep the changed files for raw literals: hex colors,
   `rgb()`/`rgba()`/`hsl()` values, px/rem literals outside the token file.
   Every hit is a finding; name the token that should have been used.
3. **States**: for every new or changed interactive element (links, buttons,
   inputs, custom controls) check hover, focus-visible, active, disabled.
   A missing focus state is a defect. Flag missing disabled states where the
   element can be disabled.
4. **Scale adherence**: spacing, radii, and font sizes on the project's
   scale. Flag one-off values even when they are not raw literals: an
   unusual repeated 17px is drift too.
5. **Reuse**: does the diff introduce a component or class duplicating an
   existing one (yet another button, another card)? Name the existing one.
6. **Accessibility floor**: contrast where feasible to compute, visible
   focus, semantic elements for interactions, alt text on new images.
7. **Exemplars**: where possible, render before/after screenshots and compare
   against the project's exemplar: structure and density should match.
8. Report findings grouped by category, each with the minimal fix. Stop;
   do not auto-fix. Present alongside the self-review output for the diff.

