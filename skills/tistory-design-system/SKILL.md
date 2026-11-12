---
name: tistory-design-system
description: Apply or revise the bundled Tistory article design, including its CSS and HTML examples. Use when creating a styled Tistory article or when the user names an existing HTML post for a design update; preserve article content and leave unrequested posts untouched.
---

# Tistory design system

This skill carries its own CSS and design references. Users do not need an existing stylesheet or template. Read [design-guide.md](references/design-guide.md), [components.html](references/components.html), and [article.css](assets/article.css) before making a design change.

## Apply the bundled design to a named post

- Change only the named post's embedded design styles unless the user explicitly requests content or markup changes. Preserve all article text, section order, code, links, and image-placement descriptions.
- Scope selectors to the article's root class so styles do not leak into the surrounding Tistory page.
- Replace `{{ROOT_CLASS}}` in the bundled CSS with the post's root class. Keep the CSS inline in the post's `<style>` element so the resulting HTML does not depend on an external stylesheet.
- Do not update other existing posts unless the user names them or asks for a broader migration.

## Revise the design

- Treat `assets/article.css` as the source of the skill's shared visual rules. Update `references/design-guide.md` and `references/components.html` when their rules or examples become stale.
- Keep CSS, guide, and examples consistent. Preserve root-class scoping and standalone HTML behavior.
- Apply approved design changes to newly generated articles by default. Leave existing posts unchanged unless the user requests their update.
- Preserve semantic distinctions between the table of contents, emphasis boxes, quotations, and image captions. Do not reintroduce a dashed image wireframe unless the user changes that requirement.

## Scope

This skill covers applying and maintaining visual design. It does not rewrite article content or decide whether source facts are technically correct. Ask for a preference only if a requested visual change leaves a material choice unresolved.
