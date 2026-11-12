# Tistory article design guide

This guide defines the design bundled with this skill. `../assets/article.css` is the source of truth for exact CSS values; `components.html` shows the supported markup patterns.

## Global style

- Maximum content width: 720px.
- White background and charcoal body text (`#18181b`). Use a system Korean sans-serif stack that includes Pretendard when available.
- Desktop body text: 16.5px with 1.75 line height. At 600px and below: 15px.
- Body letter spacing: `-0.015em`; headings may use the tighter setting defined in CSS.
- Use blue `#2563eb` as the single accent color. Keep neutrals in heading, table, and divider styling.
- Keep every selector scoped under the article root class. The finished HTML should work without an external stylesheet.

## Component distinctions

- `.toc`: minimal index between thin 1px top and bottom rules. No background and no left border.
- `.note`: white emphasis surface with charcoal text, a thin neutral border, and modest rounded corners. Use the blue accent sparingly for key labels.
- `.image-slot`: visible centered caption-style image placement. No dashed border, card background, or wireframe treatment.
- `blockquote`: retain quotation semantics; do not make it indistinguishable from `.note`.
- `.step` and `.step-label`: use the restrained divider and accent treatment shown in the CSS and component example.

## Applying the CSS

For standalone Tistory HTML, substitute a unique class for `{{ROOT_CLASS}}` and embed the complete stylesheet in a `<style>` block. Do not emit a link to `assets/article.css` as the only style reference.

Existing posts are not migrated automatically. Apply the design only to posts named by the user.
