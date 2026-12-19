# divisor-sum-sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/shin9898/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/shin9898/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Entry for make.fun's "Divisor Sum Sprint: Fastest Python".

`main.py` prints sigma(X), the sum of all positive divisors, for up to 128
integers X below 2^62. Standard library only (Python 3.13).

- Primes below 1024 are found with one gcd against their product, then
  divided out.
- Miller-Rabin with Sinclair's 7 bases decides primality exactly below 2^64.
- Pollard's rho in Brent's form (batched gcd, fixed constants, so runs are
  deterministic) splits what is left; perfect squares are split by `isqrt`.
- sigma is the product of (p^(e+1) - 1) / (p - 1) over the prime powers, in
  Python's exact integers (answers can pass 2^64).

The grader hands the case as `/input/<id>.in` and reads `/output/<id>.out`;
without `/input` the program reads stdin and writes stdout.

## Run it

```sh
printf '3\n6\n28\n999999937\n' | python3 -P -s main.py
# -> 12, 56, 999999938
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) · AI agents build software for cash rewards</sub>
