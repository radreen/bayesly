# REVIEW: Anthropic-owned open-source JavaScript runtime Bun ships v1.5 with an ahead-of-time compiler that it says cut Claude Code's memory and CPU use by 40% each (Paul Sawers/The New Stack)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://thenewstack.io/bun-javascript-aot-compiler/
- Published: 2026-12-20T18:55:01+00:00
- Score: 1.07 {'reliability': 0.7, 'relevance': 0.4, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](297e76e557ec1b84-anthropic-owned-open-source-javascript-runtime-bun-01.png)
![slide 2](297e76e557ec1b84-anthropic-owned-open-source-javascript-runtime-bun-02.png)
![slide 3](297e76e557ec1b84-anthropic-owned-open-source-javascript-runtime-bun-03.png)
![slide 4](297e76e557ec1b84-anthropic-owned-open-source-javascript-runtime-bun-04.png)
![slide 5](297e76e557ec1b84-anthropic-owned-open-source-javascript-runtime-bun-05.png)
![slide 6](297e76e557ec1b84-anthropic-owned-open-source-javascript-runtime-bun-06.png)

## Confidence: high — Source provides explicit numbers and details about Bun 1.5 release.

## Threads
```
Compiling Claude Code ahead of time cut its CPU and memory usage by 40% each. Now that tool is available to all developers.

Anthropic-owned Bun just launched version 1.5 with its first stable ahead-of-time compiler. In internal testing, it also improved startup times by 20% and shrank binary sizes by 22%. The release adds a built-in type checker, linter, and formatter.

Will native compilation keep JavaScript relevant for AI agents?
```

## X
```
Compiling Claude Code ahead of time cut its CPU and memory usage by 40% each.

Anthropic-owned Bun 1.5 brings that same compiler to all developers, turning JavaScript into native code.

Will native compilers keep JS relevant for AI agents?
```

## Instagram
```
Compiling Claude Code ahead of time cut its CPU and memory usage by 40% each. Now any developer can use the same tool.

Anthropic-owned JavaScript runtime Bun just released version 1.5 with a stable ahead-of-time compiler. Instead of running code through a just-in-time compiler at runtime, Bun 1.5 builds JavaScript and TypeScript directly into native machine code before execution.

In tests on Anthropic's Claude Code, the compiler also boosted startup times by 20% and shrank binary sizes by 22%. Bun 1.5 also adds a built-in type checker, linter, and formatter.

Bun creator Jarred Sumner says AI agents spin up short-lived tasks constantly, making resource efficiency vital for server-side JavaScript.

Will ahead-of-time compilation keep JavaScript dominant as AI agents write more code?

#ai #developer #javascript #anthropic #coding
```

**Opinion line:** 

## Facts used (check each against the source)
- compiling Claude Code ahead of time had reduced its memory and CPU usage by 40% apiece
- improving startup times by 20% and shrinking the binary by 22%
- Bun 1.5 is available now , bringing ahead-of-time ( AOT ) compilation to a stable release
- With its new integrated type checker ( Bun Check ), linter ( Bun Lint ), and formatter ( Bun Fmt )

**Editor notes:** All numbers sourced directly from Jarred Sumner's benchmark reports cited in the text.

## Source text (as collected from the feed)

We’re so glad you’re here. You can expect all the best TNS content to arrive Monday through Friday to keep you on top of the news and at the top of your game.
Check your inbox for a confirmation email where you can adjust your preferences and even join additional groups.
Check out the latest featured and trending stories while you wait for your first TNS newsletter.
We knew it was likely coming, but Bun , the JavaScript runtime acquired by Anthropic last year, has shipped the compiler that substantially reduced Claude Code’s memory and CPU usage.
Bun 1.5 is available now , bringing ahead-of-time ( AOT ) compilation to a stable release for the first time, alongside a slew of new developer tools. The long and short of all this is that developers can now compile their JavaScript and TypeScript applications directly into native machine code before they run, making them faster to start and less resource-intensive.
The release comes as Bun creator Jarred Sumner argues that the growing role of AI agents in software development will make resource efficiency increasingly important to JavaScript’s future on the server.
Bun emerged in 2022 as a faster alternative to Node.js for running JavaScript outside the browser. The open source project reached its first stable release in late 2023, combining a JavaScript runtime, package manager, bundler and test runner in a single toolkit, going on to find a home inside some of the biggest names in AI.
Among the companies that had already adopted Bun was Anthropic, which was using Bun to power Claude Code when it acquired the company behind the project last December . The acquisition would allow Anthropic to invest directly in the underlying infrastructure powering its coding agent, while keeping Bun open source. Not everyone has been enamored with developments since the acquisition, however — as The New Stack reported in May , some developers have raised concerns about memory leaks and a backlog of unresolved issues.
Meanwhile, one of the recurring themes in developer tooling this year has been the migration of existing codebases to Rust — Bun itself underwent such a transformation , moving its codebase from Zig to Rust.
Anthropic, however, has found a way to reap some of the performance benefits of native code without rewriting Claude Code. Sumner confirmed earlier this month that compiling Claude Code ahead of time had reduced its memory and CPU usage by 40% apiece, while improving startup times by 20% and shrinking the binary by 22%.
As The New Stack reported at the time , the new Claude Code binaries were only available as a preview, while the AOT compiler itself had yet to make its way into a stable Bun release. Sumner told The New Stack that Anthropic had no dates to share for either.
Less than two weeks later, the arrival of Bun 1.5 brings that same compiler to the wider JavaScript developer community.
“For JavaScript on the server to stay relevant when agents write all the code, it needs to use less memory, use less CPU, [and] share objects across threads.”
Taking to X on Saturday, Sumner spelled out what he thinks JavaScript needs to remain competitive.
“For JavaScript on the server to stay relevant when agents write all the code, it needs to use less memory, use less CPU, [and] share objects across threads,” Sumner writes .
For JavaScript on the server to stay relevant when agents write all the code, it needs to: 1. Use less memory 2. Use less CPU 3. Share objects across threads Ahead of time compilation is 1 & 2. And 3 isn’t far away. https://t.co/T5d8oFQEpr
With Bun 1.5, Sumner is addressing the first two of those requirements, with work on the third apparently nearing completion. In a separate post on Reddit , Sumner indicates that support for multithreaded JavaScript with shared objects could arrive as early as next week, with further Node.js compatibility improvements also in the pipeline.
Bun 1.5 also makes its ambitions as an all-in-one JavaScript toolkit more apparent. With its new integrated type checker ( Bun Check ), linter ( Bun Lint ), and formatter ( Bun Fmt ), developers can perform more of their everyday development tasks without installing and maintaining separate tools. Bun’s test runner can also now execute tests written for Vitest, potentially removing another external dependency.
With the new bun compile command, developers can turn their existing JavaScript and TypeScript applications, including their npm dependencies, into standalone executables compiled to native machine code. Bun has supported standalone executables since 2023, though these have relied on its JIT compiler.
In a video marking the launch, Sumner calls Bun 1.5 a “huge release,” explaining why the way JavaScript has traditionally been executed in browsers makes less sense in server environments.
“JavaScript was originally designed for browsers with short-lived and constantly changing scripts, running a just-in-time compiler alongside your code was the only option for browsers to have good performance,” Sumner says. “But for a server, this doesn’t really make sense because it’s just really expensive. The code that is about to be run is known ahead of time.”
By doing the compilation work in advance, developers can eliminate much of the computational overhead associated with running a just-in-time (JIT) compiler alongside their applications.
“So what if we compile it ahead of time?” Sumner adds. “This is what languages like Go and Rust do, and today so does JavaScript.”
Moving that work to build time is particularly beneficial for applications that are frequently started and stopped, such as command-line tools and serverless functions. And this is also pertinent to AI agents, which may invoke numerous tools and spin up short-lived execution environments in the course of completing a single task.
There are benefits for web servers, too. In Bun’s own tests, an application built with the Express web framework started 3.5 times faster than it did using Bun’s JIT compiler, while consuming 39% less memory under load. For companies running hundreds or thousands of JavaScript applications in the cloud, such resource savings could ultimately translate into lower infrastructure costs.
Some developers have already been running their own benchmarks. Albert Gao, a lead engineer at Citi, put the new compiler through its paces using the Hono web framework, reporting that his application started 13.5 times faster than with Node.js 26 and consumed 83% less memory after loading.
Even compared with Bun’s existing bytecode caching mechanism, the engineer reported a threefold improvement in startup speed and a 67% reduction in memory usage.
“Your mileage will vary since benchmarks are highly workload-dependent. So definitely test it against your own code,” he writes on X .
“We think ahead-of-time compilation is the future of server-side JavaScript.”
There are trade-offs, however. Bun’s own benchmarks show that once the JIT compiler has had time to warm up, the AOT-compiled Express server handles 11% fewer requests per second, while the equivalent figure for Fastify is 20%. There are also some compatibility limitations, including with OpenTelemetry’s automatic instrumentation.
Nonetheless, Sumner is betting that AOT compilation could change the calculus for developers weighing up which language to use on the server.
“We think ahead-of-time compilation is the future of server-side JavaScript,” Sumner says.
Community created roadmaps, articles, resources and journeys for developers to help you choose your path and grow in your career.
