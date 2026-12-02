---
name: tistory-design-system
description: 완성된 블로그 마크다운(.md) 또는 시맨틱 HTML을 단일 디자인 소스(design-preview.html) 기준의 티스토리 게시용 HTML로 변환·적용하고 자동·시각 검증하는 스킬.
---

# Tistory Design System

Convert a finalized blog Markdown (`.md`) file—or style an existing semantic HTML file—into a self-contained Tistory-ready HTML document using `assets/design-preview.html` as the single design source.

## 1. Prerequisites & Single Design Source

- Read `AGENTS.md` and `INDEX.md` when present and follow applicable project instructions. If either is absent, use the defaults in this skill: `post/<html파일명>.html` for output and `resource/<html파일명>/` for images; create output directories as needed. Require an input `.md` or `.html` path and enough information to determine the output name and post type; ask for essential information that cannot be inferred. Use a Notion page count of 1 when none is supplied or inferable.
- Resolve `assets/design-preview.html` relative to the directory containing this `SKILL.md`, regardless of the working directory or installation location, and extract **only** the CSS rules inside its `<style>` element verbatim. Do not modify or substitute the design source, invent CSS rules, add inline styles, or reference external stylesheets. If `design-preview.html` or its `<style>` block is missing, stop and report the error.

## 2. Semantic HTML Mapping Rules

Preserve the finalized article's exact meaning, prose, order, links, and code whitespace without summarizing or rewriting content. Map Markdown structures strictly as follows:

- **Document Wrapper & Title (`h1`)**:
  - Wrap the file in a minimal HTML5 document (`<!doctype html>`, `<html lang="ko">`, UTF-8 and viewport meta tags, `<title>`) for local inspection.
  - Place the post title outside `<article class="post-content">` as `<!-- 티스토리 제목: ... -->` and `<h1 id="post-title">...</h1>` so pasting `<style>...</style><article class="post-content">...</article>` into Tistory HTML mode never duplicates or breaks heading hierarchy.
- **Style & Article Root**:
  - Embed the verbatim `<style>` block immediately above `<article class="post-content">`.
- **Permitted Elements Inside `<article class="post-content">`**:
  - `h2`, `h3`, `p`, `strong`, `em`, `del`, `a`, `br`, `ul`, `ol`, `li`, `nav`, `blockquote`, `pre`, `code`, `table`, `thead`, `tbody`, `tr`, `th`, `td`, `hr`, `figure`, `figcaption`, and `<aside class="ad-box">`. HTML comments and already-uploaded Tistory `[##_Image|kage@...|CDM|1.3|{...}_##]` macros (when restyling existing Tistory HTML) are permitted.
  - **Strictly forbidden**: `img` (`<img>` tags), `div`, `span`, inline `style` attributes, or any CSS class other than `post-content`, `ad-box`, and `language-*` on `<code>`. Raw `<img>` tags conflict with Tistory's photo attachment system and break formatting in Tistory HTML mode.
- **Component Mapping**:
  - **Table of Contents (`목차`)**: Wrap in `<nav aria-label="목차"><p><strong>목차</strong></p><ol>...</ol></nav>` with matching `id` anchors on `<h2>` headings.
  - **Images & Upload Guidance (No `<img>` Tags)**:
    - **Never emit `<img>` tags** when converting Markdown images (`![alt](...)`) or image notes.
    - Always place `<!-- 이미지 삽입: 파일명.확장자 -->` immediately before an `<img>`-free upload guidance block:
      ```html
      <!-- 이미지 삽입: 파일명.확장자 -->
      <figure>
      <figcaption>이미지 삽입 안내 — 파일명.확장자: 설명</figcaption>
      </figure>
      ```
    - **Tistory HTML mode image attachment format**: When uploaded in the Tistory editor, Tistory generates a proprietary substitution macro:
      `[##_Image|kage@<path>/img.<ext>?<signed-query>|CDM|1.3|{"originWidth":1200,"originHeight":630,"style":"alignCenter","width":null,"caption":"...","alt":"...","filename":"..."}_##]`
      Because `kage@...` and its signed query parameters (`credential`, `expires`, `signature`) are issued only by Tistory upon actual upload, never fabricate `[##_Image|..._##]` locally. When restyling an existing Tistory HTML file that already contains valid `[##_Image|kage@...|CDM|1.3|{...}_##]` macros, preserve them verbatim outside `<figure>` (Tistory expands them into `<figure class="imageblock ...">` upon publishing).
    - Never use `blockquote` or plain `<p>` as an image placeholder.
  - **Callouts / Warnings / Quotes**: Map Markdown `>` to `<blockquote><p>...</p></blockquote>`.
  - **Code Blocks**: Map fenced code blocks to `<pre><code class="language-...">...</code></pre>` with HTML-escaped `<`, `>`, `&`.
  - **Affiliate Ad Box (when requested or present)**: Wrap inside `<aside class="ad-box" aria-label="제휴 광고">` containing disclosure `<p>` and product text `<a>` links without `<img>` or `<div>` wrappers.

## 3. Output & Mandatory Verification

- Save the designed HTML to `post/<html파일명>.html` (or the user-specified path). Leave source `.md` files and `design-preview.html` unchanged.
- Run the bundled `scripts/validate_html.py` resolved relative to this `SKILL.md` with the right post type and Notion page count. Run from the project root so the default `resource/` is used, or supply `--resource-dir` with the image resource directory:
  ```bash
  python3 "<skill-dir>/scripts/validate_html.py" "post/<html파일명>.html" --type <concept|tutorial> --notion-pages <N>
  ```
  Fix any failure before delivery.
- Inspect local rendering at both **desktop (`1280px`)** and **mobile (`390px`)** widths, verifying heading hierarchy, TOC card, paragraph rhythm, `<figure>`/`<figcaption>` upload-guidance box framing (with no `<img>` tags), horizontal scrolling of tables and code blocks, and `.ad-box` alignment.
- Report the output path, validator results, and visual inspection summary (explicitly noting if visual inspection could not be performed).
