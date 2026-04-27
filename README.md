# Daily Reflection System 🚀

This repository contains the solution for building a deterministic Daily Reflection System.

## ✅ PART A — Deterministic Decision Tree

### 🌳 Decision Tree
```
START
1. Was your day productive? (yes / no)
IF yes:
    2. What contributed most?
        1. Planning
        2. Focus
        3. Support
    3. Replicate tomorrow? (yes / no)
    IF yes:
        → Action: Document what worked + reuse plan
    IF no:
        → Action: Identify improvement area
IF no:
    2. Biggest blocker?
        1. Distractions
        2. Lack of clarity
        3. Low energy
    IF Distractions:
        3. Source?
            1. Phone
            2. Environment
        → Action: Limit distractions (app blocker / workspace fix)
    IF Lack of clarity:
        → Action: Define top 3 priorities
    IF Low energy:
        → Action: Improve sleep / breaks
4. Final Step:
    → 1 Key Learning
    → 1 Next Action
END
```

### ⚠️ Guardrails (Anti-Hallucination Design)
- Fixed input options only (no ambiguity)
- Strict rule-based traversal
- No generative reasoning
- No inferred insights
- Mandatory final outputs: Insight (derived from path), Learning (user input), Next Action (user input)

### ✅ Why This Works
- Fully deterministic → predictable outputs
- Converts reflection → action
- Eliminates ambiguity → improves consistency

---

## 🤖 PART B — AI Agent (Implemented)

### 🧠 Features
- Guided reflection (CLI-based agent)
- Productivity score (1–10)
- Data storage (JSON & CSV)
- 7-day trend tracking
- Actionable summary output

### 📊 System Output Example
```
Insight: Document and reuse strategy
Learning: Focus improves output
Next Action: Start early
Score: 8
7-day avg: 7.4
```

### 🏗️ Architecture (Extended — Web Version)
- **Frontend:** Next.js
- **Backend:** API Routes
- **Storage:** JSON (can upgrade to DB)
- **Analytics:** Trend API

## 🚀 Result
This system converts daily reflection into measurable improvement while maintaining deterministic integrity and enabling tracking & optimization over time.
