# REVIEW: MinervaE: Training an Open-Source Multilingual MoE with Two Pivot Languages

- Status: **pending_review** (nothing is published automatically)
- Source: arXiv cs.CL (Computation and Language) (research, reliability 0.7)
- Link: https://arxiv.org/abs/2612.27322
- Published: 2026-12-18T05:00:00+00:00
- Score: 0.93 {'reliability': 0.7, 'relevance': 1.0, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'fresh_bonus': 0.1, 'niche_research_penalty': -0.15}
- Model: gemini-3.8-flash

## Warnings
- Threads post is 505 chars (> 500).
- Fact-check: not in the source: Threads post claim that English and Italian are used as "equal" pivot languages (source states they serve as pivot languages, but does not use the word "equal").
- Fact-check: not in the source: Instagram caption claim that English and Italian are treated as "equal" pivot languages.
- Fact-check: not in the source: Slides title/text claim that English and Italian are treated as "equal" pivot languages.

## Images (carousel, in order)
![slide 1](87c764ee223f35a8-minervae-training-an-open-source-multilingual-moe-01.png)
![slide 2](87c764ee223f35a8-minervae-training-an-open-source-multilingual-moe-02.png)
![slide 3](87c764ee223f35a8-minervae-training-an-open-source-multilingual-moe-03.png)
![slide 4](87c764ee223f35a8-minervae-training-an-open-source-multilingual-moe-04.png)
![slide 5](87c764ee223f35a8-minervae-training-an-open-source-multilingual-moe-05.png)
![slide 6](87c764ee223f35a8-minervae-training-an-open-source-multilingual-moe-06.png)

## Confidence: high — Clear technical specs and dataset metrics in arXiv abstract

## Threads
```
MinervaE is an open-source multilingual MoE trained on 8.3T tokens using both English and Italian as equal pivot languages.

The model has 20B total parameters, but only 3B are active per token. It covers 24 European languages using a bi-pivot tokenizer optimized for Italian morphology and tokenization efficiency and a three-stage pretraining pipeline. The authors released all training data, intermediate checkpoints, and documentation.

Do models need dual pivot languages, or is English-first enough?
```

## X
```
MinervaE is a 20B open MoE trained on 8.3T tokens with English and Italian as dual pivots.

Only 3B parameters activate per token across 24 languages. Checkpoints and data are fully open.

Do models need dual pivot languages, or is English-first enough?
```

## Instagram
```
MinervaE is an open-source multilingual MoE model trained on roughly 8.3T tokens, treating English and Italian as equal pivot languages.

Most open models remain English-centric. MinervaE takes a different path across 24 European languages:

- 20B total parameters, with 3B active per token
- Pretrained in three stages that progressively improve data quality
- Bi-pivot tokenizer optimized for Italian morphology and tokenization efficiency
- Full release of training data, intermediate checkpoints, and documentation

The researchers report leading scores on Italian linguistic and cultural benchmarks alongside strong general results.

Do models need dual pivot languages, or is English-first enough?

#ai #opensource #llm #machinelearning
```

**Opinion line:** 

## Facts used (check each against the source)
- MinervaE is an open-source multilingual Mixture-of-Experts (MoE) language model
- 20B total parameters, of which 3B are active per token
- Pretrained on approximately 8.3T tokens spanning 24 European languages
- English and Italian serve as pivot languages
- Releases training data, intermediate checkpoints, and comprehensive documentation
- Tokenizer optimized for Italian morphology and tokenization efficiency
- Three-stage pretraining strategy that progressively improves data quality

**Editor notes:** All numbers and architectural details verified directly from the abstract.

## Source text (as collected from the feed)

arXiv:2612.27322v1 Announce Type: new Abstract: Large Language Models (LLMs) are increasingly capable, yet the data and training processes underlying their capabilities often remain opaque. While recent open-source efforts improve reproducibility, they remain largely English-centric, limiting the study of training strategies that treat multiple languages as equally central. To address this, we introduce MinervaE, an open-source multilingual Mixture-of-Experts (MoE) language model with 20B total parameters, of which 3B are active per token. MinervaE is pretrained on approximately 8.3T tokens spanning 24 European languages, with English and Italian serving as pivot languages. We release the training data, intermediate checkpoints, and comprehensive documentation. MinervaE features a bi-pivot tokenizer optimized for Italian morphology and tokenization efficiency, and a three-stage pretraining strategy that progressively improves data quality. The model achieves strong general performance and leading results on Italian linguistic and cultural benchmarks. MinervaE offers an open, reproducible case study of large-scale multilingual training with dual pivot languages.
