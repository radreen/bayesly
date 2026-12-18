# REVIEW: Thinking Machines launches a free US preview of Inkling Interaction, an AI model that can listen, watch, and talk in real time while running tools and agents (Thinking Machines Lab)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://thinkingmachines.ai/news/inkling-interaction/
- Published: 2026-12-18T00:25:03+00:00
- Score: 1.17 {'reliability': 0.7, 'relevance': 0.8, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'stakes_bonus': 0.08, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](2681d5c6d9d8356b-thinking-machines-launches-a-free-us-preview-of-in-01.png)
![slide 2](2681d5c6d9d8356b-thinking-machines-launches-a-free-us-preview-of-in-02.png)
![slide 3](2681d5c6d9d8356b-thinking-machines-launches-a-free-us-preview-of-in-03.png)
![slide 4](2681d5c6d9d8356b-thinking-machines-launches-a-free-us-preview-of-in-04.png)
![slide 5](2681d5c6d9d8356b-thinking-machines-launches-a-free-us-preview-of-in-05.png)
![slide 6](2681d5c6d9d8356b-thinking-machines-launches-a-free-us-preview-of-in-06.png)
![slide 7](2681d5c6d9d8356b-thinking-machines-launches-a-free-us-preview-of-in-07.png)
- Image warning: card.confidence_reason trimmed from 74 to 70 chars.

## Confidence: high — All facts are taken directly from the provided Thinking Machines Lab text.

## Threads
```
Inkling Interaction can now build a 3D model, a web page, and a chart all at once while you talk to it.

Inkling Interaction is available to try in our playground. It uses ~11.6B active parameters to listen, watch, and speak in real-time. It uses time-aligned micro-turns to know when to interject or stay quiet while you work together.

Would you let an AI assistant stay unmuted in the room during your work meetings?
```

## X
```
Inkling Interaction builds 3D models and web pages while talking to you.

Inkling Interaction uses ~11.6B active parameters to watch your screen and speak in real-time. It can even control robots via tool calls.

Would you use this as a partner?
```

## Instagram
```
Inkling Interaction can build a 3D model, a web page, and a chart at once while keeping a conversation going.

Inkling Interaction is available to try in our playground. It doesn't just talk; it watches your screen and uses tools to help you work.

The details:
- It uses ~11.6B active parameters.
- It supports real-time tool calls via MCP.
- It knows when to interject or wait for you to finish.
- It can help with math or even songwriting.

Would you trust an AI that watches your screen to help you work?

#ai #aiagents #llm #tech
```

**Opinion line:** 

## Facts used (check each against the source)
- ~410B total and ~11.6B active parameters
- turn an idea into a chart, a 3D model and a web page at once
- free US preview of Inkling Interaction
- model is always on and follows what you’re seeing, saying, and doing
- proactively make rapid, real-time tool calls through MCP

**Editor notes:** The release date in the source is Dec 2026, which aligns with the Bayesly persona's current date of late 2026.

## Source text (as collected from the feed)

In May, we shared a research preview of interaction models , built on a simple idea: interactivity should be part of the model itself rather than external scaffolding. Interaction models let us collaborate with AI the way we naturally collaborate with each other: through any modality and in real time. Since the preview, we’ve been glad to see others exploring similar ideas, and we’ve pushed the idea further ourselves, letting the model act as a natural real-time interface connecting users with what their computer or other models can do for them. Today we’re excited to make Inkling Interaction available to try , so that you can experience it, too.
We focused on two things at the heart of any collaboration. The first is intelligence in the interaction itself : the model is always on and follows what you’re seeing, saying, and doing, which gives it the context to anticipate, interject, or stay quiet, as appropriate. The second is parallel output : the model forks off separate streams for agentic tasks and merges each result back into the main stream, so it can search, show, and build while staying fully present and engaged.
The best way to get a feel for Inkling Interaction is to try it yourself in our playground . We’ve also included a few demos below that show different ways people collaborate with the model. Developers who want to build on it can join the waitlist for the Interaction API, which we have opened to a group of design partners and plan to open to everyone soon. Enjoy building!
Below are a few scenarios our team and partners created. They build on the capabilities we previewed in May and showcase the model’s intelligence in the interaction and its ability to do several things at once. These are just a starting point, and we can’t wait to see what the community comes up with.
Knowing when to jump in: Brilliant’s tutor Koji listens to a student talk through his homework, writes out the math, and gives visual feedback in real time. When the student makes a mistake, Koji reacts with a timely intervention that helps him self-correct.
Knowing when to hold back: Abridge’s assistant briefs the clinician before a visit, then stays quiet while the clinician and patient talk, taking notes as they go. It speaks only when the clinician calls on it. 1
Playground multi-tasking: Think out loud and the model builds and explores with you. Here it works with the user to turn an idea into a chart, a 3D model and a web page at once, while keeping the conversation going.
Real-time control: Besides listening and speaking, the model can proactively make rapid, real-time tool calls through MCP. Here it controls a small, friendly robot that reacts to two people as they talk and play with it. (For security reasons, MCP access will be available through the API, not the playground.)
Video tutorial: Share your screen and the model walks you through changing a setting on your Mac, one step at a time. It follows what you’re doing and interjects proactively when you take a wrong turn.
Creative collaboration: Share your screen and write a song with the model the way you would with another person. It suggests chords, melody and drums as you build the song, and follows every change you make. 2
Steerability: Tell the model how to behave and it changes on the spot: translating from Italian, talking like a sports commentator, or acting as an assistant that checks the weather for you, then asks you to turn on your camera to see if you’re dressed for it.
Our research preview described how real-time interaction is enabled by time-aligned micro-turns and by a fast interaction model working together with a backend reasoning model. We built on this with four goals in mind. The model should take many kinds of actions in each micro-turn, from listening and speaking to watching video, calling tools, and taking in their results. It should vary its timing with context, knowing when to jump in and when to hold back. It should be steerable, for example adjusting its pace and tone, or behaving differently in a large meeting than in a one-on-one. And it should be capable on its own, handing off to a backend model only for the hardest tasks. To get there, we made changes to pretraining, post-training, and our serving infrastructure.
Architecture. Inkling Interaction is a model from the Inkling 2 family, with ~410B total and ~11.6B active parameters. Like Inkling 2 Small , it uses a Perception Encoder for visual tokenization, while audio tokenization stays encoder-free using dMel . Relative to our research preview, we halved the audio token rate from 20Hz to 10Hz, so each 200ms frame has 2 audio tokens each for input and output, instead of 4. This makes inference cheaper and lets us train on ~1.5x more audio for the same token budget, improving audio understanding with negligible loss in audio quality.
Data and training. We also upgraded our pretraining science and data. We grew our full-duplex data 4x, to 400B tokens, using an improved pipeline that cleans, filters and separates multi-speaker recordings into two high-quality channels: what the model hears, and what it learns to say. We developed separate scaling laws for real-time intelligence and interactivity, splitting the pretraining loss into one term for what the model says and one for when it says it, helping us guide our pretraining decisions at scale. After pretraining, we mid-trained the model on 500B tokens in a long-context setup, spanning video conversation, high-quality STEM corpora, general agents and multilingual conversation. These changes substantially improve the base model over our research preview, at a similar active parameter count.
Intent awareness. Many capabilities, like video proactivity, are already shaped well by mid-training. Building on this, we use high-quality post-training supervision to make the model intent-aware. It learns to vary its latency by context, behave naturally in multi-person settings, follow instructions that steer its behavior, enter and exit behavioral modes (such as translation or note-taking), manage multiple long-horizon agentic sessions, and call tools asynchronously. Two things proved key. Hallucinations, in both content and timing (e.g., reacting to something before it could be observed), are much harder to detect and correct in real-time data than in turn-based data, so we focus on reducing them in SFT. And since a continuous conversation has no clear turns to reward, we train on narrow scenarios that each target one skill, and rely on compositional generalization to combine them. Together, these teach the model what to do, when to do it, and how to adapt when steered.
Parallel decoding. We designed a new fork-based mechanism that lets the model carry out agentic tasks asynchronously, without affecting the latency or efficiency of the main stream (the continuous loop in which the model listens, watches, and speaks with you). At any micro-turn, and as often as needed, the model can fork a short-lived branch that runs with a stateful harness. Each branch can call a tool directly or start a longer-running backend session, then merge its result back into the main stream as soon as it arrives. Because the main stream and its branches are decoded in parallel, the model keeps listening and speaking while the branches are executing.
The model as harness. Unlike traditional System 1 / System 2 delegation, where a fast model hands work off to a single slower reasoning model, this parallel decoding-based approach enables the model to simultaneously manage multiple agentic tasks across several backend sessions, both short and long-horizon. It can build on and proactively steer each task, and coordinate tasks with one another when needed. Put together, this makes Inkling Interaction serve as a real-time harness, full-duplex not just in speech but in agency itself: it can act, and keep acting, while it listens and speaks, as shown in the figure below.
Inkling Interaction serves as a real-time harness: it takes in multiple voices and live video, speaks and presents results, calls tools directly, and starts, steers and coordinates both short and long-horizon backend sessions, all at once. This lets it take on real work for you without pausing the conversation.
Keeping the model responsive over long sessions and many concurrent branches required several changes to our serving infrastructure.
Context compaction. Our system now supports asynchronous context compaction, so long sessions keep their context. When a session reaches a predefined length threshold, its history is sent to a separate model for compaction while the session continues. Once compaction is complete, a new session started from the compacted history catches up to the live one over multiple rounds, by processing the frames that arrived since compaction began. When it reaches real time, the client switches over to it without interrupting the conversation.
Forking and decoding. To support fork-based actions, we extended our streaming sessions infrastructure to fork into non-streaming branches, which we have also contributed to SGLang [ 1 , 2 ]. We also applied speculative decoding to non-audio output tokens, jump-forward decoding to silent audio and fixed framing tokens, and distilled the flow-matching head to one step, all of which we found effective at reducing the inference latency of each frame.
We evaluate Inkling Interaction in two settings, because each reflects a different part of how it works.
We compare against leading real-time models. First, we report the Speech to Speech Index from Artificial Analysis, an independent benchmarking site. We then cover three categories: voice agents with tools (spoken customer-support tasks that require correct tool use), reasoning and instructions (spoken reasoning and multi-turn instructions), and live video and interaction (understanding what the model sees and responding at the right moment).
Results for leading real-time models. Inkling Interaction has two scores (standalone and with an Inkling 2 backend at medium reasoning), as does Gemini 3.8 Live (minimal and extended thinking). Dark yellow highlights the best score in each row and light yellow the second best; bold marks the score that counts. * marks a score we measured ourselves through the model’s public API; – means not published or not evaluated, and N/A means the model doesn’t take video input.
In standalone mode, Inkling Interaction leads on several benchmarks, even against models evaluated with thinking or a backend. Comparing the two modes shows what the backend adds: its biggest gains are on the hardest multi-step tasks, such as τ-Banking.
We also evaluate live translation on mTEDx (translating speech into English as it listens), reporting both quality and delay. Inkling Interaction has the shortest delay of any model we tested, and the general models that score higher on quality lag about ten times further behind the speaker. For comparison, we include Gemini 4 Live Translate, a specialized model trained only for translation. Inkling Interaction trails it slightly in quality, but its delay is even shorter. This places it on the score–delay Pareto frontier (models use the same thinking modes as in the table), shown below.
Inkling Interaction is also among the fastest to start speaking. In Artificial Analysis’s measurements on clear questions from Big Bench Audio, it begins answering in about half a second (the chart below shows a selection of models from its leaderboard). It can answer this quickly, but it doesn’t always: in conversation, it varies its timing with context, sometimes waiting on purpose.
Inkling Interaction has real limitations, and we want to be upfront about them.
Tool-call timing. The model can call tools while you’re still talking, including several in parallel, but it often waits until you’ve finished, even when your intent is already clear. When asked “Find me a ramen place near the office… with vegetarian options,” it could st
