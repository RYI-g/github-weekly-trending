# GitHub 每周热门项目

每周一自动收集 [GitHub 官方 Trending weekly 榜单](https://github.com/trending?since=weekly)，按周归档，方便回看每一周的热门项目。

📱 [在线浏览（卡片流）](https://ryi-g.github.io/github-weekly-trending/)

**最新更新：2026-12-26 18:15 UTC（2026-W52）**

## 本周热门

| # | 项目 | 简介 | 语言 | ⭐ 总 Star | 本周新增 |
| --- | --- | --- | --- | --- | --- |
| 1 | [google/GNM](https://github.com/google/GNM) | An open ecosystem of parametric human models and perception stacks, starting with GNM Head. | Python | 10,115 | +7,767 |
| 2 | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | Cinematic launch films and motion design from code, directed by your coding agent. | TypeScript | 13,556 | +9,306 |
| 3 | [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) | Reverse engineer any website into a typed API client. Works with Claude Code, Codex, Cursor and OpenCode. | Python | 12,565 | +4,978 |
| 4 | [deepseek-ai/3FS](https://github.com/deepseek-ai/3FS) | A high-performance distributed file system designed to address the challenges of AI training and inference workloads. | C++ | 12,870 | +2,137 |
| 5 | [fastrepl/anarlog](https://github.com/fastrepl/anarlog) | Open-source, local-first AI notepad for private meetings. Bot-free, local SQLite, BYOK & native Rust/GPUI alternative to Granola. | Rust | 14,633 | +4,169 |
| 6 | [NVIDIA/garak](https://github.com/NVIDIA/garak) | the LLM vulnerability scanner | Python | 13,325 | +2,675 |
| 7 | [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) | "Vibe-Trading: Your Personal Trading Agent" | Python | 43,893 | +3,482 |
| 8 | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 3,967+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection and plan preview. CLI, MCP and plugins. | Python | 55,185 | +3,351 |
| 9 | [Thysrael/Horizon](https://github.com/Thysrael/Horizon) | 📡 Your own AI-powered news radar. Generates daily briefings in English & Chinese. \| 用 AI 构建你专属的新闻雷达 | Python | 19,312 | +2,685 |
| 10 | [immich-app/immich](https://github.com/immich-app/immich) | High performance self-hosted photo and video management solution. | TypeScript | 124,242 | +2,295 |
| 11 | [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | from vibe coding to agentic engineering - practice makes claude perfect | HTML | 76,090 | +2,788 |
| 12 | [Ray-lea/Argus](https://github.com/Ray-lea/Argus) | 现代 Windows 任务管理器 · A modern task manager for Windows, built with Rust and GPUI Kit. | Rust | 38,475 | +11,506 |
| 13 | [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) | real time face swap and one-click video deepfake with only a single image | Python | 102,413 | +2,749 |
| 14 | [mlflow/mlflow](https://github.com/mlflow/mlflow) | The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of all sizes to debug, evaluate, monitor, and optimize production-quality AI applications while controlling costs and managing access to models and data. | Python | 30,500 | +934 |
| 15 | [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) | UI motion agent, a library of 66+ crafted transitions, skills that fits your workflow. | HTML | 8,145 | +1,047 |

## 历史归档

- [2026-W52](archive/2026-W52.md)

## 工作方式

- `scripts/update_trending.py` 抓取官方 weekly 榜单，生成 README、当周归档和 `data/latest.json`。
- `.github/workflows/weekly-update.yml` 每周一 09:00（北京时间）自动运行脚本并提交更新，也可以在 Actions 页手动触发。
