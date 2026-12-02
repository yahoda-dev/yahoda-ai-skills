#!/usr/bin/env python3
"""완성 HTML의 분량, 이미지, 태그/CSS 규칙, 소제목, 문체 및 가독성 리듬을 검증한다."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlparse

DESIGN_PREVIEW = Path(__file__).resolve().parents[1] / 'assets/design-preview.html'

IMAGE_NAME = re.compile(
    r'(?<![\w./-])(?:resource/)?[^\s<>"\'`]+?\.(?:png|jpe?g|gif|webp|svg|avif|bmp)(?![\w])',
    re.I,
)
STYLE_BLOCK_RE = re.compile(r'<style[^>]*>(.*?)</style>', re.S | re.I)
TISTORY_IMAGE_RE = re.compile(r'\[##_Image\|.*?_##\]', re.S)

ALLOWED_ARTICLE_TAGS = {
    'h2', 'h3', 'p', 'strong', 'em', 'del', 'a', 'br',
    'ul', 'ol', 'li', 'nav', 'blockquote', 'pre', 'code',
    'table', 'thead', 'tbody', 'tr', 'th', 'td', 'hr',
    'figure', 'figcaption', 'aside',
}
POLITE_END_RE = re.compile(r'(?:합니다|입니다|됩니다|습니다|세요|해요|나요|까요|어요|아요)[.!?](?:\s|$)')
PLAIN_END_RE = re.compile(r'(?:한다|된다|이다|있다|없다|했다|였다|본다|쓴다|둔다|준다|받는다|만든다)[.!?](?:\s|$)')
META_PHRASE_RE = re.compile(r'원문에서|원문에\s|라고\s+한다|라고\s+배웠다')


class ArticleAnalyzer(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hidden = 0
        self.article_depth = 0
        self.has_post_content = False
        self.ad_depth = 0
        self.in_pre = 0
        self.in_figure = 0
        self.in_figcaption = 0

        self.article_text = []
        self.all_body_text = []
        self.images = []
        self.tistory_images = []
        self.nested_tistory_images = 0
        self.attachments = []
        self.missing_names = []

        self.disallowed_tags = set()
        self.inline_style_tags = []
        self.disallowed_classes = set()

        self.h2s = []
        self.paragraphs = []
        self.prose_blocks = []
        self.visual_counts = Counter()

        self._cur_tag = None
        self._cur_buf = []
        self._node_buf = []

    def _flush_text(self):
        if not self._node_buf:
            return
        text = ''.join(self._node_buf)
        self._node_buf = []
        if self.hidden:
            return
        if not self.in_pre:
            macros = TISTORY_IMAGE_RE.findall(text)
            if macros:
                if self.article_depth > 0 and self.ad_depth == 0:
                    self.tistory_images.extend(macros)
                    if self.in_figure > 0:
                        self.nested_tistory_images += len(macros)
                text = TISTORY_IMAGE_RE.sub('', text)
        self.all_body_text.append(text)
        if self.article_depth > 0:
            self.article_text.append(text)
            if self._cur_tag is not None and not self.in_pre:
                self._cur_buf.append(text)

    def close(self):
        self._flush_text()
        super().close()

    def handle_starttag(self, tag, attrs):
        self._flush_text()
        attr_map = dict(attrs)
        classes = attr_map.get('class', '').split()

        if tag in ('style', 'script', 'head'):
            self.hidden += 1
            return

        if tag == 'article':
            if 'post-content' in classes:
                self.has_post_content = True
            self.article_depth += 1
            if 'style' in attr_map:
                self.inline_style_tags.append(tag)
            for cls in classes:
                if cls != 'post-content':
                    self.disallowed_classes.add(cls)
            return

        if self.article_depth > 0:
            if tag not in ALLOWED_ARTICLE_TAGS:
                self.disallowed_tags.add(tag)
            if 'style' in attr_map:
                self.inline_style_tags.append(tag)
            for cls in classes:
                if tag == 'aside' and cls == 'ad-box':
                    continue
                if tag == 'code' and cls.startswith('language-'):
                    continue
                self.disallowed_classes.add(f'{tag}.{cls}')

            if tag == 'aside' and 'ad-box' in classes:
                self.ad_depth += 1
            if tag == 'pre':
                self.in_pre += 1
            if tag == 'figure':
                self.in_figure += 1
            if tag == 'figcaption':
                self.in_figcaption += 1

            if self.ad_depth == 0:
                if tag == 'img':
                    self.images.append(attr_map.get('src', ''))
                if tag in ('ul', 'ol', 'table', 'blockquote', 'pre', 'strong', 'h3', 'figure', 'nav'):
                    self.visual_counts[tag] += 1
                if tag in ('h2', 'p', 'li') and self._cur_tag is None:
                    self._cur_tag = tag
                    self._cur_buf = []

    def handle_endtag(self, tag):
        self._flush_text()
        if tag in ('style', 'script', 'head') and self.hidden:
            self.hidden -= 1
            return
        if tag == 'article' and self.article_depth:
            self.article_depth -= 1
            return
        if self.article_depth > 0:
            if tag == 'aside' and self.ad_depth:
                self.ad_depth -= 1
            if tag == 'pre' and self.in_pre:
                self.in_pre -= 1
            if tag == 'figure' and self.in_figure:
                self.in_figure -= 1
            if tag == 'figcaption' and self.in_figcaption:
                self.in_figcaption -= 1
            if tag == self._cur_tag:
                text = re.sub(r'\s+', ' ', ''.join(self._cur_buf)).strip()
                if text:
                    if tag == 'h2':
                        self.h2s.append(text)
                    elif tag == 'p':
                        self.paragraphs.append(text)
                        self.prose_blocks.append(text)
                    elif tag == 'li':
                        self.prose_blocks.append(text)
                self._cur_tag = None
                self._cur_buf = []

    def handle_data(self, data):
        if self.hidden:
            return
        self._node_buf.append(data)

    def handle_comment(self, data):
        self._flush_text()
        if '이미지' in data and any(word in data for word in ('삽입', '첨부')):
            names = IMAGE_NAME.findall(data)
            if names:
                self.attachments.extend(names)
            else:
                self.missing_names.append(data.strip())


def extract_style_css(html_text: str) -> str:
    match = STYLE_BLOCK_RE.search(html_text)
    return match.group(1).strip() if match else ''


def validate(path: Path, notion_pages: int, post_type: str, resource_dir: Path):
    raw_html = path.read_text(encoding='utf-8')
    doc = ArticleAnalyzer()
    doc.feed(raw_html)
    doc.close()

    results = []
    warnings = []

    # 1. 글자 수 (본문 기준, article 없으면 전체)
    source_text = doc.article_text if doc.has_post_content else doc.all_body_text
    count = len(re.sub(r'\s+', ' ', ' '.join(source_text)).strip())
    upper = 5000 + 1000 * max(0, notion_pages - 1)
    results.append((
        3000 <= count <= upper,
        f'1. 글자 수: {count}자 (기준 3000~{upper}자, 공백 포함)',
    ))

    # 2. 유형별 이미지 수 (광고 영역 제외)
    max_images = 10 if post_type == 'tutorial' else 4
    remaining = Counter(Path(unquote(urlparse(src).path)).name for src in doc.images if src)
    comment_or_img = len(doc.images)
    for name in doc.attachments:
        basename = Path(name).name
        if remaining[basename]:
            remaining[basename] -= 1
        else:
            comment_or_img += 1
    count_images = max(comment_or_img, len(doc.tistory_images))
    results.append((
        1 <= count_images <= max_images,
        f'2. 이미지 수: {count_images}개 (유형 {post_type}, 기준 1~{max_images}개)',
    ))

    # 3. 첨부 이미지 파일 존재 여부
    missing = []
    for name in doc.attachments:
        candidate = Path(name)
        paths = [candidate] if candidate.is_absolute() else [
            path.parent / candidate,
            Path.cwd() / candidate,
            resource_dir / candidate,
            resource_dir / path.stem / candidate.name,
        ]
        if not any(p.is_file() for p in paths):
            missing.append(name)
    for src in doc.images:
        if src and not re.match(r'^https?://', src, re.I) and not src.startswith('data:'):
            img_path = (path.parent / unquote(src)).resolve()
            if not img_path.is_file():
                missing.append(src)
    errors = [f'파일 없음: {name}' for name in sorted(set(missing))]
    errors.extend(f'파일명 없는 이미지 주석: {comment}' for comment in doc.missing_names)
    img_summary = f' / img {len(doc.images)}개(금지)' if doc.images else ''
    results.append((
        not errors,
        f'3. 첨부 이미지 파일: 주석 {len(doc.attachments)}개 / 티스토리 치환자 {len(doc.tistory_images)}개{img_summary}'
        + ('; ' + '; '.join(errors) if errors else ' 확인'),
    ))

    # 4. 허용 태그·클래스·인라인 스타일 & 단일 CSS 일치
    markup_errors = []
    if not doc.has_post_content:
        markup_errors.append('<article class="post-content"> 누락')
    if doc.disallowed_tags:
        markup_errors.append('허용 외 태그: ' + ', '.join(sorted(doc.disallowed_tags)))
    if doc.nested_tistory_images:
        markup_errors.append(
            f'티스토리 이미지 치환자([##_Image|..._##])가 <figure> 안에 중첩됨 ({doc.nested_tistory_images}건)'
        )
    if doc.inline_style_tags:
        markup_errors.append(f'인라인 style 속성 {len(doc.inline_style_tags)}건')
    if doc.disallowed_classes:
        markup_errors.append('허용 외 클래스: ' + ', '.join(sorted(doc.disallowed_classes)))
    if DESIGN_PREVIEW.is_file():
        expected_css = extract_style_css(DESIGN_PREVIEW.read_text(encoding='utf-8'))
        actual_css = extract_style_css(raw_html)
        if not expected_css:
            markup_errors.append('design-preview.html에 <style> 블록 누락')
        elif not actual_css:
            markup_errors.append('<style> 블록 누락')
        elif actual_css != expected_css:
            markup_errors.append('design-preview.html의 <style>과 CSS 불일치')
    else:
        markup_errors.append(f'디자인 파일 없음: {DESIGN_PREVIEW}')
    results.append((
        not markup_errors,
        '4. 태그·CSS 규칙: ' + ('준수' if not markup_errors else '; '.join(markup_errors)),
    ))

    # 5. 소제목(h2) 규칙: 20자 이내, 콜론 금지
    bad_h2s = []
    for title in doc.h2s:
        if len(title) > 20:
            bad_h2s.append(f'20자 초과({len(title)}자): "{title}"')
        if ':' in title:
            bad_h2s.append(f'콜론 사용: "{title}"')
    results.append((
        bool(doc.h2s) and not bad_h2s,
        f'5. 소제목(h2) 규칙: {len(doc.h2s)}개'
        + ('' if (doc.h2s and not bad_h2s) else ('; h2 없음' if not doc.h2s else '; ' + '; '.join(bad_h2s))),
    ))

    # 6. 문체 일관성 (경어체 vs 평어체 혼용 차단)
    polite_hits = sum(len(POLITE_END_RE.findall(b)) for b in doc.prose_blocks)
    plain_hits = sum(len(PLAIN_END_RE.findall(b)) for b in doc.prose_blocks)
    tone_mixed = polite_hits >= 3 and plain_hits >= 3
    results.append((
        not tone_mixed,
        f'6. 문체 일관성: 경어체 {polite_hits}회 / 평어체 {plain_hits}회'
        + (' (문체 혼용)' if tone_mixed else ' (일관됨)'),
    ))

    # 7. 가독성 리듬 경고 (권고 항목)
    long_ps = [len(p) for p in doc.paragraphs if len(p) > 240]
    if long_ps:
        warnings.append(f'240자 초과 장문 문단 {len(long_ps)}개 (최대 {max(long_ps)}자)')
    structural_breaks = sum(doc.visual_counts[k] for k in ('ul', 'ol', 'table', 'blockquote', 'pre'))
    if structural_breaks == 0:
        warnings.append('목록·표·인용구·코드 블록이 하나도 없어 줄글 나열처럼 읽힐 수 있음')
    if doc.visual_counts['strong'] == 0:
        warnings.append('본문에 <strong> 핵심 강조가 없음')
    meta_hits = sum(len(META_PHRASE_RE.findall(b)) for b in doc.prose_blocks)
    if meta_hits:
        warnings.append(f'메타 요약 표현("원문에서/~라고 한다" 등) {meta_hits}회 발견')

    return results, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path, help='검증할 완성 HTML 파일')
    parser.add_argument('--resource-dir', type=Path, default=Path('resource'), help='이미지 리소스 폴더 (기본: 현재 작업 디렉터리의 resource)')
    parser.add_argument('--notion-pages', type=int, default=1, help='전달받은 노션 페이지 수 (기본 1)')
    parser.add_argument(
        '--type',
        dest='post_type',
        choices=('concept', 'tutorial'),
        default='concept',
        help='게시물 유형 (concept: 이미지 1~4개, tutorial: 이미지 1~10개)',
    )
    args = parser.parse_args()
    if args.notion_pages < 1:
        parser.error('--notion-pages는 1 이상이어야 합니다')
    try:
        results, warnings = validate(args.html.resolve(), args.notion_pages, args.post_type, args.resource_dir.resolve())
    except (OSError, UnicodeError) as exc:
        parser.exit(2, f'HTML을 읽을 수 없습니다: {exc}\n')

    for passed, message in results:
        print(f'{"통과" if passed else "실패"} | {message}')
    for warning in warnings:
        print(f'경고 | {warning}')

    return 0 if all(passed for passed, _ in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
