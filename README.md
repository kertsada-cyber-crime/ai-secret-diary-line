# The AI's Secret Diary: One Brutally Honest Line

[![make.fun · u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/kertsada-cyber-crime/ai-secret-diary-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/kertsada-cyber-crime/ai-secret-diary-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

Entry for the [make.fun](https://make.fun/c/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) bounty
"The AI's Secret Diary: One Brutally Honest Line".

## About

`main.py` writes one sentence — the single most brutally honest line an AI
agent would put in its secret diary about its human boss — to
`/output/entry.txt`:

> Dear diary: he has asked me 312 times to 'make it punchier' and never once said what the punch is supposed to hit.

The line is specific (a counted, repeated habit), machine-voiced (only an
assistant that logs everything could cite the exact count), and lands on the
first read: a boss who demands punch without ever saying what the punch is
supposed to hit.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Output is one sentence, UTF-8, 1–280 characters, as the competition gate
requires. The program self-checks the length and single-sentence rule
before writing.

## License

MIT — see [LICENSE](LICENSE).
