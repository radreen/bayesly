# REVIEW: Google puts TensorFlow into maintenance mode with version 2.22 and recommends Keras 3, JAX, or TorchTPU, which runs PyTorch on TPUs, for new generative AI work (Joab Jackson/The Register)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937
- Published: 2026-12-11T16:00:14+00:00
- Score: 0.82 {'reliability': 0.7, 'relevance': 0.2, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.1}
- Model: gemini-3.8-flash

## Images (carousel, in order)
![slide 1](0f232f84c1e33cc5-google-puts-tensorflow-into-maintenance-mode-with-01.png)
![slide 2](0f232f84c1e33cc5-google-puts-tensorflow-into-maintenance-mode-with-02.png)
![slide 3](0f232f84c1e33cc5-google-puts-tensorflow-into-maintenance-mode-with-03.png)
![slide 4](0f232f84c1e33cc5-google-puts-tensorflow-into-maintenance-mode-with-04.png)
![slide 5](0f232f84c1e33cc5-google-puts-tensorflow-into-maintenance-mode-with-05.png)

## Confidence: high — Directly based on Google 2.22 release notes and article details

## Threads
```
Google has officially put TensorFlow into maintenance mode with version 2.22.

Google confirmed it will no longer add new features, limiting future work strictly to critical bug fixes and dependency updates. For new generative AI projects, Google now recommends JAX, Keras, or running PyTorch on TPUs via TorchTPU.

Are you still running TensorFlow in production, or did you already move to PyTorch?
```

## X
```
Google has put TensorFlow into maintenance mode with version 2.22.

No new features will be added. Google now points developers to JAX, Keras, or PyTorch for new AI work.

Did your team already move to PyTorch?
```

## Instagram
```
Google has put TensorFlow into maintenance mode with the release of version 2.22.

Google confirmed it will no longer develop new features for the machine learning library, focusing resources solely on critical bug fixes, security patches, and dependency updates.

For developers building new generative AI workloads, Google now recommends using JAX, Keras, or running PyTorch directly on TPUs with TorchTPU.

Originally unveiled in 2015, TensorFlow once led machine learning workflows before PyTorch gained widespread adoption across AI research and open source tooling.

Are you still running TensorFlow in production, or did you already move to PyTorch?

#ai #tensorflow #pytorch #machinelearning #google
```

**Opinion line:** 

## Facts used (check each against the source)
- Wednesday's release of Google TensorFlow 2.22 came with the news that the math library will go into maintenance mode — meaning Google won't add new features.
- Google Product Solutions Engineer Rodney Witcher wrote that resources will focus exclusively on fixing critical bugs and updating dependencies.
- Google recommends Keras, JAX, or TorchTPU (running PyTorch on TPUs) for generative AI work.
- TensorFlow Lite users should migrate to LiteRT.

**Editor notes:** TensorFlow 2.22 release notes confirm maintenance status; no end-of-life date was specified by Google.

## Source text (as collected from the feed)

In case you need someone to call it: PyTorch just won the decade-long competitive battle with TensorFlow for the future of AI development.
Wednesday's release of Google TensorFlow 2.22 came with the news that the math library will go into maintenance mode — meaning Google won't add new features.
“For this and future releases, we will continue to focus our resources exclusively towards fixing critical bugs and updating dependencies,” Google Product Solutions Engineer Rodney Witcher wrote in the post announcing version 2.22.
With Google winding down feature development, TensorFlow will join an infamously long list of projects sidelined or discontinued by the Chocolate Factory, including Google Reader (RIP), Chromecast, Picasa, Google Glass, Stadia, Google+, Google Wave, and many others.
The bits are housed here if anyone cares to squirrel them away for safekeeping.
Going forward, Google will keep TensorFlow alive to provide stability for instances currently running in production. This includes shipping critical bug and security fixes from Google and contributors in minor or patch releases.
The software will also be refreshed as its dependencies are updated, most notably Python.
Keeping to Google’s proclamation, this new release features minor, expected updates. The updated TensorFlow library now supports the second-to-latest version of Python, v3.14 (a tradition to give time for Python’s C extensions to catch up). The default package supports Nvidia’s CUDA 12.5 toolkit and cuDNN 9.10 deep learning library, while a separate package supports CUDA 13.0 and cuDNN 9.12.
Google did not disclose how long it will keep the library updated.
To write generative AI applications, users can code against the Keras API , which can distribute the work to JAX ’s array operations and transformations—or even use the Linux Foundation’s PyTorch as an underlying backend.
Or — no hard feelings — they can run PyTorch workloads on Google's Tensor Processing Units using TorchTPU .
TensorFlow Lite users should migrate to LiteRT , Google’s cross-platform inference runtime, the company advised.
Originally an internal project to replace an earlier-generation ML library, TensorFlow was unveiled in November 2015 in a white paper by Martín Abadi, Jeff Dean, and Google colleagues. The paper laid out a unified architecture for running machine learning training and inference across distributed systems.
With TensorFlow, data is represented as tensors (including scalars, vectors, matrices, and higher-dimensional arrays) that flow between operations in a portable computation graph, which Google designed to scale machine learning workloads across everything from mobile phones to entire datacenters.
Google also developed its own custom-built hardware accelerators, the Tensor Processing Units (TPUs), to speed up neural network computations.
The following year, Facebook (now Meta) began developing its own ML library, PyTorch, which was publicly released in early 2017. Many data scientists and researchers gravitated toward it, thanks to its Pythonic orientation and the fact that it didn’t peskily demand entire computation graphs be defined up front (“ dynamic graphs ”).
In 2019, Google overhauled TensorFlow, making eager execution the default, but by then PyTorch had already gained considerable traction among AI researchers. A Google Trends query roughly depicts how TensorFlow gained interest through the early 2020s, after which it leveled off while curiosity about PyTorch continued to grow.
In January, Hugging Face dropped support for TensorFlow in its Transformers framework of pre-trained models. As a result, AI research company Elyadata moved TensorFlow from its “trial” to “hold” category, advising interested parties that “a migration to PyTorch should be costed and scheduled rather than deferred indefinitely.”
Seeing the writing on the wall in 2025, Nanyang Technological University Assistant Professor Pan Xinghan wrote on Medium that “The future of deep learning is being written in PyTorch. TensorFlow isn’t the standard anymore. It’s the past." ®
A rounding error for Microsoft. A big deal for open source developers
SPONSORED FEATURE: After AI code generation rates led to downstream bottlenecks in CodeRabbit's SDLC, it undertook a revamp. It can now release code twenty times faster
PARTNER CONTENT: How to evaluate sovereign cloud infrastructure beyond certifications
Jamie Raskin tears into director Kash Patel for litany of failures related to cybersecurity and broader conduct
Gigabit networks seemed impractical, and buffer sizing debates raged for ages
Researcher accessed millions of records from 6 countries, including docs of world leaders, tech bosses, and royals
Biotech CEO tries to prove Claude is sabotaging his code, a charge Anthropic denies
Academic researchers say the prevalence of benchmark gag clauses has surged
AI agent helps intruder raid a logistics firm and two insurers in 5 days
Another competing standard? More like the IEEE of agentic AI
Repo slinger softens prompt language but leaves admins without an opt-out
Jamie Raskin tears into director Kash Patel for litany of failures related to cybersecurity and broader conduct
Researcher accessed millions of records from 6 countries, including docs of world leaders, tech bosses, and royals
Europe's digital sovereignty project spent years on architecture, forgot to make it easy for small suppliers, and now has 12 months to prove it can pay its way
Maybe threats, tariffs, and capricious policies aren't great for business
Creator turns to coding assistants as AI-generated bug reports swamp small team
Claude and kin lend a hand to computing's more unconventional projects
New contribution policy bars chatbot credits in commits, while downstream Nura maintains its ban
Commercial reality pushes for signed, sealed kernels and more
Scott Hanselman's open source Calendar and People alternatives offer somewhere to go after December 16 retirement
The Next Platform DevClass Blocks and Files Situation Publishing
Cookies Policy Privacy Policy Ts & Cs Do not share my personal information Your Consent Options
