import argparse
from collections import Counter
from scripts.data import load_draws

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    a = p.parse_args()
    draws = load_draws(a.input)
    if not draws: raise SystemExit("无开奖数据")
    print(f"数据期数：{len(draws)}；截至：{draws[-1].issue}")
    for window in (30, 100, 300):
        sample = draws[-window:]
        freq = Counter(n for d in sample for n in d.numbers)
        ranked = sorted(range(1, 81), key=lambda n: (-freq[n], n))
        print(f"\n最近{len(sample)}期频次前10：", " ".join(f"{n:02d}({freq[n]})" for n in ranked[:10]))
        print(f"最近{len(sample)}期频次后10：", " ".join(f"{n:02d}({freq[n]})" for n in ranked[-10:]))
    last_seen = {n: None for n in range(1, 81)}
    for idx, d in enumerate(draws):
        for n in d.numbers: last_seen[n] = idx
    gaps = {n: (len(draws)-1-last_seen[n] if last_seen[n] is not None else len(draws)) for n in range(1,81)}
    print("\n当前遗漏较大的10个号码：", " ".join(f"{n:02d}({gaps[n]})" for n in sorted(gaps, key=lambda n:(-gaps[n],n))[:10]))
    print("\n说明：冷热与遗漏是历史描述，不代表下一期概率变化。")

if __name__ == "__main__":
    main()
