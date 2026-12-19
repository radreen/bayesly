# REVIEW: Anthropic says it will block LLM pretraining research starting with its next Opus model and expects it to be "unpopular" but "the right thing to do for safety" (Sam McCandlish/Anthropic)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://www.anthropic.com/news/expanding-safeguards-ai-research
- Published: 2026-12-19T02:41:56+00:00
- Score: 1.18 {'reliability': 0.7, 'relevance': 1.0, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](64dacc568130ade2-anthropic-says-it-will-block-llm-pretraining-resea-01.png)
![slide 2](64dacc568130ade2-anthropic-says-it-will-block-llm-pretraining-resea-02.png)
![slide 3](64dacc568130ade2-anthropic-says-it-will-block-llm-pretraining-resea-03.png)
![slide 4](64dacc568130ade2-anthropic-says-it-will-block-llm-pretraining-resea-04.png)
![slide 5](64dacc568130ade2-anthropic-says-it-will-block-llm-pretraining-resea-05.png)
![slide 6](64dacc568130ade2-anthropic-says-it-will-block-llm-pretraining-resea-06.png)
- Image warning: card.confidence_reason trimmed from 77 to 70 chars.

## Confidence: high — The source text is a detailed official blog post from Anthropic's co-founder.

## Threads
```
Anthropic's next Opus model will literally refuse to help you build other large language models.

Starting soon, Claude will block research on LLM pretraining, tokenizers, and scaling. Anthropic says AI is getting too good at finding "compute multipliers"—ideas that halve the number of chips needed to train models.

If your work is flagged, you'll be moved to an older Claude model to finish.

Should AI labs be allowed to decide who gets to research AI?
```

## X
```
Anthropic is about to stop Claude from helping you build AI.

Starting with the next Opus model, it will block work on LLM pretraining and scaling. Anthropic says this prevents an "intelligence explosion" we can't control.

Is this safety or gatekeeping?
```

## Instagram
```
Anthropic is pulling the plug on AI research—but only for other AIs.

The company says its next Opus model will block requests related to LLM pretraining, architectures, and scaling. The goal is to stop an "intelligence explosion" that humans can’t control.

Anthropic claims these "compute multipliers" are ideas that can halve the number of chips needed to train a model. Once these ideas leak or are published, they can't be taken back.

If the new model blocks your research, it will automatically fall back to an earlier version of Claude so you can keep working.

Should AI labs be allowed to decide who gets to research AI?

#anthropic #claude #aisafety #ai #llm
```

**Opinion line:** 

## Facts used (check each against the source)
- Starting with our next Opus model, we will block research on pretraining
- A medium-size compute multiplier might halve the number of chips needed to train a model to a given level of capability
- I also don’t want Claude to help authoritarian governments such as China’s close the gap with democracies
- users can continue blocked work on an earlier Claude model
- We’re also limiting how much each new model improves at developing pretraining methods

**Editor notes:** The source explicitly mentions version 'Claude Opus 5.5' as the capability ceiling they are aiming for, and 'Fable 5.2' as where training changes started.

## Source text (as collected from the feed)

By Sam McCandlish, Co-Founder and Responsible Scaling Officer
We’re expanding safeguards on the use of Claude for AI research. Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models (LLMs). Since launching Claude Fable 5.2, we’ve also made targeted changes to how we train publicly released models, in order to slow how quickly each new model improves at LLM research and development. Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5.5 in this area.
We aren’t blocking all AI research. Coding and machine-learning work on models other than LLMs (e.g., financial models, recommendation systems, or fraud prevention tools) aren’t targeted. But the blocks won’t be perfect and may flag some work we didn’t mean to block, especially work related to LLM training. Any blocks will be visible to the user, and when they’re applied, users can continue blocked work on an earlier Claude model.
AI is becoming better at finding algorithms that make AI more powerful. When such algorithms are discovered, they’re hard to keep under wraps. I don’t want Claude to help build dangerous models without safeguards, or to feed an intelligence explosion that humans can’t control. I also don’t want Claude to help authoritarian governments such as China’s close the gap with democracies.
We don’t train Claude to sabotage work, hide its abilities, or mislead people. Some people suspect otherwise, and that’s partly our fault: in June, we launched a safeguard that weakened Claude’s responses without telling users when it affected their requests. We did this so that we could target the safeguard more narrowly and launch more quickly with fewer false positives. We quickly updated it to visibly fall back to an earlier model, but triggering the safeguard invisibly was the wrong choice.
Unlike that safeguard, our training changes aren’t triggered by certain requests. They’re part of the model itself and slow how quickly Claude improves in these areas by limiting what it knows. They don’t target how it acts.
We expect this approach to be unpopular, and we know it’s already frustrated some of our customers. But we think it’s the right thing to do for safety, and an important way to reduce the risks of accelerating AI development. Our internal research models do not have these limits, for reasons I explain below.
One way to boost an AI model’s capabilities is to give it more computing power. Another way is to improve its algorithms, so that it can do the same work with fewer chips. These improvements are called compute multipliers (CMs). Researchers find small ones regularly. A medium-size compute multiplier might halve the number of chips needed to train a model to a given level of capability. CMs also compound, meaning that three multipliers that each halve compute demand would, together, divide it by eight. As I’ve written before , better algorithms are a large part of why our models take much less computing power to train than people tend to assume.
It’s relatively easy to control the spread of powerful chips, which can only be made in a few highly specialized factories. But compute multipliers are ideas. They can be found in cheap experiments, and can spread via published papers, leaks, or shared code—or simply by researchers changing jobs. Once shared, they cannot be recalled.
Labs guard their compute multipliers closely. Discovering them has required extensive work by skilled researchers, but models are becoming better at finding them, which could let many more developers build powerful models with less compute. A multiplier that once took humans over a year to find might now be found by a state-of-the-art AI model in hours.
There would be three main risks if anyone with a Claude account could discover compute multipliers:
More broadly, slowing the pace of AI development gives the industry and society time to agree on shared rules, and it gives safety work time to keep up with capabilities. It’s harder to pace the frontier if Claude allows many more developers to push it forward, especially across labs and governments with different priorities and laws.
Blocks with fallback. Starting with our next Opus model, we’ll block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes. We’re starting here because we think these are the areas of greatest risk. Most reinforcement learning (RL) and kernel work won’t be blocked on our next Opus model, but we expect to add more blocks to future models, possibly including on RL work. The blocks will be visible. Blocked work will fall back to an earlier Claude model automatically in our apps, and API developers can opt in.
The blocks will apply to all users by default, partly because we often can’t tell who’s behind a request, and partly because compute multipliers spread quickly. If a startup or independent researcher publishes one in the morning, labs across the world could be using it by the afternoon. That means some legitimate research will be blocked, and sometimes some unrelated work, as well. This isn’t a judgment on anyone’s work, and we’re working on making the blocks more accurate.
Training changes. We’re also limiting how much each new model improves at developing pretraining methods, AI architectures, and kernels. In areas like kernels, using training changes instead of blocks allows us to support more adjacent work, such as GPU code for video games. This also lets users benefit from newer models’ stronger reasoning, coding, and agentic capabilities across more areas. For the highest-risk work, we’ve found that training changes on their own aren’t enough to sufficiently reduce risk, so we also use blocks as “defense in depth.” I recognize we didn’t go into detail on our training changes when we disclosed them with the launch of Fable 5.2 in November—that’s partly why I’m writing this post.
Our training changes aren’t triggered by particular requests. They’re part of the model itself, so they’re always there. They affect capability by limiting what Claude knows; they don’t target how it acts. We’ve taken care to make sure there’s minimal impact on behaviors and capabilities outside the specific AI R&D work we discuss above. Fable 5.2 was at least as honest as a version trained without the changes in an internal evaluation, and within noise of it on hallucination, general coding, and traditional machine-learning work.
Claude can still behave in ways that we don’t intend. Sometimes it’s too cautious, and asks for approvals it doesn’t need or stops before it’s finished. We’re working to reduce these problems in future models, but our evidence doesn’t suggest that they’re caused by our safeguards for LLM research work, as these behaviors are also present in models without the changes.
We also use AI to build AI, and the same risks apply to our own work. But our research models don’t have the limits described above, so people might reasonably object that we’re keeping a capability for ourselves. I understand the suspicion, but we place these limits on released models for safety, and they come with commercial costs: they stop us from serving use cases that customers value.
The difference between released and internal models is what we can do about the risks. When our models help us find a compute multiplier, we can guard it, test the models we build with it, and slow down if we need to. When a released model helps someone else find one, we can’t do any of that.
Much of the danger comes from the risk of discoveries spreading, so we’ve been working hard to strengthen security around our models and algorithms. We delayed our next major pretraining run by at least six weeks, primarily to improve model-weight security and alignment, and we’re testing a 14-day waiting period before we use new frontier models on capabilities research. We also give external evaluators employee-like access to our systems, so they can check our safety and security work.
These steps are voluntary. We would prefer them not to be: we support laws that would apply to every frontier developer, including us, with waiting periods of perhaps 60–90 days and government power to block training runs or model releases.
Although we can’t stop every advance from spreading, the risks of accelerating AI development will be much lower if each developer tackles these concerns head-on. Every frontier developer should disclose how its released models could speed up AI research, and what it’s doing about these risks.
Anthropic is a Public Benefit Corporation. Our mission is the responsible development and maintenance of advanced AI for the long-term benefit of humanity.
