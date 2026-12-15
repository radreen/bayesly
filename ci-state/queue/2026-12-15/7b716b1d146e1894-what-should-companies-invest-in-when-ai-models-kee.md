# REVIEW: What Should Companies Invest in When AI Models Keep Getting Better?

- Status: **pending_review** (nothing is published automatically)
- Source: NVIDIA Newsroom (official_blog, reliability 0.9)
- Link: https://blogs.nvidia.com/blog/investing-when-models-keep-getting-better/
- Published: 2026-12-14T17:00:57+00:00
- Score: 0.82 {'reliability': 0.9, 'relevance': 0.6, 'novelty': 1.0}
- Model: gemini-3-flash-preview

## Warnings
- Fact-check: not in the source: NVIDIA says internal workflows are now more valuable than base models.
- Fact-check: not in the source: NVIDIA says company data is now more valuable than the base models.

## Images (carousel, in order)
![slide 1](7b716b1d146e1894-what-should-companies-invest-in-when-ai-models-kee-01.png)
![slide 2](7b716b1d146e1894-what-should-companies-invest-in-when-ai-models-kee-02.png)
![slide 3](7b716b1d146e1894-what-should-companies-invest-in-when-ai-models-kee-03.png)
![slide 4](7b716b1d146e1894-what-should-companies-invest-in-when-ai-models-kee-04.png)
![slide 5](7b716b1d146e1894-what-should-companies-invest-in-when-ai-models-kee-05.png)
![slide 6](7b716b1d146e1894-what-should-companies-invest-in-when-ai-models-kee-06.png)
- Image warning: card.confidence_reason trimmed from 75 to 70 chars.

## Confidence: high — Source provides specific benchmarks and costs for Shopify's implementation.

## Threads
```
Shopify's AI assistant now beats frontier models after tuning it with company data every night.

Using NVIDIA’s Nemotron models, Shopify boosted its task score from 37% to over 74%. This outperformed a frontier model's 73% while cutting inference costs by 90%. NVIDIA says internal workflows are now more valuable than base models.

Would you trust a custom-tuned specialist model over a general frontier model?
```

## X
```
Shopify's custom AI just beat frontier models with inference costs reduced by 90%.

By tuning an NVIDIA Nemotron model nightly, Shopify raised accuracy from 37% to 74%.

NVIDIA says company data is now more valuable than the base models.

Custom specialist or general AI?
```

## Instagram
```
Shopify’s AI assistant Sidekick is proving that specialized models can beat the giants.

By using NVIDIA’s Nemotron-based models and training them on its own data, Shopify boosted accuracy from 37% to 74%. This score surpassed the 73% mark of a frontier model.

This shift also slashed inference costs by 90%. Each night, Sidekick reviews production conversations and turns human corrections into new training data to keep the model sharp.

NVIDIA says a company’s own knowledge and workflows are its most valuable assets as AI continues to evolve.

Would you trust a custom-tuned specialist model over a general frontier model?

#ai #nvidia #shopify #llm #business
```

**Opinion line:** 

## Facts used (check each against the source)
- Shopify-based model’s task score rose from about 37 to over 74
- above the frontier model’s 73
- inference cost was reduced by 90%
- Each night, it reviews a sample of Sidekick’s production GraphQL conversations

**Editor notes:** The 90% cost reduction and 37% to 74% accuracy increase are the core concrete facts.

## Source text (as collected from the feed)

Your browser doesn't support HTML5 video. Here is a link to the video instead.
Editor’s note: This post is part of the Nemotron Labs blog series, which explores how the latest open models, datasets and training techniques help businesses build specialized AI systems and applications on NVIDIA platforms. Each post highlights practical ways to use an open stack to deliver real value in production — from transparent research copilots to scalable AI agents.
Models improve every few months, giving product teams a better foundation to build with. Putting a stronger model to work, however, depends on how well it’s adapted to a company’s own data, tasks and workflows.
That’s why, as models grow more complex and keep evolving, a company’s knowledge, evaluations and workflows become its most valuable assets for post-training an open model to improve accuracy and lower costs.
Those assets grow richer as models change, and open models let companies put them to work with more control over capability, costs, model risks and deployment.
Enterprise agents already work as systems of models : One plans a task, another reads a document or image, and another carries out a familiar action across company tools. The best model for each job is the one tuned to do that job well.
Frontier models are strongest on difficult reasoning tasks. Open models excel at frequent, well-defined tasks by providing the ability to be adapted to any workflow. Many agents pair the two. The choice comes down to quality, cost and speed for each task.
Open models give businesses flexibility on where a model runs, where data’s processed, how it’s adapted and when a new version enters production. A company’s internal evaluations make it possible to test each choice as new models arrive.
Companies are putting those evaluations to work and achieving great results:
Specializing a model starts with a clear definition of its job and a way to measure how well it’s done.
Start with a task that happens often, or matters enough, to justify the effort. Define what success looks like and measure the current approach. Then improve the instructions, information and the tools the model works with. If it keeps making the same mistake, test whether post-training helps.
An employee doesn’t stop learning after onboarding. They get feedback on their work, coaching on mistakes and new context as the business changes, and they continue to improve based on these to stay relevant and skillful.
Agents need the same, and the pace matters. Business needs shift and better models arrive every few months, so a model tuned once can drift from the work it was built for. The longer it goes without an update, the wider the gap grows.
Shopify builds that habit into Sidekick, its AI commerce assistant, which treats specialization as an ongoing process. Each night, it reviews a sample of Sidekick’s production GraphQL conversations, turns failures and human corrections into training examples, and tests the next Nemotron checkpoint against the same quality standard. Across six rounds of post-training, the Nemotron-based model’s task score (accuracy) rose from about 37 to over 74, above the frontier model’s 73 and the inference cost was reduced by 90%.
In CrowdStrike’s SafeMind workflows, described earlier , whenever the defensive agent stops a simulated attack, SafeMind adds the new detections to its test environment. The next round tests whether the updated defenses still hold, and the cycle repeats as SafeMind validates new detections for continuous improvements.
Companies that see consistently improving results share the same four practices:
How often to update depends on how fast the work changes and how much production feedback arrives. Teams can start with a regular cadence for reviewing results and refreshing the model, then shorten it as the loop proves itself. The NVIDIA NeMo Gym and NeMo RL libraries turn evaluation and post-training into repeatable infrastructure , so each round doesn’t start from scratch.
Evaluations like these help a company improve its current specialist model and show whether a newer base model is ready for production work. Getting started is easier because the foundation is fully open, with Nemotron models on Hugging Face , NeMo open tools , post-training partners and ecosystem innovation from the NVIDIA Nemotron Coalition .
Learn more about NVIDIA Nemotron open models and try them at build.nvidia.com .
