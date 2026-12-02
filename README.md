# 快乐8·选九研究室

一个以数据质量、可复现统计和严格滚动回测为核心的快乐8选九 Skill 初始项目。

## 快速开始

需要 Python 3.10+，仅使用标准库。

```bash
python -m scripts.validate_data --input data/kl8_history.csv
python -m scripts.analyze_numbers --input data/kl8_history.csv
python -m scripts.generate_xuanjiu --input data/kl8_history.csv --groups 5
python -m scripts.backtest --input data/kl8_history.csv --min-history 100 --groups 5
```

## CSV 数据格式

```csv
issue,draw_date,numbers
2026001,2026-01-01,"01 05 09 12 16 20 23 27 31 35 39 42 46 51 55 60 64 69 73 78"
```

`numbers` 必须包含每期20个不重复的 1–80 整数。请从可信来源取得数据，并保留来源及下载时间记录。

## 模块
- `scripts/data.py`：读取、规范化与校验开奖数据
- `scripts/analyze_numbers.py`：频率、遗漏和基础分布统计
- `scripts/generate_xuanjiu.py`：生成选九候选组合
- `scripts/backtest.py`：逐期滚动回测并与随机基准比较
- `config/game_rules.json`：成本、奖金和规则核验状态

## 重要说明
该项目是统计研究与回测工具，不是可验证的中奖预测器。每期开奖具有随机性，历史数据不能保证下一期结果。奖金配置默认标记为待核验；正式计算前请以中国福利彩票官方现行规则核对。
