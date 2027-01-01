# Template: TypeScript / JavaScript

## Language section: TypeScript / JavaScript

Commands (match the project's runner: npm / pnpm / bun):

- Build: `npm run build`
- Test: `npm test`
- Lint / format: per the project's configured tooling

Style:

- `strict: true`; no `any` (use `unknown` and narrow).
- Prefer `const` and immutability by default.
- Functional patterns preferred; a class needs state to justify itself.
- Follow the project's quote and semicolon config; never mix.

Structure:

- One module or component per file; colocate tests as `*.test.ts` next to source.
- No re-export barrels deeper than one level.

