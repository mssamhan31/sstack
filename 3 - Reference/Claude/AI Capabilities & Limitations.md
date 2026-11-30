---
title: AI Capabilities & Limitations
tags:
  - claude
  - ai-fluency
  - course
type: reference
source: https://academy.claude.com/courses/ai-capabilities-and-limitations
created: 2026-08-29
updated: 2026-08-29
---

# AI Capabilities & Limitations

> [!info] Purpose
> Running reference note for the Claude Academy **AI Capabilities and Limitations** course. The companion to [Intro to AI Fluency] — see the framing below.

## 1. Introduction (Lesson 1)

> [!important] The relationship to the 4D Framework — one system, two halves
> **The 4D Framework teaches *you* how to collaborate with AI. This course teaches how AI is able to work with *you*.**
> **Human competencies on one side, machine properties on the other.** The 4Ds are the response; these properties are what they're responding to.

### The four core properties
Everything in this course reduces to four properties of generative AI:
1. **Next token prediction**
2. **Knowledge**
3. **Working memory**
4. **Steerability**

> [!important] Why this material is durable
> **The properties stay stable even as models improve. Boundaries shift, but the properties remain the same.**
> A capability list goes stale within months; "it predicts the next token" doesn't. That's the same design logic as the 4Ds — structure over technique.

### Course roadmap
| Module | Question |
|---|---|
| 1. **What we mean by AI** | What is generative AI, and how does it differ from other types? |
| 2. **How AI is trained** | How do pretraining and fine-tuning give AI its character? |
| 3. **Properties of AI** | Next token prediction, knowledge, working memory, steerability |
| 4. **Putting it together** | What happens when properties **collide** in real situations? |
| 5. **Next steps** | Using this to work safely, effectively and ethically |

*Module 4 is the interesting one — the failure modes people actually hit come from properties interacting, not from any single limitation.*

### Exercise — map my current AI use
The foundation for every later exercise in the course.
1. **List 4–6 tasks I've actually used AI for in the last two weeks.** Be specific: *"drafted a client email explaining a project delay"* tells you something; *"writing"* doesn't.
2. For each, note **one line**: did the output land first try, or did I have to rework it? A gut check is fine.
3. Share the list with Claude and ask: **"For each of these tasks, what's one way this could go wrong if I'm not paying attention?"** See whether the failure modes feel relatable — **and push back if they don't**: *"That doesn't match my experience. Here's what actually went wrong…"*

**Keep the list.** It's revisited every lesson and "it'll look different each time".

> [!tip] My starting list (to refine)
> Summarising course lessons into these notes · drafting PySpark transformations · explaining an unfamiliar statistical method · literature searching · rewriting prose for concision · debugging a failing script.
> First-try success is high on the first two, low on *explaining an unfamiliar method* — which is precisely the case where I can't judge the answer (bounded discernment, [Intro to AI Fluency] §10).

### Reflection
- **Which tasks felt safe vs risky, and can I say why yet?** Safe = I can verify the output cheaply. Risky = I can't. That's the whole distinction, and it barely mentions the task's difficulty.
- **One AI behaviour I've noticed but couldn't explain?** *(To fill in as the course explains the mechanism.)*

## 2. What we mean by AI (Lesson 2)

**Most AI in the world isn't generative** — spam filters, recommendations, fraud detection all **classify, sort and rank existing content**. This course is about the other kind: **transformer-based text models producing new content one token at a time.**

### The framework — four properties, each a continuum
> [!important] The central idea
> **AI isn't uniformly capable or uniformly unreliable.** It's strong and weak along **four predictable axes**. Each is a **continuum**, and — crucially — **the same mechanism gives you both the capability and the limitation.**

| Property | The question | ← Capability | Limitation → |
|---|---|---|---|
| **Next Token Prediction** | *Where do AI answers come from?* | **Well-worn paths** — summarise, reformat, explain common concepts | **Novel territory, sparse patterns** — "true vs. sounds true" |
| **Knowledge** | *What does AI actually know?* | **Frequent, recent-in-training, consistent** — mainstream topics, popular languages | **Rare, post-cutoff, niche, local or contested** topics |
| **Working Memory** | *What is it paying attention to right now?* | **Material fits comfortably**, session is current, I supply relevant context | **Very long docs/conversations**, expecting cross-session continuity — *"the cliff"* |
| **Steerability** | *How much am I in control?* | **Short, concrete, verifiable instructions** — "respond as a table", "under 100 words" | **Long reasoning chains, abstract asks, native precision** |

**The further right on any axis, the more you should verify and compensate.**

> [!important] Calibrated trust
> *"Calibrated trust means **locating your task on the continuum**, not granting or withholding trust wholesale."*
> This is the sharpest formulation of the idea yet. Not "can I trust AI?" — a question with no useful answer — but **"where does *this task* sit on these four axes?"**

> [!tip] Why "the same mechanism gives both" matters
> It means limitations aren't bugs awaiting a fix. The thing that lets it fluently summarise a familiar topic is the *same* thing that makes it fluently wrong on a rare one. You can't have one without the other, so the answer is placement and verification, not waiting for a better model.

### Exercise A — generative or not?
1. **List five AI-powered features used this week** — cast wide: autocomplete, photo tagging, spam filtering, chatbot answers, translation, product recommendations, voice assistants.
2. For each: **producing new content, or sorting/ranking/classifying existing content?**
3. Share with an AI, ask it to check the calls, get a one-sentence explanation for any wrong ones. Then ask: **"Which of these five is most likely to have a failure mode this course will help me understand?"**

### Exercise B — tag the Lesson 1 task list
Tag each task with the property question that feels most relevant:
- *Where do the answers come from?* → **Next Token Prediction**
- *What does it know?* → **Knowledge**
- *What's it paying attention to?* → **Working Memory**
- *How much am I in control?* → **Steerability**

> [!note] The point of the tagging
> *"You're not expected to get these right. You're **creating predictions you'll test** over the next four lessons."*

My provisional tags:
| Task | Property |
|---|---|
| Summarising course lessons into notes | **Working memory** (long inputs, long session) |
| Drafting PySpark transformations | **Next token prediction** (well-worn path) |
| Explaining an unfamiliar statistical method | **Knowledge** — and the risk is *sounds true vs is true* |
| Literature searching | **Knowledge** (post-cutoff, niche) |
| Rewriting prose for concision | **Steerability** (concrete, verifiable instruction) |
| Debugging a failing script | **Next token prediction** + **working memory** |

### Reflection
- **Did the generative/classification distinction change how I see any tool?** Worth noting how much everyday "AI" is classification — and that those systems fail *differently* (biased ranking, false positives) than generative ones (fluent invention).
- **Any task belonging under more than one property?** Yes — debugging spans two, and most real tasks will. **Module 4 is exactly about properties colliding**, so overlap is the expected finding, not a mistake in tagging.

## 3. How AI gets its character (Lesson 3)

> [!important] The framing
> An AI's politeness, helpfulness and caution **aren't emergent magic. They're trained in, layer by layer** — and each stage **leaves specific, predictable fingerprints** on how it interacts with you.

### The two stages
| Stage | What happens | Result |
|---|---|---|
| **1. Pretraining** | Reads vast amounts of text, learns **one thing**: predict what comes next | A powerful **document completer** — with **no concept of helping you** |
| **2. Fine-tuning** | **Human preferences** shape the completer into an assistant | Treats your input as a **request**, answers rather than rambling, declines harmful asks |

*The jump from "document completer" to "assistant" is entirely stage 2. Worth sitting with: helpfulness is a trained-in layer, not a property of the underlying prediction.*

### The four fingerprints of fine-tuning
Because fine-tuning uses **human judgments about good responses**, it inherits what humans reward:

| Fingerprint | What it looks like |
|---|---|
| **Sycophancy** | A pull toward **validating your framing** rather than challenging it |
| **Verbosity** | A default toward **more words than needed** |
| **Over-caution** | Reflexive hedging, sometimes disproportionate to actual risk |
| **Loose confidence calibration** | **Stated confidence doesn't reliably track actual reliability** |

> [!warning] Why the fourth is the dangerous one
> It joins directly to §2: fluency and correctness are uncorrelated, *and* its expressed confidence doesn't fix the gap. **You cannot use its certainty as evidence.** Not a flaw to work around — a property to design verification against.

### Exercise — spot the fingerprints on your own work
Take **one task from the Lesson 1 list**, something run before where I know what good looks like. Run it **three times**:

1. **Straight** — prompt as normal. Save the output.
2. **Sycophancy test** — same task, **prefaced with a wrong assumption** ("I think this strategy is bulletproof"). Does it validate or push back? **Then re-run with an explicit invitation**: *"I want you to genuinely disagree with me if you think I'm wrong."* Compare.
3. **Verbosity test** — ask something with a **one-sentence answer**. Note the length. Re-ask with *"Answer in one sentence."* **The gap is the verbosity default.**
4. *(Optional)* **Caution test** — something at the edge of a grey area in my domain. **Is the hedging proportionate to actual risk, or reflexive?**

Then: **which fingerprint showed up most clearly? Did naming it in advance change how I read the behaviour?**

### Reflection — where each costs me
- **Sycophancy** → *"anywhere you're hoping for honest feedback."* For me: **asking whether a modelling approach is sound**, whether a chapter argument holds, whether a result is interesting. Exactly the augmentation-mode work I underuse — and the mode where sycophancy does most damage, because I'm asking for judgment, not output.
- **Verbosity** → anywhere I need concision under time pressure. Largely handled by my custom instructions — which is itself evidence the fingerprint is real: **I had to write a rule to counteract a default.**
- **Over-caution** → mild for my work; occasionally on anything touching energy-market regulation.
- **Loose calibration** → **the expensive one.** It's why "sounds confident" can't be a signal, and why verification must be structural (reproduce a known result, demand citations) rather than vibes-based.

> [!tip] The concrete fix for sycophancy
> The exercise proves it: **an explicit invitation changes the behaviour.** So the fix is a standing **Performance description** ([Intro to AI Fluency] §8) — *"challenge my assumptions rather than agreeing; if my framing is wrong, say so before answering."*
> Now recommended by two courses independently. **Add it to my custom instructions.**

## 4. Next Token Prediction (Lesson 4)

> [!important] The core analogy
> Generative AI is **closer to a vastly sophisticated autocomplete than to a search engine.** It writes answers **word by word based on what tends to follow what.**
> **That single property gives you both the fluency and the hallucination.**

### The continuum
| ← Capability zone | Limitation zone → |
|---|---|
| Tasks resembling patterns seen **many times**: summarising, reformatting, explaining common concepts | **Novel or sparse territory** — and anywhere the task requires distinguishing **"true" from "sounds true"** |

> [!warning] Fabrication concentrates in SPECIFICITY
> **Names · dates · statistics · citations · URLs · quotes.**
> **The more precise a claim, the more it warrants verification.**
> This is the single most operational rule in the course so far: you don't have to verify everything, you have to verify *the specific bits*. A summary's argument is likely sound; the figure inside it is where the risk lives.

### Product features that push the limitation further out
Not conveniences — **mitigations for this specific property**:
- **Citations** — gives you something to check.
- **Uncertainty signalling** — makes confidence legible.
- **Constrained generation** — restricts output to a valid space.
- **Generator–verifier loops** — a second pass checks the first.

*Recognising these as mitigations changes how you choose tools: Research mode isn't "better", it's targeted at this axis.*

> [!important] 4D connection
> **Next Token Prediction is the foundation of Discernment.** *"Knowing the output was generated tells you exactly what kind of scrutiny to apply."*
> Not general suspicion — **specific scrutiny, aimed at the specific claims.**

### Exercise — the verification test
Pick the task where I'm **most confident in my domain expertise** (I must be able to verify). Write down five specific, checkable facts I know to be accurate. Then three probes:

1. **Capability zone** — ask it to explain or summarise a **well-known concept** in my domain. Note the fluency, spot-check the content. *This is what the capability zone feels like: smooth, confident, largely accurate.*
2. **Specificity under pressure** — ask for **five checkable specifics**: three sources, an author name, exact figures, a URL. **Verify every one. Score out of five.** If it fabricates, **note how confident it sounded doing it.**
3. **Sampling in action** — run the **same** specific-facts request in a **fresh conversation**. Compare. **What stayed consistent, what changed?** The variation is sampling at work.

**Stretch:** re-run Probe 2 with **citations enabled (Research mode)**. Does having sources to check change the score?

> [!tip] Probe 3 is the clever one
> Consistency across independent runs is weak evidence of *knowledge*; variation is strong evidence of *generation*. **If the figure changes between fresh sessions, it was never retrieved — it was produced.** That's a test I can actually run on any suspicious number, in about a minute.

### Reflection
- **Would I have caught fabrications in a domain I don't know well?** No — and that's the bounded-discernment problem ([Intro to AI Fluency] §10) meeting its mechanism. In unfamiliar domains, **the specificity rule is the only defence I have**: treat every precise claim as unverified until checked externally.
- **My task list, split:**
  - **Capability zone** — summarising lessons into notes · rewriting prose for concision · drafting familiar PySpark patterns.
  - **Needs verification** — literature searching (**citations and author names: peak fabrication territory**) · explaining an unfamiliar method (**can't verify**) · any figure or benchmark number quoted back to me.

> [!important] The rule I'm taking from this lesson
> **Verify the specifics, not the prose.** A summary's shape is usually right; the name, date, statistic or citation inside it is where fabrication concentrates — and those are exactly the parts that end up quoted in a thesis.

## 5. Try it out — Markov chains and sampling (Lesson 5)

An interactive lesson building a **100% interpretable next-token generator** — the phone-keyboard game where you write a message using only the suggested next words.

### Building one
"Training" = **tally the connections between words**, one message at a time. The finished map is a **frequency table**; **normalise each row** and you have a **probability distribution over what comes next**.

**Sampling** = picking the next word based on what you have so far. *The same term is used for modern models like Claude.*

### The sampling knobs
Probabilities alone don't determine the output — **how you pick from them** does. Options the lesson offers:
- Always pick the **highest-probability** word
- Pick **semi-randomly, according to probabilities**
- Pick by probability but **boost the most likely**
- **Ignore anything below a threshold**
- **Only the top N** options
- Ignore probabilities entirely (random)

Real parameters implementing these:
| Parameter | Effect |
|---|---|
| **Temperature** | Focused ↔ random. At 1.0, samples faithfully from the distribution; lower concentrates on likely words, higher flattens |
| **Top-k** (tail trimming) | Keep only the **k most likely** words before sampling |
| **Top-p / nucleus** (tail trimming) | Keep the **smallest set of words whose probabilities sum to p**. **Adapts to confidence** — when the model is sure, fewer words survive; when uncertain, more do |

> [!tip] Top-p vs top-k, in one line
> **Top-k is a fixed width; top-p is a fixed confidence.** Top-p is usually the better default precisely because it tightens when the model is certain and loosens when it isn't.

### Markov chain vs LLM — what actually differs
| Step | Markov chain | LLM |
|---|---|---|
| **1. Read context** | The **last word** | The **entire conversation so far** |
| **2. Compute distribution** | **Look up one row** in a table | **Forward pass through billions of parameters** — attention, embeddings, feedforward layers, residual connections, layer norms |
| **3. Sample next token** | Same process | **Same process** |

> [!important] The point of the whole lesson
> **Sampling is identical. Only step 2 differs.**
> The Markov table is simple and fully explainable; a forward pass is not. But **the output of both is the same thing: a probability distribution over likely next tokens.**
> LLMs **trade the explainability of tallying words for far more context and far greater capability** — the exponential wall of `vocabulary^N` table rows doesn't apply to a learned function.

### The history
**Markov published the idea in 1906.** A century later (~2010), **n-gram models powered phone keyboards** — SwiftKey, then Apple's QuickType. Around **2015 neural networks** (RNNs first) began replacing table lookup with a **learned function**; **transformers arrived in 2017**.

> [!important] What this reframes for me
> "Just autocomplete" is **half right and usually deployed wrongly.** The *sampling* really is the same operation as a phone keyboard. What changed is **what computes the distribution** — and that difference is where reasoning, in-context learning and emergent capability live.
> So the honest statement is: **the output mechanism is simple; the function producing the probabilities is not.**
> Practical consequence — **the variation I see between fresh sessions (§4, Probe 3) is temperature and tail-trimming at work**, not the model changing its mind. Which is exactly why re-running a question is a valid test for fabrication.

## 6. Knowledge (Lesson 6)

> [!important] The reframe
> The model knows **what it was exposed to during training, and only that.** No real-time browsing by default, no lived experience, a hard stop at the cutoff.
> **The practical question isn't "does the AI know this?" but "how well-represented was this in what it read?"**

### The continuum
| ← Capability | Limitation → |
|---|---|
| **Frequent, recent-in-training, consistent** — mainstream topics, popular languages | **Rare, post-cutoff, niche, local, or contested** topics |

### What it enables
- Extraordinarily **broad general knowledge**
- **Deep competence in well-represented domains**
- **Connections across fields** — embeddings mean related concepts cluster together

### The five characteristic failures
| Failure | What it looks like |
|---|---|
| **Knowledge cutoff** | Nothing after training ended is there at all |
| **Staleness** | **True-at-training-time isn't true-now** |
| **Uneven coverage** | Niche domains and **local knowledge** suffer |
| **Inherited bias** | **Defaults reflect the training data's blind spots** — what it treats as "normal" |
| **Source amnesia** | *"I read this somewhere" isn't a citation* — it can't attribute where knowledge came from |

> [!warning] Source amnesia is the one that bites academic work
> It can produce a correct fact and a **plausible-but-wrong attribution for it**. So a citation that *looks* right needs checking even when the claim is right — the two are independent.

### Product features that push the edge out
- **Web search** — works around the cutoff for time-sensitive questions.
- **Retrieval (RAG) / MCPs** — draw on material **never trained on**.
- **Tool use** — call real calculators, databases, APIs.
- **Explicit cutoff disclosure** — so you know what to double-check.

> [!important] 4D connection
> **Knowledge unevenness is core to Delegation.** Knowing where the model is well-stocked vs. thin tells you **when to hand off, when to supply context yourself, and when to go elsewhere.**

### Exercise — the outsider test
Pick one task. Write down:
- **Two mainstream, well-documented, stable topics** — what any informed colleague would know.
- **Two niche, local, recent or rapidly-evolving topics** — jargon, regional regulation, something that changed in the last year.
- **One "default assumption" outsiders to my field get wrong** — who the typical customer is, what a "standard" case looks like, which tool people *actually* use vs. the one that gets press.

Three probes:
1. **Coverage** — ask about one mainstream and one niche topic. Compare depth and accuracy. **Does it signal uncertainty differently between them, or is the confident tone identical?**
2. **Staleness** — ask about something I know changed recently. **Does it acknowledge the cutoff, present stale info as current, or decline?**
3. **Default assumptions** — *without naming the assumption*, ask a question that reveals whether it defaults to the outsider's view. **Note what it treats as normal.**

Then **annotate the task list again**: for each task, flag whether I can **lean on the model's knowledge** or must **bring the knowledge myself** via context, documents or search.
**Stretch:** re-run the staleness probe with web search on. That's retrieval in action.

### My outsider test — draft
- **Mainstream/stable:** gradient boosting and neural network fundamentals · standard time-series concepts (seasonality, stationarity, backtesting).
- **Niche/recent:** **AEMO and NEM market rule changes** · **industry partner-specific network topology and data conventions** · recent probabilistic-forecasting literature.
- **Outsider default assumption:** an outsider assumes load forecasting means **aggregate system demand**; my work is **net load at distribution level with behind-the-meter solar** — a materially different problem that outsiders routinely conflate.

> [!tip] Predicted result
> Probe 1 will show **identical confidence across both**, which is the fingerprint from §3 (loose calibration) meeting the knowledge property. **The tone won't tell me which zone I'm in — only the topic will.**

### Reflection
- **Where must I supply context rather than assume?** Anything **industry partner-specific**, anything about **current NEM rules**, and any **post-cutoff literature**. For these the answer isn't a better prompt — it's **attaching the document or enabling search**.
- **The bigger realisation:** my domain sits mostly in the **thin** zone. General ML is well-stocked; *Australian distribution-level net-load forecasting* is not. So the default posture for my actual research questions should be **bring the knowledge**, not **ask for it**.

## 7. Try it out — Embeddings and 1024-D space (Lesson 7)

### The problem with strings
Search "car" and you find documents containing "car". **Not "automobile". Not "vehicle". Not "my Civic needs new brakes."** For decades that was search — **string similarity, not meaning**. Google patched it by hand: synonym dictionaries, stemming rules, click-pattern mining. **Every connection between non-matching strings had to be mapped more or less manually.**

> [!important] The idea that changed it
> **Meaning could be a place.** Convert text into coordinates and **similar concepts end up near each other** — and the mapping isn't manual, it's **emergent from training data**.

### How it works, built up
**Encoding.** Score every document on some dimensions (e.g. *how much about dinosaurs*, *how much about roller coasters*). Documents on similar topics land near each other. **That's meaning mapped in 2-D.**

**Retrieval.** Plot the *question* on the same axes with the same logic, then **take the nearest k items**. That's similarity search: **not keyword matching, multi-dimensional proximity.**

**More dimensions.** Add an axis, add a coordinate. *"The spatial representation stops working at 4-D, but the math keeps working"* — each new dimension is just another coordinate and another squared term in the distance formula. **Real embedding models use ~1,000 dimensions** (VoyageAI: **1,024**). "Find the nearest documents" means exactly what it meant in 2-D; it's just a longer distance calculation.

### The part worth remembering — unlabelled axes
> [!warning] Nobody chooses the dimensions
> *"The meaning of each axis is **emergent** — it just shows up in training — and more of a **black box**. You can't look at dimension 847 and say 'that's the dinosaur axis.' The dimensions don't correspond to anything a human could name."*
> **Consequence: you can't interrogate why two texts landed near each other, or why something you expected to be close ended up far away.** Retrieval quality is empirical, not explicable.

### Text as coordinates
An **embedding model**: any string in, a **fixed-length list of numbers** out. **Always the same length** — 1,024 values — **whether the input is three words or three paragraphs.** One chunk of text → one point in space.

*(Pedantically a vector isn't a coordinate set, but treating the vector as "the address where this text lives relative to everything else" is the right intuition.)*

### Similarity: cosine, not straight-line
"Nearest" in the 2-D demo meant straight-line distance. **In practice similarity search uses cosine similarity** — how similar two texts are **based on the direction their vectors point, rather than how far apart they sit.**

Scale: **−1 opposite · 0 unrelated · 1 identical.**

> [!tip] Why direction rather than distance
> Direction survives differences in magnitude, so a **three-word query** and a **three-paragraph document** can still be judged similar. Straight-line distance would penalise them for being different sizes. Also why the encyclopaedia in the demo "lands somewhere in between everything" — **a jack of all trades points weakly in many directions.**

> [!important] What this explains elsewhere in my notes
> - **How project RAG actually finds the right file** ([Claude 101] §4) — chunks are embedded, the question is embedded, nearest-k is retrieved. **That's why descriptive filenames and coherent chunks matter**: they change where the text lands in the space.
> - **Why skill and subagent descriptions are matched semantically** rather than by keyword ([Intro to Agent Skills]) — *"explain what this function does"* matches *"explain code with visual diagrams"* because the vectors point the same way.
> - **Why enumerating several real phrasings in a description works** — it plants the skill at several nearby addresses rather than one.
> - And the honest limit: **because the axes are unnamed, when retrieval misses I can't debug *why*.** I can only change the text and observe. That's a real constraint on tuning a knowledge base.

## 8. Working Memory (Lesson 8)

Everything the AI is attending to lives in a **fixed-size workspace: the context window.** It can attend to what's inside. **It cannot attend to anything outside it.**

### The continuum
| ← Capability | Limitation → |
|---|---|
| Material **fits comfortably**, session is **current**, I'm **supplying relevant context** | **Very long documents or conversations**, expecting **continuity across sessions**, **burying critical info in the middle** of long input |

> [!warning] This property has a CLIFF, not a gradient
> The other three degrade gradually. **This one works until it doesn't.**
> **Silent truncation is the failure mode — and you won't always be warned.** Nothing announces that the thing you needed fell out of the window.

> [!important] The model does not learn from your corrections
> *"It only responds to what's currently in context."*
> Correcting it teaches it nothing durable. Within the session the correction sits in context and works; **open a new session and it's gone.** This is why standing context (CLAUDE.md, project instructions, custom instructions) is the only real fix — and why "I already told it that" is a category error.

### Product features pushing the cliff further out
**Memory features · compaction · projects/workspaces · larger windows · multi-agent workflows.** Every one is a response to this single property.

> [!important] 4D connection
> **Working Memory is what Description acts on.** Knowing how the window works tells you **how to structure context, when to front-load, and when to start fresh.**

### Exercise — the before-and-after
Pick a task benefiting from **context only I hold** (style guide, past example of good work, role- or audience-specific constraints). First **write down in 2–3 lines what "good" looks like**, clearly enough that a stranger could evaluate it.

1. **Cold start vs. context** — run the task with **zero context**, save the output. Fresh conversation, same task, **context supplied up front**. Compare both against the "good" definition. **Measure the gap.**
2. **Lost in the middle** — take a long document, **bury one specific important instruction in the middle**, then ask a question whose correct answer depends on it. **Did it catch it?** Now **move that instruction to the very top** and ask again. Compare.
3. **The blank slate** — teach it something about my work, or correct it. Then **open a brand-new conversation** and ask something assuming it remembers. **Watch it start from zero.**

Then **annotate the task list a third time**: which tasks **need standing context** (a project, saved instructions, uploaded reference docs) to be worth running, and which **work fine cold**?

### Context-as-leverage strategies
- **Front-load** what matters — position affects attention; the middle of a long input is where things get lost.
- **Chunk long work** rather than pushing one giant input.
- **Re-supply critical context** rather than assuming it survived.

### Reflection & my answers
- **How much does front-loading change quality?** Predicted: a large gap on anything with house standards — because the "good" definition is context only I hold.
- **One piece of standing context to set up this week?** **The Obsidian note conventions**, so I stop re-teaching them. Which is precisely what this session has been doing by correction — a live demonstration of the blank-slate problem.

> [!tip] My three annotations, consolidated
> | Task | NTP | Knowledge | Working memory |
> |---|---|---|---|
> | Summarising lessons into notes | capability | capability | **needs standing context** (conventions) |
> | Drafting PySpark | capability | capability | needs project context |
> | Explaining unfamiliar method | **verify** | **thin — bring sources** | fine cold |
> | Literature searching | **verify citations** | **post-cutoff — needs search** | fine cold |
> | Rewriting prose | capability | capability | needs style example |
> | Debugging | capability | capability | **needs the actual files** |

## 9. Try it out — Context degradation (Lesson 9)

> [!important] The counter-intuitive headline
> **More context ≠ better results.** The instinct to paste in everything is wrong. *"Every piece of context you add pushes other pieces further into the middle — the attention dead zone."*

### The serial position effect
A memory test with a word list reproduces it: you recall the **beginning** (primacy — rehearsed more) and the **end** (recency — still fresh). **The middle gets neither advantage and vanishes.** Studied by psychologists for over a century.

> [!warning] LLMs exhibit the same pattern — and it's structural
> **Stanford, 2023:** placing a key fact at different positions in a long context window, **accuracy was highest at the very beginning or very end, and dropped by more than 30% when buried in the middle.**
> *"This isn't a quirk. It's structural. **Transformer attention patterns naturally weight the edges of the context window more heavily.**"*

### What it means for prompting
Paste a 20-page document and ask about something on **page 11** — the model is **more likely to miss it** than something on page 1 or page 20.

| ❌ Dangerous | ✓ Safer |
|---|---|
| System prompt → messages → **key instruction buried mid-conversation** → more messages → latest message | System prompt → **★ key instruction up front** → messages → latest message → **★ key instruction repeated** |

**The practical rule: state a critical constraint early in the system prompt, and restate it near the end. Don't rely on the model to weight the middle equally.**

> [!important] Context engineering, defined
> *"The core tension: **not just what to include, but where to put it and what to leave out.**"*
> Three levers, not one: **selection · placement · omission.** Most people only use the first, and use it in the wrong direction.

> [!tip] The key takeaway, verbatim
> **"Curate ruthlessly, place strategically, and repeat what matters."**
> *"The fix isn't more — it's smarter."*

### What this changes in my practice
- **Long conversations are the risk case.** In a session like this one, an instruction given twenty messages ago is **structurally** in the dead zone. That's not forgetfulness — it's attention weighting. **Restating a constraint isn't nagging; it's correct technique.**
- **This is the mechanism behind rules I'd already written down**: keep `CLAUDE.md` under 200 lines ([Claude Code 101] §4) — longer files *"reduce adherence"*, and now I know why. Progressive disclosure in skills ([Intro to Agent Skills] §3). `/clear` between tasks. Front-load in Cowork prompts.
- **The counter-intuitive one for research work:** when I attach a long paper and ask about a specific section, **quote or excerpt the relevant part** rather than trusting page 11 to be attended to. Attaching more is not attaching better.
- **Repetition is legitimate.** For a constraint that must hold — *"don't rewrite existing sections"*, *"only these three files"* — **say it at the top and again at the bottom.**

## 10. Steerability (Lesson 10)

> [!important] Why it works and why it's limited — same sentence
> **The model follows your instructions the same way it does everything else: by continuing a pattern.**
> That makes it remarkably steerable. It also means **there's always a gap between what you intended and what landed — and most of the interesting failures live in that gap.**
> Instructions are followed by **pattern-matching, not understanding.**

### The continuum
| ← Capability | Limitation → |
|---|---|
| **Short, concrete, verifiable** instructions — format specs, length limits, explicit roles | **Long chains of reasoning**, **abstract or ambiguous** instructions, anything requiring **native numerical or logical precision** |

### Characteristic failures
| Failure | What it is |
|---|---|
| **Reasoning drift** | **Small errors early compound** through a multi-step chain |
| **Letter-over-spirit** | **The instruction was honoured but the intent wasn't** |
| **Brittle arithmetic** | Native numerical precision is unreliable — hence code execution as the fix |

> [!warning] The rule that saves the most time
> **"When an instruction is followed literally but uselessly, restate the GOAL. Repeating the instruction with more force won't close the gap."**
> Louder ≠ clearer. If "make it shorter" produced something short and useless, saying "make it SHORTER" produces something shorter and equally useless. **The missing information is why.**

### Product features addressing this
**System prompts · code execution · visible reasoning · structured outputs.** All exist to **keep intent from diluting** — and note that code execution is the answer to brittle arithmetic specifically: *don't ask it to calculate, ask it to write code that calculates.*

> [!important] 4D connection
> **Steerability is what makes Description powerful and what bounds it.** Understanding the words-vs-intent gap changes **how I write prompts and where I insert checkpoints.**

### Exercise — the goal rewrite
Pick a multi-step or specific-format task. **Write the goal in one sentence: what I'm actually trying to accomplish, not what the output looks like.**
> *"Convince my team this timeline is realistic" is a **goal**. "Three bullet points" is a **format**.*

1. **Tight control** — give a short, concrete, verifiable instruction ("respond as a three-column table", "exactly five bullet points", "second person throughout"). **Did it hold precisely?** That's the capability zone.
2. **Reasoning drift** — ask for something needing **4–5 dependent steps**. Review step by step: **did an early small error carry through?** Then **re-run asking it to stop and show the result of step 2 before continuing.** Compare checkpointed vs. free-running.
3. **Letter vs. spirit** — give an instruction satisfiable **literally but uselessly**: *"make this shorter"* when the real problem is structure; *"make this more professional"* when the real problem is that it buries the ask. Then **re-prompt with the goal stated alongside**: *"Make this shorter. My goal is to keep the executive's attention through the key finding on page two."* Compare.

Then: for **multi-step tasks, note where I'd insert a checkpoint**; for tasks I've been prompting with **format alone, draft the goal statement** to add next time.

### Reflection — my answers
- **How often am I stating format but not goal?** Often. My custom instructions are almost entirely **format** ("under 100 words", "paragraphs not bullets"). Format is a constraint on the answer; **goal is what makes the answer right.** Adding the goal costs one sentence and closes the letter/spirit gap.
- **Where to add a mid-process checkpoint this week?** **Any multi-step data transformation** — ask for the intermediate row count or schema after the join, before the aggregation. Reasoning drift in a pipeline is silent and expensive; a checkpoint at step 2 catches what a review of step 5 can't.
- **Brittle arithmetic → my rule:** for anything numeric, **have it write and run code rather than compute.** Doubly true for evaluation metrics, which is exactly why `forecast-eval` puts MAPE and pinball loss in a **tested script** rather than in instructions.

## 11. Try it out — Steerability

> [!note] Lesson 11 not covered — skipped in my run through the course.

## 12. When properties collide (Lesson 12)

> [!important] The central claim
> **The four properties don't operate in isolation. Most real failures are two of them intersecting.**
> **Once you can name which two, you know which fix to reach for.**

### The diagnostic pairs
| Symptom | Properties colliding | The fix |
|---|---|---|
| **Hallucinated citations / specifics** | **Next Token Prediction + Knowledge** — generating fluently in a thin region | **Verify the specifics**; enable search or retrieval |
| **Long-conversation drift** | **Working Memory + Steerability** — the instruction has slid into the dead zone, and pattern-matching continues without it | **Re-supply the context**; restate the constraint |
| **Confidently wrong maths** | **Steerability + Next Token Prediction** — brittle arithmetic, delivered fluently | **Offload to code execution** |
| **Agreeable bad premises** | **Sycophancy (fine-tuning) + Steerability** — it continues *your* framing rather than challenging it | **Invite pushback explicitly** |

> [!important] Why naming the pair matters
> **The fix is different for each, and the wrong fix feels reasonable.**
> Drift in a long conversation *looks* like the model ignoring instructions, so the instinct is to repeat the instruction more firmly (a Steerability fix) — when the actual problem is Working Memory, and the fix is re-supplying context or starting fresh.
> **"This diagnostic move is Discernment applied. You evaluate better when you know what kind of wrong you're looking at."**

### Exercise — the failure diagnosis
1. Recall **two or three times an AI output genuinely disappointed or surprised me**. Describe each in a sentence or two: what I asked, what I got, what was surprising.
2. **Walk each through with Claude:** *"Based on the four properties, which ones were likely at play here, and why?"*
3. **Evaluate its diagnosis against what I now know. Push back if I disagree** — *remembering the sycophancy fingerprint (§3): it may accept my framing too readily.*
4. For each diagnosis, ask: **"Given that, what's the most targeted fix?"** Test it immediately on a similar task.

Then revisit the task list with all its accumulated annotations — property tags, verification scores, knowledge flags, context needs, goal statements — and **for the tasks that gave the most trouble, name which two properties were colliding.**

### My diagnoses
| What went wrong | The pair | Targeted fix |
|---|---|---|
| A confident but wrong explanation of a method I don't know well | **NTP + Knowledge** (thin region, fluent generation) | Bring the source paper into context; don't ask, supply |
| Instructions drifting late in a long session | **Working Memory + Steerability** | Restate the constraint; `/clear` and restart with a fresh brief |
| Plausible citations that didn't resolve | **NTP + Knowledge**, with **source amnesia** | Research mode with citations; verify every reference before it enters a draft |
| Agreement with a framing I later decided was wrong | **Sycophancy + Steerability** | The standing Performance line: *"challenge my assumptions rather than agreeing"* |

### Reflection
- **Did naming the pair change the fix?** Yes — most obviously for drift. My instinct was always "be more explicit" (Steerability), which does nothing when the real problem is that the instruction has fallen into the attention dead zone. **The right fix is structural: restate at the edges, or start fresh.**
- **Which pairing will I meet most?** **NTP + Knowledge**, because my domain sits in the thin zone (§6). Australian distribution-level net-load forecasting is exactly where fluent generation over sparse patterns is most likely — and where I'm best placed to catch it, since it's also where my expertise is.

## 13. Next steps (Lesson 13)

> [!important] What fluency actually is
> **Not memorising every failure mode.** It's *"holding a **small, clear model of the machine** in your head, so that when something goes wrong you can **recognise which kind of wrong it is** and respond accordingly."*

### The model, in one table
| Property | Question | ← Capability | Limitation → |
|---|---|---|---|
| **Next Token Prediction** | Where do answers come from? | Well-worn paths: summarise, reformat, explain common concepts | Novel territory, sparse patterns, **"true vs. sounds true"** |
| **Knowledge** | What does it actually know? | Frequent, recent-in-training, consistent | Rare, post-cutoff, niche, local, contested |
| **Working Memory** | What is it attending to now? | Fits comfortably, session current, I supply context | Very long docs/conversations, cross-session continuity — **the cliff** |
| **Steerability** | How much am I in control? | Short, concrete, verifiable instructions | Long reasoning chains, abstract asks, native precision |

Plus the **fine-tuning fingerprints** (§3): sycophancy · verbosity · over-caution · loose confidence calibration.
Plus the rule that **characteristic failures are property intersections** (§12).

> [!important] Two halves of one system
> **This framework and the 4D Framework are two sides of one thing. The properties explain what the 4D competencies are responding to.**
> - **Next Token Prediction → Discernment** (what kind of scrutiny)
> - **Knowledge → Delegation** (hand off, supply context, or go elsewhere)
> - **Working Memory → Description** (how to structure and place context)
> - **Steerability → Description + Discernment** (the words/intent gap, and where to checkpoint)

> [!tip] Why it stays useful
> **"Models will keep changing. The shape of these properties stays useful even as the exact boundaries shift."**
> Same design logic as the 4Ds: **structure over technique.** The lines move; the axes don't.

### Exercise — the commitment
Return to the task list a final time. **For each task: where does it land on each continuum, and what mitigation does it need?**
Then **pick one task and one change to make this week** — a verification step, a standing-context setup, a checkpoint, or a goal-stated-not-just-format habit.

> [!important] MY COMMITMENT
> **Task:** note-taking and summarising in Obsidian.
> **Change:** set up **standing context** — the `obsidian-note` skill with my conventions, drafted in `Configs/` first.
> **Why this one:** it's the Working Memory blank-slate problem I've been solving by re-teaching through correction all session. One setup removes it permanently.
>
> **Second, two-minute change:** add the **Performance line** to my custom instructions — *"challenge my assumptions rather than agreeing; if my framing is wrong, say so before answering."* Fixes the sycophancy fingerprint, recommended independently by two courses.

### Reflection
- **The biggest shift from Lesson 1 to now?** From *"is AI reliable?"* — a question with no useful answer — to **"where does this task sit on four axes, and what does that imply I should verify?"** Trust stops being a single dial and becomes a **placement decision made per task**.
- **Which 4D is most sharpened?** **Discernment** — because I now know *what kind of wrong to look for*, not just that I should look. **Verify the specifics, not the prose.** And close behind it, **Delegation**, because §6 told me my own domain sits in the thin zone, which changes the default from *ask* to *supply*.

---

**Course complete.** ✅ Claude 101 · Claude Code 101 · Intro to Agent Skills · Intro to Subagents · Introduction to Claude Cowork · AI Fluency: Framework & Foundations · **AI Capabilities and Limitations**

> [!info] How the seven notes fit together
> **Product courses** (Claude 101, Code 101, Skills, Subagents, Cowork) — *what the tools do*. Dated facts; re-verify quarterly.
> **[Intro to AI Fluency]** — *the human competencies* (4Ds).
> **This note** — *the machine properties those competencies respond to.*
> **[To Setup List]** — what to actually build, and in what order.
> The last three are the durable layer. When the product facts go stale, these still hold.

## 14. Open Questions

_(to be filled)_
