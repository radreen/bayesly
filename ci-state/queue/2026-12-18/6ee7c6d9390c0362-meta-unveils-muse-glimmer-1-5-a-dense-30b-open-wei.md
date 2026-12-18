# REVIEW: Meta unveils Muse Glimmer 1.5, a dense 30B open-weight model that it says is competitive with Haiku 5.5, and releases muse-inference, a local inference engine (Frederic Lardinois/The New Stack)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://thenewstack.io/meta-muse-glimmer-1-5-local/
- Published: 2026-12-18T21:36:07+00:00
- Score: 1.14 {'reliability': 0.7, 'relevance': 0.6, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](6ee7c6d9390c0362-meta-unveils-muse-glimmer-1-5-a-dense-30b-open-wei-01.png)
![slide 2](6ee7c6d9390c0362-meta-unveils-muse-glimmer-1-5-a-dense-30b-open-wei-02.png)
![slide 3](6ee7c6d9390c0362-meta-unveils-muse-glimmer-1-5-a-dense-30b-open-wei-03.png)
![slide 4](6ee7c6d9390c0362-meta-unveils-muse-glimmer-1-5-a-dense-30b-open-wei-04.png)
![slide 5](6ee7c6d9390c0362-meta-unveils-muse-glimmer-1-5-a-dense-30b-open-wei-05.png)
![slide 6](6ee7c6d9390c0362-meta-unveils-muse-glimmer-1-5-a-dense-30b-open-wei-06.png)
- Image warning: card.confidence_reason trimmed from 73 to 70 chars.

## Confidence: high — The source provides specific benchmarks, model sizes, and hardware specs.

## Threads
```
Meta's new Muse Glimmer 1.5 fits on a MacBook and beats GPT-6 Luna at coding benchmarks.

The 30B open-weight model is small enough for an RTX 4090 or a 32GB Mac. It can handle a 1-million-token context window on those consumer machines. Meta says it hits 250 tokens per second on an RTX 5090.

Would you switch to local AI if it matched GPT-6's performance?
```

## X
```
Meta’s Muse Glimmer 1.5 fits on a MacBook and beats GPT-6 Luna at coding.

The 30B model runs locally on an RTX 4090 or M5 Mac. It handles a 1M token context on just 32GB of RAM.

Would you trade the cloud for a local model this fast?
```

## Instagram
```
Meta's new Muse Glimmer 1.5 fits on a MacBook and beats GPT-6 Luna at coding benchmarks.

The 30B open-weight model is small enough to run on a single consumer GPU or 32GB M4/M5 Mac. It’s natively multimodal, handling both image and video inputs.

Meta says it hits speeds of 250 tokens per second on an RTX 5090. It even maintains a 1-million-token context window on machines with only 32GB of RAM. You can download it now via Hugging Face or Meta’s developer portal.

Would you switch to local AI if it matched GPT-6's performance?

#ai #meta #llm #coding #opensource
```

**Opinion line:** 

## Facts used (check each against the source)
- Meta launched Muse Glimmer 1.5, a new dense 30B open-weight model
- small enough to run on a single high-end consumer GPU like an RTX 4090 or on 32GB M4 and M5 Macs
- coding performance — at least on the standard benchmarks — is up there with models like Claude Haiku 5.5 and OpenAI’s GPT-6 Luna
- Glimmer 1.5 actually beats both Claude Haiku 5.5 (34.9 vs. 33.3) and OpenAI’s GPT-6 Luna (12.6) [on Terminal-Bench 4.1]
- Glimmer 1.5 can handle a context window of a million tokens on a machine with only 32GB of memory
- On an Nvidia RTX 5090, that number goes up to about 250 tokens per second
- For an Apple M5 Max machine, Meta expects the model to run inference at roughly 50 tokens per second
- available under the permissive Apache 2.0 license

**Editor notes:** Benchmark scores for GPT-6 Luna and Muse Glimmer are taken directly from the text. The model size (30B) and context window (1M) are verified.

## Source text (as collected from the feed)

We’re so glad you’re here. You can expect all the best TNS content to arrive Monday through Friday to keep you on top of the news and at the top of your game.
Check your inbox for a confirmation email where you can adjust your preferences and even join additional groups.
Check out the latest featured and trending stories while you wait for your first TNS newsletter.
On Friday, Meta launched Muse Glimmer 1.5 , a new dense 30B open-weight model that easily outperforms recent Chinese models in its class, while also still being small enough to run on a single high-end consumer GPU like an RTX 4090 or on 32GB M4 and M5 Macs.
What maybe stands out more, though, is that its coding performance — at least on the standard benchmarks — is up there with models like Claude Haiku 5.5 and OpenAI’s GPT-6 Luna.
Like its predecessor, Glimmer 1.5 is available under the permissive Apache 2.0 license. Developers can download the model from Hugging Face and Meta’s developer portal , both in full precision and in two 4-bit quantized versions. The model is natively multimodal and can handle both image and video inputs.
Meta says the new model “achieves best-in-class agentic and coding performance on a Mac or PC with a single consumer GPU.” On the benchmarks Meta provided, Glimmer 1.5 at its xhigh reasoning setting easily beats Qwen4-35B-A3B and Inkling 2 Mini, the open 26.4B model from Thinking Machines, on virtually every benchmark.
It’s also a huge step up from Muse Glimmer 1.0, which launched four months ago.
While Glimmer 1.0 scored a rather sad 4.4 on the DeepSWE 1.1 benchmark, for example, the new model now scores 74.1. Qwen4-35B-A3B scores 63.0 here, while Inkling 2 Mini scores 48.2. On FrontierCode-AA 2.0, Glimmer 1.5 now scores 26.2, while Glimmer 1.0 was at 1.3.
It’s worth noting that Meta tested Glimmer 1.0 at its high reasoning setting and Glimmer 1.5 at xhigh.
On Artificial Analysis’ Intelligence Index , Glimmer 1.5 (at xhigh) scores a 34, up from 6 for Glimmer 1.0. That puts it not too far behind models like Amazon’s much larger Ergo model (at 38) and Mistral 5 Flash (40 points at max reasoning), and right in line with Mistral 5 Nano (36) and Claude Haiku 5.5 (37), both at max reasoning.
What’s maybe even more interesting here is that Glimmer 1.5 used about 89 million output tokens to complete the Artificial Analysis benchmark suite, compared with about 175 million for Qwen4-35B-A3B and 172 million for Amazon’s Ergo.
On Terminal-Bench 4.1, Glimmer 1.5 actually beats both Claude Haiku 5.5 (34.9 vs. 33.3) and OpenAI’s GPT-6 Luna (12.6), even with both of these models at their highest reasoning settings.
On FrontierCode-AA 2.0, it also narrowly beats Luna (26.2 vs. 25.2), though Haiku 5.5 still has a comfortable lead here at 34.9. For comparison, OpenAI’s latest flagship model, GPT-6.3 Astra, scores 66.2 on Terminal-Bench and 48.4 on FrontierCode at max reasoning.
And while Meta doesn’t include the individual benchmarks for its Muse Spark Open model — with 816 billion parameters (and 42 billion active ones) — that model only scored 25 on the AA Intelligence Index. On Terminal-Bench 4.1, it scored only 8.1, and on FrontierCode-AA 2.0, it scored 7.6 (both at xhigh reasoning).
For an open model you can run locally, to compete with the likes of Claude Haiku 5.5 and GPT-6 Luna is quite the achievement.
The model is launching with two quantized checkpoints for running locally (INT4 and NVFP4). To run the model efficiently on this local hardware, Meta is also launching a new inference engine (dubbed muse-inference) for Apple Silicon, Nvidia, and AMD GPUs.
For an Apple M5 Max machine, Meta expects the model to run inference at roughly 50 tokens per second. On an Nvidia RTX 5090, that number goes up to about 250 tokens per second. Even with 128,000 tokens of input, Meta says the model can still generate between 160 and 180 tokens per second on the 5090.
To achieve these speeds, Meta is also releasing a set of small DFlash-2 draft models for speculative decoding. These smaller models essentially predict the next few tokens, which the larger model can then verify in parallel.
What’s maybe most impressive here is that thanks to some additional optimizations, including a 4-bit quantized KV cache, Glimmer 1.5 can handle a context window of a million tokens on a machine with only 32GB of memory.
Even on an RTX 4090 with its 24GB of memory, the model can still handle 512,000 tokens of context, or the full million if you offload the vision encoder to the CPU.
Getting started with the new model and inference engine is a matter of running three commands, Meta says.
Once installed, muse-inference starts a local HTTP server that developers can point their existing AI applications at. It supports tool calling and multiple sessions.
Developers can also use Glimmer 1.5 with llama.cpp and ExecuTorch, serve it with vLLM and SGLang, and fine-tune it with TorchTitan.
Maybe given the recent discussions around AI safety and open-weight models, Meta also notes that “American open source AI can help entrepreneurs build the next generation of businesses by lowering barriers to entry, giving developers more control over deployment, and enabling wider scrutiny of the models they build on.”
The company says the new model was post-trained to “meet a strong safety bar” and evaluated based on its Meta Superintelligence Scaling Framework .
Community created roadmaps, articles, resources and journeys for developers to help you choose your path and grow in your career.
