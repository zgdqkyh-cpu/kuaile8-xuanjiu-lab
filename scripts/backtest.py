import argparse, json, random
from collections import Counter
from pathlib import Path
from scripts.data import load_draws
from scripts.generate_xuanjiu import make_groups

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--min-history", type=int, default=100)
    p.add_argument("--groups", type=int, default=5)
    p.add_argument("--seed", type=int, default=20261202)
    a = p.parse_args()
    draws = load_draws(a.input)
    if len(draws) <= a.min_history: raise SystemExit("数据量不足以进行回测")
    cfg = json.loads(Path("config/model_weights.json").read_text(encoding="utf-8"))
    rules = json.loads(Path("config/game_rules.json").read_text(encoding="utf-8"))
    rng = random.Random(a.seed)
    strat_hits, rand_hits = Counter(), Counter()
    n_tests = 0
    for idx in range(a.min_history, len(draws)):
        history = draws[:idx]  # 关键：只使用预测期之前的数据
        actual = draws[idx].numbers
        groups, _ = make_groups(history, a.groups, cfg, a.seed + idx)
        random_groups = [sorted(rng.sample(range(1,81), 9)) for _ in range(a.groups)]
        for group in groups:
            strat_hits[len(set(group) & actual)] += 1
        for group in random_groups:
            rand_hits[len(set(group) & actual)] += 1
        n_tests += a.groups
    print(f"滚动回测期数：{len(draws)-a.min_history}；每期组合数：{a.groups}；总组合数：{n_tests}")
    print("命中数 | 统计策略 | 随机基准")
    for h in range(10):
        print(f"{h:>4} | {strat_hits[h]:>8} | {rand_hits[h]:>8}")
    if rules.get("rules_status") != "verified":
        print("\n奖金/收益：未计算。config/game_rules.json 的规则状态仍为 unverified，请先核验官方现行规则。")
    else:
        cost = float(rules["cost_per_ticket"])
        prizes = {int(k): float(v) for k,v in rules["prizes_by_hits"].items()}
        spend = n_tests * cost
        payout = sum(strat_hits[h] * prizes.get(h, 0.0) for h in strat_hits)
        print(f"\n统计策略模拟成本：{spend:.2f}元；模拟奖金：{payout:.2f}元；净额：{payout-spend:.2f}元")
        print(f"模拟返奖率：{(payout/spend*100 if spend else 0):.2f}%")
    print("\n注意：这是历史样本内的回放，不构成未来收益预测；随机基准和统计策略均受样本波动影响。")

if __name__ == "__main__":
    main()
