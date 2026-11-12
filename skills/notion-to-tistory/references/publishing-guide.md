# Publishing guide

This guide accompanies the `notion-study-to-tistory` skill. Use it with the CSS, template, and component example in this same skill directory.

## Article structure and length

- Produce a final HTML article between 3,000 and 5,000 characters.
- Begin the body with an introduction. Use headings to clarify the source's ideas and learning flow. A table of contents is optional; when useful, put one after the introduction.
- Reorder the Notion source only when the explanation benefits. Do not change a sound original sequence just for variety.
- Use paragraphs, short lists, quotations, and the bundled `.note`, `.step`, `.table-wrap`, and `.image-slot` components only where they help. Do not force every idea into a component.
- Keep long code blocks and tables outside lists. Escape HTML-sensitive characters in code and preserve intentional whitespace and line order.

## Technical fidelity

- Read all supplied notes before drafting and preserve their meaning.
- Do not silently change technical claims. Present a correction proposal and wait for the user's approval before changing the article.
- Include only code needed to teach the relevant concept; avoid copying all source snippets.

## Images

- Use 1–5 images or image placements per article.
- Prefer relevant downloadable web images when appropriate. If unavailable, use the image-generation options available to the user and workflow.
- Store prepared image files under `resource/` when working in the original project, with the requested article-based filename pattern. Do not rename a user-provided image.
- Put an HTML comment immediately before each placement that explains the image's subject, content, and purpose. Keep a visible `.image-slot` caption in the HTML so the user knows what to attach. The user performs the Tistory upload.

## Bundled visual rules

- Use `assets/article.css` and `assets/template.html`; the final HTML must include the CSS inline in its `<style>` element.
- The design uses a 720px maximum content width, white background, charcoal text, 16.5px desktop text, 1.75 line height, and `-0.015em` letter spacing; use 15px text below 600px.
- The table of contents has only thin top and bottom separators, with no background or left rule.
- Emphasis boxes use white background, charcoal text, a thin neutral border, and blue `#2563eb` as the single accent.
- Image insertion notices use a centered caption treatment with no dashed border or wireframe background.
- The CSS is namespaced to the article root class. Replace `{{ROOT_CLASS}}` consistently before putting it in the final HTML.
