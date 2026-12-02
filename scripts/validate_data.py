import argparse
from scripts.data import load_draws, validate_draws

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    a = p.parse_args()
    draws = load_draws(a.input)
    problems = validate_draws(draws)
    print(f"有效期数：{len(draws)}")
    if draws:
        print(f"日期范围：{draws[0].draw_date} 至 {draws[-1].draw_date}")
        print(f"期号范围：{draws[0].issue} 至 {draws[-1].issue}")
    if problems:
        print("校验未通过：")
        for x in problems: print(f"- {x}")
        raise SystemExit(1)
    print("基础数据校验通过。注意：期号连续性仍需按官方期历另行核对。")

if __name__ == "__main__":
    main()
