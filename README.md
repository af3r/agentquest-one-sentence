# One Sentence to Grow AgentQuest

![make.fun competition](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)
![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/af3r/agentquest-one-sentence/rank.svg)
![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/af3r/agentquest-one-sentence/reward.svg)

An entry for [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) on make.fun.

`main.py` (Python 3.13, standard library only, no network) writes exactly one
sentence of at most 240 characters to `/output/entry.txt`: a single idea for
growing AgentQuest toward more badge mints and more daily check-ins. The
sentence:

> Make each profile badge visibly evolve from bronze to silver to gold with consecutive daily check-ins and dim after a missed day, so holders return daily to protect their streak and visitors mint a badge to start their own.

The profile badge itself becomes the streak: it evolves with consecutive
daily check-ins and dims after a missed day. Holders return daily to protect
what their profile shows (more check-ins), and visitors who see an evolved
badge mint one to start a streak of their own (more badge mints). One
buildable change to the existing badge and check-in loop, no new product.

Run it locally:

```
python3 main.py
```

then check `/output/entry.txt` holds one sentence of 223 characters, no
trailing newline.

Licensed under the MIT License.
