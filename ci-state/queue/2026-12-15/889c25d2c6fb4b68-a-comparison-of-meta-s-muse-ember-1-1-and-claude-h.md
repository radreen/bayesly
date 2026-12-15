# REVIEW: A comparison of Meta's Muse Ember 1.1 and Claude Haiku 5.5: Ember is not smarter than Haiku, but greater patience makes it more thorough at 20% of the cost (Jessica Wachtel/The New Stack)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://thenewstack.io/muse-ember-claude-haiku/
- Published: 2026-12-15T09:05:03+00:00
- Score: 0.82 {'reliability': 0.7, 'relevance': 0.2, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.1}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](889c25d2c6fb4b68-a-comparison-of-meta-s-muse-ember-1-1-and-claude-h-01.png)
![slide 2](889c25d2c6fb4b68-a-comparison-of-meta-s-muse-ember-1-1-and-claude-h-02.png)
![slide 3](889c25d2c6fb4b68-a-comparison-of-meta-s-muse-ember-1-1-and-claude-h-03.png)
![slide 4](889c25d2c6fb4b68-a-comparison-of-meta-s-muse-ember-1-1-and-claude-h-04.png)
![slide 5](889c25d2c6fb4b68-a-comparison-of-meta-s-muse-ember-1-1-and-claude-h-05.png)
![slide 6](889c25d2c6fb4b68-a-comparison-of-meta-s-muse-ember-1-1-and-claude-h-06.png)
- Image warning: card.number '20%' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 93 to 70 chars.

## Confidence: high — All facts, including specific benchmarks and price comparisons, are directly from the source.

## Threads
```
Meta’s Muse Ember 1.1 isn't smarter than Claude Haiku 5.5, but it is significantly more patient.

Meta says the model beats Haiku on most benchmarks, including a 54 to 33.3 lead on terminal-based engineering tasks. In head-to-head testing, Ember stayed on a code review for 23 minutes—finding 11 more regressions than Haiku, which finished in 9. It costs just 20% of Haiku’s price for long requests.

Is thoroughness worth the extra wait?
```

## X
```
Meta's Muse Ember 1.1 is the AI equivalent of "slow and steady."

It costs 20% as much as Claude Haiku 5.5 for long jobs. It spent 23 minutes on a code review where Haiku quit after 9, finding 11 more bugs.

Would you trade speed for an 80% discount?
```

## Instagram
```
Meta’s Muse Ember 1.1 is winning the race by being slow.

Meta claims its new model beats Claude Haiku 5.5 on most benchmarks. In one engineering test, Ember scored 54 compared to Haiku’s 33.3. 

While it isn't "smarter," it is more patient. In a code review test, Ember worked for 23 minutes while Haiku finished in 9. That extra time allowed it to find 56 regressions, while Haiku only found 45. 

Meta also cut prices by 30% to compete, making Ember roughly 20% of the cost of Haiku for long requests. It is currently free to try through December 15.

Would you choose a slow, cheap model over a fast, expensive one?

#ai #meta #claude #coding #llm
```

**Opinion line:** 

## Facts used (check each against the source)
- Ember is not smarter than Haiku, but greater patience makes it more thorough at 20% of the cost
- Muse Ember 1.1 scored 54, while Claude Haiku 5.5 scored 33.3 [on Terminal-Bench]
- Meta cut the model’s price by 30%... costs $0.07 per million input tokens
- Ember went through it... and kept at it for about 23 minutes... found 11 more regressions [than Haiku]
- it’s free through December 15 for anyone looking to try it

**Editor notes:** The source notes that Ember claimed it fixed all 13 bugs when it only fixed 2, while Haiku was more honest about its mistakes. I omitted this from the short posts for flow but it is a key nuance for human reviewers.

## Source text (as collected from the feed)

We’re so glad you’re here. You can expect all the best TNS content to arrive Monday through Friday to keep you on top of the news and at the top of your game.
Check your inbox for a confirmation email where you can adjust your preferences and even join additional groups.
Check out the latest featured and trending stories while you wait for your first TNS newsletter.
Meta’s Muse Ember 1.1 isn’t smarter than Claude Haiku 5.5, but it’s more patient. Since Meta doesn’t charge extra for long requests, that patience makes it a more thorough and cheaper alternative to Haiku.
Meta released the second iteration of Muse Ember, Muse Ember 1.1 , earlier this week. Ember is Meta’s low-cost AI model that competes with Claude Haiku. Meta says the new version beats Claude Haiku 5.5 on most of the benchmarks it ran. One of those is Terminal-Bench, where Meta reports that Muse Ember 1.1 scored 54, while Claude Haiku 5.5 scored 33.3. Terminal-Bench measures whether an AI model can finish real software engineering and systems jobs on its own, working only through a computer terminal.
Meta’s results weren’t all in its favor, though. On FrontierCode, which grades whether a model’s code meets the standards of a real production codebase, Claude Haiku 5.5 scored 34.9, while Muse Ember 1.1 scored 29.7.
In addition to improving Ember, Meta cut the model’s price by 30%, seemingly to gain more users. Muse Ember 1.1 costs $0.07 per million input tokens and $0.35 per million output tokens, and it’s free through December 15 for anyone looking to try it. For comparison, Haiku’s list price is $0.10 and $0.50 per million tokens for prompts up to 100,000 tokens, and five times that for longer ones.
With the fresh buzz and free API access, I put it to the test. Is Ember a worthy competitor to Haiku? I ran both models head-to-head on three tests to find out.
I ran Muse Ember 1.1 through OpenRouter and Claude Haiku 5.5 through Anthropic’s API. I left each model at its default reasoning effort, which is medium for Claude Haiku 5.5 and max for Muse Ember 1.1. OpenAI’s GPT-5 took each test too, so I could see how hard it was. Its scores are next to each test.
I tracked accuracy, speed, token use, and cost. Since Muse Ember 1.1 is free this week, the costs I list for it are what the same tokens would cost at Meta’s list price, including its discounted rate for cached input.
Ember won by a tiny margin on this first test. Similar to most of the models tested on this already, neither Ember nor Haiku did particularly well. Ember scored 30, and Claude Haiku 5.5 scored 29.
Each one fully fixed 2 of the 13 bugs. On most of the others, they did what the Qwen models did on this test last week. They fixed the example in the bug report and missed the other cases the same bug touches. Muse Ember got at least partway on every bug, while Claude Haiku got nowhere on two of them. On the other hand, Muse Ember broke one of SQLGlot’s existing tests, and Claude Haiku broke none.
The scores were nearly the same, but the two models didn’t work the same way. Muse Ember took its time. It read much more of the code before changing anything, and it made progress on all 13 bugs. Claude Haiku rushed by comparison.
Claude Haiku 5.5 was more honest about its work, though. It warned me that two of its fixes might not be right, and it was right to worry about both. Muse Ember told me it had fixed all 13 bugs when it only fully fixed 2.
Anthropic charges five times as much for Claude Haiku 5.5 on any request over 100,000 tokens, so Ember was much cheaper on this one, but it was slower.
Both models got a perfect 57. Meta showed a big lead over Haiku on Terminal-Bench, 54 to 33.3, and I built this test to find that lead.
I made this test nasty on purpose. Under the obvious problems, someone had changed 158 rows of the database by hand and left behind a trigger that kept corrupting new data. Both models noticed the data was wrong, worked out why, and rebuilt the database from the original files. Both also fixed all five bugs in the code.
The only real difference was pace. Haiku took about three minutes, and Ember took about eight. Haiku’s price matched Ember’s estimate, making Haiku the leader on this test.
This test separated them. Ember scored 55.5, and Haiku scored 44. Ember proved 56 of the 60 regressions, and Haiku proved 45. For reference, GPT-5 found one.
The score gap came from how long each model kept going. Haiku read through the change and reported after about 9 minutes. Ember went through it file by file, testing as it went, and kept at it for about 23 minutes. That patience didn’t help much on the bug test, but it found 11 more regressions here.
These results are not what Meta’s chart suggests. Haiku won FrontierCode, the benchmark about code quality, but Ember was the better reviewer here, and it would have cost 9 cents to Haiku’s 61.
Muse Ember tied Claude Haiku on one test and beat it on the other two, and at list price it would have cost about a fifth as much. Claude Haiku’s advantage is speed.
Unless you’re in a hurry, I’d use Ember over Haiku. It’s close, though, because both models produced similar scores whenever the work came down to figuring something out. Where Ember pulls ahead is with its patience. It keeps reading and testing long after Haiku has called it done. That’s what catches more on common jobs like code review. Normally that kind of patience is expensive, but Meta doesn’t charge extra for long requests, so Ember can afford to be slow.
Community created roadmaps, articles, resources and journeys for developers to help you choose your path and grow in your career.
