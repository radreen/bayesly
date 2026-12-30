# REVIEW: US AI labs remain vulnerable to IP exfiltration, including algorithmic secrets, codebases, and training pipelines, and such thefts might help China catch up (Redwood Research)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://www.redwoodresearch.org/blog/could-chinese-ip-theft-destroy-the
- Published: 2026-12-30T12:15:00+00:00
- Score: 0.84 {'reliability': 0.7, 'relevance': 0.6, 'novelty': 1.0, 'fresh_bonus': 0.1}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](283df2699becc441-us-ai-labs-remain-vulnerable-to-ip-exfiltration-in-01.png)
![slide 2](283df2699becc441-us-ai-labs-remain-vulnerable-to-ip-exfiltration-in-02.png)
![slide 3](283df2699becc441-us-ai-labs-remain-vulnerable-to-ip-exfiltration-in-03.png)
![slide 4](283df2699becc441-us-ai-labs-remain-vulnerable-to-ip-exfiltration-in-04.png)
![slide 5](283df2699becc441-us-ai-labs-remain-vulnerable-to-ip-exfiltration-in-05.png)
![slide 6](283df2699becc441-us-ai-labs-remain-vulnerable-to-ip-exfiltration-in-06.png)
- Image warning: card.confidence_reason trimmed from 71 to 70 chars.

## Confidence: high — Source provided clear estimates, compute metrics, and specific details.

## Threads
```
Less than 10% of compute at most US AI labs goes toward frontier training runs—the rest is spent on experiments.

A new analysis from Redwood Research warns that Chinese developers already have about 40% as much compute as top US labs. If Chinese teams steal code, data pipelines, and research secrets, they could catch up within a few months.

Securing IP requires physical and human security, which could slow down US AI progress.

Can US labs protect their IP without slowing down development?
```

## X
```
Most US AI labs spend less than 10% of compute on final frontier training runs.

The rest goes to experiments. Redwood Research says if China steals that experimental code, they could catch up in a few months.

Can US labs lock down IP without slowing down?
```

## Instagram
```
Less than 10% of compute at most US AI labs goes toward actual frontier training runs. Most is spent on experiments.

That gap makes US labs vulnerable to IP theft, according to new research from Redwood Research. Chinese developers already have about 40% as much compute as the leading US lab. If they steal codebases, Slack archives, or research secrets, Redwood estimates China could catch up to US AI models within a few months.

Redwood notes that securing IP is far harder than securing model weights, requiring human and physical security that could slow down AI progress.

Should AI labs prioritize physical security even if it slows research speed?

#ai #cybersecurity #tech #aisafety
```

**Opinion line:** 

## Facts used (check each against the source)
- less than 10% of most labs' compute goes to frontier training runs
- Chinese developers have about 40% as much compute as the most compute-rich US AI developers
- the Chinese AI project would probably be able to catch up within a few months
- Google said that an attacker obtained copies of code from versions of two widely available AI models

**Editor notes:** All claims are grounded directly in Redwood Research's blog post.

## Source text (as collected from the feed)

US AI companies often justify continued AI development by arguing that it is crucial for US national security for US AI models to maintain a substantial lead over Chinese ones. An obvious and widely-discussed flaw in this argument is that China can simply steal US AI model weights, which are currently poorly secured . This has inspired substantial effort on improving model weight security.
But that might not be enough. As many have noted , even if model weights themselves are secure, Chinese AI projects might be able to catch up quickly just by stealing US developers’ intellectual property. By IP we mean everything a developer uses to train frontier models other than the weights themselves, such as code, data pipelines, and research insights (often called “algorithmic secrets”).
Google’s announcement today of a Gemini security breach makes this scenario feel particularly plausible. Google said that an attacker obtained “copies of code from versions of two widely available AI models”. This statement is ambiguous; it could mean that the attackers stole model weights, but it would also be consistent with much less concerning possibilities.
The core argument for concern is simple: even though the US has much more compute than China, most US compute is spent on experiments: and less than 10% of most labs’ compute goes to frontier training runs. 1 Combined, Chinese developers have about 40% as much compute as the most compute-rich US AI developers in the world. Naively comparing these numbers suggests that Chinese AI developers have, between them, more than enough compute to match US frontier training runs.
But this is easier said than done. After stealing IP, China would still have to use it to train a frontier model, which could be difficult and slow. In this post, we analyze potential difficulties that this fast-following AI project might face, and conclude that none of them seem likely to defeat the basic case for concern.
We think it makes sense to analyze this in terms of two questions:
How long would it take for China to use this stolen IP in a large training run of their own? We call this catch-up time .
If China continued to steal secrets incrementally and adapt them, how far behind would their AI be? We call this steady-state lag.
Unlike model weight theft, IP theft is a spectrum: the more China can steal, the more easily they can re-implement frontier model training. We consider two scenarios:
In the high severity case we assume a Chinese AI project has full network access to a US AI developer, which lets them exfiltrate the codebase, Slack, and small datasets, but not model weights or large datasets. China could easily attain this level of access today. Under these assumptions, the Chinese AI project would probably be able to catch up within a few months, and we expect almost no steady-state lag.
In the low severity case we assume the Chinese AI project can only access verbal descriptions of proprietary information, e.g. from compromised employees. Even if AI developers make a tremendous effort to improve security over the next six months, we expect China to still have this level of access. We suspect that filling in the gaps in this stolen knowledge would add another three months of catch-up time and lead to a steady-state lag of about a month. We are much more uncertain about this case. One argument against a very short catch-up time is that Meta Superintelligence Labs did not rapidly catch up to the frontier despite hiring many researchers from AI companies who presumably knew most of the most important IP.
The Chinese AI project might have access to the IP of multiple frontier developers. This might significantly reduce steady-state lag or even allow a steady-state lead, because they can imitate the strongest developer in each area of the production pipeline, or combine techniques from different developers in the same area. We refer to this as “splicing,” and estimate that it would be worth 1-3 months of progress; it’s plausible but unlikely that splicing would let a Chinese AI project produce a model ahead of the US frontier.
This is a pretty bad situation. Unfortunately, IP security is harder than model weight security, for two main reasons. Firstly, it requires human security and physical security, rather than just software security fixes. Secondly, model-weight security measures can exploit the fact that weights are large and only used in specific ways. So securing IP would be very costly, slow down AI progress, and probably require greater entanglement between AI developers and the government.
All the above assumes that training frontier models is an urgent priority for the CCP, and that Chinese AI developers pool their compute; neither of these are the case today. We think this might change suddenly, but this isn’t our domain so we’re very unsure.
This analysis is quite speculative; almost all of it depends on speculation about AI company IP. And for the analysis of splicing, even AI company insiders might not be able to do the analysis, because it requires knowledge of the IP of many AI companies. The best version of this analysis might only be possible for actors who’ve already done the IP theft we’re discussing.
Overall, we think that failure to secure IP means that US AI developers don’t have a robust lead in AI capabilities, and it casts serious doubt on whether continued AI R&D is beneficial for US AI competitiveness right now even if you totally ignore loss-of-control risks.
Thanks to Brendan Halstead for help with writing this post, and to Ethan Jiang, Girish Gupta, Hewson Duffy, Jay Kim, Joseph Yudelson, Konstantin Pilz, Mauricio Baker, and Nate Thomas for providing feedback on drafts.
Before asking how much stolen IP would help, we first ask whether China could do a US-frontier-scale training run at all. We expect China to have enough raw FLOPs to match US training runs, especially if multiple Chinese developers consolidate their compute, but this might require a few months to retrofit datacenters.
AI developers don’t usually disclose the number of FLOPs used to train their frontier models, but we can make educated guesses based on recent releases:
Sam McCandlish of Anthropic stated that “Most of the Claude models we released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs.”
Elon Musk recently stated that the 3.6T-parameter Grok model now in pretraining will take about 2.5e26 FLOPs .
Our best estimate is that most frontier training runs use about 3e26 FLOPs today.
We consider three possibilities for compute for Chinese training runs:
China rents compute from four large datacenters in Malaysia which collectively host about 1.4mm H100e 2 , 3 . We think it is likely that China will no longer be able to access Malaysian datacenters at all by early 2027 because of tightened export controls .
Reuters (2026) reports 600k H200s (600k H100e) sitting in storage in Hong Kong, blocked from import into China by Beijing. China has spare electricity and datacenter floor capacity; we estimate that it could get these chips online in as little as three months.
If China cannot deploy its Hopper chips in time, then they would use Huawei Ascend chips. The largest datacenters running Huawei chips have about 100k H100e each; they could probably combine several Huawei datacenters to reach ~300k H100e. This would be considerably more difficult than training with Nvidia chips: Will DePue published evidence suggesting that most leading Chinese open-weight models were trained on Nvidia chips.
Even if they have enough compute, a combined Chinese effort might run into several other blockers, which we expect will take 2-4 months to resolve:
Training requires densely networked compute , especially during pretraining. China was likely not planning to train US-frontier-scale models when constructing their datacenters, so they probably do not have dense enough internal networking for pretraining, nor enough networking between datacenters for posttraining. The easiest scenario would be reconfiguring a single Malaysian datacenter; this would take about a month. Networking together several datacenters, as in the third scenario, would be considerably harder and might take several months.
Heterogeneous compute makes training harder. This affects both pretraining and posttraining. If China uses a large fraction of their available compute for training runs, it might be hard for them to choose a homogeneous subset. They might be able to mitigate this by matching the numerics of forward and backward passes exactly on different hardware, which would take some development time. Alternatively they might just match the numerics closely enough to not degrade large training runs, which might take significant experimental compute to get right. In either case, this is a one-time issue and so will only affect catch-up time, not steady-state lag.
Taken together, these issues imply 2-4 months of catch-up time before China can train their first model at US-frontier scale, but they imply almost no steady-state lag.
After Chinese AI projects have reconfigured their compute to be suitable for frontier training runs, they would still face some obstacles to training a frontier model using a stolen US training pipeline. But if they had full network access to a frontier AI developer, we do not think these additional obstacles would prevent China from catching up quickly and maintaining a small steady-state lag. Here are potential obstacles and why we think they can be overcome:
Some IP is hardware-specific. Some of it can be quickly transferred between hardware stacks by coding agents, like certain GPU kernel speedups. Others might not be transferable even in principle. For example, Huawei 910C chips don’t support FP8 arithmetic, so a quantization trick specific to FP8 would be irrelevant when using them. 5 We think that hardware-specific IP is unlikely to be a large fraction of IP.
Large datasets are hard to steal. Pretraining datasets are hundreds of TB, and posttraining probably uses millions of RL environments. Missing out on all data progress would make IP theft significantly weaker. However, there are many workarounds China could use to steal data progress without exfiltrating large datasets. They could steal data processing or synthetic data generation code, which creates large SFT datasets from public dependencies and/or AI inference. They could steal many small RL environments, and drop heavy public dependencies from larger ones. They could steal directly from data vendors. Overall, we think this will not be a significant issue.
AI is used for AI R&D. Frontier AI companies use non-public models during model production, for tasks including filtering data, grading rollouts, and monitoring training runs. Without stealing model weights, China will not have access to them. We expect this to add to catch-up time but not steady-state lag: at first China would have to use its own best models, but once it has trained a near-frontier model this will no longer be a problem.
Not all knowledge is written down. Some ideas might have only been conveyed verbally, or never transmitted at all, and therefore cannot be stolen via network exfiltration. Given how heavily AI is involved in AI R&D , we believe this represents a small and shrinking share of IP.
Overall, our central estimate is that China would catch up in about four months, including the time necessary to adapt the stolen IP, set up a cluster for a large training run, and complete said training run. After that, the lag would stay small: with ongoing access, China sees each new idea as soon as it is written down, so it is only behind by the time it takes to port it.
In this section, we assume that China can steal nothing electronically, but its human assets in core research teams can leak secrets verbally. We would be very surprised if US AI developers become more secure than this with
