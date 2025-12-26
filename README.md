# Review Trend Analysis Agent

## Problem
Analyze Google Play Store reviews daily and generate a topic-wise trend report.

## Approach
- Agent 1 extracts topics from reviews using LLM
- Agent 2 merges semantically similar topics
- Daily topic frequencies are aggregated into a trend table

## Why Agentic AI?
- No static topic modeling (LDA/TopicBERT avoided)
- Dynamic topic discovery
- High recall through LLM reasoning
- Ontology-like topic consolidation

## Output
CSV trend report with rows as topics and columns as dates.

## How to Run
```bash
pip install -r requirements.txt
python pipeline.py

---

# STEP 10 — PUSH TO GITHUB (VERY IMPORTANT)

### 1️⃣ Create GitHub Repo
- Go to GitHub
- Click **New Repository**
- Name: `review-trend-agent`
- Keep it **Private**
- Create

---

### 2️⃣ PUSH CODE

```bash
git init
git add .
git commit -m "Initial submission"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/review-trend-agent.git
git push -u origin main
