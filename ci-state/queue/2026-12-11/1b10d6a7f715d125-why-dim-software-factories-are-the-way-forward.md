# REVIEW: Why dim software factories are the way forward

- Status: **pending_review** (nothing is published automatically)
- Source: MIT Technology Review - AI (press, reliability 0.75)
- Link: https://www.technologyreview.com/2026/12/11/1152208/why-dim-software-factories-are-the-way-forward/
- Published: 2026-12-11T18:23:07+00:00
- Score: 0.93 {'reliability': 0.75, 'relevance': 0.8, 'novelty': 1.0, 'fresh_bonus': 0.1}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](1b10d6a7f715d125-why-dim-software-factories-are-the-way-forward-01.png)
![slide 2](1b10d6a7f715d125-why-dim-software-factories-are-the-way-forward-02.png)
![slide 3](1b10d6a7f715d125-why-dim-software-factories-are-the-way-forward-03.png)
![slide 4](1b10d6a7f715d125-why-dim-software-factories-are-the-way-forward-04.png)
![slide 5](1b10d6a7f715d125-why-dim-software-factories-are-the-way-forward-05.png)
![slide 6](1b10d6a7f715d125-why-dim-software-factories-are-the-way-forward-06.png)
- Image warning: card.confidence_reason trimmed from 76 to 70 chars.

## Confidence: high — Source explicitly provides NBER, Wharton, and industry benchmark statistics.

## Threads
```
After developers adopted AI agents, code written jumped 2,450%—but software releases only rose 30%, according to an NBER study.

Human review isn't keeping up either: Wharton research found people follow AI advice 80% of the time even when it's wrong. Meanwhile, only 5% of teams run agentic coding factories today, though 34% plan to within a year.

Should teams let AI agents ship code directly, or require human review at every step?
```

## X
```
AI coding agents boosted written code by 2,450%, but actual releases grew just 30%.

An NBER study shows output exploded while shipping stalled. Wharton research found humans accept wrong AI code 80% of the time.

Would you trust AI to ship code directly?
```

## Instagram
```
AI coding agents boosted written code by 2,450%, but actual software releases grew by just 30%, according to a study by the National Bureau of Economic Research.

While developers produce far more code with AI, shipping it remains a bottleneck. Wharton research found human reviewers followed AI advice 93% of the time when it was right, and 80% of the time when it was wrong. 

A recent analysis also found standard benchmarks overstate how well AI agents perform on real-world code bases by 20x or more. Today, only 5% of dev teams use agentic software factories, but 34% expect to adopt them within a year.

Should companies mandate human approval for every line of AI code?

#ai #software #coding #developer #tech
```

**Opinion line:** 

## Facts used (check each against the source)
- after developers adopted autonomous agents, lines of code rose 2,450% while releases rose just 30%
- participants followed AI’s advice 93% of the time when it was right and still followed it 80% of the time when it was wrong
- only 5% of developers and engineering managers use agentic software factories today, while 34% expect their teams to adopt them within a year
- benchmarks overstate how well agents perform on real-world codebases by 20x or more

**Editor notes:** Note that this MIT Tech Review article is sponsored content produced by Sonar. The cited NBER study and Wharton research are grounded directly in the text.

## Source text (as collected from the feed)

In the 1980s, most automobiles were not built as well as they are today. Often, the parts didn’t quite fit together, and they came off the assembly line still needing work. Manufacturers were building for volume, with a fix-at-the-end mindset. Then, in 1992, Lexus (Toyota’s luxury brand) ran a commercial showing a ball bearing rolling across the seams of a car body without catching. The ad heralded a shift: Toyota wasn’t simply building in a better inspection at the end of the line. It had overhauled its entire factory system, moving from building for volume and fixing what broke to getting it right the first time, with no rework required. Quality wasn’t a tax on speed; it was the source of it. Software is facing similar challenges with coding agents. A study published by the National Bureau of Economic Research found that after developers adopted autonomous agents, lines of code rose 2,450% while releases rose just 30%. We’ve gotten very good at producing code with AI, but haven’t figured out how to ship it with confidence. A typical response to ensuring code is ready to ship is having a “human in the loop” to check it. Many business leaders I talk to still require a human to review every line of code, and some regulations mandate it. But when AI agents create 10 or 100 times the code, reviewers can’t read everything, and they start deferring to AI to check it for them. In Wharton research , participants followed AI’s advice 93% of the time when it was right and still followed it 80% of the time when it was wrong. Human review alone can’t be the safety net. Engineer Addy Osmani describes two ends of a spectrum. In what’s known as a light factory, people stay in the loop and review the work, which slows everything down and doesn’t hold up at agent volume. In a dark factory, agents ship code that nobody reads, which can be a serious concern in regulated industries. While only 5% of developers and engineering managers use agentic software factories today, 34% expect their teams to adopt them within a year. Most of those teams will end up building what I call a “dim” factory: people are involved at the key stages, where they can make a difference, and quality is engineered into everything else. This design scales with agents and still leaves someone accountable for what ships. Toyota’s factory floor had another practice that carries over: anyone could stop the line. A worker who spotted a problem could pull a cord and halt production. It looked expensive, but it actually made the factory faster, because a defect caught at its station never compounded at the next one. Agents need this practice even more than people do. They don’t hesitate and they don’t get tired, so they keep building on whatever came before, and small errors pile up. Short benchmark tasks hide this problem, which is why a recent analysis found that benchmarks overstate how well agents perform on real-world codebases by 20x or more. Because errors build on one another, the line has to stop the moment an error is introduced, instead of at the end of the process. We can’t rely on the agent’s own judgment to catch these defects. In a dim factory, people decide up front what the software must do and what an agent is authorized to change. As the agent works, checks verify it stays within those limits, and any failed check can stop the line. Three things make that work. 1. Be explicit about what stops the line. Define clear triggers up front: a breaking change that affects other teams or customers, an attempt to modify something the agent isn’t authorized to touch, or a failed check the agent can’t fix. Those are the key stages where a human needs to weigh in, because they’re decisions about risk, not code. 2. Make sure the checks are credible. Using another AI to confirm the check isn’t reliable: researchers have found that AI judges change their verdicts 7% to 17% of the time on identical reruns. Instead, use deterministic checks, which follow fixed rules and give the same verdict every time, for everything a rule can catch. Reserve agentic review for what rules can’t evaluate, such as intent and business logic, and use a different model from the one that wrote the code. Most importantly, keep the checks out of the agent’s reach: an agent that can edit the tests can pass them without fixing the underlying problem. 3. Leave an audit trail for the reviewer. When the line stops, give the human reviewer a clear record of what was checked, what failed, and what the agent tried. That lets them make an informed decision in minutes instead of rereading the code. Meanwhile, boards, auditors, and regulators get proof that the factory works as designed. How dim you can run a factory depends on the stakes. Where failure is costly or the work is regulated, add more stops and keep more lights on. In today’s agentic coding landscape, code is abundant and confidence is scarce. A leader may trust the engineer who says a change is ready, but confidence comes from seeing what the factory checked and why the remaining risk is acceptable. That’s a better answer to “Who’s in the loop?” than the name of the last person who clicked approve. To learn more about Sonar and the SonarQube platform, please visit sonar.com . This content was produced by Sonar. It was not written by MIT Technology Review’s editorial staff.
