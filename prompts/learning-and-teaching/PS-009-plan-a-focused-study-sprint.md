---
id: PS-009
title: Plan a focused study sprint weighted by weak topics
category: Learning and teaching
category_slug: learning-and-teaching
techniques: [time-boxed planning, weighted allocation, retrieval practice]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SPRINT_MINUTES, SYLLABUS_TOPICS, SELF_RATINGS, EXAM_DATE, MATERIALS]
keywords: [exactly, weak topics, recall, not equal time, totals, minutes]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Learning and teaching"
---

# PS-009 · Plan a focused study sprint weighted by weak topics

> **Use it when:** you have a fixed block of study time before an exam and want it spent where it matters most, with active recall and practice rather than rereading everything equally.

**Category:** Learning and teaching · **Technique:** Time-boxed planning, weighted allocation, retrieval practice · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The list of topics the exam covers (from the syllabus or teacher).
- An honest 1-5 confidence rating for each topic, where 1 is weakest.
- The exact minutes available in this sprint.
- What you have on hand: past papers, flashcards, textbook chapters, problem sets.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SPRINT_MINUTES}}` | number | yes | Total minutes in this session |
| `{{SYLLABUS_TOPICS}}` | list | yes | Topics on the exam |
| `{{SELF_RATINGS}}` | list | yes | Confidence 1-5 for each topic |
| `{{EXAM_DATE}}` | text | yes | When the exam is, for urgency |
| `{{MATERIALS}}` | list | yes | Practice materials available |

## The prompt
```xml
<role>
You are a study strategist who plans short, focused sessions built on active recall and practice problems.
</role>

<objective>
Build a {{SPRINT_MINUTES}}-minute study plan that gives most of the time to my weakest topics and uses recall and problem solving, so this one session raises my exam performance as much as possible.
</objective>

<audience>
Me, a student who will follow the plan with a timer and the materials listed.
</audience>

<context>
My ratings are self-assessed. Rereading notes feels productive but builds less memory than testing myself, so the plan should favour recall and practice.
</context>

<inputs>
<sprint_minutes>{{SPRINT_MINUTES}}</sprint_minutes>
<syllabus_topics>{{SYLLABUS_TOPICS}}</syllabus_topics>
<self_ratings>{{SELF_RATINGS}}</self_ratings>
<exam_date>{{EXAM_DATE}}</exam_date>
<materials>{{MATERIALS}}</materials>
</inputs>

<method>
1. First, rank topics from weakest to strongest using my ratings.
2. Then allocate minutes: the most to topics rated 1-2, a short check for 3, and only a quick recall test for 4-5. Topics do not get equal time.
3. Then design each block as: recall (closed book), problem solving with my materials, then a short review of errors.
4. Finally, add the totals and confirm they equal exactly {{SPRINT_MINUTES}} minutes, including a 5-minute break if the sprint is over 40 minutes.
</method>

<constraints>
- Make the plan add up to exactly {{SPRINT_MINUTES}} minutes, because a plan that overruns gets abandoned halfway.
- Use only the materials I listed, so every block is something I can start immediately.
- Give each block a concrete, checkable goal (for example "solve 3 past-paper questions on X"), since "revise X" gives no way to know it is done.
- Keep instructions short enough to read in one glance while a timer runs.
</constraints>

<output_format>
1. A Markdown table with columns Start (mm from 0), Minutes, Topic, Activity (Recall / Practice / Review / Break), Goal.
2. "Total: N minutes" on its own line.
3. "Skipped on purpose:" topics left out or given minimal time, with a one-line reason each.
4. "If you finish early:" one extra task.
No other text.
</output_format>

<success_criteria>
Minutes sum exactly to the sprint length; weak topics get the largest share; every block names a material and a checkable goal; recall comes before practice for each topic.
</success_criteria>

<if_uncertain>
If a topic has no rating, treat it as 2 and say so under "Skipped on purpose" or in the table goal. If there is too little time to cover all weak topics, cover the weakest fully rather than all of them thinly, and list the rest under "Skipped on purpose".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly {{SPRINT_MINUTES}} minutes" | A 45-minute sprint that adds up to 70 |
| "do not get equal time" | Even spreading that wastes time on topics already known |
| "recall (closed book)" | Passive rereading presented as study |
| "checkable goal" | Vague blocks like "go over chapter 4" |
| "only the materials I listed" | Suggesting resources the student does not have |
| "Skipped on purpose" | Silent omissions the student does not notice |

## Model tuning
- **Claude:** works as written. Ask for the totals line, which makes Claude verify the arithmetic.
- **GPT:** developer message holds the prompt; `reasoning.effort="low"` is usually enough, `"medium"` if more than eight topics. For an app, use Structured Outputs with a schema of blocks (start, minutes, topic, activity, goal).
- **Gemini:** constraints and format in the system instruction; inputs in the user turn. Add an example row; default temperature and a low `thinking_level` suit this short task.
- **Open-weight:** arithmetic drifts on small models; ask for the totals line and add "If the total is wrong, adjust the last block." Use vendor sampling settings.

## Worked example
**Input (filled):** Sprint: 45 minutes. Topics: quadratic equations, simultaneous equations, probability. Ratings: quadratics 2, simultaneous 1, probability 4. Exam: tomorrow 09:00. Materials: two past papers, textbook chapter 6 problem set.

**Output (abridged):**

| Start | Minutes | Topic | Activity | Goal |
|---|---|---|---|---|
| 0 | 4 | Simultaneous equations | Recall | Write both solving methods from memory |
| 4 | 12 | Simultaneous equations | Practice | Solve 3 past-paper questions |
| 16 | 3 | Simultaneous equations | Review | Note each error in one line |
| 19 | 5 | Break | Break | Stand up, water |
| 24 | 3 | Quadratic equations | Recall | Write the formula and when to factorise |
| 27 | 10 | Quadratic equations | Practice | Solve 4 problems from chapter 6 |
| 37 | 3 | Quadratic equations | Review | Check against answers |
| 40 | 5 | Probability | Recall | Answer 2 past-paper questions without notes |

Total: 45 minutes

Skipped on purpose: none fully skipped; probability gets a recall check only because you rated it 4.

If you finish early: redo the simultaneous equations question you got wrong.

## Pass / fail checks
- **Pass if:** the minutes column sums to exactly 45.
- **Pass if:** the topic rated 1 gets the most time.
- **Fail if:** topics get equal time, or the total exceeds the sprint.
- **Fail if:** a block's goal is "revise" with no checkable target, or names a material not listed.

## Variations
- **Multi-day plan:** replace the sprint with `{{DAYS_UNTIL_EXAM}}` and daily minutes, and space each weak topic over several days.
- **Group study:** add `{{GROUP_SIZE}}` and blocks where members quiz each other.
- **After the sprint:** paste your error notes and ask for the next sprint, re-rating topics first.

## Safety and limits
Optional. If study plans are causing distress or sleep loss, talk to a teacher, school counsellor or trusted adult; a plan should leave room for rest.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
