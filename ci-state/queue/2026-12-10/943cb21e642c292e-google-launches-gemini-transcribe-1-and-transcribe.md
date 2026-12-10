# REVIEW: Google launches Gemini Transcribe 1 and Transcribe Live 1, using a new naming system for Gemini Audio, with higher accuracy and support for ~1,000 custom terms (Google)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/
- Published: 2026-12-10T18:25:01+00:00
- Score: 1.07 {'reliability': 0.7, 'relevance': 0.4, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3.8-flash

## Images (carousel, in order)
![slide 1](943cb21e642c292e-google-launches-gemini-transcribe-1-and-transcribe-01.png)
![slide 2](943cb21e642c292e-google-launches-gemini-transcribe-1-and-transcribe-02.png)
![slide 3](943cb21e642c292e-google-launches-gemini-transcribe-1-and-transcribe-03.png)
![slide 4](943cb21e642c292e-google-launches-gemini-transcribe-1-and-transcribe-04.png)
![slide 5](943cb21e642c292e-google-launches-gemini-transcribe-1-and-transcribe-05.png)
![slide 6](943cb21e642c292e-google-launches-gemini-transcribe-1-and-transcribe-06.png)
- Image warning: card.confidence_reason trimmed from 80 to 70 chars.

## Confidence: high — Official Google announcement with explicit specifications and benchmark numbers.

## Threads
```
Google launched Gemini Transcribe 1 and Transcribe Live 1, its new speech-to-text models for batch audio and live streaming.

The batch model handles audio up to 8 hours long and separates up to 8 speakers. The live model works across noisy phone calls and 88 languages. Both let teams add up to 1,000 custom terms so specialized jargon stays accurate.

Would you use this for live voice agents, or mostly for long recorded meetings?
```

## X
```
Google's new Gemini Transcribe models can process an 8-hour recording in a single request.

They let teams add up to 1,000 custom terms so medical and technical jargon stays accurate.

Would you use this for live voice agents, or mostly for long recordings?
```

## Instagram
```
Google just launched Gemini Transcribe 1 and Transcribe Live 1, its new speech-to-text models built for long-form batch audio and real-time streaming.

The long-form model can process single recordings up to 8 hours long, separating up to 8 speakers cleanly on clips under 15 minutes. Google says it processes pre-recorded audio ~30% faster than Gemini 3.5 Transcribe.

For real-time calls, Gemini Transcribe Live 1 supports 88 languages and is designed to cut through noisy compressed phone audio without cutting off speakers early. To prevent specialized vocabulary from getting misspelled, both models accept up to 1,000 custom terms per request for things like medications and ticker symbols.

Both models are available today in Google AI Studio and the Gemini API.

Would you use this for live voice agents, or mostly for long recordings?

#ai #google #gemini #speechtotext
```

**Opinion line:** 

## Facts used (check each against the source)
- Google launches Gemini Transcribe 1 and Transcribe Live 1
- Both models let developers add up to 1,000 custom terms to capture specialized vocabulary correctly
- Gemini Transcribe 1 can handle continuous audio up to 8 hours long
- Gemini Transcribe Live 1 handles compressed 8kHz phone audio and background chatter
- Gemini Transcribe 1 can separate up to 8 speakers cleanly on recordings under 15 minutes
- Gemini Transcribe Live 1 supports 88 languages and Gemini Transcribe 1 supports 93 languages
- Google says Gemini Transcribe 1 processes pre-recorded audio ~30% faster than Gemini 3.5 Transcribe

**Editor notes:** 

## Source text (as collected from the feed)

Gemini Transcribe Live 1 and Gemini Transcribe 1 bring higher-accuracy speech-to-text to real-time voice agents, long-form audio, and everyday Google products.
We're launching Gemini Transcribe Live 1 and Gemini Transcribe 1, our latest speech-to-text models built for real-time streaming and long-form batch audio. Both models deliver higher accuracy across dozens of languages, handle background noise on phone calls, and let you add up to 1,000 custom terms to capture specialized vocabulary correctly. Developers and businesses can start building with both models today through Google AI Studio and the Gemini API.
We launched two new speech-to-text models, Gemini Transcribe Live 1 and Gemini Transcribe 1, to turn speech into clear text. They capture live phone calls through background noise, transcribe recordings up to eight hours long, and accurately spell specialized terms like medicine names. Developers and businesses can use them to create accurate captions, separate different speakers, and build helpful voice agents. You'll see these updates rolling out in the Gemini app and on YouTube.
Today we're announcing Gemini Transcribe Live 1 and Gemini Transcribe 1, building on our previously released transcription models. These are our first Gemini Audio models to use a new naming system, marking a new era of audio models as our research in this area continues to accelerate. Both models deliver higher accuracy and let you add up to 1,000 custom terms to improve recognition, tailored for two core transcription workflows:
Transcription quality shows up in the details: a pharmaceutical drug name spelled correctly, an account number captured in the right order, or a reply understood through background noise. Across external benchmarks, both Gemini Transcribe Live 1 and Gemini Transcribe 1 deliver clear accuracy gains over our previous transcription models , in both streaming and on pre-recorded audio use-cases.
On Voice Arena , Gemini Transcribe Live 1 ranks #1 for streaming on both word error rate (WER) and entity accuracy, staying accurate even through background chatter, and #3 for pre-recorded audio. Both models also deliver major accuracy gains on Artificial Analysis over their predecessors, Gemini 3.5 Transcribe Live and Gemini 3.5 Transcribe. On Artificial Analysis , Gemini Transcribe Live 1 reaches a 2.6% streaming WER (#3 overall) and Gemini Transcribe 1 achieves 2.2% on non-streaming WER, down from 2.6%.
Gemini Transcribe Live 1 also holds up under everyday background noise. On the Simple Voice Queries ( SVQ ) streaming benchmark across 12 locales, it leads across competitors and outperforms our previous transcription model, Gemini 3.5 Transcribe Live, across real-world audio conditions, staying close to its clean-speech accuracy.
Gemini Transcribe Live 1 supports 88 languages and Gemini Transcribe 1 supports 93 languages. On Voice Arena, Gemini Transcribe Live 1 achieves top performance in WER and entity accuracy across all seven evaluated accents. On FLEURS, both models deliver consistently low word error rates across 25 major languages, with 19 below 5% WER/CER. They also automatically identify and return the language tags of the spoken audio so that downstream applications can skip manual language selection, automatically route calls, pick regional formatting, and trigger regional compliance workflows.
Contact and live support centers are where live speech-to-text gets put to the test: compressed 8kHz phone audio, background chatter, and callers who answer with a quick "yes" or few words. Gemini Transcribe Live 1 can keep up with rapid voice-agent turn-taking on noisy phone lines without cutting speakers off early. It also accurately captures alphanumeric account codes as they are spoken out.
Watch Gemini Transcribe Live 1 handle noisy 8kHz phone audio, background chatter, and rapid voice-agent turn-taking.
Meetings, earnings calls, and podcasts often run for hours. Gemini Transcribe 1 can handle continuous audio up to 8 hours long without losing track of the recording, processing pre-recorded audio ~30% faster than Gemini 3.5 Transcribe. Word-level timestamps let teams build synced captions, subtitle alignment, and compliance review tools out of the box.
Transcribe a 6 hour 37 minute recording in one request, with word-level timestamps and accurate entities. Gemini Transcribe 1 supports recordings up to 8 hours long.
In domains like finance, legal, and customer support, one misspelled term can change the meaning of a record, whether it's a medication name, a ticker symbol, or a legal citation. With custom vocabulary biasing, teams can pass up to 1,000 domain-specific terms in a single request, so both Gemini Transcribe Live 1 and Gemini Transcribe 1 spell them correctly when they're spoken and leave them out when they're not.
Spell complex pharmaceutical drug names accurately using a custom medical glossary (up to 1,000 terms supported) in Gemini Transcribe 1.
Accurately separating different speakers is essential for transcribing videos. For recordings under 15 minutes, Gemini Transcribe 1 can separate up to 8 speakers cleanly in a single request.
Cleanly attribute turns across up to 8 speakers with word-level timestamps.
Whether you are building a new cascaded voice agent or scaling high-volume contact center and media transcription pipelines, Gemini Transcribe 1 and Gemini Transcribe Live 1 fit directly into existing production stacks on Google AI Studio and Gemini for business . Real-time voice platforms like Pipecat, Agora, LiveKit, and Stream are already integrating Gemini Transcribe Live 1, so teams can drop streaming transcription directly into voice agents, telephony pipelines, and web apps:
Early access teams are already putting Gemini Transcribe 1 and Gemini Transcribe Live 1 to work across multilingual speech therapy, audiobook quality control, contact centers, and real-time voice-agent captions:
Gemini Transcribe Live 1 and Gemini Transcribe 1 are rolling out starting today:
Your information will be used in accordance with Google's privacy policy. You may opt out at any time.
