# REVIEW: Meta launches Muse Ember 1.1, saying it is smarter across agents, coding, and multimodal work, at $0.07/1M input and $0.35/1M output tokens, 30% below Ember 1.0 (Meta AI Research)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://research.meta.ai/blog/muse-ember-1-1
- Published: 2026-12-08T16:21:14+00:00
- Score: 1.21 {'reliability': 0.7, 'relevance': 0.8, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Warnings
- Fact-check: not in the source: The claim that the model handles coding subtasks agents send off 'hundreds of times a session' (the source text says 'hundreds of times a session' for coding subtasks, but does not explicitly attribut
- Fact-check: not in the source: The claim in the 'facts' list that it is 'Free through December 15 on Muse Code and Meta Model API' (the source says available on Muse Code and Meta Model API, and free through December 15, but combin
- Fact-check: not in the source: Wait, let's review all posts and facts against the text:
- Fact-check: not in the source: Threads post: no unsupported claims.
- Fact-check: not in the source: X post: no unsupported claims.

## Images (carousel, in order)
![slide 1](f2a693c6a944aedb-meta-launches-muse-ember-1-1-saying-it-is-smarter-01.png)
![slide 2](f2a693c6a944aedb-meta-launches-muse-ember-1-1-saying-it-is-smarter-02.png)
![slide 3](f2a693c6a944aedb-meta-launches-muse-ember-1-1-saying-it-is-smarter-03.png)
![slide 4](f2a693c6a944aedb-meta-launches-muse-ember-1-1-saying-it-is-smarter-04.png)
![slide 5](f2a693c6a944aedb-meta-launches-muse-ember-1-1-saying-it-is-smarter-05.png)
![slide 6](f2a693c6a944aedb-meta-launches-muse-ember-1-1-saying-it-is-smarter-06.png)
- Image warning: card.confidence_reason trimmed from 71 to 70 chars.

## Confidence: high — All facts including pricing, dates, and context benchmarks are in text.

## Threads
```
Meta’s new Muse Ember 1.1 model is free through December 15. 

The company says it is 30% cheaper than the previous version, with pricing starting at $0.07 per million input tokens. It handles 256K tokens of context for the same cost that 48K used to take on the old model. 

Is low cost or high reasoning more important for your bots?
```

## X
```
Meta’s Muse Ember 1.1 is free through December 15.

Meta says it's 30% cheaper than version 1.0 and 50% cheaper for cached reads. It handles the coding subtasks agents send off.

Is low cost or high reasoning power more important?
```

## Instagram
```
Meta’s new Muse Ember 1.1 model is free through December 15.

The company cut prices for new input and output tokens by 30% compared to the 1.0 version. Meta states it handles the coding subtasks agents send off while removing the extra cost for long prompts. It is also 50% cheaper for cached input reads, making it cheaper to reuse context across requests.

Would you prefer a cheaper worker model like this or one top-tier model for everything?

#ai #meta #llm #coding #tech
```

**Opinion line:** 

## Facts used (check each against the source)
- Free through December 15.
- at $0.07/1M input and $0.35/1M output tokens, 30% below Ember 1.0
- With 256K tokens of context, Muse Ember 1.1 costs about as much per generated token as Muse Ember 1.0 did with 48K.
- 50% price cut for cached input reads
- handles the coding subtasks agents send off hundreds of times a session
- available today on Muse Code and the Meta Model API

**Editor notes:** Note that the source mentions 'Muse Wonder' as a larger model that plans while Ember handles the volume.

## Source text (as collected from the feed)

Last month, Muse Ember launched on the efficiency frontier: no model scored higher for less per task. Muse Ember 1.1 pushes that frontier further. It's smarter across agents, coding, and multimodal work, at about half the cost per task.
Artificial Analysis Intelligence Index v5.0.2 against cost per task at each reasoning effort for Muse Ember 1.0, Claude Haiku 5.5 and GPT-6 Luna, with Muse Ember 1.1 at max reasoning.
Artificial Analysis. Each point is one reasoning-effort setting. Cost per task at list pricing.
Muse Ember 1.1 carries more business workflows through to the end, handles the coding subtasks agents send off hundreds of times a session, and reads long documents and picks out fine visual detail more accurately than before. It works especially well as a subagent: a larger model like Muse Wonder plans, Muse Ember handles the volume.
Muse Ember 1.1 builds on its predecessor with a more efficient architecture. Longer contexts now add much less to our cost per new token. With 256K tokens of context, Muse Ember 1.1 costs about as much per generated token as Muse Ember 1.0 did with 48K. We’re passing those savings on to developers with a 50% price cut for cached input reads, making it cheaper to reuse the same context across requests. We’ve also cut prices for new input and output tokens by 30% and removed the long-context premium.
Relative cost per input token (prefill) and per output token (decode) as context grows from 32K to 1M tokens, Muse Ember 1.0 against Muse Ember 1.1. Muse Ember 1.0 at 32K context is 1×.
Relative cost is estimated from measured serving throughput per GPU; Muse Ember 1.0 at 32K context = 1×.
Decode at up to 15 ms per token; prefill on new input tokens after a cached prefix.
Before release, we evaluated Muse Ember 1.1 under our Meta Superintelligence Scaling Framework , the same framework we apply to our larger models, across chemical and biological, cybersecurity and loss-of-control risks. In those evaluations, Muse Ember 1.1 was below the framework's high-risk thresholds in all three areas after mitigation. It received the same core safety training and testing as those models and runs with the same level of system guardrails on Meta Model API.
Free through December 15. Muse Ember 1.1 is available today on Muse Code and the Meta Model API as muse-ember-1.1 . After a week, it’s priced at $0.07 per million input tokens and $0.35 per million output tokens, 30% below Muse Ember 1.0, with no premium for long prompts.
Muse Ember 1.1 is also available through Google Cloud, Cloudflare, Oracle, OpenCode, OpenRouter, Vercel, and Box.
