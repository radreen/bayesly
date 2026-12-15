# REVIEW: Google releases Gemini Decision 2, saying it is faster and improves multimodal and long-context accuracy; it ties for #1 on Artificial Analysis' Decision Index (Google)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/
- Published: 2026-12-15T22:10:00+00:00
- Score: 1.07 {'reliability': 0.7, 'relevance': 0.4, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Warnings
- Threads post contains a hashtag (rule: none on Threads).

## Images (carousel, in order)
![slide 1](e04ac360ed233e06-google-releases-gemini-decision-2-saying-it-is-fas-01.png)
![slide 2](e04ac360ed233e06-google-releases-gemini-decision-2-saying-it-is-fas-02.png)
![slide 3](e04ac360ed233e06-google-releases-gemini-decision-2-saying-it-is-fas-03.png)
![slide 4](e04ac360ed233e06-google-releases-gemini-decision-2-saying-it-is-fas-04.png)
![slide 5](e04ac360ed233e06-google-releases-gemini-decision-2-saying-it-is-fas-05.png)
![slide 6](e04ac360ed233e06-google-releases-gemini-decision-2-saying-it-is-fas-06.png)
- Image warning: card.confidence_reason trimmed from 87 to 70 chars.

## Confidence: high — Source provides full technical details, pricing, benchmark scores, and latency numbers.

## Threads
```
Google's new Gemini Decision 2 model scores text, images, audio, and video in 120 to 170 milliseconds—and charges $0 for output tokens.

Instead of writing out text word by word, it takes your input and returns probability scores for your questions in one step. Google says it can scan 100 PDF contracts in under 1 second to flag missing signatures.

It tied for #1 on the Artificial Analysis Decision Index.

Would you use a decision model over a general LLM?
```

## X
```
Google's Gemini Decision 2 runs AI decisions in 120-170 ms with zero output token fees.

It tied for #1 on the Artificial Analysis Decision Index with a score of 79 by outputting probability scores in one pass.

Will decision models replace custom AI classifiers?
```

## Instagram
```
Google's Gemini Decision 2 scores text, video, audio, and PDFs in 120 to 170 milliseconds—and output tokens cost $0.

Unlike standard LLMs that generate text word by word, decision models evaluate fixed questions and output probability scores in a single step. Input costs $0.10 per 1M tokens, with no charge for output tokens or variable thinking tokens.

Key details from Google's release:
• Tied for #1 on the Artificial Analysis Decision Index with a score of 79.
• Google says it scanned 100 PDF agreements in under 1 second to flag unsigned files.
• Developers have already scored over 30 billion decisions through the API since last month's launch.
• Available now in Google AI Studio and Gemini for business.

Would you use a decision model instead of a standard LLM classifier?

#ai #google #gemini #tech
```

**Opinion line:** 

## Facts used (check each against the source)
- Gemini Decision 2 ties for the top spot on the Artificial Analysis Decision Index with a score of 79.
- It also lowers end-to-end API latency to 120-170 ms.
- Gemini Decision 2 costs $0.10 per 1M input tokens and $0 for output tokens...
- Unlike generative models that write out text word by word, a decision model... directly returns probability scores...
- Gemini Decision 2 scans 100 PDF agreements in under 1 second...
- Since we launched the Gemini Decisions API last month, teams across Google and external developers have scored more than 30 billion decisions...

**Editor notes:** All benchmarks and latency numbers are company-reported by Google or cited from Artificial Analysis. [auto-shortened: x_post]

## Source text (as collected from the feed)

Gemini Decision 2 is frontier on the Artificial Analysis Decision Index, up 13 points, with native text, image, audio, video, and PDF support. It’s faster than Gemini Decision 1, at the same $0.10 per 1M input tokens. Available now in Google AI Studio and Gemini for business.
We're releasing Gemini Decision 2, our latest decision model that delivers faster speeds and higher accuracy across native multimodal and long-context tasks. It lets you score text, images, audio, and video in milliseconds to answer complex questions without output-token fees. You can try it today in Google AI Studio or in public preview with Gemini for business.
Today, we're releasing Gemini Decision 2, our latest decision model. It is frontier on the Artificial Analysis Decision Index, improves native multimodal and long-context accuracy, and runs faster than Gemini Decision 1. You can access it today through the Gemini Decisions API in Google AI Studio and in public preview in Gemini for business , at the same price of $0.10 per 1M input tokens with $0 output tokens.
Unlike generative models that write out text word by word, a decision model takes your input (text, images, audio, video, or PDFs) along with fixed questions and directly returns probability scores for each option in one step. You can ask hundreds of yes/no, multiple-choice, or rubric-scoring questions against one shared input in milliseconds. Since we launched the Gemini Decisions API last month, teams across Google and external developers have scored more than 30 billion decisions through the API.
Gemini Decision 2 ties for the top spot on the Artificial Analysis Decision Index with a score of 79. It also lowers end-to-end API latency to 120-170 ms. Across our evaluations, it displays the largest gains on multi-step reasoning, 256K long-context evaluation, rubric scoring, multilingual understanding, and native multimodal tasks.
Here is how to evaluate a video across yes/no (noul), multiple-choice (choice), and rubric-scoring (score) questions in one API call:
Gemini Decision 2 scans 100 PDF agreements in under 1 second to flag 97 signed and 3 unsigned contracts drilling into each flagged file and highlighting missing vendor signatures.
Call Router classifies incoming customer support audio across Billing, IT, Shipping, and Sales in a single forward pass with Gemini Decision 2 routing handoffs without a separate speech-to-text step.
Gemini Decision 2 evaluates 10 parallel yes/no checks looking for red cars in a video scoring 2,330 decisions in 9.7 seconds to count 10/10 passing red cars.
Gemini Decision 2 evaluates four multimodal scenarios running yes/no, 4-option choices and rubric checks in parallel to trigger downstream tool calls.
Teams across Google are adopting Gemini Decision 2 to replace custom classifiers and slower generative checks across large-scale production systems:
Across our Early Access Program on Google AI Studio via Gemini API and Gemini for business , teams are already using Gemini Decision 2 on production workflows:
Gemini Decision 2 costs $0.10 per 1M input tokens and $0 for output tokens, with a no-cost tier in Google AI Studio for prototyping. Your shared input is billed once per request regardless of how many questions you evaluate, with no output-token charges or variable thinking-token bills.
Your information will be used in accordance with Google's privacy policy. You may opt out at any time.
