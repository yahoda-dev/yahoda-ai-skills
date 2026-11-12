---
name: notion-to-tistory
description: Turn Notion-based study notes into a Tistory-ready Korean HTML learning article using the bundled article design. Use when the source is Notion study material; not for web-only market analysis or general trend research.
---

# Notion study notes to Tistory

Create a faithful, readable Tistory learning article from supplied Notion material. This skill is self-contained: use its bundled design files so the user does not need to provide CSS or a template.

Before drafting, read [publishing-guide.md](references/publishing-guide.md), [components.html](references/components.html), [article.css](assets/article.css), and [template.html](assets/template.html).

## Workflow

1. Read the supplied Notion material as a whole before deciding the article order. Reorder sections only when it improves the explanation; keep an already sound sequence.
2. Preserve the source's meaning and distinguish source facts from your own explanation. Do not silently correct a technical claim. If a correction is needed, present the proposed correction and wait for the user's approval before incorporating it.
3. Select only code snippets needed to explain the main concepts. Do not copy every snippet from Notion. Preserve meaningful code, whitespace, and ordering.
4. Draft a Korean article with an introduction and headings that express the material's concepts and flow. Follow the bundled guide's length and component rules.
5. Include 1–5 image placements when a diagram, screenshot, or comparison materially helps. Follow the guide's image sourcing, naming, and insertion-caption rules. Preserve the exact filename and extension when the user supplies an image. The user attaches prepared images to Tistory.
6. Create a unique root class for the article. Replace `{{ROOT_CLASS}}` in the bundled CSS, then put the complete resulting CSS inside the template's `<style>` element. Replace `{{TITLE}}` and `{{BODY}}` with the title and article HTML. Do not link to the CSS file externally: the final article must carry its design with it.
7. Save the final HTML where the user requests. If working in a Tistory project, follow that project's output directory and build workflow when available.

## Boundaries

- Use for Notion-based learning articles. Do not use for web-only market analysis or other research-led article types.
- Keep technical corrections behind explicit user approval.
- Do not force a fixed section count, code count, or image count beyond the stated image range.
