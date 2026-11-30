---
title: Intro to AI Fluency
tags:
  - claude
  - ai-fluency
  - course
type: reference
source: https://academy.claude.com/courses/ai-fluency-framework-foundations
created: 2026-08-29
updated: 2026-08-29
---

# Intro to AI Fluency

> [!info] Purpose
> Running reference note for the Claude Academy **AI Fluency: Framework & Foundations** course. The conceptual layer under the product courses — [Claude 101], [Claude Code 101], [Intro to Agent Skills], [Intro to Subagents], [Introduction to Claude Cowork].

## 1. Introduction (Lesson 1)

> [!important] What this course is actually about
> **Human–AI collaboration, not AI as a technology.** The aim is a **lasting framework** rather than "tips and tricks" that expire with the next model release.

**AI Fluency** = the ability to collaborate with AI in ways that are **effective, efficient, ethical and safe.**

Four words doing real work there:
- **Effective** — you get the outcome you actually wanted.
- **Efficient** — at a reasonable cost in time, tokens and attention.
- **Ethical** — appropriate use, honestly represented.
- **Safe** — no harm from the process or the output.

### The 4D competencies
The framework centres on four competencies (developed by **Prof. Rick Dakan**, Ringling College of Art and Design, and **Prof. Joseph Feller**, University College Cork):

| Competency | What it covers |
|---|---|
| **Delegation** | Deciding what work goes to humans, what to AI, and how to split it. Requires knowing your goal *and* the system's real capabilities |
| **Description** | Communicating with the system — defining outputs, guiding process, specifying behaviour |
| **Discernment** | Critically evaluating outputs, processes and behaviour: quality, accuracy, appropriateness |
| **Diligence** | Using it responsibly — transparency about AI's role, accountability for the result |

### The three modes of collaboration (preview, Lesson 2)
**Automation · Augmentation · Agency** — three distinct ways people work with AI. Covered next.

> [!tip] Why a framework rather than tips
> Tips are tied to a specific model's quirks and expire. The 4Ds describe **the relationship**, which doesn't change when the model does. Everything product-specific in my other notes hangs off these four.

> [!note] Where I've already met the 4Ds
> - **Description** — the stage/task/rules prompt structure (Claude 101 §2); skill and subagent descriptions.
> - **Discernment** — evals, the with/without-skill comparison, testing against known answers.
> - **Diligence** — permissions, safety rules, not pasting credentials or participant data.
> - **Delegation** — subagent vs main thread; Chat vs Cowork vs Code.
> **Delegation is the one I've thought about least explicitly**, and it's the one the course puts first.

### Course goal
By the end: a framework for thoughtful AI interaction · confidence in **when and how** to work with AI · practical collaboration skills · the ability to **evaluate and disseminate AI-assisted work responsibly**.

Exercises use any language model — a free claude.ai account suffices.

### Reflection prompts
- What challenges have I hit trying to get a specific outcome from AI?
- What possibilities for collaboration excite me most?
- What do I want from this course?

*(Worth answering honestly rather than skipping — the course returns to these.)*

## 2. Why we need AI Fluency (Lesson 2)

### The gap the course is aimed at
Having powerful systems **doesn't automatically mean knowing how to use them well or responsibly**. The signs of the gap are familiar:
- An unexpected response, and no idea how to proceed.
- Struggling to explain exactly what you needed, ending frustrated.
- Wondering whether what you shared is properly protected.

> [!important] What fluency is *not*
> Not technical expertise, and **not memorising "the 10 best prompts" for this month's trending task**. It's a collection of **practical skills, knowledge, insights and values that reinforce each other and adapt as the technology changes.**

Restated: **effective** (maximise what you get), **efficient** (without wasting time and energy), **ethical and safe** (honest, responsible, protecting your privacy and others').

### The three modes of collaboration
| Mode | What happens | You are… | Works best when |
|---|---|---|---|
| **Automation** | AI **completes a specific task** on your instructions — summarise this document, draft this email, create this image, plan this itinerary. You define the outcome; AI executes | The one specifying the task | You have a **clear outcome in mind**. Struggles when you're not yet sure what you're looking for |
| **Augmentation** | You and AI **work on the task together** — a creative thinking and problem-solving partner. Bouncing ideas, elaborating, experimenting, refining | A collaborator | **Solutions aren't straightforward** and you need space to explore and experiment |
| **Agency** | AI **works independently on your behalf** — triaging incoming email by urgency and drafting the urgent replies; a dynamic interactive experience. You establish **knowledge and behaviour patterns**, not specific actions | *"Less a script writer giving exact directions, more a **director setting a vision**"* | The work is ongoing or must respond to situations you can't enumerate |

> [!important] None is inherently better
> They serve different purposes and excel in different situations — **you might use all three in a single project.**
> But: *"while many start with automation, **augmentation and agency** are the approaches that really take advantage of AI's unique capabilities, and often lead to the most creative and effective solutions."*

### The reframe that matters
> [!tip] AI is not just a tool
> "It's a technology that can act as a **tool**, but also as a **medium**, or as a **partner**, or **co-creator** — and sometimes all of these at once."
> That shift from tool to collaborator **gives technology a new role in creative and problem-solving work — which means we have new roles too**, and need new skills. Those skills are the 4Ds.

### Mapping to what I already do
- **Automation** — "summarise this lesson into my note", "convert this to a spreadsheet". Most of my current use.
- **Augmentation** — thinking through a forecasting method choice, working out why a model underperforms, drafting an argument for a chapter. *Underused.*
- **Agency** — scheduled tasks (the Monday research brief, the news digest), subagents, a `forecast-eval` skill that fires on its own. **The whole parked scheduling backlog is agency-mode work.**

> [!note] Honest read on where I sit
> Almost everything I've set up so far is **automation**. The setup list is mostly a plan to move into **agency**. **Augmentation is the gap** — using Claude as a thinking partner on the hard research questions, not just as an executor of well-specified tasks.

## 3. The 4D Framework (Lesson 3)

| D | One line | The question it answers |
|---|---|---|
| **Delegation** | Thoughtfully deciding **what work to do with AI vs. yourself** | *Should this go to AI at all, and which part?* |
| **Description** | **Communicating clearly** with AI systems | *How do I say what I actually want?* |
| **Discernment** | Evaluating outputs and behaviour **with a critical eye** | *Is this any good, and how would I know?* |
| **Diligence** | Interacting **responsibly** | *Am I being honest and accountable about this?* |

> [!important] The two structural claims
> 1. **The 4Ds apply across all three modes** — automation, augmentation and agency alike. They're not mode-specific techniques.
> 2. **They prepare you for whatever comes next.** Model capabilities change; "should I delegate this, how do I describe it, is the output good, am I being responsible" does not.

### Applying the 4Ds — the research-project version
The course offers three scenarios. The research one, adapted to my work:

**Delegation — how to divide the analytical work?**
Mine: framing the research question, choosing which methods are defensible, interpreting what a result *means* for the grid.
Claude's: data cleaning, boilerplate transformation, running a defined evaluation protocol, drafting prose from decided content, literature sweeps.
Shared (augmentation): deciding between two modelling approaches, diagnosing why a model underperforms.

**Description — what context does it need?**
The research question and why it matters · the data's structure and quirks · what's already been tried and rejected · the standard the output must meet. *This is what a project's instructions and a `CLAUDE.md` exist to hold.*

**Discernment — how to verify the analysis?**
Reproduce a result I already know (the eval habit) · demand `file:line` or cell-level citations · check figures against source rather than accepting the summary · watch for numbers that are plausible but untraceable.

**Diligence — ethical considerations when publishing AI-assisted research?**
The live ones for me: **disclosure** — what journals, university and industry partner require me to state about AI assistance; **data governance** — participant and industry partner data must not leave an approved boundary; **accountability** — I own every number in the thesis regardless of who generated it; **reproducibility** — an AI-assisted result that can't be re-run isn't a result. *(Note the Cowork gap here: no audit trail, so keep scripts and outputs in git.)*

### Reflection — where I actually stand
- **Most confident: Description.** Prompt structure, skill descriptions, specifying output formats — the courses have drilled this repeatedly and it's the easiest to practise.
- **Reasonably solid: Discernment.** I have the eval habit and the with/without-baseline idea; what I lack is doing it consistently rather than when I remember.
- **Needs development: Delegation.** Still defaulting to "ask a question" rather than deciding deliberately what should be automated, worked on jointly, or handed over entirely.
- **Needs attention: Diligence** — not because I'm careless, but because the *disclosure and governance* questions for an industry PhD are real and I haven't actually checked what university and industry partner require.

> [!warning] Action item this raises
> **Find out what university and my journals require me to disclose about AI-assisted work, and what industry partner's data policy permits.** That's a Diligence gap with actual consequences, not a hypothetical.

## 4. Deep Dive 1 — Generative AI fundamentals (Lesson 4)

*Presented by Drew Bent, Anthropic.*

### What "generative" means
Systems that **create new content** rather than analysing existing data.
- Traditional AI: classifies an email as spam or not, based on patterns. **Analyses and categorises.**
- Generative AI: **writes a completely new email.** Creates something that didn't exist before.

**LLMs** — *language* models because trained to predict and generate human language; *large* because they hold **billions of parameters**, mathematical values determining how the model processes information, "somewhat like synaptic connections in your brain".

### The three developments that had to converge
1. **Architecture** — neural networks are decades old, but the **transformer (2017)** was the game changer: it processes sequences of text **while maintaining relationships between words across long passages**, which is what makes context possible.
2. **Data** — the explosion of digital text: websites, code repositories, and other writing representing human knowledge and communication.
3. **Compute** — GPUs, TPUs, and distributed clusters made training on that data feasible.

### Scaling laws
The empirical finding that **as models grew larger, with more data and more compute, performance improved in predictable ways.**

> [!important] The surprising part
> **Entirely new capabilities emerged with scale** — abilities nobody explicitly programmed, like reasoning through problems step by step, or adapting to new tasks from minimal instruction. **Emergent, not designed.**

### How training actually works
**Pre-training** — the model analyses patterns across billions of text examples, learning **statistical relationships between words, phrases and concepts**. Mechanically: show it text, ask it to predict what comes next, iterate. It builds "something like a complex map of language and knowledge".

**Fine-tuning** — afterwards, the model learns to follow instructions, give helpful responses, and avoid harmful content. Uses **human feedback** and **reinforcement learning** (rewards and penalties) to shape behaviour — for Anthropic's models, toward **helpful, honest and harmless**.

### At inference — what happens when you prompt it
> [!important] It is not retrieving pre-written answers from a database
> Your **prompt** is text the model reads and **continues from**, based on patterns learned in training. It **generates new text that statistically follows from what you wrote.**

**Context window** = the AI's working memory: your prompts, its responses, everything shared in the conversation. Companies keep growing it, but the limit is real — **the model cannot use anything beyond its current context window without tools like web search.**

### The three characteristics that make it powerful
1. **Vast training** — learns complex, nuanced patterns in language and knowledge.
2. **In-context learning** — **adapts to new tasks from instructions or examples in your prompt, without additional training.** This is why examples in a prompt work at all, and why references in a skill teach a standard.
3. **Emergent capabilities from scale** — abilities that weren't designed in, "sometimes surprising even their creators".

> [!tip] What this explains about everything else in these notes
> - **Why context management matters** — the window is working memory, and the whole conversation is re-read each turn.
> - **Why examples beat descriptions** — in-context learning is a *native* capability; showing a good output is a stronger instruction than describing one.
> - **Why hallucination happens at all** — the model generates what *statistically follows*, not what it looked up. Plausible-and-wrong is the expected failure mode, which is exactly why Discernment is a competence and not a nicety.
> - **Why "it's just autocomplete" is misleading** — next-token prediction is the *training objective*; the reasoning and task-adaptation abilities are emergent from scale, not the objective itself.

## 5. Capabilities & limitations (Lesson 5)

### Current capabilities
- **Versatility across language tasks** — and the ability to **switch between diverse tasks without additional training**.
- **Conversational awareness** — maintains flow and context across a conversation.
- **Connection to external tools** — which is what turns a text generator into an agent.

### Current limitations
| Limitation | What it means in practice |
|---|---|
| **Knowledge cutoff** | Training data stops at a date. Anything after it is unknown unless retrieved via search or supplied in context |
| **Hallucinations** | Factually incorrect outputs, delivered fluently. Follows directly from §4: the model generates what *statistically follows*, it doesn't look things up |
| **Context window constraints** | Finite working memory. Nothing outside it exists to the model without tools |
| **Complex reasoning** | Long multi-step chains remain a weak point |

> [!warning] The field moves fast
> The lesson is explicit that this list is **current, not permanent**. Which is an argument for holding the *framework* (the 4Ds) firmly and the *capability list* loosely — and for re-checking dated claims in these notes periodically.

> [!important] The conclusion the lesson draws
> **The most effective applications combine human and AI strengths** — with humans supplying **critical thinking, judgment, creativity, and ethical oversight.**
> Note what that list is: it maps almost exactly onto **Discernment** and **Diligence**. The competencies aren't compensating for AI's weaknesses by accident; they *are* the human half of the pairing.

### Reflection — how the technical picture changes my practice
**Knowing it's next-token prediction over learned patterns** reframes three things:
1. **Hallucination isn't a malfunction to be surprised by** — it's the expected behaviour of a system generating plausible continuations. So verification isn't distrust, it's the correct workflow. My eval habit is the right response, not paranoia.
2. **Context is everything the model has.** It doesn't "know" my project between sessions; it knows what's in the window. That's the whole justification for CLAUDE.md, project knowledge, and `/clear` discipline.
3. **Fine-tuning shapes behaviour, not truth.** Helpful/honest/harmless training makes it *behave* well; it doesn't make it *right*. Confidence in tone carries no information about accuracy.

**Ethical considerations raised by the mechanism:**
- Training data came from human-written text at scale — provenance, consent and bias questions live upstream of anything I do.
- The model reproduces patterns in that data, **including biases**, which matters when analysing anything about people or places.
- Fluent output invites over-trust — the **presentation quality is uncorrelated with correctness**, and that gap is where most misuse happens.
- For my own work: **disclosure and accountability** (§3), and the plain fact that I own every number in the thesis regardless of what produced it.

## 6. A closer look at Delegation (Lesson 6)

**Delegation** = deciding what to do yourself, what to collaborate on, and what to let AI handle independently — **and how to distribute the pieces.**

### The three components
| Component | What it is | The failure if you skip it |
|---|---|---|
| **Problem Awareness** | Clearly understanding **your goals and the nature of the work** *before* involving AI | You delegate a task you haven't defined, and can't tell whether the output is right |
| **Platform Awareness** | Knowing **what different AI systems can and can't do** | You either ask for the impossible, or do by hand what could have been handed over |
| **Task Delegation** | Thoughtfully **distributing work** to leverage the strengths of each | Everything or nothing goes to AI, rather than the right parts |

> [!important] Delegation needs *both* kinds of expertise
> **Domain expertise** (to know what the work actually involves and what "good" means) **and** an understanding of AI capabilities. Neither alone is enough — which is why this can't be outsourced to a prompt guide.

> [!important] The goal is not to automate everything
> *"The goal isn't to automate everything, but to create the **most effective human-AI partnership** for any given task or goal."*
> Worth sitting with, given the pull of a setup list: the measure is partnership quality, not coverage.

### Problem Awareness is the one that gets skipped
Notice the ordering: **understand the goal and the work first**, *then* consider AI. Most bad delegation isn't a bad prompt — it's handing over a task whose success criteria were never defined. This is the same root cause as "a deliverable wrong in a load-bearing way is a missing-context failure" (Cowork §4) and "define success criteria in the plan" (Claude Code 101 §10), stated at the level of the decision rather than the prompt.

### The exercise — a delegation conversation
The method, worth using rather than skimming:
1. Pick a real, fairly small task.
2. Tell Claude the task and ask for help building a **delegation plan** — *"which parts should I delegate to an AI like you vs. not?"*
3. Explore together:
   - **What's the overall vision? What does a good result look like?**
   - **What are the different bits of work needed to get there?**
   - **Which bits require human expertise, creativity, or judgment?**
4. Produce a plan using both sets of strengths.

> [!warning] The instruction the course emphasises
> **"Have an actual conversation. Don't just make statements or list answers."** Back and forth — *"you each may see something the other doesn't."*
> This is itself an **augmentation**-mode exercise (§2). Which is the mode I identified as my gap — so the exercise is the practice, not just the lesson.

### My delegation map — PhD work
| Mine alone | Shared (augmentation) | Delegated (automation / agency) |
|---|---|---|
| Framing the research question; deciding what's defensible; interpreting what a result means for the grid; the argument of a chapter; anything I'll be examined on | Choosing between modelling approaches; diagnosing why a model underperforms; structuring a chapter; stress-testing an interpretation | Data cleaning and transformation; running a defined evaluation protocol; literature sweeps; drafting prose from decided content; formatting and figures; recurring briefs |

> [!tip] Reflection — what I'd do differently
> With this framework in mind, my earlier AI use skipped **Problem Awareness** most often: asking for output before I'd decided what good looked like. The fix is cheap — spend two minutes defining the vision and success criteria *before* opening the chat, which also makes the eventual prompt nearly write itself.

## 7. Project planning and Delegation (Lesson 7)

A **running project** carried through the rest of the course — the canvas for practising Description, Discernment and Diligence later.

### Step 1 — choose the project
Criteria: **substantial** enough to involve multiple types of task · **manageable** enough to finish in about an hour · **something I'm genuinely interested in.**

Course categories: communication (presentation, explainer posts, proposal, bio) · research (survey an emerging technology, analyse a dataset, compare options and recommend) · creative (story outline, site structure, product concept) · **learning (a structured learning plan, a resource collection, a tutorial, a set of study materials).**

> [!tip] My candidate
> **A structured CFA L3 study plan**, or **a short explainer on probabilistic load forecasting for a non-specialist audience.** Both are ~1 hour, both mix research, judgment and drafting, and both are things I'd actually use. The CFA plan has the advantage that I can judge the output — I know what good looks like, which makes it a better Discernment exercise later.

### Step 2 — vision and goals
Share the idea and **invite Claude to ask questions** until the vision is solid. Work until there's a clear picture of:
- **What success looks like** for the project.
- **What would make it particularly valuable or meaningful to me.**

*Note the direction of travel: Claude interrogates me, not the reverse. That's Problem Awareness being built collaboratively rather than assumed.*

### Step 3 — task breakdown and delegation analysis
1. Identify the **major tasks** together.
2. For each, **one at a time**, discuss:
   - What specific skills, knowledge or AI capabilities are needed?
   - Which parts benefit from **uniquely human strengths**?
   - Which parts **leverage AI capabilities** well?
   - **Where might collaboration have the most impact?**
3. Produce a project plan with the tasks and delegation decisions.
4. **Save the plan** — it's reused for the Description, Discernment and Diligence lessons.

> [!warning] Same instruction, repeated for emphasis
> **Have a genuine conversation, not an exchange of statements.** *"Challenge assumptions, ask for clarification, and remain open to unexpected insights that emerge during your discussion."*
> Twice in two lessons — the course clearly regards this as the thing people get wrong. Listing answers at Claude isn't augmentation; it's automation wearing a conversation's clothes.

### Reflection prompts (to answer after doing it)
- What insights emerged from the planning conversation?
- What will be the **most challenging** part of the delegation plan?
- What additional information or skills would help me delegate more effectively?

> [!important] Practical note
> **Save the plan as a file**, not as a conversation — same reason as writing Claude Code plans to `docs/plan-*.md`. A plan I have to come back to across four more lessons needs to outlive the session it was made in.

## 8. A closer look at Description (Lesson 8)

Description is **not "writing prompts"** — it's *"creating a collaborative environment where both you and the AI can work effectively together."*

> [!important] The framing that does the work
> **AI systems are interactive partners, not databases or vending machines.**
> A vending machine takes a code and dispenses. A partner needs to know what you want, how you'd like it approached, and how to behave while doing it. **AI can't read your mind** — the quality of results often comes down to how clearly you articulate all three.

### The three types
| Type | Defines | Example content |
|---|---|---|
| **Product Description** | **What** you want created | Outputs, **format, audience, style**, length |
| **Process Description** | **How** the AI should approach the request | The steps, the order, the method. *"Can be as important as specifying the end goal"* |
| **Performance Description** | **How the AI should behave** during the collaboration | Concise or detailed · challenging or supportive · ask questions or proceed · push back or comply |

> [!tip] Performance is the one almost everyone omits
> Product feels obvious; Process people learn eventually. **Performance — telling it how to *be* with you** — is rarely stated, and it's the difference between an assistant that agrees with everything and one that argues with you usefully.

### Mapping to what I already have
- **Product** — "a one-page brief", "under 100 words", "paragraphs not bullets". ✅ Covered by my custom instructions.
- **Process** — "explain your plan and ask up to 5 clarifying questions before writing code". ✅ Already written, and it's a *process* instruction, not a product one.
- **Performance** — partially: "no hallucination, prioritise accuracy, say if uncertain". **Missing: how much to push back.** Worth adding something like *"challenge my assumptions rather than agreeing; if my framing is wrong, say so before answering."*

### Exercise — Bad Prompt Makeover
1. Ask Claude to **challenge me with poorly written prompts** to improve.
2. Rewrite each using all three: clear **product**, **process** guidance, **performance** specification.
3. **Discuss before/after with Claude** and ask how the improved version helps it respond better.
4. After ~5 minutes, **switch roles** — I supply bad prompts for Claude to fix. **Notice what information Claude tends to add, and how it organises it.**

> [!tip] Why the role-switch is the clever half
> Watching what Claude *adds* to a weak prompt reveals what it was missing all along — it's a diagnostic of my own habitual omissions. Cheap and worth doing once.

### Reflection
- **Which component am I overlooking?** → **Performance.** I specify what and how, rarely how it should behave toward me.
- **A recent interaction that fell short?** Almost always missing **Process** — I asked for the output without saying how to get there, and got a plausible route I wouldn't have chosen.

## 9. Deep Dive 2 — Effective prompting techniques (Lesson 9)

**Prompt engineering** = simply the practice of designing effective instructions for AI systems. It combines **familiar human communication principles** with **AI-specific considerations**. Nothing mystical.

### The six foundational techniques
| # | Technique | What it means |
|---|---|---|
| 1 | **Give context** | Be specific about **what** you want, **why** you want it, and relevant background |
| 2 | **Show examples** | Demonstrate the output style or format you're after. *(Works because in-context learning is native — §4)* |
| 3 | **Specify constraints** | Format, length, and other output requirements, stated explicitly |
| 4 | **Break complex tasks into steps** | Guide it through multi-step reasoning rather than asking for the end state |
| 5 | **Ask the AI to think first** | Give it space to work through its process before answering |
| 6 | **Define role or tone** | Specify how you want it to communicate |

> [!important] The "secret weapon"
> **Ask the AI itself to help improve your prompt.**
> Underrated because it inverts the problem: instead of guessing what's missing, ask the system that will consume the prompt what it needs. Same logic as the role-switch exercise in §8.

> [!tip] Prompting is iterative — and collaborative
> "Expect to refine your approach based on results." The first prompt is a hypothesis, not a specification.

### Common successful patterns
Clear task overview · format specification · explicit constraints · relevant background information.

### How this maps to Description (§8)
The six techniques aren't a separate skill — they're **Description made operational**:
- **Product** ← give context (the *what*), specify constraints, show examples.
- **Process** ← break into steps, ask it to think first.
- **Performance** ← define role or tone.

That mapping is the answer to the lesson's own reflection question, and it's why the framework is worth holding: **techniques change, the three things you're communicating don't.**

### Reflection
- **Which technique would most improve my interactions?** → **Show examples.** I describe standards in prose when attaching one good artefact would teach it faster. This is exactly the `references/` insight from the skills course, applied to ordinary prompting.
- **Second: ask it to think first** — I default to wanting the answer, which on hard problems is the wrong trade.
- **Recent interactions that fell short** → usually missing #1 (why I want it) and #4 (the steps), so it optimised for a goal I hadn't stated.

## 10. A closer look at Discernment (Lesson 10)

> [!important] Discernment is the flip side of Description
> **Description** helps you communicate your intentions clearly. **Discernment** helps you evaluate whether what you got back meets your needs. Same three axes, opposite direction — and they run as a **continuous feedback loop**.

### The three types
| Type | Evaluates | Ask |
|---|---|---|
| **Product Discernment** | The **output** itself | Accuracy, appropriateness, coherence, relevance. Any factual errors? Is the level of detail right? |
| **Process Discernment** | **How it got there** | Logical errors, gaps in analysis, inappropriate reasoning, missed connections between concepts |
| **Performance Discernment** | **How it behaved** in the collaboration | Was it attentive to my actual question? Responsive to feedback and direction? Is terminology used correctly? Does the tone and style help or hinder clarity? |

**Product ↔ Product · Process ↔ Process · Performance ↔ Performance.** The symmetry with §8 is exact, and that's the point: whatever you specified, you evaluate.

> [!tip] Process Discernment is the one that catches subtle failures
> A wrong answer is easy to spot. **A right answer reached by faulty reasoning** is the dangerous case — it works on this input and fails silently on the next. Checking *how* it got there is what generalises.

### The exercise — expert discernment
The design is worth noting: **evaluate AI output in a domain where you have real expertise.**

1. Ask Claude for **three different explanations or analyses** of one aspect of your expert topic.
2. Evaluate all three on Product, Process and Performance.
3. **Tell Claude specifically why the strongest is strong, and what makes the weakest problematic.**
4. Work together on an improved version.
5. Reflect *with Claude*: what knowledge let me spot the strengths and weaknesses? How would someone without that expertise struggle? **What does this say about the relationship between domain knowledge and Discernment?**

> [!warning] The uncomfortable conclusion the exercise is engineered to produce
> **Discernment is bounded by expertise.** You can only reliably evaluate output in domains where you already know things. Outside them, fluency is indistinguishable from correctness (§5).
> Practical consequence: **the further a task sits from my expertise, the more I must rely on verification mechanisms rather than judgment** — citations, reproducing known results, cross-checking sources — because my judgment isn't available there.

### For my work
- **In my domain** (load forecasting, energy markets, PySpark): my judgment is the check. Use it — read the reasoning, not just the number.
- **Adjacent** (CFA material, statistics beyond my training): judgment is partial. Demand sources; verify against Schweser/CFAI rather than trusting fluency.
- **Outside** (law, policy, anything institutional): judgment is near zero. **Verify externally or don't rely on it.**

### Reflection
- **Most challenging type?** **Process** — it takes deliberate effort to read *how* it reasoned once the answer looks right. Product is easy; Performance is noticeable. Process requires slowing down.
- **How do they work together?** A loop: describe → evaluate → refine the description → re-evaluate. **A discernment failure is usually a description failure one step earlier.**
- **Signals that output needs closer scrutiny:** a specific figure, date, name or quote I can't trace to a source · unusual confidence on a contested question · an answer that matches what I hoped rather than what I asked · reasoning that skips a step I'd expect · anything outside my expertise where it sounds authoritative.

## 11. The Description–Discernment loop (Lesson 11)

An exercise lesson: execute the Lesson 7 project using both competencies together.

### Step 1 — review the plan
Pull up the project plan, review the delegation decisions, **refine them based on what's been learned since.**

### Step 2 — plan the Description approach *before* executing
Establish expectations with Claude up front, across all three axes:
- **Product** — what specific outputs, in what format, style, length, level of detail?
- **Process** — how should it approach each task? Specific methods, frameworks, steps?
- **Performance** — what collaborative behaviour? Concise or detailed, **challenging or supportive**, ideas-focused or analysis-focused?

*Discussing these with Claude first is itself the move — you're negotiating the working relationship before starting the work.*

### Step 3 — the loop, per task
```
1. DESCRIBE   → product · process · performance
2. DISCERN    → evaluate output · approach · behaviour
3. REFINE     → feedback on what worked, adjust the description, iterate
4. INTEGRATE  → add my expertise, decide what to keep/modify/discard,
                take responsibility for the final output
```

> [!important] Step 4 is the one that can't be delegated
> *"Make the final decisions about what to keep, modify, or discard. **Take responsibility for the final output.**"*
> The loop is collaborative; ownership isn't. This is where Discernment hands off to Diligence.

### Reflection prompts (answer after running it)
- What patterns in my descriptions led to the **best outcomes**?
- **Which took more effort — Description or Discernment?** And why?
- How did execution compare with the Lesson 7 plan? What did I adjust along the way?

> [!tip] My prediction, to check against reality later
> **Discernment will take more effort.** Description is front-loaded and I can prepare it; Discernment demands sustained attention on every response, and the temptation to accept a good-looking output is constant. The Lesson 10 point applies — Product discernment is quick, **Process discernment is the one I'll skip when tired.**

> [!note] The stated goal of the loop
> *"Create results through human–AI collaboration that exceed what either could achieve alone."* That's the augmentation mode (§2) as a success criterion, not just a description — if the output is merely what I'd have produced alone but faster, the loop hasn't done its job.

## 12. A closer look at Diligence (Lesson 12)

> [!important] Why Diligence is its own competency
> Delegation, Description and Discernment address **effectiveness and efficiency**. Diligence addresses the **ethical and safety** side — *"equally crucial"*. It's about **taking responsibility for our AI collaborations.**

### The three components
| Component | What it covers | The question |
|---|---|---|
| **Creation Diligence** | Being thoughtful about **which AI systems you choose and how you work with them** | Which system, why, what did I share with it, what privacy/security/ethical considerations applied? |
| **Transparency Diligence** | Being **open about AI's role** in your work, with everyone who needs to know | Who is the audience, what disclosure do they expect, how specifically did AI contribute? |
| **Deployment Diligence** | Taking **ownership for AI-assisted outputs you share** | How did I verify accuracy and appropriateness? What responsibility am I taking? |

> [!important] Context sets the bar
> Personal, academic and professional settings have **different expectations for disclosure and verification** — *"we each have a responsibility to understand and meet these expectations."*
> Meaning: **it's on me to find out what university, my journals and industry partner expect.** Not knowing isn't a defence.

### The Diligence Statement
A transparent acknowledgment of AI's role **plus** a commitment to responsibility for the final output. The course's own template:

> *"In creating this [document/project/content], I collaborated with [AI assistant name] to assist with [specific tasks: drafting, research, editing, etc.]. I affirm that all AI-generated and co-created content underwent thorough review and evaluation. The final output accurately reflects my understanding, expertise, and intended meaning. While AI assistance was instrumental in the process, I maintain full responsibility for the content, its accuracy, and its presentation. This disclosure is made in the spirit of transparency and to acknowledge the role of AI in the creation process."*

Five things a statement must address:
1. **Which AI systems** were used.
2. **How AI contributed** to the project.
3. **The review process** employed.
4. **An assertion of responsibility** for the final output.
5. **Context-specific considerations** (academic, professional…).

Place it in a footer, appendix or metadata. *(The course publishes its own diligence statement — practising what it teaches.)*

### Applied to my PhD
- **Creation** — which model, what I share. **industry partner and participant data must not cross an approved boundary** ([Introduction to Claude Cowork] §11); no credentials; be deliberate about what a connector or Chrome session can reach.
- **Transparency** — audiences are my **supervisor, examiners, journal reviewers, and industry partner**. Each may have a different expected disclosure. **This is the open question I keep flagging: I need to actually ask.**
- **Deployment** — verification per task type ([Intro to AI Fluency] §10): reproduce known results, demand citations, check figures against source. **And the non-negotiable: I own every number in the thesis regardless of what produced it.**

> [!warning] The gap Cowork creates here
> Cowork activity **isn't captured in audit logs or data exports**. If any of this ever needs to be shown to an ethics or data-governance review, the trail has to come from elsewhere — **keep scripts and outputs in git.**

### Reflection
- **Most challenging component?** **Transparency** — not because I'd hide anything, but because the *expected standard is genuinely unclear* in academic publishing right now, and it varies by journal.
- **How does context change it?** Personal notes need none. A thesis chapter needs a stated position. An industry partner deliverable needs whatever the agreement says. **The bar rises with the stakes and the number of people relying on it.**
- **How does acknowledging AI affect perception?** Honest answer: in some rooms it invites scepticism. The counter is that a **specific, considered** statement — what was delegated, what was verified, what I own — reads as rigour, whereas silence or vagueness reads as evasion once discovered.
- **Personal guidelines going forward:** never delegate the interpretation · verify anything that becomes a claim · disclose before being asked · keep a trail in git · **treat "I didn't know the expectation" as my failure, not the institution's.**

## 13. Conclusion (Lesson 13)

### The framework, consolidated
| Competency | The core claim |
|---|---|
| **Delegation** | **Our expertise and judgment remain the foundation** of effective collaboration — deciding what to do with AI vs. independently |
| **Description** | Clear communication that **bridges our intentions and AI capabilities** |
| **Discernment** | Critical evaluation of outputs, **working within the system's constraints** |
| **Diligence** | Accountability, transparency and responsibility |

Applies across all three modes — **automation, augmentation, agency**.

> [!important] Three closing claims worth keeping
> 1. **Fluency develops through practice, not overnight mastery.** Each interaction is an opportunity to refine.
> 2. **The most powerful outcomes emerge when humans and AI build on each other's strengths** — not when either substitutes for the other.
> 3. **"AI systems are powerful but not magical solutions; they're only as useful and safe as we enable them to be through our thoughtful engagement."**

The framework is deliberately designed to **stay relevant as AI evolves** — which is why it's competencies rather than techniques.

### Closing exercise — discuss the framework with Claude
Upload the framework (ringling.libguides.com/ai/framework) and talk it through. Suggested starters:
- *"I've completed a course on AI Fluency covering the 4Ds. Let's discuss how these apply to [my PhD / my industry partner work]."*
- *"How might the framework evolve as AI capabilities advance? What new competencies might become important?"*
- *"Help me identify which of the 4Ds I understand well and which I need to develop, based on our conversation."*
- *"Here's [an exercise I did]. Let's analyse it to improve my competencies."*

> [!tip] The third starter is the one to actually run
> A self-assessment made *with* Claude, on evidence from real conversations, beats my own guess. And it's an **augmentation**-mode task — the mode I identified as my gap in §2, so the exercise doubles as the practice.

---

## My honest self-assessment across the 4Ds

| | Standing | The specific gap |
|---|---|---|
| **Delegation** | Weakest | Default to "ask a question" rather than deciding deliberately what to automate / share / hand over. **Problem Awareness skipped most often** — asking before defining what good looks like |
| **Description** | Strongest | Product and Process well covered by my custom instructions. **Performance missing** — nothing tells Claude how to *behave* toward me (push back vs. agree) |
| **Discernment** | Adequate but inconsistent | Have the eval habit; don't apply it reliably. **Process discernment** (checking *how* it reasoned) is what I skip when the answer looks right |
| **Diligence** | Unresolved, not careless | **Haven't established what university, my journals and industry partner actually expect.** That's the live gap with consequences |

### Three concrete next actions
1. **Add a Performance line to my custom instructions** — *"challenge my assumptions rather than agreeing; if my framing is wrong, say so before answering."* Two minutes.
2. **Ask about disclosure and data governance** — supervisor first. See [To Setup List].
3. **Build the delegation deck** — the artefact that forces the Delegation decision I keep making implicitly. See [To Setup List].

---

**Course complete.** ✅ Claude 101 · Claude Code 101 · Intro to Agent Skills · Intro to Subagents · Introduction to Claude Cowork · **AI Fluency: Framework & Foundations**

> [!info] Where this note sits among the others
> The product courses taught **what the tools do**. This one taught **the relationship** — and it's the layer that survives the next model release. When something in the other notes goes stale (and dated facts will), the 4Ds are what still holds.

## 14. Additional activities (Lesson 14)

Self-directed practice after the course. Pick what resonates.

### 1. A personal AI fluency plan
Built **with** Claude as a thinking partner:
1. **Current competency assessment** — rate each 4D **novice / developing / confident**; document strengths and growth areas per competency; identify which **modes** (automation, augmentation, agency) I use most and least effectively.
2. **Development priorities** — pick **1–2 competencies** to focus on first; identify which aspects matter most in my context; decide which modes to become more proficient with.
3. **Action planning** — specific activities per priority · a timeline and practice frequency · supporting resources · **how I'll recognise progress**.

> [!tip] Mostly done already
> §13 of this note *is* the assessment. Priorities: **Delegation** (weakest) and the **augmentation mode** (least used). What's missing is the action plan and a way to notice progress.

### 2. A personal prompt & pattern library
1. **Templates** — identify **5–10 tasks I regularly do with AI**, write a template prompt for each that reliably works, with placeholders for the variable parts.
2. **Strategy documentation** — Description techniques that work for different task types · **Discernment patterns** that help me evaluate outputs · which approaches suit which mode.
3. **A reference resource** — organised so it's searchable, with **examples of successful outputs**, and a system for updating it as I learn.

> [!important] This is just skills, one layer earlier
> A prompt library is the manual version of what a **skill** automates. Building the library first is the cheap way to discover *which* skills are worth writing — the 5–10 recurring tasks are exactly the skill candidates. And it lives naturally in Obsidian.

### 3. Game night — Description and Discernment practice
Why games: **puzzles have specific instructions** (unlike "draft a thank-you note"), so they're excellent for practising precise Description. And they're deliberately tricky, so they're a Discernment workout.

- **Swap riddles** — have Claude guess **and explain its reasoning**. Note not just *what* it guesses but *why*. **Don't give the answer** — nudge it toward the right chain of thought. Then switch sides.
- **Co-operative crosswords** (cryptic especially) — *"not about how good you or Claude are at the crossword. It's about learning to guide and refine thinking"*: "it's only 5 letters", "can't be that, it starts with B", "maybe *swallow* the bird, not the drink". **These steering skills transfer directly to real projects.**
- **Word association** — take 12–20 random words and find relationships. Point out questionable connections and guide toward better reasoning; **be open to Claude spotting connections I miss.**
- **Twenty questions · collaborative storytelling · RPG with Claude as GM or player · concepts under tight constraints** ("explain using cooking metaphors only") · **advanced puzzling** — or, for programmers, Project Euler problems together.

Practising all three Discernment types on a puzzle:
- **Product** — do the answers actually fit a cohesive theme?
- **Process** — does it consider multiple possibilities, or fixate on one interpretation?
- **Performance** — is its thinking clear? Does it ask good questions? Does it build on my suggestions?

> [!tip] Why this is smarter than it looks
> A puzzle has a **verifiable answer**, so my Discernment isn't bounded by expertise for once (§10) — I can practise evaluating *reasoning* in a setting where I can check whether the reasoning was right. That's hard to arrange in real work.
> The crossword note is the sharpest line in the lesson: **the skill being trained is steering, not solving.**

## 15. Open Questions

_(to be filled)_
