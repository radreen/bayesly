# REVIEW: Right Answer, Wrong Register: Evaluating Frontier LLMs on Code-Switched Moroccan Darija

- Status: **pending_review** (nothing is published automatically)
- Source: arXiv cs.CL (Computation and Language) (research, reliability 0.7)
- Link: https://arxiv.org/abs/2612.15506
- Published: 2026-12-11T05:00:00+00:00
- Score: 0.91 {'reliability': 0.7, 'relevance': 1.0, 'novelty': 1.0, 'fresh_bonus': 0.18, 'niche_research_penalty': -0.15}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](246982eb155ead0b-right-answer-wrong-register-evaluating-frontier-ll-01.png)
![slide 2](246982eb155ead0b-right-answer-wrong-register-evaluating-frontier-ll-02.png)
![slide 3](246982eb155ead0b-right-answer-wrong-register-evaluating-frontier-ll-03.png)
![slide 4](246982eb155ead0b-right-answer-wrong-register-evaluating-frontier-ll-04.png)
![slide 5](246982eb155ead0b-right-answer-wrong-register-evaluating-frontier-ll-05.png)
![slide 6](246982eb155ead0b-right-answer-wrong-register-evaluating-frontier-ll-06.png)
- Image warning: card.confidence_reason trimmed from 80 to 70 chars.

## Confidence: high — The source provides specific model names, sample sizes, and clear failure modes.

## Threads
```
Even the smartest AI models struggle to match the way Moroccans actually text.

A new 60-item benchmark shows Gemini 3.1 Flash-Lite and Claude Sonnet 5 often answer Arabizi in formal Modern Standard Arabic. They also tend to follow the surface presence of French in a prompt.

Should AI adapt to how people actually talk or stick to formal grammar?
```

## X
```
Top AI models are failing the "vibe check" for Moroccan Darija.

Gemini 3.1 Flash-Lite and Claude Sonnet 5 often collapse Arabizi prompts into formal Arabic.

Should AI match your slang or stick to formal grammar?
```

## Instagram
```
AI models are having a hard time keeping up with Moroccan Darija.

A new diagnostic benchmark of 60 items tested Gemini 3.1 Flash-Lite and Claude Sonnet 5 on real-world messaging. The result? "Register infidelity."

The models often get the facts right but the style wrong. They tend to turn Arabizi into formal Modern Standard Arabic. Models tend to follow the surface presence of French in a prompt, answering French-containing code-switched items entirely in French—even when the question is about Morocco.

Should AI match your casual slang or always stick to formal grammar?

#ai #morocco #darija #llm #research
```

**Opinion line:** 

## Facts used (check each against the source)
- Evaluating two frontier models... Gemini 3.1 Flash-Lite and Claude Sonnet 5
- native-reviewed diagnostic benchmark of 60 items
- models frequently recover the correct content while answering in the wrong register
- collapsing an Arabizi prompt into formal MSA
- answering French-containing code-switched items entirely in French

**Editor notes:** The source mentions model versions Gemini 3.1 Flash-Lite and Claude Sonnet 5 which do not currently exist; however, per instructions, I have used only the names provided in the source text.

## Source text (as collected from the feed)

arXiv:2612.15506v1 Announce Type: new Abstract: Published benchmarks for Moroccan Arabic (Darija) evaluate large language models (LLMs) on clean, single-register input: a prompt written wholly in Darija, wholly in Modern Standard Arabic (MSA), or wholly in Latin-script Arabizi. Real Moroccan messaging does none of these consistently; it code-switches between French, Arabic-script Darija, and Arabizi, often within a single sentence. We introduce a small, native-reviewed diagnostic benchmark of 60 items that targets this gap, spanning three registers (French-Darija code-switch, Arabizi, Arabic-script Darija) and three task categories (factual QA, reasoning, instruction-following). Evaluating two frontier models from different families (Gemini 3.1 Flash-Lite and Claude Sonnet 5) with an LLM-judge protocol and manual spot-checks, we find that the dominant non-content failure is register infidelity: models frequently recover the correct content while answering in the wrong register, most clearly by collapsing an Arabizi prompt into formal MSA. A related pattern is that both models tend to follow the surface presence of French in a prompt, answering French-containing code-switched items entirely in French even when the question is about Morocco. We also present a case in which a model reproduces exactly a lexical confusion documented in our native-review log, suggesting the by-products of dataset construction are themselves a diagnostic resource. We release the items, the evaluation harness, and the running style guide. We frame this as a diagnostic probe, not a large-scale benchmark, and discuss its limitations candidly, including the absence of controlled single-register baselines needed to isolate code-switching as a causal factor.
