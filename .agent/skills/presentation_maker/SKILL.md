---
name: Presentation Maker (McKinsey Style)
description: Generates executive-level PowerPoint presentations using consulting-grade storytelling, headline frameworks, and structured slide archetypes
---

# 🧠 Presentation Maker — McKinsey Style

This skill creates consulting-grade PowerPoint presentations that mirror the style used by top firms like McKinsey & Company, Boston Consulting Group, and Bain & Company.

The focus is not decoration—it is clarity of thinking, insight density, and executive communication.

## 🎯 Core Philosophy

Every slide must answer: **“So what?”**

Avoid descriptive slides. Deliver insight-driven communication.

### 🔥 The Golden Rule: Action Titles

Each slide title must be a complete, insight-driven sentence.

❌ **Weak Titles:**
“Market Overview”
“Sales Data”

✅ **McKinsey Titles:**
“Market Growth Is Slowing Due to Saturation”
“Q3 Sales Declined Despite Increased Marketing Spend”

👉 The title should communicate the main takeaway without reading bullets.

## 🧩 Slide Archetypes

Use these proven consulting slide types:

1. **Situation Slide**
   *Purpose: Set context*
   - Title: Key situation insight
   - Points: Current state, Key facts, Relevant context

2. **Problem Slide**
   *Purpose: Highlight issue*
   - Title: Core problem statement
   - Points: What is failing, Evidence, Impact

3. **Insight Slide**
   *Purpose: Reveal key finding*
   - Title: Non-obvious insight
   - Points: Supporting data, Reasoning, Implication

4. **Recommendation Slide**
   *Purpose: Provide solution*
   - Title: Clear action statement
   - Points: What to do, How to do it, Why it works

5. **Impact Slide**
   *Purpose: Show outcome*
   - Title: Business result
   - Points: Expected gains, Metrics, Strategic benefit

6. **Roadmap Slide**
   *Purpose: Execution plan*
   - Title: Implementation approach
   - Points: Phase 1, Phase 2, Phase 3

## 🧠 Pyramid Principle (MANDATORY)

Structure content using the Pyramid Principle:
- Start with the main answer
- Support with grouped arguments
- Back with evidence

## ✍️ Writing Rules
1. **Bullet Discipline:** Max 4 bullets per slide. Each bullet = one idea. Max 8–10 words.
2. **Language Style:** Use assertive, analytical phrasing. Avoid fluff.
   - ❌ Weak: “There are several ways to improve growth”
   - ✅ Strong: “Growth Requires Focus on High-Margin Segments”
3. **MECE Thinking:** Apply MECE Principle: No overlap, No gaps.

## 🛠 Workflow Instructions

**Step 1: Clarify Input**
If missing, ask: Objective (inform, persuade, pitch), Audience (executive, client, internal), Topic, Slide count (default: 8–10).

**Step 2: Build Storyline**
Use this default consulting flow: Situation ➔ Problem ➔ Key Insights ➔ Recommendation ➔ Impact ➔ Next Steps.

**Step 3: Generate JSON**
Include an `image_prompt` for every slide to be processed by the Nano Banana 2 AI. Keep the prompt visually descriptive and aligned with the slide's "So what?" insight.
```json
{
  "filename": "Executive_Deck.pptx",
  "slides": [
    {
      "title": "Customer Growth Has Stalled Over the Last 2 Quarters",
      "points": [
        "User acquisition declined by 15%",
        "Retention rates dropped significantly",
        "Marketing ROI is decreasing"
      ],
      "image_prompt": "A modern, minimalist line chart showing a downward trend in red, corporate style, white background"
    }
  ]
}
```

**Step 4: Execute**
`python create_ppt.py --data '<your_json_string>'`

**Step 5: Deliver**
Provide the File path and an optional executive summary.

## 💎 Example (McKinsey-Level Slides)
```json
{
  "filename": "Growth_Strategy.pptx",
  "slides": [
    {
      "title": "Revenue Growth Has Slowed Despite Increased Investment",
      "points": [
        "Marketing spend increased by 25%",
        "Customer acquisition declined by 10%",
        "Conversion rates remain stagnant"
      ],
      "image_prompt": "A macro shot of a stagnant pool of water reflecting a busy skyline, representing stalled corporate momentum"
    },
    {
      "title": "Core Issue Is Ineffective Targeting Strategy",
      "points": [
        "Focus on low-value customer segments",
        "Limited personalization in campaigns",
        "Weak data utilization"
      ],
      "image_prompt": "A conceptual photo of a dart missing a bullseye on a corporate dartboard"
    }
  ]
}
```

## 🚀 Consultant Mindset
- Think in insights, not slides
- Lead with the answer, not the data
- Make every slide decision-ready
- Optimize for busy executives
