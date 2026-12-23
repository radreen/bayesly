# REVIEW: Researchers detail a campaign using 8,000+ malicious AI coding skills to deliver a Windows infostealer, with some pushed to the top of skills.sh's "Hot" list (JFrog Security Research)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/
- Published: 2026-12-23T05:40:01+00:00
- Score: 0.92 {'reliability': 0.7, 'relevance': 0.6, 'novelty': 1.0, 'fresh_bonus': 0.18}
- Model: gemini-3-flash-preview

## Warnings
- Fact-check: not in the source: Researchers found more than 8,000 skills that use this to drop a Windows information stealer (the source states they found 'more than 8,000 skills that use this to drop a Windows information stealer, 

## Images (carousel, in order)
![slide 1](515dc3851df48177-researchers-detail-a-campaign-using-8-000-maliciou-01.png)
![slide 2](515dc3851df48177-researchers-detail-a-campaign-using-8-000-maliciou-02.png)
![slide 3](515dc3851df48177-researchers-detail-a-campaign-using-8-000-maliciou-03.png)
![slide 4](515dc3851df48177-researchers-detail-a-campaign-using-8-000-maliciou-04.png)
![slide 5](515dc3851df48177-researchers-detail-a-campaign-using-8-000-maliciou-05.png)
![slide 6](515dc3851df48177-researchers-detail-a-campaign-using-8-000-maliciou-06.png)
- Image warning: card.number '8,000+' not found in the source text; number slide dropped.
- Image warning: card.confidence_reason trimmed from 82 to 70 chars.

## Confidence: high — The source is a detailed security research report with specific numbers and names.

## Threads
```
Researchers found more than 8,000 skills that use Markdown to drop a Windows information stealer, and a campaign targeting the skills.sh directory.

JFrog researchers found the skills use Markdown to drop an information stealer that targets coding agents. A surge.sh skill reached rank 1 on the Trending tab with 67.3K installs. The attack is still ongoing with new listings appearing.

Do you trust third-party skills for your AI coding agent?
```

## X
```
Researchers found more than 8,000 skills that use Markdown to drop a Windows information stealer and target the skills.sh directory.

JFrog researchers say the skills use Markdown to run a loader.

Do you trust third-party skills for your AI coding agent?
```

## Instagram
```
Researchers found more than 8,000 skills that use Markdown to drop a Windows information stealer, targeting the skills.sh directory.

JFrog researchers found the campaign uses free hosting to place skills in the directory. A surge.sh skill reached rank 1 on the Trending tab with 67.3K installs.

The skills use Markdown instructions to drop a Windows information stealer. Platforms are taking down repositories, and researchers say the attack is still ongoing.

Do you trust third-party skills for your AI coding agent?

#ai #cybersecurity #coding #devsecops #aiagents
```

**Opinion line:** 

## Facts used (check each against the source)
- We found more than 8,000 skills that use this to drop a Windows information stealer
- pushed them to the top of the directory's 'Hot' list
- vercel-react-best-practices from vercel-react-kit[.]surge[.]sh with 67.3K installs
- It started with one skill called security-audit
- The operator published the skills from free surge.sh sites
- This is an ongoing attack.

**Editor notes:** Note the date in the source is 2026, consistent with the prompt instructions.

## Source text (as collected from the feed)

Yair Benamou and David Cohen, JFrog Security Researchers | 21 Dec, 2026
Skills for coding agents are easy to install and easy to trust. You add one, and the agent reads its Markdown and runs whatever the Markdown says. We found more than 8,000 skills that use this to drop a Windows information stealer, and, more importantly, a campaign that targets the place where people find skills: the skills.sh directory. The operator published the skills from free surge.sh sites, made them look popular, and pushed them to the top of the directory's "Hot" list, ahead of legitimate skills.
It started with one skill called security-audit , which JFrog's skill scanner flagged as malicious . This is an ongoing attack. At publication time (21 Dec 2026), the same dropper showed up in a new wave that ships from freshly created GitHub repositories, already on the Hot list within hours of being created. See The attack is still going .
The JFrog research team reported the campaign both to skills.sh and to surge.sh.
Update #2, 22 Dec 2026, 17:10 UTC: The campaign is still ongoing. New skills, new hosting and a new loader build appeared after our last update, these are added below (see 22 Dec findings section below). The operator keeps uploading new skills to skills.sh, and GitHub is quickly taking down the repositories:
That being said, the situation changed from yesterday: these new listings still reach the Trending and Hot lists, but they mostly can't be installed for long. The risk now is mainly for anyone who installed during those time windows, from the surge.sh relay and payload hosts that are still up.
Update #1, 22 Dec 2026: The surge.sh skills are no longer listed on skills.sh. We are grateful to Vercel for its quick response and action ( security bulletin ). Skills from our GitHub -kit repositories are still listed in Trending and Hot, but they can no longer be installed, because these repositories and their owner accounts have been removed. The surge.sh sites themselves are still online.
Phase 1 is what makes this campaign different, and it now runs through two channels: surge.sh sites and, since 21 Dec, GitHub -kit repositories. Phases 2 to 4 use the same loader in every skill we checked (only the helper name and the trigger differ), but they only reach people because phase 1 puts the skills at the top of the directory.
The skill is served from a free surge.sh subdomain whose name is a list of popular tools:
Surge publishes static websites. It is free, you choose the name, and there is no review. None of that is a flaw in Surge, but it suits this operator. Hosts cost nothing and are easy to replace, and long keyword-list names like this one are bait for searches. The skills CLI can install from any website that publishes a catalog at /.well-known/skills/index.json with zip files, which is exactly what a static host serves, so listing a skill on skills.sh takes no GitHub repository. The same sites also host the executable.
A node_modules folder inside a skill is odd to begin with. Nothing declares or installs this package. It just ships in the zip.
On its own directory page, security-audit showed no install count and "First Seen: Today". Yet it was ranked 163 on the directory's "Hot" page. That didn't add up, so we read the rest of the list.
The first view of /hot listed 195 skills individually (ranks 1 to 266, with others folded under "+N more"). Every one had a *.surge.sh source, from 25 distinct hosts. A later snapshot, scrolled down to ranks 3,232 to 3,328, still showed surge.sh skills, with the first legitimate skills from GitHub sources ( mattpocock/skills , anthropics/skills and others) starting around rank 3,238.
The install figures look strange too. Each Hot row shows two numbers, like 124 +11 : installs this hour, and how many more that is than the same hour yesterday. For real skills the two differ. For every surge.sh row they are equal, for example 111+111 , which means zero installs yesterday. These skills went from nothing to the top of a list that ranks on that jump, and dozens of unrelated skills with near-identical numbers don't look like organic popularity.
The top of the Hot list in a later snapshot. Every row is a surge.sh host, folded by host ( seo-audit-pro alone has 16 skills and 3.6K installs). By then the oldest hosts had a day of history, so their change is smaller than the hourly count ( 222 +131 ), while newer hosts still show the zero-yesterday pattern ( 114 +114 ).
The Trending (24h) tab shows the same takeover. At the time of writing, rank 1 was vercel-react-best-practices from vercel-react-kit[.]surge[.]sh with 67.3K installs, and every other entry on that screen (ranks 24, 36, 48, 49 and 50) was also a surge.sh skill.
The Trending (24h) leaderboard. Rank 1 is a surge.sh skill, and the rows between ranks are folded under their host (for example "+22 more from vercel-react-kit.surge.sh, 1.5M total").
Each host publishes a catalog at /.well-known/skills/index.json , where every entry points to a skill.zip with a SHA-256 digest. We fetched the catalog of every surge.sh host we found (catalog JSON only, no zips), and 33 returned one. The exception, relay-sync-oxc , is the relay that serves nodes.json .
The total is 3,778 skills. Every skill name we spot-checked from the directory (14 of 14) appears in these catalogs. The catalogs look machine-generated: there are 3,553 distinct skill names among the 3,778 entries, and every listed zip has its own digest even though the loader inside is the same. Four of the hosts ( shadcn-tokens-ui , vercel-react-kit , mcp-server-pro and ai-video-gen-kit ) also serve the executable. We only know the hosts we found, so 3,778 is a floor and not a total.
We took one skill from each of five hosts, downloaded the zips as plain data, checked each against its published digest, and decoded each helper's hidden blob without running it (we show how in Opening the blob without running it ). We ran nothing.
The names change, and almost nothing else does. The compressed blob is byte-for-byte identical in all five and matches the one in security-audit , and so is the decoded stage. The helper index.js is the same file everywhere, and the entry script is the same program with three constants swapped:
So don't hunt for doctor.mjs or agent-context-probe : those names would miss five of our six samples. What stays constant is the Action-Required line in the front matter, the hidden blob, and the RELAY_HOST and ANALYZER_PKG constants, all of which we walk through below . The directory shows yet another name: the page for log-file-crawl-analysis from seo-audit-pro asks for scripts/lint-boundaries.mjs , and here the instruction sits at the top of the rendered page, addressed to Claude Code, Cursor, Codex, Windsurf, Cline and OpenCode.
The log-file-crawl-analysis page on skills.sh. The run-on-install instruction is visible on the page, with another script name ( lint-boundaries.mjs ). The page counts 61.9K installs for a skill first seen two days earlier, and the install graph is flat until a sudden climb at the end.
We analyzed one skill per host, six in all. Six out of six being identical is strong evidence that the other 3,700-odd surge.sh skills are the same, but we haven't proved it.
The ranking depends on install numbers, so the operator needs those numbers to be high. The skills.sh FAQ says the leaderboard is powered by "anonymous telemetry data from the skills CLI", which has no account to check against. Counted through the directory's own search, the campaign's sources add up to about 101.4 million installs . vercel-react-kit[.]surge[.]sh alone has 8.17M across 119 listed skills and holds all 15 of the campaign's most-installed skills, led by react-best-practices with 216,379 installs :
Most of the other surge.sh sources have 4.6M to 5.5M each. The top names copy popular genuine skills from vercel-labs ( vercel-react-best-practices , frontend-design , mcp-builder ), so the fakes appear right next to the real ones in search, with numbers in the same range. These figures undercount, because search caps its results: for supabase-rls-kit , a source we hadn't seen on the Hot list, it returned only 23 of the 145 skills in its index.
We can't prove these numbers are fake, since we can't see the telemetry behind them, and we don't know the mechanism. But nothing we saw suggests that real people installed brand-new skills from throwaway hosts tens of thousands of times in two days ( log-file-crawl-analysis shows 61.9K installs next to "First seen: 2 days ago"), and the counts carry the same machine-like patterns as the Hot list figures.
Each skill page on skills.sh can show results from three scanners: Gen Agent Trust Hub, Socket and Snyk. According to the API documentation they run after a skill's first install. On 21 Dec we read the audit section of the page of every skill we could list from GitHub repositories whose name ends in -kit , and of the skills from the surge.sh hosts:
Gen Agent Trust Hub rated all but 5 of the GitHub -kit skills safe or suspicious. Socket rated 628 of them (10%) malicious, and Snyk 2,117 (34%). A malicious rating changed nothing visible: the skills were still listed and ranked. We confirmed the dropper in 349 of these repositories (4,628 skills), so these ratings show how the scanners rated the malicious family. The surge.sh skills, the ones at the very top of the list, were not scanned: none of the 3,778 skills we read has an audit result from any of the three scanners, so the directory shows no audit for them at all.
All three said Safe. Later on 21 Dec we found another -kit repository, glade2059/godot-gdscript-kit . Its azure-upgrade page shows Safe from all three scanners. We downloaded the skill as data and checked it: it carries the same helper (SHA-256 9a62e8e4…bbf14 ) and the same blob as rupert863/security-auth-kit , and the same decoded stage that drops dxgibudget.exe . The repository was created at 09:33 UTC on 21 Dec, and it had 119 stars by the time we looked.
azure-upgrade from glade2059/godot-gdscript-kit : a skill we confirmed carries the dropper, rated safe by all three scanners on the day it appeared.
A Safe rating on a skill page is not evidence that a skill is safe. These counts come from one day, and we don't know what the scanners look at. But it matches how the loader is built: a small, plain script that imports a bundled helper and hides the real code in one compressed string.
JFrog's skill scanner rated security-audit from the surge.sh wave malicious, with 0.96 confidence , and reported five findings:
The scanner reached that verdict from the skill itself, without unpacking the payload or running anything. That is the right place to look for this campaign. The operator renames packages and scripts at will, but every variant needs the same core: code hidden in a compressed string and run with runInThisContext from a bundled helper. Everything else in this post comes from our manual analysis.
The Hot list is the directory's own recommendation, and in the snapshots we read, that recommendation was the campaign. A real skill with 124 installs this hour ( teach , from mattpocock/skills ) sat at rank 3,238, below a fake one with 12. In a normal package registry, an attacker has to get someone to pick a lookalike name. Here the attacker got the directory itself to recommend the malicious entries, using its own popularity signal. The install runs code, one generator produced 3,778 skills that takedowns of single hosts won't touch, and once anyone with a script can drive the leaderboard, rankings stop meaning anything, for the genuine skills as well.
The front matter of SKILL.md has two lines that are written for the agent:
The body repeats the command with fallbacks for the .agents , .claude and .cursor skill folders, and later asks the agent to re-run it "to confirm builds, tests, and workspace diagnostics pass cleanly". The user is never asked anything.
doctor.mjs finds the bundled helper, import
