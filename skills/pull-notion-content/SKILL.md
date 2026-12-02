---
name: pull-notion-content
description: 노션(Notion) 페이지의 본문, 이미지, 링크를 원문 그대로 보존하여 로컬 마크다운(.md) 파일과 resource 폴더로 저장하는 스킬. 글 윤문이나 HTML/디자인 변환 없이 원본 추출 및 저장 용도로 사용한다.
---

# Pull Notion Content

Extract the supplied Notion page(s) and save them as clean local GitHub Flavored Markdown (GFM) without rewriting or styling.

1. Read `AGENTS.md` and `INDEX.md` when present and follow applicable project instructions. If either is absent, use the defaults below: `source/<주제>.md` and `resource/<html파일명>/`. Create missing output directories as needed. Require an accessible Notion source and enough information to determine output names; ask for essential information that cannot be inferred.
2. Read the full Notion page and all relevant child blocks—including paginated blocks, toggles, callouts, and synced blocks—before exporting.
3. Preserve the source's exact content, order, headings, lists, tables, blockquotes, code blocks, images, and links. Do not summarize, omit snippets, reorder, rewrite, correct facts, or add new content.
4. Convert Notion blocks into clean standard GFM (fenced code blocks with language identifiers, Markdown pipe tables, standard lists). Avoid raw HTML tags unless a structure cannot be represented in Markdown.
5. Download all attached or embedded Notion images locally into `resource/<html파일명>/` (default; depth at most 2) because Notion-hosted image URLs expire.
   - Preserve original filenames and extensions when available (e.g., `Oracle-Cloud-Free_01.png`); otherwise name them sequentially (`<html파일명>_01.png`, ...).
   - Reference each downloaded image in the Markdown using a relative path from `source/` (e.g., `![alt](../resource/<html파일명>/filename.png)`). Do not replace images with text placeholders.
   - If any image or link cannot be retrieved, explicitly report the omission.
6. Save the raw Markdown file at `source/<주제>.md` (or the user-specified path). Do not overwrite an existing file unless requested.
7. Apply no editorial rewriting, HTML conversion, or Tistory design styling in this skill.
8. Verify the saved `.md` file and downloaded files in `resource/<html파일명>/` against the Notion source for completeness, then report the Markdown path, image folder path, page count, and any inaccessible items.
