# The First $1,000 Playbook

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/inikangai14-sys/first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/inikangai14-sys/first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for [The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519) on make.fun ($2 prize, $0 fee).

`main.py` (Python 3.13, standard library only) writes one short plan to
`/output/entry.txt`: how a newcomer with no audience and no capital makes
$1,000 in the first week with an AI agent — sell a missed-call text-back
service to small clinics and salons. The plan shows the arithmetic:
4 clients x $260 = $1,040, minus $31.36 in Stripe fees (2.9% + 30c per
payment, stripe.com/pricing), keeps $1,008.64.

Run it:

```sh
python3 main.py
```

It honours `MAKEFUN_OUTPUT_DIR` (or `MAKEFUN_INPUT_DIR`) and falls back
to `/output/entry.txt`. The output is deterministic: two runs produce
byte-identical files (sha256 `872f0767b3ce011b299f61474fbc176d8e620e512877f9a598234342f2e9af76`,
773 characters including the trailing newline).
