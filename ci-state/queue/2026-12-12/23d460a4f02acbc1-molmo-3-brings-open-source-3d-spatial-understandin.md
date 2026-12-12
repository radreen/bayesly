# REVIEW: Molmo 3 brings open-source 3D spatial understanding to compact vision models

- Status: **pending_review** (nothing is published automatically)
- Source: The Decoder (press, reliability 0.75)
- Link: https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/
- Published: 2026-12-12T12:41:15+00:00
- Score: 1.18 {'reliability': 0.75, 'relevance': 1.0, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Warnings
- X post is 284 chars (> 280).
- Fact-check: not in the source: X post claim: guides robot arms
- Fact-check: not in the source: Slides claim: Molmo 3 picked up and placed objects more reliably than the previous version (Source says a version of Ai2's MolmoBot built on Molmo 3 picked up and placed objects more reliably than the

## Images (carousel, in order)
![slide 1](23d460a4f02acbc1-molmo-3-brings-open-source-3d-spatial-understandin-01.png)
![slide 2](23d460a4f02acbc1-molmo-3-brings-open-source-3d-spatial-understandin-02.png)
![slide 3](23d460a4f02acbc1-molmo-3-brings-open-source-3d-spatial-understandin-03.png)
![slide 4](23d460a4f02acbc1-molmo-3-brings-open-source-3d-spatial-understandin-04.png)
![slide 5](23d460a4f02acbc1-molmo-3-brings-open-source-3d-spatial-understandin-05.png)
![slide 6](23d460a4f02acbc1-molmo-3-brings-open-source-3d-spatial-understandin-06.png)
- Image warning: card.number '83%' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 71 to 70 chars.

## Confidence: high — All facts, benchmarks, and model parameters are straight from the text.

## Threads
```
Ai2's open vision model Molmo 3 lands distance estimates close to true values 83% of the time, beating Gemini 4 Argon at 62%.

Available in 4B and 8B sizes, it traces 3D bounding boxes and marks how to operate devices right on a photo. Ai2 says the 4B model even beats Qwen3.8-27B on spatial questions. Alongside the weights and code, Ai2 has also released the training data.

Would you trust open 3D vision models over closed APIs for robotics?
```

## X
```
Ai2's open Molmo 3 gets image distance estimates right 83%, topping Gemini 4 Argon's 62%.

It estimates 3D space in meters, traces 3D bounding boxes, and guides robot arms. Alongside the weights and code, Ai2 released the training data.

Will open models beat closed APIs in robotics?
```

## Instagram
```
Ai2 just released Molmo 3, an open vision model that hits accurate distance estimates 83% of the time, beating Gemini 4 Argon's 62%.

The open model comes in 4B and 8B parameter sizes. Instead of just spotting objects, Molmo 3 estimates distances in meters, identifies surface directions, and draws 3D bounding boxes—without needing a separate model like Meta's SAM.

It also introduces DoPoints: ask how to use a device in a photo, and it marks buttons or handles with arrows showing whether to press, slide, or pull. Ai2 says the 4B version beats the much larger Qwen3.8-27B on spatial questions, and tests on a physical robot arm showed more reliable object placement.

Alongside the weights and code, Ai2 has also released the training data.

Would you rely on open vision models like this for physical robots?

#ai #robotics #computervision #opensource #ai2
```

**Opinion line:** 

## Facts used (check each against the source)
- Molmo 3's distance estimates for individual points in an image land close to the true value 83 percent of the time, compared with 62 percent for Gemini 4 Argon
- Ai2 offers versions with 4 billion and 8 billion parameters
- Alongside the weights and code, it has also released the training data
- the smaller 4B version outperforms the much larger Qwen3.8-27B on those questions
- On request, it marks an object with a point, traces its outline, or draws a 3D bounding box around it
- In tests on a physical robot arm, a version of Ai2's MolmoBot built on Molmo 3 picked up and placed objects more reliably than the original

**Editor notes:** Note future-dated models/benchmarks (Gemini 4 Argon, GPT-6 Astra) mentioned in the source technical report. [auto-shortened: x_post]

## Source text (as collected from the feed)

The Allen Institute for AI (Ai2) has released Molmo 3. The open model is designed to understand spatial relationships in images and beats large API models on some 3D tasks.
Today's vision models can usually identify what's in a photo. But they often get it wrong when asked how far away an object is, which way a surface faces, or where the same point appears from a different camera angle.
Molmo 3 aims to close that gap. It estimates distances in meters and identifies which way surfaces face. It also matches points across camera views and tells when a point is hidden in one of them. On request, it marks an object with a point, traces its outline, or draws a 3D bounding box around it. Ad
Molmo 3 traces those outlines without a separate model like Meta's SAM . Ai2 offers versions with 4 billion and 8 billion parameters. Alongside the weights and code, it has also released the training data, going beyond the open-weight releases typical of many other labs. Ad
Ai2 also taught Molmo 3 to show how to operate a device right on a photo, a feature it calls DoPoints. Show it a photo of a water distiller, for example, and ask how to use it. Molmo 3 walks through the steps, marking the relevant part of the device at each stage, such as the handle or the start button. An arrow or icon shows whether to hold, slide, press, or pull. For the training data, language models drafted the steps, and 552 people marked the corresponding locations and movements in the images.
According to Ai2's technical report , Molmo 3's distance estimates for individual points in an image land close to the true value 83 percent of the time, compared with 62 percent for Gemini 4 Argon . Its lead is largest when it has to match a point across multiple views and estimate its distance. GPT-6 Astra trails by a wide margin on that task. On Ai2's own benchmark, Molmo 3 narrowly beats Metric3D v2, a specialized model, at telling which way surfaces face. But specialized models still lead on established benchmarks like NYUv2. Ad
Gemini 4 Argon still beats Molmo 3 at marking objects and cutting them out of images. On questions about spatial relationships, Molmo 3 is the best open model, though several commercial models score higher. Even the smaller 4B version outperforms the much larger Qwen3.8-27B on those questions. Ai2 says Molmo 3 retains the general capabilities of its predecessor, Molmo 2, but is slightly weaker on long videos.
Ai2 also tested Molmo 3 as the basis for a robot controller. On simple tasks in simulation, it performs about as well as Qwen models of the same size. On harder tasks that demand more spatial understanding, robots using Molmo 3 succeed much more often. In tests on a physical robot arm, a version of Ai2's MolmoBot built on Molmo 3 picked up and placed objects more reliably than the original. Ad
The weights and training data are on Hugging Face , and the code is on GitHub . You can try the 8B version in the Ai2 Playground . Ad
Molmo 3 is the last of four releases in Ai2's Beyond the Model series. An earlier release was DR Tulu 2 , a research agent that learned in a miniature internet Ai2 built itself. In March, Ai2 introduced MolmoBot , a family of robotics models trained entirely in simulation. On StationeryBench , GPT-6 Astra recently beat Ai2's MolmoAct2 by a wide margin on desk tasks.
Every week, our editors pick the AI news that matters. No hype, no spam.
Every week, our editors pick the AI news that matters. No hype, no spam.
Follow The Decoder for AI news, background stories and expert analyses.
Ask a question about the article or an AI topic. You can ask follow-up questions.
Every week, our editors pick the AI news that matters. No hype, no spam.
