# REVIEW: Black Forest Labs releases Flung 8B, its first language model built with its Flux image-generation technique

- Status: **pending_review** (nothing is published automatically)
- Source: The Decoder (press, reliability 0.75)
- Link: https://the-decoder.com/black-forest-labs-releases-flung-8b-its-first-language-model-built-with-its-flux-image-generation-technique/
- Published: 2026-12-10T19:35:48+00:00
- Score: 1.04 {'reliability': 0.75, 'relevance': 0.6, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](244848c45d07c313-black-forest-labs-releases-flung-8b-its-first-lang-01.png)
![slide 2](244848c45d07c313-black-forest-labs-releases-flung-8b-its-first-lang-02.png)
![slide 3](244848c45d07c313-black-forest-labs-releases-flung-8b-its-first-lang-03.png)
![slide 4](244848c45d07c313-black-forest-labs-releases-flung-8b-its-first-lang-04.png)
![slide 5](244848c45d07c313-black-forest-labs-releases-flung-8b-its-first-lang-05.png)

## Confidence: high — Fully supported by detailed technical press coverage from source.

## Threads
```
Black Forest Labs just released Flung 8B, a language model that generates text from noise using the same principles as its Flux image generator.

Instead of writing one token at a time, Flung works on 128-token blocks and averages up to 6.5 tokens per pass. It was trained from scratch on one trillion tokens and runs on a single GPU. The weights are live on Hugging Face under a noncommercial license.

Will diffusion replace step-by-step text generation?
```

## X
```
Black Forest Labs built Flung 8B, a text model that generates words from noise like its Flux image generator.

It writes in 128-token blocks and averages 6.5 tokens per pass on a single GPU.

Will diffusion replace step-by-step text generation?
```

## Instagram
```
Black Forest Labs built Flung 8B, a language model that generates text from noise using the same method behind its Flux image generator.

Instead of writing line by line from left to right, Flung generates text in 128-token blocks and averages up to 6.5 tokens per pass. Black Forest Labs trained the 8-billion parameter model from scratch on roughly one trillion tokens from open datasets. It runs on a single GPU, and weights are available on Hugging Face under a noncommercial license.

Will diffusion replace standard token-by-token language models?

#ai #blackforestlabs #machinelarning #llm #tech
```

**Opinion line:** 

## Facts used (check each against the source)
- Black Forest Labs has released Flung 8B, its first language model—a name combining Flux and Language
- Flung 8B generates up to 6.5 tokens per pass
- Flung writes in 128-token blocks
- Black Forest Labs trained Flung from scratch on roughly a trillion tokens from open datasets
- Flung runs on a single GPU
- The weights are on Hugging Face under the noncommercial CC BY-NC 4.0 license

**Editor notes:** All specs, license details, and benchmark speed claims match the source text.

## Source text (as collected from the feed)

Black Forest Labs has built its first language model the same way it builds images—from noise. Flung 8B generates up to 6.5 tokens per pass and loses less quality at high speeds than comparable diffusion models.
Black Forest Labs has released Flung 8B, its first language model—a name combining “Flux” and “Language.” Flung is a diffusion language model, applying the principle behind modern image generators to text. An image model like Flux starts with pure noise and removes it step by step until an image emerges. A diffusion language model does the same with an entire passage of text.
Most language models write autoregressively, from left to right, taking a full pass for each token. A diffusion model works on many positions at once, generating several tokens per pass while still revising earlier ones. Flung writes in 128-token blocks, using the prompt and existing text to generate each new block.
Text diffusion is still young. Early research dates to 2022, but the approach didn’t draw wide attention until 2025. Early that year, startup Inception introduced Mercury , a family of diffusion language models initially focused on coding. Google DeepMind followed in May 2025 with Gemini Diffusion .
Smaller diffusion models can now rival conventional models of similar size. On coding tests, Mercury Coder performed roughly on par with Gemini 2.0 Flash-Lite and GPT-4o-mini. Diffusion models still can’t match large autoregressive models, but they are faster. That speed could pay off in coding, where frameworks and standard structures often make long stretches similar enough to generate in parallel.
Most diffusion language models learn by filling in blanks, masking words during training and learning to restore them. Flung instead represents each word as a sequence of numbers and adds noise to it, much as Flux adds noise to an image’s pixels. Black Forest Labs trained Flung from scratch on roughly a trillion tokens from open datasets, whereas many comparable models start from a pretrained conventional language model. The only component Flung borrows is Qwen3 ’s tokenizer.
During training, Flung adds varying amounts of noise to a passage’s number sequences, then tries to recover the original words. With little noise, the word comes through almost unchanged. With heavy noise, the model has to rely on context to figure out what belongs there—and that’s when it learns language.
According to the paper , image-generation settings didn’t work for text at first. The word vectors grew during training until noise barely obscured them. Even at 90 percent noise, the model could identify 71 percent of words directly, needing little context.
Black Forest Labs instead fixes vector magnitude at a small value, so far less noise obscures a word. Under settings common in earlier work, words stay recognizable up to about 85 percent noise. With Flung, that threshold drops to about 19 percent, and at 90 percent noise, the model identifies only 4 percent of tokens directly.
Training focuses on noise levels just above that threshold, forcing the model to combine faint clues in the noisy word with its knowledge of language. Image models typically measure only the distance between numerical values during training, a poor fit for tokens. Flung instead measures the probability it assigns to the correct token.
Flung’s speed depends on how many refinement steps it takes per block. Fewer steps yield more tokens per pass, usually at the cost of quality. At its fastest setting, Flung averages 6.5 tokens per pass.
To hit that speed, Flung finishes a block early if the most likely token at each position stays unchanged for four steps. Distillation makes this possible, training a second model to cover several of the original model’s steps in one.
Black Forest Labs says Flung matches or beats similarly sized open diffusion models like LLaDA on math, coding, and instruction-following tests. Rivals like iLLaDA 8B do better on hard math and chat, though they were trained on far more data. Comparable autoregressive models, such as OLMo 3 7B , remain well ahead.
Every week, our editors pick the AI news that matters. No hype, no spam.
Flung stands out when generating many tokens at once. Rival Sigma 8B also uses noisy number sequences and beats Flung on math and coding at moderate speeds, though it builds on a pretrained autoregressive model. Push the speed higher, and Sigma’s performance drops sharply. Flung gives up far less quality as it speeds up.
In tests on smaller models trained on the same data, the flow model also lost far less quality at high speeds than models trained to fill in blanks.
After pretraining, Black Forest Labs refined Flung with reinforcement learning. The model generates answers evaluated by automated code tests, reference answers, or another language model, reinforcing good answers and discouraging bad ones.
Standard reinforcement learning assumes a model can calculate how likely it is to generate a given answer. Flow models can’t do that directly. Instead, Black Forest Labs measures how well Flung reconstructs an answer after adding noise. The easier the reconstruction, the more likely the answer.
Factual accuracy saw the biggest jump: Flung learned to abstain instead of guessing. On a knowledge test, wrong answers fell from 97 percent to 34 percent. Before reinforcement learning, Flung fabricated details every time it was asked about fictitious people or things. Afterward, it did so only one time in ten.
The weights are on Hugging Face under the noncommercial CC BY-NC 4.0 license. Built for research, Flung runs on a single GPU and was trained mostly on English text and code. At eight billion parameters, it’s small next to today’s leading models and serves mainly as a proof of concept.
Above all, Black Forest Labs has shown it can train a flow language model without starting from an autoregressive one. The company plans to use the approach for multimodal models that understand and generate both text and images.
Black Forest Labs is one of the world’s leading AI image labs, making the German startup a rarity at the top of the field. Its researchers included Robin Rombach , who played a key role in developing Stable Diffusion.
The company has also expanded its lineup rapidly. In July, it introduced Flux 3 , a multimodal foundation model trained on images, video, and audio together, which it is testing on robotics tasks with Mimic Robotics. August brought Flux 3 Video , generating clips with native sound and lip-synced dialogue in more than 14 languages. Around the same time as Flung, it released Flux 3.1 Image , an image generation and editing model aimed primarily at advertising.
Every week, our editors pick the AI news that matters. No hype, no spam.
Every week, our editors pick the AI news that matters. No hype, no spam.
Follow The Decoder for AI news, background stories and expert analyses.
Ask a question about the article or an AI topic. You can ask follow-up questions.
Every week, our editors pick the AI news that matters. No hype, no spam.
