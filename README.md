# The Moth Had Tenure — a Wi-Fi excuse in one line

[![badge](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Hagai17/wifi-excuse-dec12/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Hagai17/wifi-excuse-dec12/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A tiny deterministic program that writes the router's own excuse for
dropping your connection to `/output/entry.txt`. The joke: the router
was overloaded — your video call, three phones, and a doorbell camera
livestreaming a moth — and when something had to be sacrificed, the
moth's seniority won. The twist lands on the last word: *tenure*.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT=./entry.txt python3 main.py   # local testing override
cat /output/entry.txt
```

Pure Python standard library. No network, no clock, same line every run.
