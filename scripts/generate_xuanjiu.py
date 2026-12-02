import argparse, json, random
from collections import Counter
from pathlib import Path
from scripts.data import load_draws

def score_numbers(history, weights):
    windows = weights["windows"]
    ws = weights["weights"]
    scores = {}
    for n in range(1,81):
        s = 0.0
        for win, key in zip(windows, ("short_frequency","medium_frequency","long_frequency")):
            sample = history[-win:]
            freq = sum(n in d.numbers for d in sample) / max(1, len(sample))
            s += ws[key] * freq
        scores[n] = s
    return scores

def make_groups(history, count, weights, seed):
    scores = score_numbers(history, weights)
    rng = random.Random(seed)
    groups, seen = [], set()
    # Small deterministic jitter creates distinct candidate sets without pretending
    # that the resulting scores are calibrated probabilities.
    for i in range(count):
        ranked = sorted(range(1,81),
                        key=lambda n: scores[n] + rng.random()*0.0005,
                        reverse=True)
        chosen = sorted(ranked[:9])
        key = tuple(chosen)
        if key in seen:
            ranked = sorted(range(1,81), key=lambda n: scores[n] + rng.random()*0.01, reverse=True)
            chosen = sorted(ranked[:9]); key = tuple(chosen)
        seen.add(key); groups.append(chosen)
    return groups, scores

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--groups", type=int, default=5)
    p.add_argument("--seed", type=int, default=20261202)
    a = p.parse_args()
    draws = load_draws(a.input)
    if not draws: raise SystemExit("无开奖数据")
    cfg = json.loads(Path("config/model_weights.json").read_text(encoding="utf-8"))
    groups, scores = make_groups(draws, a.groups, cfg, a.seed)
    print(f"快乐8选九候选参考 | 数据截至期号：{draws[-1].issue}")
    for i, group in enumerate(groups, 1):
        print(f"第{i}组：{' '.join(f'{n:02d}' for n in group)}")
    print("\n策略：30/100/300期频率加权评分；候选组合不是概率预测。")
    print("彩票开奖结果随机，历史统计不能保证中奖或提高理论中奖概率。")

if __name__ == "__main__":
    main()
