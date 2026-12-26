"""Check every row of witnesses.tsv for Erdos problem #479.

For each row (k, n, p, q) it checks: n > 8*10^10, n > |k|, 2^n = k (mod n),
n = p*q and q divides 2^p + |k|. Standard library only.
Usage: python verify.py witnesses.tsv
"""
import sys

def main(path):
    lines = open(path).read().strip().split("\n")[1:]
    bad = 0
    ks = set()
    for line in lines:
        k, n, p, q = (int(x) for x in line.split("\t"))
        ks.add(k)
        ok = (n > 8 * 10**10 and n > abs(k) and pow(2, n, n) == k % n
              and p * q == n and (2**p + abs(k)) % q == 0)
        # control: the same n must fail for k+1
        if pow(2, n, n) == (k + 1) % n:
            ok = False
        if not ok:
            bad += 1
            print("FAIL", k, n)
    print(len(lines), "rows,", len(ks), "distinct k,", bad, "failures")
    return bad

if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1] if len(sys.argv) > 1 else "witnesses.tsv") else 0)
