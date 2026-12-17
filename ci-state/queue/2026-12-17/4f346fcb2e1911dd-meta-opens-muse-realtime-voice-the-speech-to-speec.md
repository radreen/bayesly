# REVIEW: Meta opens Muse Realtime Voice, the speech-to-speech model powering Muse, to developers via its API; it ranks #5 on Artificial Analysis' Speech to Speech Index (Frederic Lardinois/The New Stack)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://thenewstack.io/meta-muse-realtime-voice/
- Published: 2026-12-17T19:01:09+00:00
- Score: 1.11 {'reliability': 0.7, 'relevance': 0.8, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](4f346fcb2e1911dd-meta-opens-muse-realtime-voice-the-speech-to-speec-01.png)
![slide 2](4f346fcb2e1911dd-meta-opens-muse-realtime-voice-the-speech-to-speec-02.png)
![slide 3](4f346fcb2e1911dd-meta-opens-muse-realtime-voice-the-speech-to-speec-03.png)
![slide 4](4f346fcb2e1911dd-meta-opens-muse-realtime-voice-the-speech-to-speec-04.png)
![slide 5](4f346fcb2e1911dd-meta-opens-muse-realtime-voice-the-speech-to-speec-05.png)
![slide 6](4f346fcb2e1911dd-meta-opens-muse-realtime-voice-the-speech-to-speec-06.png)
- Image warning: card.confidence_reason trimmed from 72 to 70 chars.

## Confidence: high — The source provides specific pricing, rankings, and feature comparisons.

## Threads
```
Meta’s Muse Realtime Voice is now available to developers for $0.02 per minute.

The model already powered millions of chats in the Muse app. While it isn't "full duplex"—meaning it can't listen and talk at once—it offers over 200 voices and customizable pause times for natural-feeling replies.

Is a lower price more important than being able to interrupt the AI?
```

## X
```
Meta’s Muse voice API costs $0.02 per minute, undercutting Google’s Gemini Live.

It already powered millions of chats in the Muse app.

Would you trade full-duplex talking for a lower price?
```

## Instagram
```
Meta’s Muse Realtime Voice is now open to developers via API.

The model behind the Muse agent is now accessible through Meta, LiveKit, and Pipecat. It sits at 87 points on Artificial Analysis’ Speech-to-Speech Index, placing it just behind Google’s Gemini Live.

Key details:
- Cost: $0.02 per minute (Google costs up to $0.023).
- Voices: 200+ options available.
- Languages: Trained on 70+, with 11 recommended for now.
- Logic: Hands complex work to background models like Ember or Spark.

Unlike Google’s Duplex, this isn't full duplex, so it won't listen while it talks. However, developers can adjust exactly how long the model waits for a pause before responding.

Will you switch your apps to Meta’s cheaper voice API?

#ai #meta #developers #voiceai #llm
```

**Opinion line:** 

## Facts used (check each against the source)
- the voice model will cost $0.02 per minute
- it ranks #5 on Artificial Analysis' Speech to Speech Index
- people have already talked to its voice model millions of times in the Muse app
- Meta says it will offer more than 200 voices
- Google’s Gemini Live 1 model... costs up to $0.023 per minute
- Muse Realtime Voice is not a full duplex model
- developers can choose how long the model waits for a pause before it answers

**Editor notes:** The source is dated December 2026; the drafting reflects these future-dated facts as current. Pricing for background reasoning models (Ember/Spark) is mentioned in source but kept simplified in posts for clarity.

## Source text (as collected from the feed)

We’re so glad you’re here. You can expect all the best TNS content to arrive Monday through Friday to keep you on top of the news and at the top of your game.
Check your inbox for a confirmation email where you can adjust your preferences and even join additional groups.
Check out the latest featured and trending stories while you wait for your first TNS newsletter.
On Thursday, Meta made Muse Realtime Voice , the speech-to-speech model behind its Muse agent , available to developers.
Developers can now access Muse Realtime Voice through the Meta Model API, as well as on LiveKit and Pipecat . While its benchmark performance doesn’t quite match Google’s Gemini Live 1 model that launched earlier this week, it comes very close, and Meta argues it does so at a lower price.
Meta is a relatively late entrant in this market (at least when it comes to commercial voice API offerings — there have been other projects in the past), but people have already talked to its voice model millions of times in the Muse app , Meta says.
Like OpenAI’s GPT-Live models , Muse Realtime Voice handles the conversation itself and hands more complex work off to a separate model in the background.
Developers can point it at one of Meta’s Muse language models or at an agent they built themselves. While that work runs, the voice model keeps talking, and Meta says the results only show up once the model takes its next turn, so it doesn’t cut off the user.
The model also does a bit of that thinking of its own, too. According to Meta, that makes it better at reasoning in general, including in other languages, and at adhering to instructions, even when the conversations get long.
On Artificial Analysis’ Speech-to-Speech Index, Muse Realtime Voice sits at 87 points, behind Gemini Live Duplex 1 (at medium reasoning effort) at 91 points, as well as Phonic 1.1, Gemini Live 1 and Phonic 1 (all at high reasoning effort), which all score either 90 or 89 points.
Muse Realtime Voice ties Gemini 4 Live , which Google launched about two weeks ago, on that index. On τ-Voice 2.0, which tests how well voice agents handle customer support tasks for airlines, retailers and telecom companies, it scores 83.8 percent, just behind Duplex 1 at 84.7 percent and Gemini Live 1 at 86.9 percent.
It’s worth noting that Muse Realtime Voice is not a full duplex model, making it more similar to Gemini Live 1 than to Google’s Live Duplex 1, which can listen and talk at the same time, allowing them to react very quickly.
Instead, with Muse Realtime Voice, developers can choose how long the model waits for a pause before it answers (while finding the trade-off between giving users enough time to finish a thought and making it seem like the model reacts to slowly).
Muse Realtime Voice also only handles audio, so unlike both of Google’s new models, it can’t watch a user’s camera or screen.
As for how the model sounds, Meta says it will offer more than 200 voices (which is still a bit low compared to the more than 2,000 Google supports). The model was trained on more than 70 languages, but for now, Meta only recommends the 11 it has tested most heavily.
On Meta’s API, the voice model will cost $0.02 per minute, with the reasoning cost charged separately (as is typical for these models). Google’s Gemini Live 1 model, which compares most directly to Muse Realtime Voice, costs up to $0.023 per minute. That’s not a huge difference, but one that will add up over time.
Google bills Gemini Live 1 separately for the audio a user sends ($0.005 per minute) and the audio the model generates ($0.018 per minute), so $0.023 is the most a minute can cost.
Since the voice model’s own cost is also only part of the overall cost, it’s worth noting that Meta’s benchmarks used its smaller Ember model as the backend, which is significantly cheaper than what Google, for example, is charging for its model’s reasoning tokens ($0.10 vs. $0.75 per million input tokens).
Ember 1.0 , the version Meta used for its benchmarks, costs $0.10 per million input tokens and $0.50 per million output tokens, and Meta has since cut that to $0.07 and $0.35 with Ember 1.1.
Google charges $0.75 and $4.50 per million tokens for Live 1’s text tokens, and $1.50 and $7.50 for the thinking tokens Duplex 1 uses.
In Artificial Analysis’ testing, the Ember backend added about $0.21 per hour to the $1.20 per hour the voice model itself costs. Developers who need more reasoning power can swap in Muse Spark , Meta’s larger model, at $1.25 and $4.25 per million tokens.
Community created roadmaps, articles, resources and journeys for developers to help you choose your path and grow in your career.
