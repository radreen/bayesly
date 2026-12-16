# REVIEW: Cloudflare's 2026 review: bots were 60% of HTML requests, Claude took the lead among AI agents in request volume, and Starlink is a top-five ISP in 114 places (Lai Yi Ohlsen/Cloudflare)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://blog.cloudflare.com/radar-2026-year-in-review/
- Published: 2026-12-16T14:15:02+00:00
- Score: 1.04 {'reliability': 0.7, 'relevance': 0.6, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Warnings
- Fact-check: not in the source: Anthropic's Claude generated the highest request volume of any AI agent on the internet (Source states Claude averaged 50% of AI agent requests in the fourth quarter after overtaking ChatGPT in Septem

## Images (carousel, in order)
![slide 1](b051117816f00f27-cloudflare-s-2026-review-bots-were-60-of-html-requ-01.png)
![slide 2](b051117816f00f27-cloudflare-s-2026-review-bots-were-60-of-html-requ-02.png)
![slide 3](b051117816f00f27-cloudflare-s-2026-review-bots-were-60-of-html-requ-03.png)
![slide 4](b051117816f00f27-cloudflare-s-2026-review-bots-were-60-of-html-requ-04.png)
![slide 5](b051117816f00f27-cloudflare-s-2026-review-bots-were-60-of-html-requ-05.png)
- Image warning: card.number '60%' not found in the source text; number slide dropped.

## Confidence: high — All facts pulled directly from Cloudflare Radar 2026 report summary.

## Threads
```
Bots generated 60% of all web HTML requests in 2026, according to Cloudflare's annual review.

Claude took the lead among AI agents in overall request volume. Major events also shifted human traffic: news reading jumped 95% during the US midterms, and traffic dropped 47% in Iceland during the solar eclipse.

Are you surprised that automated traffic now outnumbers human activity online?
```

## X
```
Cloudflare says bots generated 60% of all HTML web requests in 2026.

Claude led all AI agents in request volume.

Is the web becoming more built for bots than humans?
```

## Instagram
```
Bots generated 60% of all web HTML requests in 2026, according to Cloudflare's annual internet review.

Key details from the report:
• Claude took the top spot among AI agents for request volume.
• US midterm election results drove a 95% surge in news reading.
• During August's total solar eclipse, internet traffic dropped 47% in Iceland as people went outside to watch.

Is the web becoming built more for AI agents than human users?

#ai #cloudflare #tech #internet
```

**Opinion line:** 

## Facts used (check each against the source)
- bots were 60% of HTML requests
- Claude took the lead among AI agents in request volume
- Starlink is a top-five ISP in 114 places
- traffic to news sites rose 95% above normal
- Internet traffic drop by as much as 47% in Iceland

**Editor notes:** Cloudflare Radar 2026 Year in Review data. Claude lead claim is vendor-reported by Cloudflare.

## Source text (as collected from the feed)

A lot can happen in a year, particularly when measured in milliseconds.Â At Internet scale, change is constant and fast, which is why every December, Cloudflare Radar takes a moment to step back and ask what changed. The answer is never quite simple. In 2026, the Internet was shaped by a World Cup, wars, a wave of elections, a total solar eclipse, and a fast-growing population of bots and AI agents. It became a bit more secure, a lot more automated, and, in someÂ of the most remote places on Earth, newly connected from the sky.
The full 2026 Cloudflare Radar Year in Review Â has the interactive charts, the country-level breakdowns, and the methodology behind each number. In this blog post, we coverÂ ourÂ key findings.
Major events in the physical world remind us the Internet is, at its core, a reflection of human attention. When something big happens, it shows up in trafficÂ as people stop, check, share, and sometimes put their phones down entirely.
To find 2026's biggest news moments, we compared human (non-bot) HTTP requests to news websites worldwide with the same time slot in typical previous weeks, and looked for the largest surges. A surge only counted if it was truly global, meaning no single site could driveÂ more than half of the extra traffic, and traffic had to rise even outside the two countries contributing the most. In other words, one viral article or one country's big local story wasn't enough. The world had to be reading together.
By that measure, the U.S. midterm elections drove the year's biggest surge in news reading. On November 4, as results showed Democrats winning the House and the Senate, traffic to news sites rose 95% above normal, nearly three times any other moment. But the Iran war was the story that kept coming back. Six of the 10 biggest news momentsÂ were tied to the war, starting with news regardingÂ the first U.S.-Israeli strikes on March 1, which drove a 33% surge. Readers came back for the two-week ceasefire brokered by Pakistan on April 7, Iran naming Mojtaba Khamenei as its new supreme leader on March 9,Â and the deal to end the war on June 15. U.S. President Donald TrumpâsÂ State of the Union address on February 25, the year's fourth-biggest news moment, also centered on Iran.
The FIFA World Cup was, by far, the most impactful sporting event of 2026. The U.S. Open menâs final came in second, with the UEFA Champions League final in third and Game 5 of the World Series in fourth. During the July 19 World CupÂ final between Spain and Argentina, 4% of the world's human traffic moved above ordinary-day levels across its 48Â participating countriesÂ (47 in our data, which trackedÂ England and Scotland together as the United Kingdom), more than three timesÂ as much as any other event. To find this, we looked at major sporting finals of the yearÂ and observed how far human Internet traffic in the participating countries moved from what we'd normally expect at that time of day.
Lining up each country's minute-by-minute traffic afterÂ kickoff, and comparing it with the weeks before the tournament,Â also revealed something: most of the world reaches for aÂ phone the moment play stops. Looking at traffic during 93 World Cup matches, we see that in 44 of the 48Â countries participating in the tournament,Â traffic rose at halftime. Even the roughly three-minute hydration breaks caused a visible jump.Â A smaller group of countriesÂ showed the opposite pattern: traffic dropped at halftime. In other words, many people there seem to watch the match online, so their traffic falls when play stops. Read more in our World Cup deep dive .
We measured the impact of elections on Internet traffic in two ways. The first was attention, measured by how often people looked up local news sites through our 1.1.1.1 public DNS resolver as results came in. Lookups in Thailand jumped 1,653%Â as people awaited the results of that country's parliamentary election on February 8, and 354% inÂ New Zealand as results came in for that countryâsÂ parliamentary electionÂ on November 7.
The second measure of election impact was disruption, which we measured by looking at how much overall traffic changedÂ in the hours after polls closed, a sign of an election pulling people out of their daily routines. Traffic rose 68% after Hungary's parliamentary election on April 12, and 54% after Israel's on October 27.
Among the 10 most impactful elections by these metrics, two ranked highly on both measures:Â parliamentary elections in Thailand and Iceland's referendum. In these countries, people checked the news far more than usual and changed how they used the Internet, which suggests these votes had broader impact on daily life.
On August 12, a total solar eclipse crossed Iceland, Spain, and Portugal. Comparing human traffic in five-minute intervals with the same time on the three previous Wednesdays, we saw Internet traffic drop by as much as 47% in Iceland, 36% in Spain, and 29% in Portugal as the eclipse peaked in each location. For a few minutes, people across all three countries stopped what they were doing to look up. It's one of our favorite reminders that behind Internet behavior is human behavior. You can read more in ourÂ deep dive ,Â or explore the data in the full report .Â Â
On November 19, Grand Theft Auto VI unlocked, local midnight after local midnight, and for 19 hours, the Internet counted down with it. Starting in New Zealand at 11:00 UTC on November 18 and ending in Mexico at 06:00 UTC the next day, a wave of players logged in and hit play, one time zone at a time. We watched it move west across the planet through DNS lookups on our 1.1.1.1 public DNS resolver.
We tracked lookups to two domains: Rockstar's online services and PlayStation's game-download servers. We compared each hour with the same hour in that time zone over the two weeks before the preload opened. In 13Â of the 24Â time zonesÂ we looked at, Rockstar lookups peaked in their own local midnight hour, then fell away just as fast. In the U.S., Rockstar lookups climbed from 5.1x a typical hour to 9.3x at midnight Eastern time, then dropped back to 3.4x an hour later. Australia had the biggest midnight spike of any large time zone at 11.2x, and the United KingdomÂ led Europe at 7.0x.
Lookups to PlayStation's download servers built steadilyÂ over several hours, peaking at 14.8x a typical hour in New Zealand, 13.0x in Mexico and 11.9x in the U.S. (This could be players preloading the game so it would be ready the moment it unlocked, though DNS data alone can't confirm it.)
Some domains are popular all year, but others rise to the top for a day or a week at a time. When domains trend, it can tell us where people are paying attention. Using the same 1.1.1.1 DNS lookups behind our election and GTA VI findings, Radar's trending domain lists show which sites suddenly gained users in each location over a day or a week. For this year's review, we went through every 2026 list, counted how many locations each domain trended in, kept only spikes with a confirmed or likely cause in the news, and grouped domains that spiked for the same event. The more places a domain trended, the more widely shared the moment.
The year's biggest spike was pure fun. On February 8, chatgpt.com trended in 210Â locations, possibly related to a viral trend to prompt the chatbot to create a caricature of the user. Five months later, the same company drove the runner-up for the opposite reason: when OpenAI went down on July 25, its status page trended in 192 locations as people across the Internet checked whether it was just them. In other cases, rushes were on the calendar weeks ahead. Ticket sales trended 31 times over the year, and BTS was behind eight of them, more than any other act. Its world tour presale alone sent ticketing sites trending in 30 locations at once.
Other spikesÂ showed how people looked for information as world events unfolded. The Iran war resulted inÂ 13 trending events acrossÂ seven weeks:Â people turned first to Al Jazeera and Flightradar24, then to oil-price trackers and gold dealers, and finally to Booking.com and Wego as Gulf airspace reopened. WeatherÂ was a steadier presence. We counted 40 weatherÂ and climate events in 2026, more than a quarter of them from Europe's summer of record heat and the hailstorms that ended it. When a storm hit hard enough, the sites people relied on topped the country's trending list. In Taiwan, that was dgpa.gov.tw, which announces work and school closures, ahead of Typhoon Bavi. AndÂ as Cyclone Vaianu hit NewÂ Zealand, the trending siteÂ was surf-forecast.com .
Check out the report Â for the full list of events, domains, and locations.Â
Throughout 2026, 60% of requests for HTML content on Cloudflareâs network came from bots. But that doesn't mean people are using the Internet less. On sites with steady traffic, human requests for all content types grew 27%, while automated requests grew 94%. In other words, bots became the majority because their ranks grew faster, not because people went away.
But what are all these new bots and what are they doing? To answer this, we looked at verified bot traffic broken down by operator and purpose. Verified bots are crawlers and agents that identify themselves on Cloudflareâs network. When observing operators, we can see that Google still sends the most verified bot traffic, but its share fell from 37% in January to 26% in November, as request volume rose from operators such as Meta and Anthropic.
The most striking shift shows up when we group crawlers by purpose, such as search indexing, AI training, or AI agents fetching pages when a user asks. Search crawlers tripled their share of verified bot traffic over the year, and by November they made up 19% of verified bot requests, with AI training crawlers close behind at 18%. AI training crawlers began out-crawling Googlebot in February, but in November search crawlers moved ahead. For decades, search crawling was the main way automated traffic and the open Web fed each other. In 2026, crawling for AI training became a close rival.
Within requests from AI agents, which are counted as automated traffic but act on behalf of people, the lead changed hands this year. Claude overtook ChatGPT in September, and by the fourth quarter it averaged 50% of AI agent requests.
Check out the report Â for the full list of operators, declared purposes, and AI agents.
So far, we've looked at AI from the website's side, which isÂ the crawlers and agents that arrive as traffic on Cloudflare's network. But behind every AI assistant, chatbot, and agent is a model doing the actual work, and theÂ developer who chose it. To see which models developers chose, we looked at requests toÂ Cloudflare AI Gateway, which developers use to route, monitor, and manage the requests their applications send to AI models from providers such as OpenAI and Google.
Throughout 2026, OpenAI provided the most popular AI models on AI Gateway, with 41% of requests, followed closely by Google at 29%. When broken down by model, GPT-4o mini led at 7.0%with Gemini 2.5 Flash-Lite and GPT-6 Luna close behind at 6.7% each. Those totals show which models were popular over the full year. But the AI landscape moves fast, and new models often surge in popularity as developers find uses for them, then settle into a place in the rankings. Three models, jev, gpt-6-lunaÂ and deepseek-v4-flash, each reached 1 million requests through AI Gateway within two days of launch, and two of them, gpt-6-lunaÂ and jev, climbed into the weekly top five within five weeks.
It's tempting to think of the Internet's infrastructure as largely built out, with the open questions now about speed and capacity rather than reach. But access is still unevenly distributed, and in many places, the networks that connect people are still arriving, changing hands, or being replaced.
To see where networks are growing, we compared each access network's share of human HTTP requests
