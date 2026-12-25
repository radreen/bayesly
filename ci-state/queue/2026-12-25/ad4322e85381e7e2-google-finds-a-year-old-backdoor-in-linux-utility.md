# REVIEW: Google finds a year-old backdoor in Linux utility Anacron that lets local attackers gain root access; it shipped in pre-release Debian and stable Ubuntu 26.10 (Lawrence Abrams/BleepingComputer)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://www.bleepingcomputer.com/news/security/google-finds-year-old-anacron-backdoor-affecting-debian-ubuntu-kali-linux/
- Published: 2026-12-25T19:10:01+00:00
- Score: 0.82 {'reliability': 0.7, 'relevance': 0.2, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.1}
- Model: gemini-3.5-flash

## Warnings
- X post is 293 chars (> 280).

## Images (carousel, in order)
![slide 1](ad4322e85381e7e2-google-finds-a-year-old-backdoor-in-linux-utility-01.png)
![slide 2](ad4322e85381e7e2-google-finds-a-year-old-backdoor-in-linux-utility-02.png)
![slide 3](ad4322e85381e7e2-google-finds-a-year-old-backdoor-in-linux-utility-03.png)
![slide 4](ad4322e85381e7e2-google-finds-a-year-old-backdoor-in-linux-utility-04.png)
![slide 5](ad4322e85381e7e2-google-finds-a-year-old-backdoor-in-linux-utility-05.png)
![slide 6](ad4322e85381e7e2-google-finds-a-year-old-backdoor-in-linux-utility-06.png)

## Confidence: high — Source text provides full technical details of the backdoor and fix.

## Threads
```
A year-old backdoor inside Linux utility Anacron gave threat actors with limited access to a Linux system a direct path to root access.

Google security researchers found the hidden code added in December 2025 under the guise of a bug fix. It checks for a 4KB file in /tmp and executes it with root privileges. The issue affected Ubuntu 26.10, Kali Linux, and Debian pre-releases.

Should open-source projects require ID verification for code commits?
```

## X
```
A year-old Linux backdoor let threat actors with limited access to a Linux system claim full root access.

Google found the hidden code inside Anacron, disguised as a bug fix. It affected Ubuntu 26.10, Kali Linux, and Debian pre-releases.

Should open-source code commits require verified IDs?
```

## Instagram
```
A backdoor hidden for a year inside Linux utility Anacron gave threat actors with limited access to a Linux system a direct path to full root access.

Google security researcher Charlie Schaezlein discovered the malicious code during an audit of Debian packages. Introduced in December 2025 by a user named 'Henri P', the commit claimed to fix a bug and add file hash checking.

Instead, it concealed a backdoor that checks for a 4KB file in /tmp and executes commands with root privileges. The affected package shipped in Ubuntu 26.10, Kali Linux, and pre-release Debian builds. Debian 13 stable was released before the commit and remains unaffected. Debian patched the flaw on December 24, 2026.

Should open-source projects require identity verification for code committers?

#linux #cybersecurity #debian #ubuntu #security
```

**Opinion line:** 

## Facts used (check each against the source)
- Google security researcher Charlie Schaezlein discovered a backdoor planted a year ago in Debian's Anacron packages
- could let threat actors with limited access to a Linux system elevate their privileges to root
- introduced by a person named 'Henri P' through a commit that claimed to fix a bug report
- checks for a 4KB file in the Linux /tmp directory
- affected Anacron package also shipped with Ubuntu 26.10... and Kali Linux
- Debian's current stable release, Debian 13 (Trixie)... is unaffected

**Editor notes:** 

## Source text (as collected from the feed)

Vercel removes 9,100 malicious AI skills stealing Windows credentials
Ivanti shuts down ITSM cloud services after AI-driven cyberattack
USPS confirms cyberattack after 'The Cabal' claims data theft
Google finds year-old Anacron backdoor affecting Debian, Ubuntu, Kali Linux
McAfee Total Protection for 5 devices drops to $14.97 in this deal
How to enable Kernel-mode Hardware-enforced Stack Protection in Windows 11
Google security researchers discovered a backdoor planted a year ago in Debian's Anacron packages that could let threat actors with limited access to a Linux system elevate their privileges to root.
The backdoor, tracked as CVE-2026-159651 , affects Anacron versions 2.3-46 through 2.3-53, which were distributed through Debian's unstable, testing, and experimental branches. Debian's current stable release, Debian 13 (Trixie), ships with version 2.3-43, which was released before the introduction of the backdoor and is unaffected.
The backdoored Anacron package also shipped with Ubuntu 26.10, a stable release of the Linux distribution, and Kali Linux, with the latter importing the patched Anacron package from Debian on December 25.
Anacron is a Linux utility that runs scheduled tasks on systems that are not always powered on, allowing missed tasks to run when a computer is turned on again.
In a report published to the OpenWall mailing list on Thursday, Google Security researcher Charlie Schaezlein revealed that the backdoor was discovered during an audit of Debian packages.
The malicious code was introduced by a person named "Henri P" through a commit that claimed to fix a bug report submitted by the same person.
"Adds option to generate hash of job scripts for anacron to check before running jobs. Updates logging options for more helpful error messages and easier debugging," reads the commit description.
According to Debian's package changelog , the code changes were added in Anacron version 2.3-46 on December 18, 2025.
While the commit added support for verifying the integrity of Anacron files using cryptographic hashes, it also hid a backdoor in the new code.
According to Schaezlein, the backdoor was concealed across different parts of Anacron's source code, including functions used to parse configuration files, verify file hashes, execute scheduled jobs, and send email notifications.
The researcher says the backdoor checks for a 4KB file in the Linux /tmp directory with a specific filename in the format /tmp/anacron-XXXXXXX, with XXXXXXX generated from the system time.
If the file is found, the backdoor retrieves a Base64-encoded string concealed within an error message in Anacron's source code and decodes it to determine the payload's SHA256 hash.
The Base64-encoded string contains the following SHA256 hash of the expected malicious payload, followed by the path "/usr/sbin/anacron":
d7f2db3b224f3a5fe4365534d3c64bbf893f5329beabd698d3c65fb93964d01d
The backdoor then calculates the file's SHA256 hash and compares it to the hash extracted from the error message.
If the hashes match, the malicious code uses Anacron's email notification feature to execute the file's contents as a command with root privileges.
As the /tmp directory is usually accessible to unprivileged users and processes, threat actors who have already gained low-level access to a Linux system could potentially use the backdoor to gain root privileges.
While Google has not recovered the original payload, the researchers suspect it is a stager designed to execute additional code with elevated privileges.
Google confirmed the backdoor's functionality by modifying a vulnerable Anacron binary to accept a test payload.
During testing, the researchers successfully executed a command with root privileges without configuring any legitimate scheduled tasks.
Google privately disclosed its findings to the Debian Security Team on December 23, 2026.
The following day, Debian Security Team member Sébastien Delafond removed the backdoor in Anacron version 2.3-53.1, reverting the malicious commit introduced a year earlier.
Users running affected versions of Anacron should upgrade to a package containing the fix and check their systems for signs of compromise.
It is currently unclear whether the backdoor was ever used in attacks or if any downstream Linux distributions incorporated the affected packages.
On December 15th, join Eoin Hinchy, our co-founder and CEO; Martin Moroney, our Head of AI Transformation; and Christina Troy, our Sr. Manager, IT for an open conversation about what worked, what didn't, and what we learned along the way.
Hackers backdoor Linux servers using trojanized CWP web server
G.SKILL website hacked to distribute malware in software downloads
Critical 21-year-old Linux flaw lets hackers bypass IPv6 firewall rules
New NFS2ROOT Linux flaw can let attackers gain root privileges
Palo Alto Networks warns of Fragnesia flaw exploited in PAN-OS attacks
ServiceNow warns of AI Platform zero-day exploited in attacks
PaperCut NG, MF servers targeted in AI-assisted zero-day attacks
Overdue a password health-check? Audit your Active Directory for free
Terms of Use - Privacy Policy - Ethics Statement - Affiliate Disclosure
Copyright @ 2003 - 2026 Bleeping Computer ® LLC - All Rights Reserved
Read our posting guidelinese to learn what content is prohibited.
