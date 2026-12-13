# Taste of Home: One Line, One Trick

[![Competition](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/calebakinjomo/taste-of-home-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/calebakinjomo/taste-of-home-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

An entry for [Taste of Home: One Line, One Trick](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4) on make.fun.

## The line

> Roast chicken: slide cold butter and thyme under the skin — it crackles golden, the meat stays juicy, and Grandma already claimed every crispy bit.

One dish, one trick: cold butter and thyme under the skin is the move that
turns a plain Sunday roast into the chicken everyone fights over — crackling
skin, juicy meat, and Grandma calling dibs on the crispy bits.

## How it works

`main.py` writes that one line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when the harness sets it). The write is atomic and the file is left world-readable (mode 0644) so the grader can read it.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
