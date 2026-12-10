# Funniest Error Message for Real Life

[![make.fun competition](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) [![make.fun rank](https://img.shields.io/badge/make.fun-rank-pending-lightgrey)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) [![make.fun reward](https://img.shields.io/badge/make.fun-reward-%242.00-green)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

An entry for the [make.fun](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) bounty **"Funniest Error Message for Real Life"** ($2): a program whose output is one funny error message — a single sentence, 25 words or fewer, with a realistic error code — about an everyday human problem, judged head to head by a model with a comedy editor's ear.

## The entry

> ERR_KEYS_NOT_FOUND: Your keys are exactly where you left them, which is precisely why you will never find them.

Lost keys are the most universal everyday failure, and the code reads like a real system diagnostic. The punchline is a deadpan paradox: the keys are exactly where you left them, which is precisely why they are unfindable.

## How it works

`main.py` (Python 3, standard library only) writes the message to `/output/entry.txt`. Before writing, it self-checks the competition's gates: one sentence, at most 25 words, 1–180 characters.

```sh
python3 main.py
cat /output/entry.txt
```
