# REVIEW: Alibaba's Qwen team unveils Qwen-SVG, an AI model that generates images, animation, text, and sound as code

- Status: **pending_review** (nothing is published automatically)
- Source: The Decoder (press, reliability 0.75)
- Link: https://the-decoder.com/alibabas-qwen-team-unveils-qwen-svg-an-ai-model-that-generates-images-animation-text-and-sound-as-code/
- Published: 2026-12-11T17:47:29+00:00
- Score: 1.09 {'reliability': 0.75, 'relevance': 0.4, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](ab338dccaee20eb2-alibaba-s-qwen-team-unveils-qwen-svg-an-ai-model-t-01.png)
![slide 2](ab338dccaee20eb2-alibaba-s-qwen-team-unveils-qwen-svg-an-ai-model-t-02.png)
![slide 3](ab338dccaee20eb2-alibaba-s-qwen-team-unveils-qwen-svg-an-ai-model-t-03.png)
![slide 4](ab338dccaee20eb2-alibaba-s-qwen-team-unveils-qwen-svg-an-ai-model-t-04.png)
![slide 5](ab338dccaee20eb2-alibaba-s-qwen-team-unveils-qwen-svg-an-ai-model-t-05.png)
![slide 6](ab338dccaee20eb2-alibaba-s-qwen-team-unveils-qwen-svg-an-ai-model-t-06.png)

## Confidence: high — Fully grounded in facts provided in the source report.

## Threads
```
Alibaba's Qwen team built an AI model that generates complete cartoon scenes—with movement and sound—entirely in code.

Instead of pixel images, Qwen-SVG outputs editable code and sound equations. Alibaba says a speech clip with over 73,000 samples takes just 107 lines of code. Everything plays in a browser and stays editable.

Alibaba hasn't released weights or benchmarks yet.

Would you choose editable AI code over standard pixel images?
```

## X
```
Alibaba built an AI model that generates animated scenes with sound entirely in code.

A speech clip with 73,000+ samples takes 107 lines of code, keeping every object fully editable. Weights aren't released yet.

Editable code or standard pixels?
```

## Instagram
```
Alibaba's Qwen team built an AI model that generates complete cartoon scenes with animation and sound entirely in code.

Instead of standard pixels, Qwen-SVG outputs SVG code, CSS motion, and mathematical sound equations. Alibaba says a speech clip with over 73,000 samples takes just 107 lines of code. Every path, character outline, and background noise frequency remains fully editable.

The team showed examples across nine tasks, including turning photos into animated vector graphics. However, Alibaba has not released model weights, benchmarks, or training data details yet.

Would you rather have AI media generated as editable code or standard pixels?

#ai #alibaba #coding #vector #svg
```

**Opinion line:** 

## Facts used (check each against the source)
- Alibaba's Qwen team has an AI model writing short cartoon scenes entirely in code.
- Qwen-SVG, Alibaba's Qwen-Image team instead uses code to represent text, images, video, and sound.
- A speech clip with just over 73,000 samples takes 107 lines of code.
- The team has yet to publish benchmarks or performance comparisons with other models. It hasn't released the model weights either

**Editor notes:** Verify if Alibaba releases open-weights or code repositories in subsequent updates.

## Source text (as collected from the feed)

Images, animation, subtitles, and a voice, all in one file that plays in any browser: Alibaba's Qwen team has an AI model writing short cartoon scenes entirely in code.
Multimodal AI models typically map images and audio into latent spaces—internal numerical representations that are hard to interpret. With Qwen-SVG, Alibaba's Qwen-Image team instead uses code to represent text, images, video, and sound. Each element in the code specifies what gets rendered and can be edited directly. That lets Qwen-SVG treat generating all of these media as a single programming task.
In its blog post , the team shows examples ranging from a photo turned into a vector graphic to an animated butterfly and a cartoon scene with movement, subtitles, and a voice. Every example is available to download as an SVG file.
Qwen-SVG draws objects with paths and basic shapes, using gradients for light, shadows, and materials. Named groups keep objects and their parts together, making it easy to find a guitar's strings or a sliced orange in the code. The team says previous SVG approaches were largely limited to simple icons. Qwen-SVG, by contrast, draws interiors, street scenes, and still lifes, and converts photos into vector graphics.
For motion, the model uses SVG animations or CSS keyframes to move, rotate, and scale objects. For gestures, it also swaps between different drawings of the same body part—two arm positions, for instance.
Qwen-SVG handles text in two ways. For standard typesetting, a text element stores the characters along with the font, position, and spacing, keeping the words and layout editable.
For calligraphy, the model traces character outlines as SVG paths. Adjusting their control points changes the shape of the characters.
For sound, the team built a format called CodeAudio. It breaks speech, sound effects, or music into short, overlapping time windows and represents each as a sum of cosine waves. The method relies on the modified discrete cosine transform (MDCT), a technique also used by audio codecs like AAC.
For each window, the code specifies when it starts, how much each frequency contributes, and how loud it is. Qwen-SVG describes background noise separately across 11 frequency bands, and a JavaScript decoder reconstructs the waveform during playback.
The team compares the approach to the Bézier curves that give vector graphics their rounded shapes. Move a control point, and the curve changes shape. In CodeAudio, tweaking a single coefficient adjusts a specific wave: in the team's example, changing a value from -3 to -6 quadruples the amplitude of the tone at 429.7 hertz. A speech clip with just over 73,000 samples takes 107 lines of code.
The report covers nine tasks. Qwen-SVG generates calligraphy, images, animation, and sound from text descriptions, turns photos and videos into animated vector graphics, and combines animation and sound in a single scene. In one example, the model takes a photo and a prompt and produces an animation of a girl lowering a book into a box with a dull thud. Audio examples range from English and Chinese speech to cartoon sound effects, flute, and clarinet.
Every week, our editors pick the AI news that matters. No hype, no spam.
The team has yet to publish benchmarks or performance comparisons with other models. It hasn't released the model weights either, and it's unclear whether Alibaba plans an open-weight release at all. The report also omits details on the base model, training data, and model size. The authors see code as a possible foundation for a new paradigm in multimodal understanding and generation.
Just under a year ago, Alibaba introduced Qwen-Image-Layered , which splits images into individually editable layers. Qwen-Image-3.0 , by contrast, still generates infographics and newspaper pages as raster images. Earlier this week, Google released Nano Banana 3 , which can split an image into up to six layers and export it as an SVG.
Every week, our editors pick the AI news that matters. No hype, no spam.
Every week, our editors pick the AI news that matters. No hype, no spam.
Follow The Decoder for AI news, background stories and expert analyses.
Ask a question about the article or an AI topic. You can ask follow-up questions.
Every week, our editors pick the AI news that matters. No hype, no spam.
