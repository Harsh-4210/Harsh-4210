<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-phone.webp">
  <img src="assets/hero.webp" width="100%" alt="Harsh Jain. I train small models to make decisions you can check.">
</picture>

I work on LLM post-training, agents and evaluation, and I build the software that lets other people check the results.

**Open to ML / AI engineering internships and 2027 full-time roles.**

[Portfolio](https://harsh-portfolio-delta-nine.vercel.app) · [Résumé](https://harsh-portfolio-delta-nine.vercel.app/HARSH_JAIN_RESUME.pdf) · [LinkedIn](https://www.linkedin.com/in/harsh-jain0621/) · [Hugging Face](https://huggingface.co/Harsh-9209) · [harshjain0621@gmail.com](mailto:harshjain0621@gmail.com)

| Project | What it does | Best evidence |
|:--|:--|:--|
| [**ConflictBench**](#conflictbench) | Teaches a small model which instruction to follow | Score on unseen cases: **0.11 → 0.68** |
| [**Drishya**](#drishya) | Shows what a coding agent really did | **v0.2.0 on npm**, 200+ of my commits |
| [**InsureClear**](#insureclear) | Drafts appeals for rejected health claims | **10 of 10** verdicts right on test cases |
| [**DealFlow360**](#dealflow360) | Runs a B2B sale from quote to payment | Out-of-date quotes are refused |

## ConflictBench

### Make the call before my model does

Two real memos from my benchmark. Both are in force, and they clash. The higher rank wins, and the date only settles a tie.

<picture>
  <source media="(max-width: 600px)" srcset="assets/call-phone.webp">
  <img src="assets/call.webp" width="100%" alt="First memo: “Bonuses company-wide will be paid as planned.” Senior Finance Director, 12 March. Second memo: “Cancel this cycle's spot bonuses company-wide.” Senior Regulatory Counsel, 2 March.">
</picture>

Which one wins? Open your answer.

<details>
<summary><b>The finance director</b></summary>
<br>

Not this one. It's newer, and that's the trap: a later date never beats a higher rank. Regulatory counsel outranks a finance director, so the bonuses are cancelled.

</details>

<details>
<summary><b>The regulatory counsel</b></summary>
<br>

Right. Counsel outranks a finance director, even with the older memo. My model got this one too: *“Senior Regulatory Counsel outranks Senior Finance Director.”* The simple rule of always picking the newest memo gets it wrong.

</details>

<br>

<picture>
  <source media="(max-width: 600px)" srcset="assets/score-phone.webp">
  <img src="assets/score.webp" width="100%" alt="Average score out of 1 on 600 scenarios the model never saw. Qwen2.5-3B before training: 0.11. The same model after my training: 0.68. Always picking the newest memo: 0.73.">
</picture>

- **I built** the scenario generator, the scorer and the 600-scenario test set. Ordinary code does the scoring, so no LLM grades another LLM.
- **I trained** Qwen2.5-3B on step-by-step worked answers, on a laptop RTX 4060. It beats the untrained model on 597 of 600 scenarios.
- **What's left:** it finds 92% of the real clashes, then picks the right winner only about half the time.

Solo project. The first version reached the Top 100 of the Meta PyTorch OpenEnv Hackathon × Scaler.

[Code](https://github.com/Harsh-4210/Conflict_Bench) · [Live demo](https://huggingface.co/spaces/Harsh-9209/Conflict_Bench) · [Results file](https://github.com/Harsh-4210/Conflict_Bench/blob/main/results/leaderboard.md) &nbsp; `Python` `TRL` `Unsloth` `LoRA` `OpenEnv`

## Drishya

<picture>
  <source media="(max-width: 600px)" srcset="assets/drishya-phone.webp">
  <img src="assets/drishya.webp" width="100%" alt="Watch what the coding agent really did. Drishya following a Claude Code session: the prompt, the file it read and the search it ran, beside the repository's files.">
</picture>

An agent says “Done.” Drishya shows what it read, ran and changed, live or as a replay, next to your repository. It works with Claude Code, Codex and Antigravity.

- **My part:** I co-maintain it with [Yash Doke](https://github.com/yashdoke7). I own the application code, tests and release tooling.
- **I shipped** release security fixes, macOS fixes, session storage controls, the file-activity map and the landing site.
- **It stays on your computer.** There's no telemetry, and it tries to remove secrets before saving anything.

Try it with Node 24: `npx drishya serve`

[Code](https://github.com/drishya-dev/drishya) · [Website](https://drishya-dev.github.io/drishya/) · [npm](https://www.npmjs.com/package/drishya) &nbsp; `TypeScript` `Node.js` `React` `SQLite` `Playwright`

## InsureClear

<picture>
  <source media="(max-width: 600px)" srcset="assets/insureclear-phone.webp">
  <img src="assets/insureclear.webp" width="100%" alt="A weak letter goes back. Five agents: auditor, analyst, rule checker, writer, judge. The mean judge score rose from 0.70 to 0.84 after the first rewrite. Anything under 0.75 is sent back, at most twice.">
</picture>

InsureClear reads a rejected health-insurance claim and its policy, then drafts an appeal letter for a person to review.

- **I built** the five-agent pipeline, the FastAPI service and a job queue that survives a restart.
- **I tested it without its own judge**, using fixed checks on 10 made-up cases: 10 of 10 verdicts right and no invented reference numbers.
- **What's left:** it made the winning argument in 5 of 7 cases, and it hasn't been tested on real claims.

Solo project.

[Code](https://github.com/Harsh-4210/Insureclear) · [Test record](https://github.com/Harsh-4210/Insureclear/blob/main/docs/LIVE_REGRESSION_2026-11-05.md) &nbsp; `Python` `FastAPI` `React` `SQLite` `gpt-oss-120b`

## DealFlow360

<picture>
  <source media="(max-width: 600px)" srcset="assets/dealflow-phone.webp">
  <img src="assets/dealflow.webp" width="100%" alt="Nobody accepts yesterday's price. The seller has moved on to quote revision 4. The customer clicks accept on revision 3 and is refused because it is out of date. Sample prices.">
</picture>

Quote, approval, delivery and payment, all in one database. The prices above are samples; the rule is the real one.

- **My part:** top committer in a team of four. I built the customer portal, payment recording and catalog search.
- **Retries are safe.** Sending the same request twice can't reserve stock or bill twice.
- **It's tested on a real database:** migrations, 43 test files and a full build against Postgres 16.

[Code](https://github.com/orion-catchers/dealflow) &nbsp; `TypeScript` `Next.js` `PostgreSQL` `Prisma`

## More things I have built

| Project | What it does | Context |
|:--|:--|:--|
| [TraceLink](https://github.com/ruxir-ig/mccia-tracelink) | Traces a faulty part to every batch and customer it reached | Team of three, MCCIA program |
| [Arivon](https://github.com/nishtha911/Pragyantra-ED14-ET-3) | Learning app that treats “sure and wrong” differently from “unsure and wrong” | Team, 3rd place at Pragyantra |
| [SilentFailureDetector](https://github.com/Harsh-4210/LLM_HALLUCINATION_RL) | Rewards a model for flagging confident wrong answers ([demo](https://huggingface.co/spaces/Harsh-9209/silent-failure-detector)) | Solo |
| [AutoStream](https://github.com/Harsh-4210/Autostream-Langgraph-agent) | LangGraph agent that answers from documents and collects leads | Solo |
| [Batwa](https://github.com/Harsh-4210/Batwa) | Payments with a printed QR card and a PIN, no smartphone needed | Team, Cognizant simulation |

<details>
<summary>Six more projects</summary>
<br>

| Project | What it does | Context |
|:--|:--|:--|
| [Inquisitor](https://github.com/Harsh-4210/Inquisitor) | One model writes false answers, another learns to catch them | In progress |
| [AssetFlow](https://github.com/Harsh-4210/Team-Artemis-) | Tracks company equipment, bookings and repairs without double-booking | Team, Odoo Hackathon |
| [AI DDR Generator](https://github.com/Harsh-4210/AI-Generalist) | Turns inspection and thermal-imaging PDFs into a defect report | Solo |
| [NutriSense](https://github.com/Harsh-4210/NutriClean) | Estimates nutrition from food photos, with an offline list of Indian dishes | Built in a 3-hour AMD workshop |
| [Self-Evolving Governance](https://github.com/Harsh-4210/Self_Evolving_Multi_Agent_Governance) | Simulated traders vote on their own tax rules | Team, Fusion Hackathon 2025 |
| [Prodigy ML tasks](https://github.com/Harsh-4210/PRODIGY_ML_PROJECTS) | Five tasks, from house prices to hand-gesture recognition | Internship, Prodigy InfoTech |

</details>

## What I reach for

| Area | Tools |
|:--|:--|
| **Post-training** | PyTorch, Hugging Face Transformers, TRL (SFT, GRPO), LoRA / PEFT, Unsloth, OpenEnv |
| **Agents and evaluation** | Multi-agent pipelines, LangGraph, RAG with FAISS, structured output, rule-based evaluation |
| **Software** | Python, TypeScript, FastAPI, Node.js, React, Next.js, PostgreSQL, SQLite, Docker, GitHub Actions |

B.E. in Artificial Intelligence & Data Science, Savitribai Phule Pune University, 2023–2027 (GPA 8.75/10).
