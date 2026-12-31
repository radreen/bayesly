# REVIEW: Dory2.0 4B: A Looped Language Model That Teaches Itself

- Status: **pending_review** (nothing is published automatically)
- Source: arXiv cs.CL (Computation and Language) (research, reliability 0.7)
- Link: https://arxiv.org/abs/2612.47240
- Published: 2026-12-31T05:00:00+00:00
- Score: 0.91 {'reliability': 0.7, 'relevance': 1.0, 'novelty': 1.0, 'fresh_bonus': 0.18, 'niche_research_penalty': -0.15}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](c45e795b8936faed-dory2-0-4b-a-looped-language-model-that-teaches-it-01.png)
![slide 2](c45e795b8936faed-dory2-0-4b-a-looped-language-model-that-teaches-it-02.png)
![slide 3](c45e795b8936faed-dory2-0-4b-a-looped-language-model-that-teaches-it-03.png)
![slide 4](c45e795b8936faed-dory2-0-4b-a-looped-language-model-that-teaches-it-04.png)
![slide 5](c45e795b8936faed-dory2-0-4b-a-looped-language-model-that-teaches-it-05.png)
![slide 6](c45e795b8936faed-dory2-0-4b-a-looped-language-model-that-teaches-it-06.png)
- Image warning: card.confidence_reason trimmed from 80 to 70 chars.

## Confidence: high — All numbers, benchmark gains, and architectural claims strictly match the paper.

## Threads
```
Running this 4B AI model through 4 processing loops instead of 1 boosts its average benchmark score from 43.3 to 58.6.

Researchers say Dory2.0 matches the performance of models almost 9x its size while cutting output length by 44%. A single checkpoint adapts to different compute budgets without adding parameters, and weights are open in GGUF, NVFP4, and BF16.

Would you prefer smaller AI models that loop more, or fixed large models?
```

## X
```
A new 4B model named Dory2.0 uses recurrent looping to boost test scores from 43.3 to 58.6.

The paper reports it matches models almost 9x its size, cutting output length by 44%. Weights are out in GGUF.

Would you trade inference speed for smaller model sizes?
```

## Instagram
```
Running a 4B AI model through 4 loops instead of 1 raises its average benchmark score from 43.3 to 58.6.

Researchers introduced Dory2.0, a looped language model that uses depth distillation—teaching itself at lower loop counts using its higher loop runs. Across 13 benchmarks, the paper reports it matches performance with models almost 9x larger while cutting output length by 44%.

It uses last-loop KV caching to keep memory low, and self-speculative decoding achieves up to 1.78x the decode throughput of standard four-loop decoding. The open weights are available now in BF16, NVFP4, and GGUF formats.

Will recursive looping become standard for lightweight local models?

#ai #llm #machinelearning #deeplearning #research
```

**Opinion line:** 

## Facts used (check each against the source)
- Dory2.0 is a 4B-parameter looped language model
- Across 13 benchmarks, increasing the loop count from one to four raises Dory2.0's average score from 43.3 to 58.6
- on par with a model that has almost 9x as many total parameters, while reducing output length by 44%
- self-speculative decoding, which achieves up to 1.78x the decode throughput of standard four-loop decoding
- We release Dory2.0 weights in BF16, NVFP4, and GGUF formats.

**Editor notes:** All claims sourced directly from paper arXiv:2612.47240 abstract.

## Source text (as collected from the feed)

arXiv:2612.47240v1 Announce Type: new Abstract: We present Dory2.0, a 4B-parameter looped language model whose accuracy improves with the number of loops per token. Dory2.0 is a hybrid model that combines Gated DeltaProduct and attention layers and applies a shared recurrent block one to four times, allowing a single checkpoint to serve multiple inference compute budgets without adding parameters. Its looping mechanism includes an adaptive-delta update that learns how far each token's hidden state moves in each loop, and loop conditioning that tells the recurrent block its position within the requested loop count. We also introduce depth distillation, a post-training stage in which the model at more loops serves as a teacher for itself at fewer loops, improving the average score at every loop count, with the largest gain at one loop. Across 13 benchmarks, increasing the loop count from one to four raises Dory2.0's average score from 43.3 to 58.6, on par with a model that has almost 9x as many total parameters, while reducing output length by 44%. To improve inference efficiency, we apply last-loop KV caching, which keeps attention KV memory at its one-loop size, and self-speculative decoding, which achieves up to 1.78x the decode throughput of standard four-loop decoding using the same checkpoint. We release Dory2.0 weights in BF16, NVFP4, and GGUF formats.
