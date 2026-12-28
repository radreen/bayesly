# REVIEW: Vague prompts are holding your AI coding agent back, new benchmark shows

- Status: **pending_review** (nothing is published automatically)
- Source: The Decoder (press, reliability 0.75)
- Link: https://the-decoder.com/vague-prompts-are-holding-your-ai-coding-agent-back-new-benchmark-shows/
- Published: 2026-12-28T18:41:12+00:00
- Score: 1.08 {'reliability': 0.75, 'relevance': 1.0, 'novelty': 1.0, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](dd0a9142e86924f9-vague-prompts-are-holding-your-ai-coding-agent-bac-01.png)
![slide 2](dd0a9142e86924f9-vague-prompts-are-holding-your-ai-coding-agent-bac-02.png)
![slide 3](dd0a9142e86924f9-vague-prompts-are-holding-your-ai-coding-agent-bac-03.png)
![slide 4](dd0a9142e86924f9-vague-prompts-are-holding-your-ai-coding-agent-bac-04.png)
![slide 5](dd0a9142e86924f9-vague-prompts-are-holding-your-ai-coding-agent-bac-05.png)
![slide 6](dd0a9142e86924f9-vague-prompts-are-holding-your-ai-coding-agent-bac-06.png)
- Image warning: card.number '11.6%' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 78 to 70 chars.

## Confidence: high — All facts, model names, percentages, and costs come directly from source text.

## Threads
```
On a new benchmark for senior developers, extra reasoning power improved AI code correctness by 11.6 percentage points, but code quality actually dropped by 0.9 points.

Researchers tested 18 models on Senior SWE-bench. Claude Opus 5 led in basic correctness at 60.7%, but Claude Fable 5 won overall thanks to a 64.0% quality score.

When tasks had to be solved 3 times in a row, the top score dropped to 23.3%.

Do you prioritize fast working code or clean code structure from AI agents?
```

## X
```
Claude Opus 5 solved 60.7% of benchmark tasks, but its code quality score was just 52.1%.

Claude Fable 5 took the overall top rank with 64% code quality at $3.80 per task. GPT-5.6 Sol scored 28.3% for $0.98.

Would you pay 4x more for cleaner AI code?
```

## Instagram
```
On a new senior software engineering benchmark, extra reasoning power improved AI code correctness by 11.6 percentage points, but code quality dropped by 0.9 points.

Senior SWE-bench tested 46 configurations of 18 leading AI models on realistic developer tasks with minimal instructions. Here is what the researchers found:

• Claude Opus 5 led on functional correctness by solving 60.7% of tasks, but scored 52.1% on code quality.
• Claude Fable 5 took the top overall score by matching a 64.0% code quality mark, though it cost $3.80 per task.
• GPT-5.6 Sol scored 28.3% overall at $0.98 per task, roughly a quarter of Fable 5's price.
• When requiring models to repeat success 3 times in a row, the top score dropped to 23.3%.

Do you prefer paying more for cleaner AI code, or using cheaper models that just get the job done?

#ai #coding #llm #softwareengineering #anthropic
```

**Opinion line:** 

## Facts used (check each against the source)
- going from the lowest to the highest improved functional correctness by an average of 11.6 percentage points. Code quality barely budged, slipping 0.9 percentage points on average.
- Claude Opus 5 led the field at the xhigh reasoning setting, solving an average of 60.7 percent of tasks.
- Claude Fable 5 takes the lead... solved just 54.1 percent of tasks correctly, but its quality score of 64.0 percent tied for the best in the field.
- Fable 5 ran up $3.80 per task in output tokens. GPT-5.6 Sol ( xhigh ) earned an overall score of 28.3 percent for $0.98 per task
- When only tasks a model solved three times in a row counted, even the highest overall score fell to 23.3 percent.

**Editor notes:** All model names (Opus 5, Fable 5, GPT-5.6 Terra/Sol, Gemini 3.7 Flash) and benchmark names are futuristic benchmark research models cited in the article.

## Source text (as collected from the feed)

Vibe coding with vague prompts is all the rage, but on a new benchmark built around realistic tasks for senior developers, AI agents fare far better with specific instructions.
The researchers behind Senior SWE-bench, published at ICLR 2027, take issue with how much help popular benchmarks like SWE-bench and SWE-Bench Pro give AI agents. Task descriptions include file names, function names, and hints about what's causing a bug. That gives models nearly ideal conditions for getting the code right.
Senior SWE-bench instead gives agents the kind of terse requirements the researchers say experienced developers routinely work with. The median task description is just 26 percent as long as its counterpart in SWE-Bench Pro. In an experiment involving 30 tasks and five leading models, the researchers added hints about software design and how to diagnose the problem. The share of functionally correct solutions jumped by an average of 24.6 percentage points, but Code quality improved by just 2.3 percentage points.
Giving models more computing power produced a similar pattern. For models with multiple reasoning settings, going from the lowest to the highest improved functional correctness by an average of 11.6 percentage points. Code quality barely budged, slipping 0.9 percentage points on average.
All three Anthropic models the team tested earned their best overall scores at an intermediate reasoning setting. Pushing past that sweet spot brought code quality back down.
Taken together, the two experiments suggest that code quality depends more on the model itself than on how much guidance or computing power it gets, the researchers say. Sparse instructions mainly make it harder to get the code to work.
One reason to treat the quality scores with caution is that the researchers used two AI models to judge the code: Claude Sonnet 4.6 and GPT-5.4. The models draw on similar training data, so they could reinforce each other's errors and biases. Judging code quality is also inherently subjective to some degree, a limitation the authors acknowledge. To cross-check the AI assessments, they had four software engineers independently review 119 code changes.
In all, the team tested 46 configurations of 18 leading models on 95 tasks, with three independent runs per task. On functional correctness alone, Claude Opus 5 led the field at the xhigh reasoning setting, solving an average of 60.7 percent of tasks. Factor in how clean the code is and how closely it follows the project's conventions, and the top score drops to 34.6 percent. By that measure, Claude Fable 5 takes the lead.
What gives Fable 5 the edge is the quality of its working code. It solved just 54.1 percent of tasks correctly, but its quality score of 64.0 percent tied for the best in the field. Opus 5's lead on correctness at 60.7 percent came with a much lower quality score of 52.1 percent.
The tradeoff is even starker for GPT-5.6 Terra ( high ). It solved just 38.9 percent of tasks, yet its working solutions matched Fable 5's 64.0 percent quality score. Gemini 3.7 Flash ( high ) did better on correctness at 47.0 percent and considerably worse on quality at 41.5 percent.
Every week, our editors pick the AI news that matters. No hype, no spam.
Cost puts the rankings in a different light. Fable 5 ran up $3.80 per task in output tokens. GPT-5.6 Sol ( xhigh ) earned an overall score of 28.3 percent for $0.98 per task, about a quarter of what Fable 5 cost.
The researchers also checked how reliably the models could repeat their success. When only tasks a model solved three times in a row counted, even the highest overall score fell to 23.3 percent.
More detailed specifications alone won't cut it. Senior SWE-bench expects agents to do what experienced developers do: infer unwritten standards from the codebase and recognize, for example, when to hook a new interface into an existing authentication system or put a limit on an otherwise unbounded list.
The benchmark doesn't yet capture how well agents ask follow-up questions when requirements are unclear, review teammates' code, or pick up where they left off on larger projects across multiple sessions. The authors say experienced developers still have an edge precisely where reading between the lines is no longer enough and professional judgment comes into play.
Prices are in USD before tax. You may be charged in your local currency.
Every week, our editors pick the AI news that matters. No hype, no spam.
Put your product in front of AI professionals on our website and in our newsletter.
Every week, our editors pick the AI news that matters. No hype, no spam.
Follow The Decoder for AI news, background stories and expert analyses.
Ask a question about the article or an AI topic. You can ask follow-up questions.
Every week, our editors pick the AI news that matters. No hype, no spam.
