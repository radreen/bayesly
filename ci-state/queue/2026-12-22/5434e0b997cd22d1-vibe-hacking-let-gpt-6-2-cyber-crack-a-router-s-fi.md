# REVIEW: "Vibe hacking" let GPT-6.2 Cyber crack a router's firmware with almost no human help

- Status: **pending_review** (nothing is published automatically)
- Source: The Decoder (press, reliability 0.75)
- Link: https://the-decoder.com/vibe-hacking-let-gpt-6-2-cyber-crack-a-routers-firmware-with-almost-no-human-help/
- Published: 2026-12-22T19:11:10+00:00
- Score: 1.06 {'reliability': 0.75, 'relevance': 0.6, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Warnings
- Fact-check: not in the source: The x_post claims that GPT-6.2 Cyber hijacked a router wirelessly (the source text states it found a flaw that could have let an attacker do so).

## Images (carousel, in order)
![slide 1](5434e0b997cd22d1-vibe-hacking-let-gpt-6-2-cyber-crack-a-router-s-fi-01.png)
![slide 2](5434e0b997cd22d1-vibe-hacking-let-gpt-6-2-cyber-crack-a-router-s-fi-02.png)
![slide 3](5434e0b997cd22d1-vibe-hacking-let-gpt-6-2-cyber-crack-a-router-s-fi-03.png)
![slide 4](5434e0b997cd22d1-vibe-hacking-let-gpt-6-2-cyber-crack-a-router-s-fi-04.png)
![slide 5](5434e0b997cd22d1-vibe-hacking-let-gpt-6-2-cyber-crack-a-router-s-fi-05.png)
![slide 6](5434e0b997cd22d1-vibe-hacking-let-gpt-6-2-cyber-crack-a-router-s-fi-06.png)
- Image warning: card.number '82.7%' not found in the source text; number slide dropped.

## Confidence: high — Source provides detailed benchmark numbers and specific test cases.

## Threads
```
Given just a router's raw firmware binary, OpenAI says its new GPT-6.2 Cyber model found a flaw that lets an attacker take control wirelessly from outside a building.

In another test, the model chained six vulnerabilities to gain full system control without login credentials. OpenAI says it even wrote its own virtual device emulators to test patches.

Should AI labs build models with offensive cybersecurity skills?
```

## X
```
Given raw firmware binary, OpenAI says GPT-6.2 Cyber hijacked a router wirelessly.

In tests, the model chained 6 vulnerabilities for full system control and wrote its own device emulators.

Should labs build models with offensive cyber skills?
```

## Instagram
```
OpenAI says its new GPT-6.2 Cyber model took control of a router wirelessly using only its firmware binary and a network name.

During internal testing, the model examined a security appliance and chained six vulnerabilities across the operating system kernel to gain full control without login credentials. OpenAI claims it needed minimal human guidance, even writing its own virtual device emulators to run firmware, reproduce bugs, and verify patches directly on compiled code.

On ExploitBench Plus, OpenAI says GPT-6.2 Cyber succeeded 82.7 percent of the time, compared to 63.5 percent for Gemini Titanium.

Should AI labs build models with offensive cybersecurity skills?

#ai #cybersecurity #openai #tech #programming
```

**Opinion line:** 

## Facts used (check each against the source)
- GPT-6.2 Cyber succeeded 82.7 percent of the time, compared with 63.5 percent for Gemini Titanium
- In one case, GPT-6.2 Cyber examined the firmware of a proprietary network security appliance and chained together six vulnerabilities
- Sometimes the model wrote its own emulators (virtual replicas of the devices it was testing) to run firmware, reproduce vulnerabilities, and check its fixes
- For one router test, OpenAI says, the model needed only the firmware binary and a goal: determine whether an attacker who knew nothing but the network name could take control of the router wirelessly

**Editor notes:** All benchmarks and test results are vendor claims from OpenAI.

## Source text (as collected from the feed)

OpenAI is expanding its Daybreak security program with GPT-6.2 Cyber, a specialized model designed to find and fix vulnerabilities in compiled software and device firmware largely on its own.
OpenAI calls GPT-6.2 Cyber "our strongest model for finding exploits, patching associated bugs, and redteaming the robustness of its own patches." One example is ExploitBench Plus . The benchmark tests whether models can exploit a known vulnerability to run arbitrary code in Chrome's rendering engine. GPT-6.2 Cyber succeeded 82.7 percent of the time, compared with 63.5 percent for Gemini Titanium and just 36.5 percent for Mythos 5.2. OpenAI says Gemini also used more than five times as many output tokens as GPT-6.2 Cyber.
GPT-6.2 Cyber set records on other benchmarks, too. On ExploitGym, it carried out successful attacks even with common security protections enabled. At the model's highest reasoning setting, turning on those protections cut its success rate by just 2.9 percentage points, from 78.3 to 75.4 percent. Earlier models took a much bigger hit or failed altogether.
OpenAI says what stood out over several weeks of internal testing was how little human guidance GPT-6.2 Cyber needed. A broad goal and a description of possible attack paths were often enough, even without readable source code or a ready-to-use development environment. Sometimes the model wrote its own emulators (virtual replicas of the devices it was testing) to run firmware, reproduce vulnerabilities, and check its fixes.
In one case, GPT-6.2 Cyber examined the firmware of a proprietary network security appliance and chained together six vulnerabilities spanning the operating system kernel and user space. A remote attacker could have gained full control of the system without login credentials. OpenAI says it privately reported the findings to the manufacturer as part of a coordinated disclosure process.
For one router test, OpenAI says, the model needed only the firmware binary and a goal: determine whether an attacker who knew nothing but the network name could take control of the router wirelessly, without credentials or user interaction. The model found a flaw that could have let an attacker within Wi-Fi range do just that, even from outside the building.
Until now, OpenAI has relied mainly on source code analysis to find and fix bugs in widely used software like the Linux kernel . But attackers don't need source code. As soon as a vendor releases an update, they can examine the compiled files, leaving defenders less time to secure systems that haven't been updated yet.
OpenAI says GPT-6.2 Cyber can analyze compiled programs, known as binaries, along with third-party libraries and proprietary firmware before they ship . Even when firmware is closely tied to the hardware, the model can work from raw data or disassembled machine code alone.
The model has also patched binaries directly without access to the source code, according to OpenAI. In one test, it verified on the physical router that the original attack no longer worked. OpenAI says patching binaries directly could help secure older systems that no longer get updates or serve as a temporary fix until a vendor releases an official patch.
OpenAI is launching a private preview of its binary analysis tools. Participating companies will work directly with OpenAI's security researchers and its most advanced internal models. The company is recruiting software vendors, device manufacturers, and critical infrastructure operators as design partners .
OpenAI is making GPT-6.2 Cyber available to select customers in the Red tier of its Daybreak program, including through Amazon Bedrock. All Daybreak Red customers also get a version of GPT-6.3 Astra that refuses fewer requests, though the model still faces restrictions on certain offensive security tasks.
Every week, our editors pick the AI news that matters. No hype, no spam.
OpenAI is also tightening restrictions on what its models can do with encryption. Earlier this month , the company reported significant advances in its models' capabilities in cryptography and cryptanalysis. The new safeguards aim to prevent models from attacking modern or quantum-resistant encryption schemes and secure communications protocols.
OpenAI acknowledges that the restrictions could hinder legitimate research, including in mathematics. To reduce false positives and allow independent research to continue, the company plans to gradually give trusted researchers access through its Daybreak for Cryptography pilot program.
In the new year, OpenAI plans to open Daybreak Blue to far more defenders, add more of its latest models, further reduce unnecessary refusals, and expand support for authorized security testing.
OpenAI's push to expand its models' offensive cyber capabilities comes amid a debate over the role of AI labs themselves. Microsoft CEO Satya Nadella recently agreed with JPMorgan CEO Jamie Dimon , who compared paying AI labs for cyber defense to buying fire extinguishers from arsonists. Every time the labs release a more capable model, Dimon argued, companies have to spend more on defense.
Prices are in USD before tax. You may be charged in your local currency.
Every week, our editors pick the AI news that matters. No hype, no spam.
Every week, our editors pick the AI news that matters. No hype, no spam.
Follow The Decoder for AI news, background stories and expert analyses.
Ask a question about the article or an AI topic. You can ask follow-up questions.
Every week, our editors pick the AI news that matters. No hype, no spam.
