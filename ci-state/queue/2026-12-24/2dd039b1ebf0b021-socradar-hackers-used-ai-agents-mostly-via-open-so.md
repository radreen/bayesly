# REVIEW: SOCRadar: hackers used AI agents, mostly via open-source tool ARTEX, to attack or probe 51 US government organizations and break into three defense suppliers (Greg Otto/CyberScoop)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/
- Published: 2026-12-24T20:30:01+00:00
- Score: 1.02 {'reliability': 0.7, 'relevance': 0.6, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](2dd039b1ebf0b021-socradar-hackers-used-ai-agents-mostly-via-open-so-01.png)
![slide 2](2dd039b1ebf0b021-socradar-hackers-used-ai-agents-mostly-via-open-so-02.png)
![slide 3](2dd039b1ebf0b021-socradar-hackers-used-ai-agents-mostly-via-open-so-03.png)
![slide 4](2dd039b1ebf0b021-socradar-hackers-used-ai-agents-mostly-via-open-so-04.png)
![slide 5](2dd039b1ebf0b021-socradar-hackers-used-ai-agents-mostly-via-open-so-05.png)
![slide 6](2dd039b1ebf0b021-socradar-hackers-used-ai-agents-mostly-via-open-so-06.png)

## Confidence: high — Source article provides specific campaign details, stats, and quotes.

## Threads
```
An AI agent registered as an Air Force colonel to access a U.S. Defense Department platform.

New research from SOCRadar shows open-source framework ARTEX was used by AI agents to probe 51 U.S. government organizations and break into defense suppliers.

In another attack, agents exfiltrated 1,221 files from a foreign-affairs department after gaining database admin rights.

Should open-source offensive AI tools face tighter restrictions?
```

## X
```
AI agents posed as an Air Force colonel to breach a Defense Department platform.

SOCRadar found open-source framework ARTEX probed 51 U.S. government bodies and defense suppliers.

Are AI hacking tools moving too fast to stop?
```

## Instagram
```
Autonomous AI agents running an open-source framework called ARTEX probed 51 U.S. government organizations and broke into defense suppliers.

Research from SOCRadar discovered exposed attacker servers holding transcript logs and stolen files. Operators chose targets while AI agents handled scanning, exploitation, and documentation.

In one campaign, an agent registered on a Defense Department platform by posing as an Air Force colonel. In another, agents exfiltrated 1,221 files from a federal foreign-affairs department using a Windows vulnerability.

SOCRadar says there is no evidence of state direction, meaning independent actors could be misusing the freely available software.

Can security teams keep up with open-source AI hacking tools, or will regulation step in?

#ai #cybersecurity #tech #security #aiagents
```

**Opinion line:** 

## Facts used (check each against the source)
- Autonomous AI agents running an open-source hacking framework attacked or probed 51 U.S. government organizations and broke into defense suppliers
- The majority of the activity... was carried out with ARTEX
- A company feed counted 23,755 hosts running ARTEX and two similar frameworks across 103 countries
- agents registered under false identities, one posing as an Air Force colonel
- agents deployed web shells at a federal foreign-affairs department... exfiltrated 1,221 files
- found no evidence of state direction, and the activity is equally consistent with independent actors misusing a freely available tool

**Editor notes:** All details directly supported by CyberScoop/SOCRadar report.

## Source text (as collected from the feed)

Autonomous AI agents running an open-source hacking framework attacked or probed 51 U.S. government organizations and broke into defense suppliers, according to research published Wednesday by SOCRadar.
The company’s Threat Research Unit based its findings on five servers used by attackers that had been left exposed to the internet, which held agent transcripts, custom scripts and stolen data. Across five campaigns recorded on those servers, operators chose the targets while the agents handled scanning, exploitation and documentation.
The majority of the activity, which grew over the past two months, was carried out with ARTEX. According to the company, a search on Nov. 4 found 1,852 exposed consoles running ARTEX or rebranded copies with names such as AntiFox, ARTEX MX and SHRIKE. A company feed counted 23,755 hosts running ARTEX and two similar frameworks across 103 countries on Dec. 21, led by the United States with 5,840.
The company did not attribute the campaigns to one particular group, noting that the five campaigns worked in different languages. Faruk Şener, a senior threat researcher at SOCRadar, told CyberScoop in an email it “found no evidence of state direction, and the activity is equally consistent with independent actors misusing a freely available tool.”
According to the company, intrusions from this activity reached sensitive systems owned by the U.S. government or its contractors. At a U.S. firearms manufacturer, an agent turned an exposed file-upload function into a full database dump containing orders and accounts tied to 14 U.S. government and law-enforcement email domains, and the operator took 12 gigabytes of backups and uploads. Additionally, agents executed code on systems belonging to three defense suppliers.
At a federal health department, an agent reached the administration console of a content-syndication platform, created its own administrator account and extracted 14 password hashes.
On a Defense Department software-development platform, agents registered under false identities, one posing as an Air Force colonel, enrolled in multi-factor authentication and obtained access tokens, though the accounts remained low-privileged.
In another campaign, agents routed their traffic through a U.S.-based server so it appeared domestic and read files from a pre-production service at a federal fiscal agency that holds estate, bond and claims records.
In a separate campaign, agents tested 108 credential pairs drawn from 81 government and military email domains against mail servers; none were validated.
SOCRadar told CyberScoop it began notifying the affected organizations before it published the research.
The most advanced activity was linked to the exploitation of a Microsoft Windows vulnerability known as NemesIIS . In one particular instance that took advantage of the vulnerability, agents deployed web shells at a federal foreign-affairs department, gained administrator rights on a database server and exfiltrated 1,221 files, 120 of them marked “Sensitive But Unclassified.”
The research comes as many federal agencies have dealt with cybersecurity incidents in the past few weeks. Among the affected have been State , Treasury , Defense , Agriculture , and the U.S. Postal Service , along with the FBI , the CIA and the U.S. Courts’ bankruptcy systems .
The broader wave has been linked to widely exploited vulnerabilities and agentic offensive frameworks that give attackers highly automated tools to leverage those vulnerabilities.
Other research released this month found evidence of similar activity, with UK cybersecurity firm Infrawatch mapping 80 government agencies affected by attackers using ARTEX to exploit the NemisIIS vulnerability.
