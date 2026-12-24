<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Harsh Jain. I train small models to make decisions you can verify. Example: “Open 4 new positions in Sales” from a VP is overridden by “Hiring in Sales is frozen” from the CFO.">
</picture>

I work on LLM post-training, agent pipelines and evaluation. I also build the software around them, so other people can run the results and check them.

**Open to ML / AI engineering internships and 2027 full-time roles.**

[Portfolio](https://harsh-portfolio-delta-nine.vercel.app) · [Résumé](https://harsh-portfolio-delta-nine.vercel.app/HARSH_JAIN_RESUME.pdf) · [LinkedIn](https://www.linkedin.com/in/harsh-jain0621/) · [Hugging Face](https://huggingface.co/Harsh-9209) · [harshjain0621@gmail.com](mailto:harshjain0621@gmail.com)

| Project | What it is | Best evidence |
|:--|:--|:--|
| [**ConflictBench**](#conflictbench) | Teaches a small model to settle conflicting instructions | Held-out score **0.106 → 0.682** |
| [**Drishya**](#drishya) | Shows what your coding agent is really doing | **v0.2.0 on npm**, 200+ commits from me |
| [**InsureClear**](#insureclear) | Drafts appeals for rejected health claims | **10 of 10** correct verdicts on test cases |
| [**DealFlow360**](#dealflow360) | Takes a B2B sale from quote to payment | Retries can't bill twice |

## ConflictBench

**When two instructions clash, which one should a model follow?** ConflictBench generates business instructions that contradict each other, asks a model for one plan in JSON, and scores that plan with ordinary code. No LLM grades another LLM.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/conflictbench-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/conflictbench-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/conflictbench-dark.svg">
  <img src="assets/conflictbench-light.svg" width="100%" alt="Score on 600 held-out scenarios: base model 0.106, after fine-tuning 0.682, simple latest-wins rule 0.730. The gain is similar at all three difficulty levels.">
</picture>

- **Built** the scenario generator, the rule-based scorer and a fixed 600-scenario test set, after auditing my own hackathon version and finding its reward could be gamed.
- **Trained** Qwen2.5-3B on step-by-step worked answers (4-bit LoRA) on a laptop RTX 4060. It scores higher than the base model on 597 of 600 scenarios.
- **Still open:** always picking the latest instruction scores 0.730, so the model doesn't beat that yet. It finds the conflicts well but picks the right winner only about half the time.

Solo project. The hackathon version reached the Top 100 of the Meta PyTorch OpenEnv Hackathon × Scaler.

[Code](https://github.com/Harsh-4210/Conflict_Bench) · [Live demo](https://huggingface.co/spaces/Harsh-9209/Conflict_Bench) · [All results](https://github.com/Harsh-4210/Conflict_Bench/blob/main/results/leaderboard.md) &nbsp; `Python` `TRL` `Unsloth` `LoRA` `OpenEnv`

## Drishya

**A coding agent says “Done.” What did it actually do?** Drishya runs on your computer and shows a Claude Code, Codex or Antigravity session as it happens: the files it read, the commands it ran and the changes it made, next to your repository.

<a href="https://drishya-dev.github.io/drishya/"><img src="assets/drishya.png" width="100%" alt="Drishya following a Claude Code session: the prompt, the file the agent read and the search it ran, with the repository's files on the left and the tools used on the right."></a>

- **My part:** I co-maintain it with [Yash Doke](https://github.com/yashdoke7) and look after the application code, tests and release tooling.
- **Shipped:** release security fixes, macOS fixes, session storage controls, the file-activity map and the landing site.
- **Private by design:** it runs locally with no telemetry, and tries to remove secrets before saving anything.

Try it with Node 24: `npx drishya serve`

[Code](https://github.com/drishya-dev/drishya) · [Website](https://drishya-dev.github.io/drishya/) · [npm](https://www.npmjs.com/package/drishya) &nbsp; `TypeScript` `Node.js` `React` `SQLite` `Playwright`

## InsureClear

**A rejected health-insurance claim is hard to argue with.** InsureClear reads the rejection letter and the policy, finds the grounds for an appeal, and drafts a letter for a person to review before it goes anywhere.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/insureclear-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/insureclear-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/insureclear-dark.svg">
  <img src="assets/insureclear-light.svg" width="100%" alt="Five agents in order: auditor, policy analyst, IRDAI checker, appeal writer, judge. Drafts scoring below 0.75 go back to the writer, at most twice. The first rewrite raised the mean score from 0.70 to 0.84 over 14 drafts.">
</picture>

- **Built** the five-agent pipeline, the FastAPI service and a job queue that picks up where it left off after a restart.
- **Tested** separately from its own judge, using fixed checks on 10 made-up cases with a written answer key: 10 of 10 verdicts correct and no invented reference numbers.
- **Still open:** it made the winning argument in 5 of 7 cases, and it hasn't been tested on real claims.

Solo project.

[Code](https://github.com/Harsh-4210/Insureclear) · [Test record](https://github.com/Harsh-4210/Insureclear/blob/main/docs/LIVE_REGRESSION_2026-11-05.md) &nbsp; `Python` `FastAPI` `React` `SQLite` `gpt-oss-120b`

## DealFlow360

**Quote, approval, delivery and payment, all in one database.** In a team of four I was the top committer, and I built the customer portal, payment recording and catalog search.

- **Out-of-date quotes are refused.** A customer can accept only the current version.
- **Retries are safe.** Sending the same request twice can't reserve stock twice or bill twice.
- **Checked on a real database.** Every change runs migrations, 43 test files and a full build against Postgres 16.

[Code](https://github.com/orion-catchers/dealflow) &nbsp; `TypeScript` `Next.js` `PostgreSQL` `Prisma`

## More work

| Project | What it does | Context |
|:--|:--|:--|
| [TraceLink](https://github.com/ruxir-ig/mccia-tracelink) | Traces a faulty part to every batch and customer it reached | Team of three, MCCIA program |
| [Arivon](https://github.com/nishtha911/Pragyantra-ED14-ET-3) | Learning app that treats “sure and wrong” differently from “unsure and wrong” | Team, 3rd place at Pragyantra |
| [SilentFailureDetector](https://github.com/Harsh-4210/LLM_HALLUCINATION_RL) | Rewards a model for flagging confident wrong answers ([demo](https://huggingface.co/spaces/Harsh-9209/silent-failure-detector)) | Solo |
| [AutoStream](https://github.com/Harsh-4210/Autostream-Langgraph-agent) | LangGraph agent that answers from documents and collects leads | Solo |
| [Batwa](https://github.com/Harsh-4210/Batwa) | Payments with a printed QR card and a PIN, no smartphone needed | Team, Cognizant simulation |

<details>
<summary>Six more projects</summary>

| Project | What it does | Context |
|:--|:--|:--|
| [Inquisitor](https://github.com/Harsh-4210/Inquisitor) | One model writes false answers, another learns to catch them | In progress |
| [AssetFlow](https://github.com/Harsh-4210/Team-Artemis-) | Tracks company equipment, bookings and repairs without double-booking | Team, Odoo Hackathon |
| [AI DDR Generator](https://github.com/Harsh-4210/AI-Generalist) | Turns inspection and thermal-imaging PDFs into a defect report | Solo |
| [NutriSense](https://github.com/Harsh-4210/NutriClean) | Estimates nutrition from food photos, with an offline list of Indian dishes | Built in a 3-hour AMD workshop |
| [Self-Evolving Governance](https://github.com/Harsh-4210/Self_Evolving_Multi_Agent_Governance) | Simulated traders vote on their own tax rules | Team, Fusion Hackathon 2025 |
| [Prodigy ML tasks](https://github.com/Harsh-4210/PRODIGY_ML_PROJECTS) | Five tasks, from house prices to hand-gesture recognition | Internship, Prodigy InfoTech |

</details>

## Tools I use

| Area | Tools |
|:--|:--|
| **Post-training** | PyTorch, Hugging Face Transformers, TRL (SFT, GRPO), LoRA / PEFT, Unsloth, OpenEnv |
| **Agents and evaluation** | Multi-agent pipelines, LangGraph, RAG with FAISS, structured output, rule-based evaluation |
| **Software** | Python, TypeScript, FastAPI, Node.js, React, Next.js, PostgreSQL, SQLite, Docker, GitHub Actions |

B.E. in Artificial Intelligence & Data Science, Savitribai Phule Pune University, 2023–2027 (GPA 8.75/10).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Harsh-4210/Harsh-4210/output/github-contribution-grid-snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Harsh-4210/Harsh-4210/output/github-contribution-grid-snake.svg" width="100%" alt="My GitHub contributions over the last year">
</picture>
