# REVIEW: Amsterdam-based Desert Ant Labs, which builds compact on-device AI models for phones, laptops, and robotics, raised a €21M seed led by Plural and Relentless (Jeremy Kahn/Fortune)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://fortune.com/2026/12/21/desert-ant-labs-a-startup-building-powerful-ai-models-that-run-on-phones-and-laptops-raises-23-million-in-seed-funding/
- Published: 2026-12-21T15:30:01+00:00
- Score: 1.0 {'reliability': 0.7, 'relevance': 0.6, 'novelty': 1.0, 'stakes_bonus': 0.08, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Warnings
- Threads post is 604 chars (> 500).

## Images (carousel, in order)
![slide 1](1a227c37133e6835-amsterdam-based-desert-ant-labs-which-builds-compa-01.png)
![slide 2](1a227c37133e6835-amsterdam-based-desert-ant-labs-which-builds-compa-02.png)
![slide 3](1a227c37133e6835-amsterdam-based-desert-ant-labs-which-builds-compa-03.png)
![slide 4](1a227c37133e6835-amsterdam-based-desert-ant-labs-which-builds-compa-04.png)
![slide 5](1a227c37133e6835-amsterdam-based-desert-ant-labs-which-builds-compa-05.png)
![slide 6](1a227c37133e6835-amsterdam-based-desert-ant-labs-which-builds-compa-06.png)
![slide 7](1a227c37133e6835-amsterdam-based-desert-ant-labs-which-builds-compa-07.png)
- Image warning: card.number '3x' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 85 to 70 chars.

## Confidence: high — The source provides specific benchmarks, funding amounts, and business model details.

## Threads
```
Desert Ant’s speech-to-text model can transcribe 10 minutes of audio in about a second on an iPhone. 

The Amsterdam-based startup raised €21 million in a seed round to build small AI models designed to run on phones and laptops, rather than in data centers. Their engine, Ant Kernels, claims to run models up to three times faster than the most widely used existing software while using up to 75% less memory. They let companies use models for free until apps reach 100,000 monthly active devices, after which they charge a flat fee per device.

Would you prefer local AI over cloud-based subscriptions?
```

## X
```
Desert Ant’s new AI can transcribe 10 minutes of audio in about a second on an iPhone.

The Amsterdam startup raised €21 million in a seed round. Their engine claims to run models up to three times faster and use up to 75% less memory.

Local AI or cloud subscriptions?
```

## Instagram
```
Desert Ant’s speech-to-text model, Voz, can transcribe 10 minutes of audio in about a second on an iPhone.

The Amsterdam-based startup raised €21 million in a seed round to build compact AI models for hardware people already own. Their custom software, Ant Kernels, is built for Apple chips, Nvidia GPUs, and other hardware to run models up to three times faster than existing tools while using up to 75% less memory. 

Instead of charging by the token, the company lets companies use its models for free until apps built on top of the software reach 100,000 monthly active devices, above which it charges a flat fee per device for unlimited use. It is a bet that everyday execution can be done faster, more cheaply, and more privately on device.

Would you trust a robot more if its brain was entirely local?

#ai #ondeviceai #robotics #machinelearning #tech
```

**Opinion line:** 

## Facts used (check each against the source)
- raised €21 million (about $23 million) in a seed round
- speech-to-text model, Voz, can transcribe 10 minutes of audio in about a second on an iPhone
- Ant Kernels... runs models up to three times faster than the most widely used existing software, using up to 75% less memory
- charges a flat fee per device for unlimited use... once apps reach 100,000 monthly active devices
- Desert Ant is also targeting other smart devices, such as meeting room cameras and robotics

**Editor notes:** Benchmark of 10 hours in one second refers specifically to an Nvidia H200; the iPhone benchmark of 10 minutes in one second is more suitable for general tech consumers.

## Source text (as collected from the feed)

Desert Ant Labs, an Amsterdam-based startup that builds small AI models designed to run on phones and laptops, rather than in data centers, has raised €21 million (about $23 million) in a seed round.
European venture firms Plural and Relentless co-led the funding round.
The company, which spun out video editing software developer Detail Technologies just over three months ago, is betting that much of the work people now send to big AI models in the cloud—transcribing audio, cleaning up recordings, masking personal data—can be done faster, more cheaply and more privately by compact, single-purpose models running on hardware people already own. And it is betting that it can also get increasingly powerful general-purpose large language models (LLMs) to run on these devices too. “A lot of the everyday execution and a lot of the bulk chores in everyday work can definitely happen on device,” Paul Veugen, Desert Ant’s co-founder and CEO, told Fortune . He noted that even human intelligence is not a single model, but depends on specialized areas of the brain, some of which handle critical tasks, around perception and reflexes and even language, without you really being conscious of what they’re doing. Meanwhile, other areas of the brain specialize in deeper, more conscious reasoning. “I look at these cloud-based models, the large models in the cloud, and it’s like your big brain. It’s slow,” he said.
Veugen cofounded Desert Ant with Laurier Rochon and Fredrik Wallin, his collaborators on Detail. The three previously worked together at fitness app Human, which Mapbox acquired in 2016. Detail’s AI-powered video editing features had come to rely heavily on cloud APIs from OpenAI and Anthropic, Veugen said. Around June, the team began training its own models for tasks such as audio enhancement, speech-to-text transcription and cutting long videos into short social media clips. The clipping model, which replaced Anthropic’s Claude Sonnet, does in about five seconds on a device what took about 50 seconds in the cloud, he said.
The effort was “very much driven by cost savings” at first, Veugen said. “But while building this, we actually discovered that you can actually build way better product experiences as well by leaving the information on the device.”
Desert Ant now offers 18 specialized models covering audio, text and vision, which were downloaded more than 90,000 times from Hugging Face in November alone, according to the company. Its speech-to-text model, Voz, can transcribe 10 minutes of audio in about a second on an iPhone.
To speed the models up, Desert Ant has completely rebuilt the software that executes them, even writing its own low-level code, known as kernels, for Apple’s chips, Nvidia’s GPUs and other hardware. The resulting engine, called Ant Kernels, launched this month. Desert Ant claims it runs models up to three times faster than the most widely used existing software, using up to 75% less memory than comparable engines. The company has also begun using Ant Kernels to run eight open-weight LLMs, which Veugen said run about twice as fast as on Apple’s MLX framework or llama.cpp, the two most popular open-source engines for running open-weight AI models on desktops.
Rather than charging by the token, Desert Ant lets companies use its models for free until the apps they build on top of the software reach 100,000 monthly active devices. Above that threshold, Desert Ant charges a flat fee per device for unlimited use. “In a world where everything is charged by token and is charged by usage, we actually flipped that model,” Veugen said. That said, Desert Ant is still waiting for a customer to cross that 100,000 device limit. Right now, it does not have any paying customers, Veugen said.
The money Desert Ant has raised will go mainly toward hiring, expanding beyond its current 30 employees, with an emphasis on adding more researchers and engineers, he said. It will also pay for more computing power and sales efforts. Because its models are small, Desert Ant doesn’t have to spend as much on expensive Nvidia chips as many AI labs do, he said, although the company still needs to pay for some GPUs in the cloud to train its larger models. Beyond phones and laptops, Desert Ant is also targeting other smart devices, such as meeting room cameras and robotics. Many robots also need to be able to run AI models locally since communicating with cloud-based AI systems can take too long for some tasks. It also introduces potential dangers if the robot loses its connection to the cloud.
“It makes these devices also work offline, and I think that’s increasingly important in a world where connections can no longer be fully trusted,” Veugen said. The company also thinks its innovations in making kernels run more efficiently could potentially be used inside data centers to make them more efficient. On a single Nvidia H200 GPU, the company’s Voz model can transcribe about 10 hours of audio in a second, Veugen said.
Sten Tamkivi, a partner at Plural, said Desert Ant’s cofounders “have spotted an enormous, underused source of computing power in the billions of devices people already own.”
Eric Gundersen of Relentless, who cofounded Mapbox and worked with the Desert Ant founders there, said “the best AI for apps is not going to run in a data center.”
Jeremy Kahn is the AI editor at Fortune , spearheading the publication's coverage of artificial intelligence. He also co-authors Eye on AI , Fortune ’s flagship AI newsletter.
