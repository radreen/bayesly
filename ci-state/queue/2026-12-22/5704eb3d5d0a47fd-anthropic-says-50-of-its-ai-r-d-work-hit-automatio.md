# REVIEW: Anthropic says ~50% of its AI R&D work hit Automation Level 4, where humans supervise while agents execute most tasks, in November, up from under 1% in February (Anthropic)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://www.anthropic.com/research/ai-changing-ai-research
- Published: 2026-12-22T11:10:00+00:00
- Score: 0.97 {'reliability': 0.7, 'relevance': 0.4, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](5704eb3d5d0a47fd-anthropic-says-50-of-its-ai-r-d-work-hit-automatio-01.png)
![slide 2](5704eb3d5d0a47fd-anthropic-says-50-of-its-ai-r-d-work-hit-automatio-02.png)
![slide 3](5704eb3d5d0a47fd-anthropic-says-50-of-its-ai-r-d-work-hit-automatio-03.png)
![slide 4](5704eb3d5d0a47fd-anthropic-says-50-of-its-ai-r-d-work-hit-automatio-04.png)
![slide 5](5704eb3d5d0a47fd-anthropic-says-50-of-its-ai-r-d-work-hit-automatio-05.png)
![slide 6](5704eb3d5d0a47fd-anthropic-says-50-of-its-ai-r-d-work-hit-automatio-06.png)
![slide 7](5704eb3d5d0a47fd-anthropic-says-50-of-its-ai-r-d-work-hit-automatio-07.png)
- Image warning: card.number '~50%' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 73 to 70 chars.

## Confidence: high — All facts are taken directly from the Anthropic research update provided.

## Threads
```
Anthropic says half of its AI research work is now handled by agents. 

In February, that number was less than 1%. Today, humans act as managers while internal agents author almost all the code merged into the company's codebase. Median researcher spend on AI tools has jumped 100x since January.

Would you trust an AI to write 100% of your company's code?
```

## X
```
Anthropic says agents now execute ~50% of its R&D work.

That’s up from under 1% in February. Humans now act as managers while agents write almost all the code.

Are you ready for AI to manage its own research?
```

## Instagram
```
Half of Anthropic’s research is now handled by AI agents. 

The company says its R&D work hit “Level 4” automation in November, a massive jump from just 1% in February. At this level, humans act as supervisors while agents execute the tasks. 

Internal agents now author almost all code merged into Anthropic’s codebase. To keep up, the median researcher’s spend on AI tools has grown 100x since the start of the year. The company is even delaying its next major model training run to focus on safety as AI self-improvement speeds up.

Is AI self-improvement moving too fast?

#ai #anthropic #claude #automation #coding
```

**Opinion line:** 

## Facts used (check each against the source)
- ~50% of its AI R&D work hit Automation Level 4... in November, up from under 1% in February
- AL4, where humans supervise while agents execute most tasks
- the median researcher’s spend has grown about 100 times
- Almost all merged changes are now authored by these agents.
- delaying our next major pretraining run... to strengthen model-weight security and make progress on alignment

**Editor notes:** The source is dated December 2026, which is in the future relative to the current date. I have written the post as if this date is current per the system prompt's source text.

## Source text (as collected from the feed)

We’re sharing an update on how AI is changing AI research at Anthropic. It builds on some of the metrics we’ve reported in our previous posts about recursive self-improvement and the pace of AI development , and includes new data that offers a more complete picture of our work.
As AI plays an increasing role in its own development, it’s critical for the public and for policymakers to understand how AI research is changing. We were glad to see OpenAI share similar reports recently of its internal AI usage, and we encourage more public reporting from other developers.
In all, our data suggests that AI is speeding up our research. As models improve, automation could accelerate it faster still, even with humans still directing much of the work. This is one of the reasons we’re taking steps to pace the development of our own models, as we described in our recent AI R&D Risk Update . This includes delaying our next major pretraining run 2 , which we’re doing primarily to strengthen model-weight security and make progress on alignment, as well as shifting more staff to safety and security work. Most of our analysis of humans’ work ends in October, so it only partly reflects this shift. Ultimately, our aim is to keep AI from improving itself faster than humans can understand and control it.
Figure 1 shows AI agent usage for the median and 90th-percentile researcher on our Research, Safety, and Inference teams, measured at API list prices rather than our own cost. Usage spans Claude Code, Cowork, and our internal agents, and is averaged over the previous 28 calendar days.
Since January, the median researcher’s spend has grown about 100 times (Figure 1). Some of our internal models don’t have a list price, so we make simple assumptions like using the price of the closest public models. Depending on those assumptions, growth ranged from about 60 times to 350 times, and dollar amounts moved by a factor of two or more (Appendix E). Spend has fluctuated with the price and popularity of different models, but underlying use rose steadily for most of the year.
Among researchers, agent spend is increasingly concentrated in a small group of “power users.” In the first half of the year, the 90th-percentile researcher spent about four to five times as much as the median researcher. The gap began to widen in early August, reaching 11 times the median by late November (Figure 2).
The Anthropic R&D Automation Index, first introduced in Measurements for understanding the pace of AI development inside frontier labs , sorts AI R&D into 542 workstreams. It rates each on six levels defined by Epoch AI , from no AI involvement (AL0) to fully automated (AL5). At AL3, AI collaborates with humans under close direction. At AL4, humans act as managers while AIs drive the task to completion. While we’ve previously referred to this level as “AI leads,” we find this shortening glosses over the role of human oversight that is present in the full definition by Epoch :
By contrast, AL5 is defined as “Autonomous, end-to-end with little or no human involvement.”
By late November, the share of AI R&D work at AL4 had risen to about half, up from under 1% in February and 26% in August (Figure 3), with humans increasingly acting as managers.
Our use of coding agents is a good illustration of what work at AL4 looks like. We previously reported that in May 2026, Claude was authoring more than 80% of the code merged into our codebase. At the time, this often happened via turn-by-turn collaboration with humans. Today, most of our code is written by our internal agents, with humans acting more like managers, often directing several agents at once. This matches the move from AL3 to AL4. Almost all merged changes are now authored by these agents.
No workstream has yet reached AL5. The Automation Index counts a workstream as AL5 only when fully autonomous work is the norm there. For example, if humans set up a standing job for an agent but still step in regularly to review work or revisit its goals, the work isn’t fully autonomous, since humans are still needed. Whether a workstream counts as fully autonomous partly reflects how finely we divide the work: the Automation Index’s workstreams are broad, so an automated system designed by humans may cover only part of a workstream, or it may lie across multiple workstreams where humans still hold authority. At the level of individual tasks, we do see some work at AL5, which we discuss later in this post.
To see which kinds of work AI is taking on, we created a new, expanded dataset that builds on the methodology of our Automation Index and covers the whole company. Both draw on “work traces,” which are the records that humans and agents leave in internal communication channels and documents. Where transcripts show what agents work on, work traces also capture the work that happens outside AI tools, such as discussion among humans, where a piece of work came from, and what it affected.
The dataset is built in stages: we sample staff work each week, group it into workstreams, gather evidence on how each one gets done, and rate it against fixed criteria for each automation level (Appendix D). We rely on Claude agents and classifiers to carry out the data collection and rating. For the Automation Index, which used broadly the same methodology, Claude agreed with staff ratings about as often as staff agreed with each other. We haven’t yet calibrated the numbers in this analysis, and our estimates should be treated as approximate. We believe the dataset covers most of our AI R&D work, though it misses some private channels. For this post, we leave out teams such as sales, policy, finance, and legal. 3
We sampled about 200 employees each week. We sorted what they worked on into 5,597 workstreams, then rated how automated each workstream was at four time points: January, April, July, and October 2026. We also closely followed a sample of each workstream’s individual units of work from start to finish, noting, for example, what work was done by agents and where humans stepped in. We weighted workstreams by the total time humans spent on them from January to October, held fixed across months. Automation levels in this dataset aren’t directly comparable with Figure 3, which covered an overlapping but differently defined scope of work.
Unless stated otherwise, we report specifically on AI R&D work, including training models, building tools and infrastructure, serving models, and safety research and evaluation. This spans about 2,200 workstreams. For full definitions on how we defined scope, see Appendix B.
To see which parts of research are most automated, we broke AI R&D work down by type using a taxonomy from Epoch AI’s O*NET for AI R&D , which lists 62 tasks in six types: deciding, designing, building, running, analyzing, and communicating. Per their taxonomy, a task is one step within our units of work, such as launching a run or reviewing code. For each traced unit of work, we identified what tasks it includes and rated the level of automation. 4
Automation varied widely across task types. In October, 78% of Analyze tasks were at AL4 or above, followed by Build (74%), Communicate (70%), Run (64%), Design (32%), and Decide (14%). Individual tasks can reach higher levels of automation earlier than whole workstreams, since a workstream includes many tasks, some slower to automate than others.
Our task-level analysis also reveals some individual tasks being done at AL5, or without a person involved. These tend to be routine steps within a larger unit of work, such as monitoring runs, fixing common failures, and posting status updates.
Tasks don’t need to be fully automated, however, for AI to speed up research. For example, most of our work on writing kernels (the low-level code that runs on AI chips) is now at AL4. Agents propose and test speedups, while humans still ultimately decide what ships. In one case, an internal model sped up one of our most heavily optimized kernels in under a day. Claude can also build reinforcement learning environments from only a short brief. One researcher built a system in which Claude created a large number of candidate environments over three weeks. After human review, we ended up selecting about 2% of them for a production training run. Although cases like these are still a small share of total research, they matter more than raw figures suggest. Because we weight work by how much time humans spend, not by how much it contributes to AI progress, our averages may understate large gains that come from a few areas.
AI plays a smaller role in coming up with ideas. Twenty-three percent of “Have the core idea” tasks were at AL4 or above (Figure 5), though this covers a wide variety of day-to-day ideation work, and the core insights behind the vast majority of our research advances still come from humans. Still, we are seeing early signs that Claude can find good ideas autonomously, though humans are still needed to review, refine, and integrate them into production.
As AI carries out more of the work, the volume of work has grown too. Although more research activity doesn’t necessarily suggest faster progress, we believe it’s indicative of how AI use is changing the research process in ways likely to speed up progress. For our estimates of how quickly capabilities are advancing and how much AI contributes, see our December AI R&D Risk Update .
We observe that growth narrows like a funnel from one end of the research process to the other. From January to October, the median researcher’s spend grew about 100 times, whereas lines of code per contributor grew about 30 times on average, and completed work per person grew about nine times. This is a familiar pattern: speeding up one part of a process sometimes moves the bottleneck somewhere else. Although agents can now write code more quickly, code is only one input to research, and as we show in the next section, much of the work still depends on humans.
Our code output has grown rapidly as Claude has taken over most of its writing. This November, lines of code changed per contributor reached about 150 times the Anthropic average between 2021 and 2024.
Researchers on core training teams also launched about six times as many training runs per week as they averaged across 2025. At the 90th percentile, the increase was nearly 30-fold.
Code changes and training runs are logged automatically, but most workstreams have no system record of their output, so we estimated volume by looking at work traces in internal channels. Agents sometimes start work that no one ends up using, so we count a unit of work as completed only if it was finished and used, and a person either asked for it, worked on it, or approved it.
By this measure, output per person in the median AI R&D workstream grew about nine times from January to October (Figure 7). This is a noisier signal than more verifiable metrics like code changes or training runs, but is a helpful complement, as it covers the types of work our systems don’t log automatically, such as analyses and operations.
Output per person rose throughout the year, but it varied widely. By October, the middle half of workstreams had grown between about three and 25 times.
To check whether these estimates are in the right range, we looked at two types of work that appear in both work traces and system logs, software and model experiments, so we could compare the two measurement methods. From January to October, work traces showed growth of about 11 times for software and eight times for model experiments. Our system logs showed about 16 times for merged code changes per author and four times for training runs per researcher. These measures count different things in different ways, so we wouldn’t expect them to match precisely. And some of the growth in our estimates likely also reflects that more of our work leaves a trace now than it did in January. But although the exact multiples are unce
