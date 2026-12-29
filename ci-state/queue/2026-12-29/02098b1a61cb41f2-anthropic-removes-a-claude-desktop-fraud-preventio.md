# REVIEW: Anthropic removes a Claude Desktop "fraud prevention" test that profiled devices on <10% of personal accounts, says its iOS and Android apps had a similar test (Claude Support)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
- Published: 2026-12-29T01:41:52+00:00
- Score: 0.82 {'reliability': 0.7, 'relevance': 0.2, 'novelty': 1.0, 'names_bonus': 0.12, 'fresh_bonus': 0.1}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](02098b1a61cb41f2-anthropic-removes-a-claude-desktop-fraud-preventio-01.png)
![slide 2](02098b1a61cb41f2-anthropic-removes-a-claude-desktop-fraud-preventio-02.png)
![slide 3](02098b1a61cb41f2-anthropic-removes-a-claude-desktop-fraud-preventio-03.png)
![slide 4](02098b1a61cb41f2-anthropic-removes-a-claude-desktop-fraud-preventio-04.png)
![slide 5](02098b1a61cb41f2-anthropic-removes-a-claude-desktop-fraud-preventio-05.png)
![slide 6](02098b1a61cb41f2-anthropic-removes-a-claude-desktop-fraud-preventio-06.png)
- Image warning: card.number '<10%' not found in the source text; number slide dropped.

## Confidence: high — Based directly on an official statement from Anthropic support page.

## Threads
```
Anthropic pulled a fraud test from Claude Desktop after finding the code was broader than necessary.

Ran on under 10% of personal accounts from Dec 15 to 27, the check logged machine IDs, disk encryption, VPN use, and antivirus status.

Anthropic says it never read chats or documents and is deleting all collected data. Mobile apps are also being updated.

Are hardware anti-fraud checks acceptable to stop account abuse?
```

## X
```
Anthropic pulled a Claude Desktop test that scanned device settings on under 10% of personal accounts.

The company says the code was broader than needed, but never read chats. All data is being deleted.

Are hardware anti-fraud checks acceptable?
```

## Instagram
```
Anthropic just removed a fraud prevention test from Claude Desktop after acknowledging the code was broader than required.

The test ran between December 15 and 27, reaching under 10% of personal accounts. To fight bulk fake accounts, it checked hardware IDs, OS versions, disk encryption, VPN usage, and antivirus status.

Anthropic says the test never read chats, documents, or typed text, and did not run on Team or Enterprise plans. The company is deleting all collected data and updating its desktop and mobile apps to wipe the inactive code.

Are hardware anti-fraud checks acceptable to stop account abuse?

#anthropic #claude #privacy #tech #ainews
```

**Opinion line:** 

## Facts used (check each against the source)
- We've updated Claude Desktop to remove a recent fraud prevention test we ran across fewer than 10% of Free, Pro, Max, and Ultra accounts.
- The test ran in Claude Desktop from December 15 to 27
- this code was broader than the test required, and could have allowed for access to data that we did not collect.
- As part of this test, we did not read your chats, your documents, or anything you typed.
- Device identifiers... System and security settings... Network settings... Device setup... Specific tools...
- Our iOS and Android apps also included code related to a similar test. Those are also turned off
- Updating your desktop app removes the inactive code from your device and we are deleting the data we collected during this test.

**Editor notes:** All claims are directly sourced from Anthropic's official support article regarding the fraud check removal.

## Source text (as collected from the feed)

We've updated Claude Desktop to remove a recent fraud prevention test we ran across fewer than 10% of Free, Pro, Max, and Ultra accounts. We did not run this test on Team or Enterprise accounts. The test did not read your chats, documents, or anything you typed. Additionally, we are deleting the information collected as part of this test.
This test has been turned off for all users. Additionally, to remove the inactive code, update Claude Desktop to the latest version .
Claude Desktop will automatically update, unless you use Linux or your organization manages your updates. If you use Linux and installed Claude with apt, run “sudo apt update && sudo apt upgrade” to get the latest version. If your organization manages your updates, ask your IT team to install it. You can also download updates at claude.ai/download .
In recent months we observed a spike in account abuse, including concerted efforts to create fake accounts in bulk and resell them to people who've been banned or live in regions we don't support. In December 2026, we ran a test designed to help us better identify the accounts behind this activity and help keep your account secure.
We've ended the test for everyone, are deleting the data we collected as part of it, and are removing the code from the app.
Preventing fraud is important, but with this test we added code to our app that led to confusion about what data we were collecting, and why. While our intention was only to gather limited data that would help us prevent abuse, this code was broader than the test required, and could have allowed for access to data that we did not collect. We will find ways to be more transparent with users when conducting similar tests in the future.
The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app. It never ran on Team or Enterprise plans, API accounts, or Claude Code in the terminal. You may have been included if you used a personal plan, even on a work device.
Device identifiers: Machine IDs, hardware serial numbers, and public keys from the computer's security chip (TPM). These were hashed (converted to a scrambled code) on your computer before the report was sent. The one exception is a public key that our app created, which we hashed before storing it.
System and security settings: Operating system version, disk encryption status, and antivirus status.
Network settings: Connection type, including whether a VPN or proxy was in use.
Device setup: Whether the computer was accessed remotely or managed by an employer or school.
Specific tools: Whether certain tools were present, such as ones used to disguise a device.
What we did not collect: As part of this test, we did not read your chats, your documents, or anything you typed.
Updating your desktop app removes the inactive code from your device and we are deleting the data we collected during this test.
The test ran on fewer than 10% of Free, Pro, Max and Ultra accounts using Claude Desktop between December 15 and 27. We are deleting the data collected as part of this test.
Version 20.3155.2 on the “stable” release channel (the default channel). For the “latest” release channel, use version 20.9373.0 or higher. For the “ staggered ” release channel, use 19.39161.8 or higher.
No. The test didn't run on Team, Enterprise, or API accounts. If you used a personal account on a work device, that personal account may have been included. The data collected as part of this test is being deleted.
No. This test never ran on third-party Claude nor Claude for Government .
No. The check didn't read your chats or the contents of your documents.
No. The check only collected the information described above. It couldn't control your device.
You don't need to do anything. We're deleting the data collected during this test, except in limited circumstances where we're legally required to keep it, in accordance with our Privacy Policy .
Our iOS and Android apps also included code related to a similar test. Those are also turned off and no longer collecting data. We’re also deleting the associated data collected. Upcoming iOS and Android app updates will remove the related code from our mobile apps. You don't need to do anything right now. When the update is available, install it from the App Store or Google Play, or your phone will install it for you if automatic updates are on.
No. Having this file on your computer does not mean that the device check ran or that any data was collected. Claude Desktop created it when it asked our servers for permission to run the check, before collecting anything. For Team and Enterprise plans the check did not run. This test ran across fewer than 10% of Free, Pro, Max, and Ultra accounts.
