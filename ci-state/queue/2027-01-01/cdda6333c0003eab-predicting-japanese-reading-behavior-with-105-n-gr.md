# REVIEW: Predicting Japanese Reading Behavior with 105 N-gram Models and Four Neural Language Models: Training Data, Perplexity, and Reading Stage

- Status: **pending_review** (nothing is published automatically)
- Source: arXiv cs.CL (Computation and Language) (research, reliability 0.7)
- Link: https://arxiv.org/abs/2612.49560
- Published: 2027-01-01T05:00:00+00:00
- Score: 1.04 {'reliability': 0.7, 'relevance': 0.6, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Warnings
- Threads post is 527 chars (> 500).
- X post is 309 chars (> 280).
- Fact-check: not in the source: Instagram caption: '—how long a reader first looks at a word—' (defining first-fixation time this way is not stated in the source text)

## Images (carousel, in order)
![slide 1](cdda6333c0003eab-predicting-japanese-reading-behavior-with-105-n-gr-01.png)
![slide 2](cdda6333c0003eab-predicting-japanese-reading-behavior-with-105-n-gr-02.png)
![slide 3](cdda6333c0003eab-predicting-japanese-reading-behavior-with-105-n-gr-03.png)
![slide 4](cdda6333c0003eab-predicting-japanese-reading-behavior-with-105-n-gr-04.png)
![slide 5](cdda6333c0003eab-predicting-japanese-reading-behavior-with-105-n-gr-05.png)
![slide 6](cdda6333c0003eab-predicting-japanese-reading-behavior-with-105-n-gr-06.png)
- Image warning: card.number '11/20' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 74 to 70 chars.

## Confidence: high — All numbers and comparisons are taken directly from the provided abstract.

## Threads
```
Simple n-gram models predict first-fixation time better than neural networks in 11 of 20 paired comparisons. Researchers tested 105 n-gram models against 4 neural language models using 40,769 eye-tracking observations from 29 readers of 64 Japanese newspaper articles. Simple models better predicted "first-fixation time" in 11 of 20 comparisons supported by simultaneous intervals, while differences in first-pass time, total dwell time, and revisits are less clear.

Should AI be designed to scan text the same way humans do?
```

## X
```
Simple n-gram models predict first-fixation time better than neural networks in 11 of 20 comparisons.

In 11 of 20 paired comparisons supported by simultaneous intervals, the models better predicted first-fixation times across 40,769 observations.

Should AI models be benchmarked on how humans actually read?
```

## Instagram
```
Simple n-gram models predict first-fixation time better than modern neural networks in certain comparisons.

A new study tested 105 n-gram models against 4 neural language models using 40,769 observations of people reading Japanese newspapers. The models were better at predicting "first-fixation time"—how long a reader first looks at a word—in 11 of 20 comparisons supported by simultaneous intervals.

Researchers found that increasing the amount of training data generally improves both perplexity and prediction of reading behavior. However, neural models did improve when they accounted for the order in which each reader encountered text.

Is human-like reading behavior a good benchmark for AI accuracy?

#ai #nlp #research #japaneselanguage #machinelearning
```

**Opinion line:** 

## Facts used (check each against the source)
- n-grams predict first-fixation time better in 11 of 20 paired comparisons
- 29 readers of 64 Japanese newspaper articles
- 40,769 reading observations
- 105 n-gram language models
- four contemporary neural language models
- Adding this predictor improves held-out first-pass prediction for all four neural models.

**Editor notes:** Note that the 'n-gram' models are the simpler, older statistical models compared to 'neural' models like GPT. [auto-shortened: threads_post]

## Source text (as collected from the feed)

arXiv:2612.49560v1 Announce Type: new Abstract: Does a language model that predicts the next word more accurately also predict how people read more accurately? I investigate this question using eye movements from 29 readers of 64 Japanese newspaper articles. First, I train 105 n-gram language models by varying the length of the context, the amount of training data, and the sample of training documents. Increasing the amount of training data generally improves both perplexity and prediction of reading behavior. Among models trained with the same amount of data and context length, however, the association is much weaker; the evidence does not establish a reversal. Second, I compare five full-data n-gram models with four contemporary neural language models on the same 40,769 reading observations. On unseen articles, n-grams predict first-fixation time better in 11 of 20 paired comparisons supported by simultaneous intervals, whereas differences in first-pass time, total dwell time, and revisits are less clear. Third, I calculate surprisal from the order in which each reader has encountered text. Adding this predictor improves held-out first-pass prediction for all four neural models. The results distinguish the roles of training conditions, reading stage, and the textual context encountered by individual readers.
