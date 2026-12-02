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
