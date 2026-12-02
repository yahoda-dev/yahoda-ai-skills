# yahoda-ai-skills

## 저장소 목적

yahoda-ai-skills는 yahoda-dev가 사용하는 스킬을 보관하는 저장소입니다. 필요한 스킬을 선택해 설치할 수 있습니다.

## 스킬 목록

| 스킬 | 설명 |
| --- | --- |
| [pull-notion-content](skills/pull-notion-content/SKILL.md) | 노션 페이지의 본문과 이미지를 원형 그대로 로컬 마크다운과 리소스 폴더에 저장합니다. |
| [create-blog-post](skills/create-blog-post/SKILL.md) | 원문 마크다운이나 조사 메모를 독자 친화적인 한국어 블로그 글로 재구성합니다. 기술 정정과 웹 보충은 사용자 승인 후 반영합니다. |
| [tistory-design-system](skills/tistory-design-system/SKILL.md) | 완성된 글에 동봉된 디자인을 적용해 티스토리용 HTML을 만들고 검증합니다. |

현재 티스토리 블로그 작업 흐름은 `pull-notion-content` → `create-blog-post` → `tistory-design-system` 순서입니다. 웹 조사 기반 글은 추출 단계를 생략합니다. 이 세 스킬은 작업 프로젝트의 `AGENTS.md`, `INDEX.md`와 출력 폴더 구성을 따르며, 마지막 단계에서는 프로젝트의 `tests/validate_html.py`와 브라우저 확인이 필요합니다. `tistory-design-system`의 디자인 소스는 동봉된 `assets/design-preview.html`입니다.

## 설치

[Vercel Skills CLI](https://github.com/vercel-labs/skills)로 전체 스킬을 설치할 수 있습니다.

```bash
npx skills add yahoda-dev/yahoda-ai-skills --skill '*'
```

Codex에 설치하거나 개별 스킬을 선택하려면 다음과 같이 실행합니다.

```bash
npx skills add yahoda-dev/yahoda-ai-skills --skill '*' --agent codex
npx skills add yahoda-dev/yahoda-ai-skills --skill pull-notion-content --agent codex
npx skills add yahoda-dev/yahoda-ai-skills --skill create-blog-post --agent codex
npx skills add yahoda-dev/yahoda-ai-skills --skill tistory-design-system --agent codex
```

기본 설치 범위는 현재 프로젝트입니다. 모든 프로젝트에서 사용하려면 `--global`을 추가하세요.
