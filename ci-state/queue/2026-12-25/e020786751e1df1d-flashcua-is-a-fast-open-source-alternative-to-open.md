# REVIEW: FlashCUA is a fast, open-source alternative to OpenAI's Skydive for computer use

- Status: **pending_review** (nothing is published automatically)
- Source: The Decoder (press, reliability 0.75)
- Link: https://the-decoder.com/flashcua-is-a-fast-open-source-alternative-to-openais-skydive-for-computer-use/
- Published: 2026-12-25T19:35:47+00:00
- Score: 1.3 {'reliability': 0.75, 'relevance': 1.0, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](e020786751e1df1d-flashcua-is-a-fast-open-source-alternative-to-open-01.png)
![slide 2](e020786751e1df1d-flashcua-is-a-fast-open-source-alternative-to-open-02.png)
![slide 3](e020786751e1df1d-flashcua-is-a-fast-open-source-alternative-to-open-03.png)
![slide 4](e020786751e1df1d-flashcua-is-a-fast-open-source-alternative-to-open-04.png)
![slide 5](e020786751e1df1d-flashcua-is-a-fast-open-source-alternative-to-open-05.png)
![slide 6](e020786751e1df1d-flashcua-is-a-fast-open-source-alternative-to-open-06.png)
- Image warning: card.number '100ms' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 83 to 70 chars.

## Confidence: high — All facts, names, and benchmarks are pulled directly from the provided source text.

## Threads
```
FlashCUA is an open-source tool from CMU that controls computers twice as fast as OpenAI’s Skydive. On a single B300 GPU, it responds in about 100 milliseconds. It skips slow XML commands and uploads frames while the GPU is still thinking. It still makes mistakes like typing too early, but it’s a big step for open-source agents.

Is speed or accuracy more important for an AI that uses your PC?
```

## X
```
CMU’s new FlashCUA tool controls a computer twice as fast as OpenAI’s Skydive.

It hits 100ms response times on a single B300 GPU using open-source models.

Would you trust a faster, open-source AI to click around your PC?
```

## Instagram
```
Carnegie Mellon researchers just released FlashCUA, an open-source system that lets AI control your computer in real time.

The system is roughly twice as fast as OpenAI’s new Skydive agent. On a single Nvidia B300 GPU, it reacts in about 100 milliseconds per step. To get these speeds, it ditches heavy XML commands for a compact format and captures the next frame while the model is still processing the last one.

While fast, it isn’t perfect. It completes 75.8% of tasks on the OSWorld benchmark compared to Skydive’s 87.6%. The researchers also warn that it can repeat commands or type too soon because it isn't used to its own speed yet.

Fast and open vs. slower and polished: which computer agent would you trust?

#ai #cmu #opensource #aiagents #nvidia
```

**Opinion line:** 

## Facts used (check each against the source)
- Qwen4-35B-A3B responds in about 100 milliseconds per step on a single B300 GPU, roughly twice as fast as Skydive, OpenAI's new computer-use agent
- FlashCUA replaces lengthy XML or JSON commands with a compact format
- captures and uploads the next frame while the GPU processes the previous one
- Qwen4-35B-A3B completes 75.8 percent of tasks on a single Nvidia B300 GPU, versus 87.6 percent for Skydive
- The code is available on GitHub under the Apache 2.0 license.
- models mistake operating system delays for errors, repeat commands, or type too soon

**Editor notes:** The source mentions Qwen4 and B300 GPUs, which are likely futuristic or specific to the 2026 context of the article; I have used them as stated. Verified that the 2x speed claim is attributed to the researchers.

## Source text (as collected from the feed)

FlashCUA is an open-source system that lets off-the-shelf AI models control computers in real time without specialized training. Researchers at Carnegie Mellon University have unveiled the toolkit for open vision-language models. They report that Qwen4-35B-A3B responds in about 100 milliseconds per step on a single B300 GPU, roughly twice as fast as Skydive, OpenAI's new computer-use agent .
To achieve those speeds, FlashCUA replaces lengthy XML or JSON commands with a compact format, sends only changed portions of each screenshot, and captures and uploads the next frame while the GPU processes the previous one.
On OSWorld-50, Qwen4-35B-A3B completes 75.8 percent of tasks on a single Nvidia B300 GPU, versus 87.6 percent for Skydive in default mode. Deepseek-V4.1-Flash matches Skydive's score but needs four B300 GPUs.
The researchers still advise against production use without further specialized training. Unaccustomed to these speeds, the models mistake operating system delays for errors, repeat commands, or type too soon. Prompts can't cover every edge case, and models often generate long chains of thought instead of acting immediately. The system also "is expensive to run, obviously."
More details are in the researchers' blog post . The code is available on GitHub under the Apache 2.0 license.
Prices are in USD before tax. You may be charged in your local currency.
Every week, our editors pick the AI news that matters. No hype, no spam.
Put your product in front of AI professionals on our website and in our newsletter.
Every week, our editors pick the AI news that matters. No hype, no spam.
Follow The Decoder for AI news, background stories and expert analyses.
Ask a question about the article or an AI topic. You can ask follow-up questions.
Every week, our editors pick the AI news that matters. No hype, no spam.
