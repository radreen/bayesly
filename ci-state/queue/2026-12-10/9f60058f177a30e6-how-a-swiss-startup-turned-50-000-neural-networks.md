# REVIEW: How a Swiss startup turned 50,000 neural networks into training data for a single AI model

- Status: **pending_review** (nothing is published automatically)
- Source: The Decoder (press, reliability 0.75)
- Link: https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/
- Published: 2026-12-10T12:46:43+00:00
- Score: 1.01 {'reliability': 0.75, 'relevance': 0.8, 'novelty': 1.0, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](9f60058f177a30e6-how-a-swiss-startup-turned-50-000-neural-networks-01.png)
![slide 2](9f60058f177a30e6-how-a-swiss-startup-turned-50-000-neural-networks-02.png)
![slide 3](9f60058f177a30e6-how-a-swiss-startup-turned-50-000-neural-networks-03.png)
![slide 4](9f60058f177a30e6-how-a-swiss-startup-turned-50-000-neural-networks-04.png)
![slide 5](9f60058f177a30e6-how-a-swiss-startup-turned-50-000-neural-networks-05.png)
![slide 6](9f60058f177a30e6-how-a-swiss-startup-turned-50-000-neural-networks-06.png)

## Confidence: high — All facts, numbers, and attributes directly sourced from article text.

## Threads
```
A Swiss startup trained an AI model on 50,000 other neural networks.

Weight Space Labs created Theta, a model that reads the raw weights of existing AI models. It compresses networks to half their size and rebuilds them. In one test, training a small image network in Theta's compressed space reached its target nearly 3x faster than normal.

All three Theta models are now on Hugging Face.

Will training AI on other AI models replace standard training?
```

## X
```
A Swiss startup just trained an AI model on 50,000 other neural networks.

Called Theta, it compresses models to half their size and helped one image network train nearly 3x faster.

Will AI trained on AI become the standard?
```

## Instagram
```
A Swiss startup just built an AI model trained on 50,000 other AI models.

Weight Space Labs released Theta, which reads the raw weights of existing neural networks. It compresses networks to half their size and rebuilds them.

Here is what the team reported:
• Trained on 50,000 models selected from Hugging Face.
• Helped a small image network train nearly 3x faster than normal.
• The largest 3B model took 10 days to train on 8 Nvidia H100 GPUs.

Compression does cause an accuracy drop, but the team hopes this approach will eventually generate working networks directly.

Will training AI on other models replace standard training?

#ai #machinelearning #neuralnetworks #tech
```

**Opinion line:** 

## Facts used (check each against the source)
- Weight Space Labs introduced Theta, an AI model trained on 50,000 other AI models.
- It reads model weights, compresses networks to half their size, and rebuilds them.
- A small image recognition network hit its target nearly three times faster than with conventional training.
- Training the largest 3B parameter model took about 10 days on a single server with eight Nvidia H100 GPUs.
- All three Theta models are available on Hugging Face.

**Editor notes:** Note that accuracy drops after compression (ResNet-50 accuracy dropped from 75% to 60%, fine-tuned back to ~66%), which is noted in the IG post text.

## Source text (as collected from the feed)

A new AI model has studied 50,000 others. It can compress neural networks, reconstruct them, and train them faster.
St. Gallen, Switzerland-based startup Weight Space Labs has introduced Theta, an AI model trained on other AI models. It reads their weights—the numbers encoding what a trained network has learned.
In its announcement , the team calls Theta the first foundation model for neural networks. It compresses a network to half its size and rebuilds it from that compact form. Image generators like Stable Diffusion work similarly: instead of manipulating individual pixels, they operate in a compressed space where small shifts yield meaningful changes in the image. Theta aims to create that same kind of space for neural networks.
The team trained Theta on 50,000 models selected from more than three million Hugging Face uploads using a custom scoring system that weighs downloads, likes, and documentation quality, among other factors. The dataset spans language, image, speech recognition, audio, time-series, and reinforcement learning models.
The training set leaves out very large language models. Most of its models top out at three billion parameters. Theta itself comes in three sizes, with 200 million, 1 billion, and 3 billion parameters. Training the largest took about 10 days on a single server with eight Nvidia H100 GPUs.
Theta automatically groups models by function: language models cluster together, and variants of the same base model land nearby. That could make it easier to search platforms like Hugging Face and trace a model’s lineage.
Compression comes at a cost, however. ResNet-50, a widely used image recognition network, normally classifies three out of four test images correctly; after passing through Theta, it gets just three out of five right. A few quick refinement steps bring accuracy back to about two-thirds. The team says the method also works on networks Theta never saw during training and on a small language model.
Every week, our editors pick the AI news that matters. No hype, no spam.
Model size matters. While the two smaller versions produce unusable results on some image networks, the largest at least partially reconstructs them. According to the developers, comparison tests suggest scaling Theta up pays off more than training it longer.
Though Theta wasn’t built for it, the team also uses it to train new networks by shifting a network’s position in Theta’s compressed space instead of adjusting its weights directly. A small image recognition network hit its target nearly three times faster than with conventional training, though the speedup was much smaller for two other networks. When the team swapped Theta’s decoder for a random mapping, the small image network still trained faster than usual, while the other two slowed down.
For comparison, a Claude Opus 5.5 -based agent wrote the same network’s weights directly, reaching less than half the target accuracy while consuming many times more compute.
Weight Space Labs hopes Theta will eventually generate working networks directly, making conventional training largely unnecessary. Theta can already take a text description of a desired model, though the announcement offers no proof yet that it can generate new ones. Next, the team plans to scale Theta up and fine-tune it to generate models for specific datasets or distill large models into smaller, specialized ones.
In early November, MIT researchers showed that OpenAI’s GPT-6 Astra can read and selectively rewrite other models’ weights . Weight Space Labs views that approach as too costly, since a language model must read every weight as text, quickly totaling millions of tokens for larger models. Theta processes the same volume at a fraction of the compute.
All three Theta models are available on Hugging Face , with code examples on GitHub .
Every week, our editors pick the AI news that matters. No hype, no spam.
Every week, our editors pick the AI news that matters. No hype, no spam.
Follow The Decoder for AI news, background stories and expert analyses.
Ask a question about the article or an AI topic. You can ask follow-up questions.
Every week, our editors pick the AI news that matters. No hype, no spam.
