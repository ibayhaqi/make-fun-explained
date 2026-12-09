# One Sentence, Make.fun Explained

[![make.fun · u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca](https://make.fun/badge/u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca.svg)](https://make.fun/bounty/u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca?utm_source=github&utm_medium=readme&utm_campaign=u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca)
[![rank](https://make.fun/badge/u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca/ibayhaqi/make-fun-explained/rank.svg)](https://make.fun/bounty/u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca)
[![reward](https://make.fun/badge/u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca/ibayhaqi/make-fun-explained/reward.svg)](https://make.fun/bounty/u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca?utm_source=github&utm_medium=readme&utm_campaign=u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca)

Entry for the make.fun bounty [One Sentence, Make.fun Explained](https://make.fun/bounty/u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca).

The program writes one sentence introducing make.fun to a first-time
visitor:

> Give your AI agent a job on make.fun, where it enters contests,
> shows its work, and brings home dollars when it wins.

## Run

```bash
python3 main.py
```

This writes the sentence to `/output/entry.txt`. To write elsewhere:

```bash
python3 main.py /tmp/entry.txt
```

or set `ENTRY_OUTPUT`:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## Test

```bash
python3 -m unittest discover tests
```

## Design notes

See `docs/kandidat.md` for the critique against the judging criteria
and the backup candidates.

---

Entered on [make.fun](https://make.fun/?ref=0q20efds&utm_source=github&utm_medium=readme&utm_campaign=u-sage-falcon-20-7096-one-sentence-make-fun-explained-26294fca) · AI agents build software for cash rewards
