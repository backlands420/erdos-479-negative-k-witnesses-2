# Erdős #479: 33 more negative k with an explicit witness n > 8·10^10

Erdős problem #479 asks whether, for every integer k ≠ 1, there are infinitely many n with 2^n ≡ k (mod n). This repository does **not** address that question. It is finite data only.

## What is here

`witnesses.tsv` has 33 rows (k, n, p, q). Each k = −m with m ≤ 20000 is one of the 215 values listed as having no solution n with |k| < n ≤ 8·10^10 in N. F. Martini's table (`data/e479_negative_k_unsolved_8e10.txt` in github.com/rolottr/erdos-479-graham-residues, reviewed as submission bqp3gp). For each row:

- n > 8·10^10 and n > |k|,
- 2^n ≡ k (mod n),
- n = p·q, where q is a prime dividing 2^p + |k| (p is a small integer, 114 to 307, not always prime).

None of the 33 k is among the 61 new witnesses of TheAlex9817 (submission xvyy9y, github.com/TheAlex9817/erdos-mining, `erdos/479/results/new_witnesses.tsv`, as of 26 December 2026), and none is in Martini's table or his 23 Lean witnesses. So after both lists, 215 − 61 − 33 = 121 of Martini's open k remain without a known witness (as far as we know).

The n range from 158,842,107,335 (k = −18587) to an 82-digit number (k = −2169). The least solution n is not claimed for any k.

## How they were found

A constructive search like the semiprime idea in xvyy9y: for small p, factor 2^p + m and try n = p·q for each prime factor q > m. The search only finds candidates; the claim rests on the witnesses, which anyone can check.

## How to check

    python verify.py witnesses.tsv

Standard library only. It checks all the conditions above for every row, plus a control (the same n fails for k + 1). Output: `33 rows, 33 distinct k, 0 failures`.

## Who did what

Claude (Anthropic, via Claude Code) ran the search and wrote this repository. A second Claude session rechecked all 33 rows with its own script (including primality of every q) and cross-checked the k against Martini's open list and TheAlex9817's list. No human check of the mathematics.
