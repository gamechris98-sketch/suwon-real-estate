# 01_suwon_real_estate — Gemini 4 Project Rules

## 1. Project Identity & Scope
- **Domain**: Suwon Real Estate & Commercial District Data Analytics
- **Encoding & Shell**: Strictly UTF-8 for all files and scripts; never use `cd` commands in PowerShell.
- **UI Baseline**: Apple HIG Minimalist Light Theme (`#F5F5F7` background, `#1D1D1F` typography, `#0071E3` accent blue, `16px~20px` border radius).

## 2. Priority Domain Skills (Auto-Activate)
Before executing complex tasks in this workspace, read and apply the relevant `SKILL.md`:
- `real-estate-analyzer` (`C:/Users/재영/.gemini/antigravity/skills/real-estate-analyzer/SKILL.md`)
- `data-storytelling` (`C:/Users/재영/.gemini/antigravity/skills/data-storytelling/SKILL.md`)
- `html-page-architect` (`C:/Users/재영/.gemini/antigravity/skills/html-page-architect/SKILL.md`)
- `playwright-web-scraper` (`C:/Users/재영/.gemini/antigravity/skills/playwright-web-scraper/SKILL.md`)

## 3. Gemini 4 Multi-Agent & Verification Gate
- Use `invoke_subagent` (`Model: "inherit"`) for parallel research, multi-file generation, or independent QA review.
- Apply the **ADU 5-Point Acceptance Gate** (item count match, numeric verification, file re-open check, unverified item separation, and `checks.md` logging) before declaring any task complete.
- Log new trial-and-error breakthroughs to `C:\Users\재영\.gemini\antigravity\scratch\00_master_brain\decisions\TRIAL_AND_ERROR_KNOWLEDGE.md`.


---

## 플러그인 활용 규칙 (Context7 · Mobbin · CodeRabbit)
- **Context7**: Pandas, FastAPI/Flask, Chart.js/ECharts, Ollama/Gemma 연동 수정 시 최신 공식 문서를 선제 조회한다.
- **Mobbin**: 수원 단지 비교 카드·지도 필터·시세 차트 UI 개선 시 부동산/핀테크 앱 레퍼런스를 탐색하고 Apple HIG 화이트톤에 맞춰 반영한다.
- **CodeRabbit**: GitHub `gamechris98-sketch/suwon-real-estate` PR 리뷰 시 `.coderabbit.yaml` 기준(실거래가 파싱 예외, 0 나눗셈 방지, API 키 보호)을 검증한다.
