---
name: create-blog-post
description: 지정한 마크다운(.md) 파일을 독자가 끝까지 자연스럽게 읽을 수 있는 한국어 블로그 게시용 마크다운으로 재구성하는 스킬. pull-notion-content 결과물이나 조사 메모를 바탕으로 글의 흐름·문체·시각 리듬을 다듬고, 기술 오류 수정 및 웹 보충 자료에 대해 사용자 승인을 받아 반영한다.
---

# Create Blog Post

Read `AGENTS.md` and `INDEX.md` when present and follow applicable project instructions. If either is absent, use the defaults stated in this skill, including `source/<주제>-post.md` for output and `resource/<html파일명>/` for images; create output directories as needed. Require the source path and enough information to determine output names, post type, and Notion page count; ask for essential information that cannot be inferred. For web-only material use a page count of 1 for the length baseline. Use the local source Markdown (`.md`) produced by `pull-notion-content` (or prepared in `source/`) as the primary input. Read the entire source before outlining the post. Do not revisit Notion as a substitute for the source Markdown. Identify how many Notion pages the input represents and whether the post is a **concept/review (`concept`)** or **hands-on tutorial (`tutorial`)**.

Work through the following steps in order:

## 1. Scope & Structural Diagnosis

- If the source mixes 4 or more loosely related major topics (e.g., a multi-day bootcamp summary), do **not** compress every concept into 1–2 sentence dictionary entries. First propose splitting it into 2 or more focused posts and confirm with the user.
- Identify the reader's core problem or goal, then design a clear narrative arc:
  - **Title (`# Title`)**: One clear, engaging sentence summarizing the value for the reader.
  - **Opening (3–4 lines)**: Open with the reader's pain point or question, then state in one sentence what this post solves or covers.
  - **Table of Contents (optional)**: For posts with 4+ sections or multi-step workflows, add a short `목차` list right after the opening.
  - **Sections (`##`)**: Select 3–6 section headings (up to +2 per extra Notion page when needed). By default use at most 20 characters, no `:`, concrete noun/adverb phrases or concise curiosity-sparking questions. Use `###` actively inside long or multi-step sections.
  - **Closing**: End with a concise takeaway (3-line summary, checklist, or next step). Never end abruptly on a screenshot or bare reference link.

## 2. Accuracy & Supplementation Gate

- Preserve the user's meaning, facts, relevant links, and useful local images. Select only the code snippets necessary to teach each idea; do not invent personal experiences or claims.
- **Technical corrections**: If you spot technical errors or outdated claims in the source, present the specific proposed corrections and reasons to the user and wait for approval before applying them. When approved, weave corrections naturally using positive phrasing (avoid `"~라고 이해하지 않는다"`).
- **Web supplementation**: If external documentation or context would clearly help readers, explain what you plan to research and obtain the user's permission **before searching the web**. Distinguish verified official facts cleanly and include attribution links.

## 3. Drafting for Flow, Tone, and Visual Rhythm

Write clean GitHub Flavored Markdown (GFM) that reads like an editorial tech blog—not a flat list of notes:

- **Consistent Voice**: Unless the user requests another tone, write the entire post in polite, clear Korean explanatory prose (`~합니다 / ~입니다 / ~하면 됩니다`). Never mix `~다` (plain form) and `~합니다` in the same post.
- **No Meta-Summary Phrasing**: Avoid third-person report phrasing such as `"원문에서는~"`, `"~라고 한다"`, `"~라고 배웠다"`, `"~도 살펴봤다"`. Speak directly to the reader.
- **Section Micro-Flow**: Open each `##` section with 1 sentence explaining *why* this step or concept matters, deliver the core explanation/procedure, and close or bridge naturally to the next section.
- **Paragraph & Visual Rhythm**:
  - Keep each paragraph concise: **2–3 sentences (roughly 120–180 characters with spaces)**; avoid walls of text over 220 characters.
  - Never stack 3+ long plain paragraphs without a visual break. Use bullet/numbered lists (`-`, `1.`), comparison tables, callout blockquotes (`>`), fenced code blocks, or images where they genuinely clarify the idea.
  - Bold (`**...**`) 1–2 key concepts per paragraph to support scannable reading, without over-bolding entire sentences.
  - Use blockquotes (`>`) strictly for **key takeaways, warnings, or real quotations**—never for image upload notices.
- **Tutorial Step-Image Pairing**: In hands-on tutorials, break procedures into `###` steps or numbered steps and place **1–2 directly relevant screenshots immediately under the step they illustrate**. Never dump 4+ images in a row beneath a single long paragraph. Omit trivial menu-click screenshots when concise text (`네트워킹 → 가상 클라우드 네트워크`) is clearer.

## 4. Curating Images & Saving Output

- Use the default image limits (`concept`: 1–4 images; `tutorial`: 1–10 curated key screenshots) and storage path (`resource/<html파일명>/`). Preserve filenames of user-provided/Notion images.
- At each selected image position, never write raw `<img>` HTML tags. Add an HTML comment with the exact filename followed by standard Markdown image syntax (for saved local assets) or a clear caption note:
  ```markdown
  <!-- 이미지 삽입: Oracle-Cloud-Free_21.png -->
  ![VM.Standard.A1.Flex 상시 무료 적격 셰이프 선택 화면](../resource/20261130_oracle-cloud-free/Oracle-Cloud-Free_21.png)
  ```
  (Because final Tistory HTML forbids `<img>` tags and images are uploaded directly in Tistory using its `[##_Image|...|CDM|1.3|{...}_##]` macro format, `tistory-design-system` will convert every image reference here into an `<img>`-free `<figure><figcaption>이미지 삽입 안내 — 파일명.확장자: 설명</figcaption></figure>` block using the alt text or caption note.)
- Check the default target text length (3,000–5,000 characters with spaces; +1,000 upper bound per extra Notion page).
- Preserve the raw source `.md` file; save the finished blog Markdown as `source/<주제>-post.md` (or the requested path).
- Do not embed CSS or final Tistory HTML styling in this skill. Hand the finalized Markdown path (along with post type `concept`/`tutorial` and Notion page count) to `tistory-design-system`.
