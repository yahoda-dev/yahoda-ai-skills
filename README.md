# yahoda-ai-skills

## 저장소 목적

yahoda-ai-skills는 본인(yahoda-dev)이 사용하기 위해 만든 Skills를 저장하기 위한 저장소입니다.
우연히 이 저장소까지 오시게 된 분들 중 스킬이 제공하는 영역이 니즈에 맞다면 설치하셔서 사용하셔도 됩니다.

## 스킬 목록

| 스킬 | 설명 |
| --- | --- |
| [notion-to-tistory](skills/notion-to-tistory/SKILL.md) | 노션 학습 노트를 재구성해, 동봉된 CSS와 HTML 템플릿을 사용한 티스토리용 한국어 학습 글을 작성합니다. 웹 조사만으로 작성하는 주식 분석이나 일반 트렌드 조사에는 사용하지 않습니다. |
| [tistory-design-system](skills/tistory-design-system/SKILL.md) | 동봉된 CSS와 디자인 가이드로 티스토리 글 디자인을 적용·수정합니다. 지정된 게시물의 본문은 보존하고 요청하지 않은 게시물은 변경하지 않습니다. |

## 설치

이 저장소의 스킬은 [Vercel Skills CLI](https://github.com/vercel-labs/skills)를 사용해 설치할 수 있습니다. 현재 CLI 기준 Node.js 22.20 이상이 필요합니다.

### 전체 스킬 설치

모든 스킬을 설치하고 지원되는 에이전트를 선택합니다.

```bash
npx skills add yahoda-dev/yahoda-ai-skills --skill '*'
```

Codex에 전체 스킬을 설치하려면 다음 명령을 사용합니다.

```bash
npx skills add yahoda-dev/yahoda-ai-skills --skill '*' --agent codex
```

### 개별 스킬 설치

```bash
npx skills add yahoda-dev/yahoda-ai-skills --skill notion-to-tistory --agent codex
npx skills add yahoda-dev/yahoda-ai-skills --skill tistory-design-system --agent codex
```

위 명령은 현재 프로젝트 범위에 설치합니다. 모든 프로젝트에서 사용하려면 `--global` 옵션을 추가하세요. 설치 후 에이전트에서 스킬 이름을 호출해 사용합니다.
