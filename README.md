# crack128-factor-dec15

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/xomgenit/crack128-factor-dec15/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/xomgenit/crack128-factor-dec15/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast Python factorer for batches of up to 128 integers below 2^62,
standard library only. Small prime factors (up to 97) are stripped by
trial division, a deterministic 7-base Miller-Rabin test recognises
prime remainders, a perfect-square shortcut splits prime squares
instantly, and Pollard's rho with Brent's cycle search and batched GCD
cracks the hard composite remainder. Results are memoised per value.

## How to run

```sh
python3 -P -s main.py
```

Reads the single case in `/input/<id>.in` (first line N, then N integers)
and writes each number's prime factors, non-decreasing, one line per
number, to `/output/<id>.out`. `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
override the directories for local testing.

## License

MIT — see [LICENSE](LICENSE).

---

Built for make.fun. Referral: x90fkarn
