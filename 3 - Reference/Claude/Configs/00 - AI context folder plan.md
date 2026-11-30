---
title: AI Context Folder — Build Plan
tags:
  - ai
  - config
  - plan
  - portability
type: plan
status: draft
created: 2026-09-10
updated: 2026-09-10
---

# AI Context Folder — Build Plan

> [!important] This is the plan only. Nothing has been built. Correct this file, then I execute it.

---

## 0. Recommendation

Do not build a new folder. You already built two thirds of this on 30 August: `3 - References/Claude/Configs/` holds `custom-instructions.md`, `cowork-global-instructions.md`, `Claude Code Personal CLAUDE md.md` and `ai-delegation-map.md`, each already carrying the source-of-truth header and a `deployed-to:` field. The convention is sound. What is wrong is the shape: the folder is named after a vendor, the same facts are written out in full inside two separate files, and a third fork of the same content sits in `3 - References/AI Assitance/Custom Instruciton for CGPT.md` untouched since February.

So the job is a restructure, not a build. Split what exists into vendor-neutral **modules** that each state a fact once, and treat every per-AI instruction file as an assembled **deployment** built from those modules. Migrating to ChatGPT then means assembling a different deployment from the same modules, not rewriting your life story into a new box.

---

## 1. Evidence the current shape is already failing

Three concrete instances, found while reading the vault today.

**Drift between the vault and the deployment.** `Configs/custom-instructions.md` says you target PhD submission in **March 2028**. The text actually live in Claude's chat settings says **December 2028**. You edited the deployment and did not edit the source, which is precisely the failure the source-of-truth header exists to prevent. A single `identity.md` module makes this impossible, because both surfaces would read one line.

**Drift between surfaces.** The identity paragraph, the mentor rule, the CFA rule, the coding rules and the email format are written out in full in both `custom-instructions.md` and `cowork-global-instructions.md`. Same facts, two files, already diverging: the Cowork copy says March 2028 and adds the Obsidian rules; the chat copy adds the Anki format and the evenhandedness rule.


**Bonus defect, unrelated but worth fixing while we are here:** your Cowork global instructions name `0 - Inbox` as the fallback folder. That folder does not exist in the vault. The 30 August note in that file claims it was corrected to "match the actual vault root" — it does not. Either create the folder or change the instruction.

---

## 2. Target structure

Under `3 - References/AI Context/` — vendor-neutral name, so it survives you leaving Claude.

```
3 - References/AI Context/
├── 00 - README.md              map, and the migration procedure
├── modules/                    facts, stated once, vendor-neutral
│   ├── identity.md             who I am, current constraints, deadlines
│   ├── working-style.md        concision, paragraphs, accuracy, browse-and-cite, do-not-agree
│   ├── output-formats.md       Anki, email, deliverable defaults
│   ├── role-mentor.md
│   ├── role-cfa-tutor.md
│   ├── role-phd-assistant.md
│   ├── role-coding-assistant.md
│   ├── vault-structure.md      Obsidian rules, including what is off limits
│   ├── drive-structure.md      GENERATED, not typed
│   ├── domain-phd.md           topic, supervisors, papers in flight, submission plan
│   ├── domain-pynnlf.md
│   ├── domain-pynrpf.md
│   ├── domain-industry-partner.md       plus the data-handling red lines
│   └── delegation-map.md       moved from Configs/ai-delegation-map.md
├── deployments/                assembled, paste-ready, one per surface
│   ├── claude-chat.md
│   ├── claude-cowork.md
│   ├── claude-code-CLAUDE.md
│   ├── chatgpt-custom-instructions.md
│   ├── chatgpt-project-phd.md
│   └── generic-system-prompt.md
├── snapshots/                  dated, read-only, never hand-edited
│   └── claude-memory-2026-09-10.md
└── skills-index.md             what each skill does, and its non-Claude equivalent
```

**The one rule that makes it work:** a fact is written in exactly one module. A deployment never states a fact of its own — it only assembles modules and adds the wording that surface needs. Every deployment carries `built-from:` (the module list) and `built-on:` (a date), so a module edited after that date visibly stales its deployments.

---

## 3. What happens to the existing files

| Existing | Action |
|---|---|
| `Configs/custom-instructions.md` | Split into modules; the file becomes `deployments/claude-chat.md` |
| `Configs/cowork-global-instructions.md` | Split into modules; becomes `deployments/claude-cowork.md` |
| `Configs/Claude Code Personal CLAUDE md.md` | Becomes `deployments/claude-code-CLAUDE.md` |
| `Configs/ai-delegation-map.md` | Moves to `modules/delegation-map.md` unchanged — it is already vendor-neutral |
| `Configs/ai-declaration-templates.md`, `acknowledgement-templates.md` | Leave in place. They are thesis artefacts, not AI configuration |
| `AI Assitance/Custom Instruciton for CGPT.md` | Delete after `deployments/chatgpt-custom-instructions.md` supersedes it. I will say so explicitly when I do |
| `AI Assitance/Shortcuts CGPT.md`, `Framework for Coding Assistant.md` | Read first, then fold in or leave. Not yet reviewed |
| `Claude/Skills/` | Stays put. Skills are a Claude-specific packaging format; `skills-index.md` is what carries them across |
| Rest of `Claude/` (the 101 notes) | Stays put. Learning material, not context |

---

## 4. ChatGPT migration specifics

Since ChatGPT is the live target, the deployment is shaped to its boxes, not to Claude's.

ChatGPT's custom instructions have two fields, and since 25 July 2026 each holds a little over 5,000 characters, up from about 1,500. Your current Claude chat instruction is roughly 4,700 characters, so it now fits in a single field where a year ago it would not have. Treat this as needing verification — the sources below are secondary, not OpenAI documentation, so I will confirm the live limit inside the settings box before sizing anything. Plan for the older 1,500-character constraint as a fallback: `identity.md` and `working-style.md` in the "about you" field, the role modules in the "how to respond" field, and the domain modules pushed into ChatGPT Projects, which carry their own instruction box.

Claude's memory does not migrate. It is auto-generated, it changes without you, and there is no import path into ChatGPT. So it is captured as a dated snapshot, read once for anything worth promoting into a module, and then left alone as a historical record. Do not maintain it.

---

## 5. Sequence

**Phase 0 — reconcile, before anything moves.** Settle March versus December 2028. Settle the `0 - Inbox` question. Confirm the ChatGPT field limit in the live settings box. Roughly fifteen minutes, and it is yours, not mine.

**Phase 1 — extract modules.** Mechanical. I split the two config files into the module set above, changing no wording except where the two copies disagree, and I list every disagreement for you to rule on rather than picking one. This is the bulk of the work, maybe an hour.

**Phase 2 — assemble deployments.** Claude chat and Cowork first, so nothing you rely on today breaks; then ChatGPT. Each gets a `built-from`/`built-on` header. You paste them into the four settings boxes.

**Phase 3 — snapshots and generated structure.** Claude memory snapshot exported. `drive-structure.md` produced by a script against the Drive folders, with the generating command recorded in the file so it can be regenerated rather than edited.

**Phase 4 — maintenance.** A monthly scheduled task that reads every module's `updated:` date, compares it against each deployment's `built-on:`, and tells you which settings boxes are stale. Without this the structure decays exactly like the February ChatGPT file did.

---

## 6. What I need from you

Rule on Phase 0's three items. Confirm the folder name `AI Context` and the module list — particularly whether the domain modules should be four files or one. Confirm you want `Custom Instruciton for CGPT.md` deleted rather than archived.

---

## Sources

- [ChatGPT Triples Custom Instructions Limit — MindStudio](https://www.mindstudio.ai/blog/chatgpt-custom-instructions-character-limit)
- [ChatGPT Custom Instructions Now Hold 5,000 Characters — LaunchReady](https://launchready.ai/insights/ai-readiness/chatgpt-custom-instructions-5000-characters-owner-playbook)
