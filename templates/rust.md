# Template: Rust

## Language section: Rust

Commands:

- Format: `cargo fmt --check`
- Lint: `cargo clippy --workspace --all-targets -- -D warnings`
- Test: `cargo test`

Style:

- Public API carries doc comments, with at least one runnable example.
- `unwrap`/`expect` only next to a comment stating the invariant; use `thiserror`
  for library errors, not stringly-typed errors.
- `Arc<Mutex<_>>` is a design smell; if you reach for it, say why in a comment.
- Derive only what the type needs.

Structure:

- Modules by feature; keep `lib.rs` and `main.rs` a table of contents.
- Unit tests inline in `mod tests`; integration tests in `tests/`.

