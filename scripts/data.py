import csv
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Draw:
    issue: str
    draw_date: str
    numbers: set[int]

def parse_numbers(raw):
    parts = raw.replace(",", " ").replace("，", " ").split()
    nums = [int(x) for x in parts]
    if len(nums) != 20:
        raise ValueError(f"应有20个号码，实际{len(nums)}个")
    if len(set(nums)) != 20:
        raise ValueError("号码存在重复")
    if any(n < 1 or n > 80 for n in nums):
        raise ValueError("号码必须在01—80范围内")
    return set(nums)

def load_draws(path):
    draws = []
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = {"issue", "draw_date", "numbers"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError(f"CSV必须包含列：{', '.join(sorted(required))}")
        for row_no, row in enumerate(reader, start=2):
            try:
                draws.append(Draw(str(row["issue"]).strip(), str(row["draw_date"]).strip(),
                                  parse_numbers(str(row["numbers"]))))
            except Exception as e:
                raise ValueError(f"第{row_no}行错误：{e}") from e
    draws.sort(key=lambda d: d.draw_date)
    return draws

def validate_draws(draws):
    issues = [d.issue for d in draws]
    dates = [d.draw_date for d in draws]
    problems = []
    if len(set(issues)) != len(issues):
        problems.append("存在重复期号")
    if len(set(dates)) != len(dates):
        problems.append("存在重复开奖日期")
    if len(draws) < 1:
        problems.append("没有有效开奖数据")
    return problems
