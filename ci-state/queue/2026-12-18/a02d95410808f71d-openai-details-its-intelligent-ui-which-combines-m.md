# REVIEW: OpenAI details its Intelligent UI, which combines Markdown, JSX, and JavaScript with a server-side compiler and has served all ChatGPT responses since October (Paul Sawers/The New Stack)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://thenewstack.io/chatgpt-intelligent-ui-compiler/
- Published: 2026-12-18T18:51:15+00:00
- Score: 0.83 {'reliability': 0.7, 'relevance': 0.0, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Images (carousel, in order)
![slide 1](a02d95410808f71d-openai-details-its-intelligent-ui-which-combines-m-01.png)
![slide 2](a02d95410808f71d-openai-details-its-intelligent-ui-which-combines-m-02.png)
![slide 3](a02d95410808f71d-openai-details-its-intelligent-ui-which-combines-m-03.png)
![slide 4](a02d95410808f71d-openai-details-its-intelligent-ui-which-combines-m-04.png)
![slide 5](a02d95410808f71d-openai-details-its-intelligent-ui-which-combines-m-05.png)
![slide 6](a02d95410808f71d-openai-details-its-intelligent-ui-which-combines-m-06.png)

## Confidence: high — All facts are explicitly stated in the source text.

## Threads
```
Every ChatGPT response since October has been powered by a new Intelligent UI that builds custom interfaces on the fly. 

It combines Markdown, JSX, and JavaScript to create interactive charts and visual guides. OpenAI claims it is much more token-efficient than standard HTML. You can even start using the interface before the AI finishes writing the answer.

Would you rather have interactive widgets or just plain text answers?
```

## X
```
Every ChatGPT response since October has been powered by a new Intelligent UI system.

It uses a custom compiler to build interactive charts and visual guides on the fly. OpenAI says it uses fewer tokens than HTML.

Interactive apps or plain text?
```

## Instagram
```
OpenAI just revealed that every ChatGPT response since October has used a new system called Intelligent UI. 

Instead of just plain text, the AI can now build bespoke, interactive interfaces on the fly. It uses a mix of Markdown, JSX, and JavaScript to create things like live charts and visual assembly guides. 

OpenAI says this new format is substantially more token-efficient than using basic HTML, and it allows users to start interacting with the UI before the model even finishes its response. 

Would you rather have interactive widgets or just plain text answers?

#ai #openai #chatgpt #coding #ux
```

**Opinion line:** 

## Facts used (check each against the source)
- has served all ChatGPT responses since October
- combines Markdown, JSX, and JavaScript with a server-side compiler
- allows users to adjust variables and see how they affect the results in real time
- Intelligent UI is substantially more token efficient than basic HTML
- users can start exploring parts of the interface before the model has finished generating

**Editor notes:** The source mentions ChatGPT started 'some four years ago' which fits the 2026-11-20 context of the prompt guide.

## Source text (as collected from the feed)

We’re so glad you’re here. You can expect all the best TNS content to arrive Monday through Friday to keep you on top of the news and at the top of your game.
Check your inbox for a confirmation email where you can adjust your preferences and even join additional groups.
Check out the latest featured and trending stories while you wait for your first TNS newsletter.
“Seeing is believing,” “a picture is worth a thousand words,” “actions speak louder than words,” and a million other sayings that convey the notion that words alone aren’t always the best way to convey information.
It’s also a principle that extends to how we interact with AI, and helps explain why, back in October, OpenAI debuted a new response system for ChatGPT , designed to give its increasingly capable AI models more freedom in how they communicate with users.
While ChatGPT could already serve up visuals and interactive elements alongside text, these typically relied on prebuilt interfaces or relatively slow-to-generate HTML. With the new Intelligent UI, ChatGPT can compose bespoke, interactive interfaces on the fly, tailored to the question at hand.
For instance, rather than leafing through a chunky instruction manual, you could ask ChatGPT for interactive visual guidance on assembling a bicycle.
Or, it could create interactive charts to explain complex statistical concepts, allowing users to adjust variables and see how they affect the results in real time.
While the benefits for consumers are easy to see, the engineering required on OpenAI’s side was no mean feat.
The New Stack checked in with Ethan Kay and Andrew Chen , both members of technical staff at OpenAI, to get the lowdown on how Intelligent UI came to be, and the tradeoffs that shaped its development.
ChatGPT has taken the world by storm since its inception some four years ago , serving as a means to plan vacations, learn new skills, or even write a song about candlestick holders in the style of Bob Dylan (if that’s your jam).
For much of that time, ChatGPT has used Markdown as its default response format, enabling the model to organize its answers into headings, lists, and tables with minimal computational overhead. This relatively simple syntax also made it easy for ChatGPT to display formatted answers as the model generated them.
However, as the models became more capable, Markdown’s limited support for visual and interactive content became clear.
In a separate engineering blog post published on Friday, Chen and Kay detail how OpenAI had experimented with letting ChatGPT generate inline HTML to deliver more elaborate responses. The downside was that the model had to spend a substantial portion of its token budget building the interface itself. There were problems on the client side, too: mobile devices had to accommodate embedded web pages within conversations, and having several of these open simultaneously could cause the app to crash.
OpenAI consequently found a place for HTML in more specialized requests, where users could tolerate a longer wait.
“But we could not justify putting it in the path of every response we served — it was too slow and too awkward,” they write.
OpenAI also relied on prebuilt UI components for common queries such as weather forecasts and stock prices, though this required its developers to anticipate the kinds of interfaces users might need.
“From the users perspective, it should always feel like any tokens spent are creating value for you.”
With Intelligent UI, the challenge was to give the model greater creative freedom without sacrificing the responsiveness users had come to expect. According to Kay, users shouldn’t have to wait any longer for ChatGPT to start answering than they did under the previous Markdown-based system. And while more elaborate visualizations can take longer to generate in their entirety, users can start exploring parts of the interface before the model has finished generating the answer.
“So from the users perspective, it should always feel like any tokens spent are creating value for you,” Kay tells The New Stack .
OpenAI didn’t provide specific comparative performance figures, though Kay explains that a model writing HTML can spend much of its time producing code that the user derives little immediate benefit from. The interface’s controls, for example, may only become operational toward the end of the generation process.
“Intelligent UI is substantially more token efficient than basic HTML, both in terms of tokens needed to generate a comparable answer, and especially in terms of time to a useful answer,” Kay continues.
“Intelligent UI is substantially more token efficient than basic HTML.”
For Intelligent UI, OpenAI developed a new response format that combines Markdown, JSX and JavaScript, resembling MDX but with its own library of UI components. Sticking with established web development conventions meant there was less for the models to learn from scratch, leaving OpenAI to concentrate its training efforts on the decisions involved in designing a good interface.
“We want the model to spend its intelligence and tokens on the parts of the interface that are unique to your question.”
Another consideration was the division of labor between the model and the application. Take a carousel, for example: Chen explains that OpenAI ultimately decided to implement the mechanics of scrolling through a series of cards within its component library, freeing the model to focus on the information each card should contain.
“One guiding principle is that we want the model to spend its intelligence and tokens on the parts of the interface that are unique to your question,” Chen tells The New Stack . “A lot of the work in choosing component granularity was figuring out where to draw that line.”
To support the new response format, OpenAI built its own server-side compiler — software that translates code from one format into another. In this case, the compiler takes the model’s output and turns it into a JavaScript program that can run on the user’s device. OpenAI also built a client-side runtime to execute the code and manage changes to the interface, alongside platform-specific renderers that use native UI elements on mobile.
The compiler also allows interfaces to start appearing before the model has finished generating them. An unfinished piece of JSX markup could ordinarily hold up the display of an interface, so the compiler supplies closing tags as needed. The runtime, meanwhile, has to accommodate two sources of change simultaneously: the model adding to the answer, and the user interacting with what’s already on screen. It does this by maintaining component identity and state between successive updates.
Of course, having a model generate executable code on demand also raises questions around reliability and security.
“In production we keep metrics on how often an answer has issues,” Kay says. “In practice, we see that in production, it’s extremely rare to see functional errors that prevent an entire response from rendering.”
The component library also provides some leeway for mistakes. Kay points to styling as an example: the application can disregard an erroneous color instruction and use a predefined alternative, salvaging the interface.
Model-generated code is executed in an isolated sandbox, with restricted access to the wider application. As part of its automated red-teaming efforts, OpenAI simulated data leaks by setting up an external destination and challenging its models to find a way of getting dummy information out of the application. The extent of this testing, according to Chen, puts Intelligent UI among OpenAI’s most thoroughly scrutinized codebases.
“One thing that became apparent pretty quickly was how most vulnerabilities arise from subtle interactions between parts of a software stack,” Chen says.
By repeatedly putting its models to work uncovering security flaws, fixing those flaws and running the tests again, OpenAI sees an opportunity to make adversarial testing an ongoing part of software development.
“I think a major paradigm shift is that it’s now becoming possible to continuously red-team your entire software stack as it evolves,” Chen says.
Separately, OpenAI discovered during testing that its new response system was eating up more than twice as much server CPU capacity as before. With the help of Codex coding agents, its engineers identified and addressed a series of performance bottlenecks, bringing the extra CPU overhead down to just a few percent before Intelligent UI went live.
All ChatGPT responses have been served through the new architecture since October, according to Kay, though that’s not to say every interaction with the chatbot is now awash with funky visuals and interactive elements.
“For answers that are text heavy, you shouldn’t even notice this change,” Kay says. “In Chat, we still have an enormous number of queries that just need a simple text answer.”
For software developers, specifically, Chen says that as AI takes on more of the coding burden, engineers increasingly need to understand unfamiliar technologies and evaluate the merits of different technical approaches.
“For answers that are text heavy, you shouldn’t even notice this change.”
An engineer investigating whether a particular compression algorithm is suitable for their data, for example, could use ChatGPT to build an interactive demonstration of the algorithm’s inner workings, Chen explains.
“I think that’s where Intelligent UI really shines,” Chen says. “It gives our models a much higher-bandwidth way to communicate ideas back to us.”
Finally, there remains the lingering question of whether developers might eventually be able to incorporate OpenAI’s generative UI technology into their own applications. Others are already exploring this opportunity, with CopilotKit introducing an open source alternative — dubbed Open Intelligent UI — shortly after OpenAI’s October launch.
When asked whether OpenAI intends to open up its technology to third-party developers, Kay is noncommittal.
Community created roadmaps, articles, resources and journeys for developers to help you choose your path and grow in your career.
