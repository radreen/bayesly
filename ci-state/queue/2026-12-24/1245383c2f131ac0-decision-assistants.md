# REVIEW: Decision Assistants

- Status: **pending_review** (nothing is published automatically)
- Source: arXiv cs.CL (Computation and Language) (research, reliability 0.7)
- Link: https://arxiv.org/abs/2612.37771
- Published: 2026-12-24T05:00:00+00:00
- Score: 0.91 {'reliability': 0.7, 'relevance': 1.0, 'novelty': 1.0, 'fresh_bonus': 0.18, 'niche_research_penalty': -0.15}
- Model: gemini-3.5-flash

## Warnings
- Fact-check: not in the source: The instagram_caption claims the team says the final model outputs are clearer on uncertainty (the source text states they 'faithfully express verbalized uncertainty').
- Fact-check: not in the source: The instagram_caption claims the final model outputs are clearer (the source text does not state the outputs are clearer).

## Images (carousel, in order)
![slide 1](1245383c2f131ac0-decision-assistants-01.png)
![slide 2](1245383c2f131ac0-decision-assistants-02.png)
![slide 3](1245383c2f131ac0-decision-assistants-03.png)
![slide 4](1245383c2f131ac0-decision-assistants-04.png)
![slide 5](1245383c2f131ac0-decision-assistants-05.png)
![slide 6](1245383c2f131ac0-decision-assistants-06.png)
- Image warning: card.number '~50x' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 107 to 70 chars.

## Confidence: high — All facts, model names, parameter counts, and benchmark comparisons come directly from the source abstract.

## Threads
```
A 594B model beat Claude Opus 5.5 and Gemini 4 Neon at predicting decision outcomes—at ~50x lower cost.

Researchers trained models to predict the real-world consequences of actions in plain English. A reader model uses predictions to answer verifiable forecasting questions. The study reports the outputs are shorter and better anticipate key results.

Would you let AI help you make high-stakes choices?
```

## X
```
A new 594B model predicts action consequences, beating Claude Opus 5.5 at ~50x lower cost.

It uses real-world outcomes to post-train language models on decision-making.

Would you let an AI evaluate options before you decide?
```

## Instagram
```
A 594B parameter AI model beat Claude Opus 5.5 and Gemini 4 Neon at predicting the outcomes of decisions, while running at ~50x lower cost.

Researchers set out to solve a growing problem: as AI speeds up work, human decision-making becomes the bottleneck. They trained models to predict consequences of actions in natural language, using personal, public, and scientific decision data from the web.

To post-train the system, they used Reader Outcome Rewards (ROR). A separate reader model uses predictions to answer verifiable forecasting questions, grounding evaluation in real-world results.

The team says the final model outputs are shorter, clearer on uncertainty, and better at anticipating important consequences.

Would you trust AI to weigh consequences before making a big decision?

#ai #machinelearning #llm #research
```

**Opinion line:** 

## Facts used (check each against the source)
- post-train models up to 594B parameters
- beating Claude Opus 5.5 and Gemini 4 Neon at ~50x lower cost
- predict the consequences of any action in free-form natural language
- a reader model uses the long-form prediction to answer relevant verifiable forecasting questions

**Editor notes:** Note the future model names mentioned in the arXiv abstract (Claude Opus 5.5 and Gemini 4 Neon).

## Source text (as collected from the feed)

arXiv:2612.37771v1 Announce Type: new Abstract: As execution gets faster with AI agents, we are increasingly bottlenecked by our ability to decide what to do. Superintelligence should help us make better decisions. We take a step towards this vision by training language models to predict the consequences of any action in free-form natural language. Users can then decide which action to take based on their preferences. We curate personal, public, and scientific decision instances from the web, as for decisions taken in the real-world, we can eventually know their outcomes. We ask models open-ended questions about the consequences of actions, which makes the predictions long-form, and not formally verifiable. We solve this challenge by measuring reader outcomes: a reader model uses the long-form prediction to answer relevant verifiable forecasting questions. This grounds the evaluation in real-world outcomes, creating a scalable supervision signal. Using Reader Outcome Rewards (ROR), we post-train models up to 594B parameters, leading to large improvements in their ability to predict consequences, beating Claude Opus 5.5 and Gemini 4 Neon at $\sim50\times$ lower cost. The trained model's outputs better anticipate important consequences, and faithfully express verbalized uncertainty, becoming both, more informative for readers, and shorter. We hope our work helps build language models that improve human decision making.
