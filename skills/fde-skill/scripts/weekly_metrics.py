"""Calculate metrics from one reporting period and scope in a local aggregate CSV."""
import argparse
import csv
import io
import json
import re
import sys
from decimal import Decimal, DecimalException
from pathlib import Path


UNITS = {
    "eligible": "task", "used": "task",
    "old_count": "task", "new_count": "task",
    "old_elapsed": "min", "new_elapsed": "min",
    "pairs": "task", "old_labor": "person-min", "new_labor": "person-min",
    "hourly_rate": "currency/hour", "cash_benefit": "currency", "cost": "currency",
}
COLUMNS = {"period", "scope", "metric", "value", "unit", "source"}


def read_metrics(csv_text, period, scope):
    values = {}
    evidence = {}
    with io.StringIO(csv_text, newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        headers = reader.fieldnames or []
        if set(headers) != COLUMNS or len(headers) != len(COLUMNS):
            raise ValueError("表头需要 period,scope,metric,value,unit,source，各出现一次")
        for row in reader:
            if row["period"] != period or row["scope"] != scope:
                continue
            if None in row or None in row.values():
                raise ValueError(f"第 {reader.line_num} 行列数与表头不一致")
            key = row["metric"].strip()
            if key not in UNITS or key in evidence:
                raise ValueError(f"第 {reader.line_num} 行的指标名未知或重复：{key}")
            unit = row["unit"].strip()
            expected = UNITS[key]
            if expected.startswith("currency"):
                pattern = r"[A-Z]{3}" + ("/hour" if key == "hourly_rate" else "")
                if not re.fullmatch(pattern, unit):
                    example = "CNY/hour" if key == "hourly_rate" else "CNY"
                    raise ValueError(f"{key} 的单位应包含三位大写币种代码，例如 {example}")
            elif unit != expected:
                raise ValueError(f"{key} 的单位应为 {expected}")
            raw = row["value"].strip()
            source = row["source"].strip()
            evidence[key] = {"value": raw or None, "unit": unit, "source": source}
            if not raw:
                continue
            if not source:
                raise ValueError(f"{key} 缺数字来源")
            try:
                number = Decimal(raw)
            except DecimalException as error:
                raise ValueError(f"{key} 需要数值，缺项请留空") from error
            if not number.is_finite() or number < 0:
                raise ValueError(f"{key} 应为有限的非负数")
            if expected == "task" and number != number.to_integral_value():
                raise ValueError(f"{key} 的任务数应为整数")
            values[key] = number
    if not evidence:
        raise ValueError("没有匹配该 period 和 scope 的行，请核对时期和范围")
    return values, evidence


def display(value):
    return format(value, ".2f")


def calculate(values, evidence, comparable_cycle=False):
    metrics = {}
    notes = []

    def available(*keys):
        missing = [key for key in keys if key not in values]
        if missing and any(key in evidence for key in keys):
            notes.append("缺少 " + ", ".join(missing))
        return not missing

    if available("eligible", "used"):
        if values["used"] > values["eligible"]:
            raise ValueError("采用的合格任务数超过合格任务总数")
        if values["eligible"]:
            metrics["合格任务采用率（%）"] = display(100 * values["used"] / values["eligible"])
        else:
            notes.append("本期没有合格任务，采用率无定义")

    averages = []
    for count, minutes, label in (
        ("old_count", "old_elapsed", "原流程"),
        ("new_count", "new_elapsed", "试点流程"),
    ):
        if available(count, minutes):
            if values[count]:
                average = values[minutes] / values[count]
                averages.append(average)
                metrics[f"{label}平均端到端耗时（分钟/单）"] = display(average)
            elif values[minutes]:
                raise ValueError(f"{label}样本数为零但累计耗时非零")
            else:
                notes.append(f"{label}缺少计时样本")
    if comparable_cycle and len(averages) == 2:
        metrics["两组平均端到端耗时之差（原减新，分钟/单）"] = display(averages[0] - averages[1])

    if available("pairs", "old_labor", "new_labor"):
        if values["pairs"]:
            hours = (values["old_labor"] - values["new_labor"]) / 60
            metrics["配对样本人工投入差额（原减新，人时）"] = display(hours)
            if "hourly_rate" in values:
                currency = evidence["hourly_rate"]["unit"].split("/")[0]
                metrics[f"样本工时价值估算（{currency}）"] = display(hours * values["hourly_rate"])
        elif values["old_labor"] or values["new_labor"]:
            raise ValueError("配对样本数为零但人工投入非零")
        else:
            notes.append("没有配对样本，工时价值待取数")
    elif "hourly_rate" in values:
        notes.append("仅有费率不足以计算工时价值，需要配对样本的人分钟")

    if available("cash_benefit", "cost"):
        currency = evidence["cash_benefit"]["unit"]
        if currency != evidence["cost"]["unit"]:
            raise ValueError("现金收益与投入成本的币种不一致")
        net = values["cash_benefit"] - values["cost"]
        metrics[f"已兑现净收益（{currency}）"] = display(net)
        if values["cost"]:
            metrics["同期现金 ROI（%）"] = display(100 * net / values["cost"])
        else:
            notes.append("已确认投入为零，ROI 无定义")
    return metrics, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="本地汇总 CSV 路径，传 - 则从标准输入读取")
    parser.add_argument("--period", required=True, help="精确匹配报告期")
    parser.add_argument("--scope", required=True, help="精确匹配业务范围")
    parser.add_argument("--compare-period", help="口径一致时填写对照期，以百分点比较采用率")
    parser.add_argument("--comparable-cycle", action="store_true",
                        help="已核实本期原流程与试点样本可比，输出平均端到端耗时差")
    args = parser.parse_args()
    try:
        if args.csv == "-":
            csv_text = sys.stdin.read().lstrip("\ufeff")
        else:
            csv_text = Path(args.csv).read_text(encoding="utf-8-sig")
        values, evidence = read_metrics(csv_text, args.period, args.scope)
        metrics, notes = calculate(values, evidence, args.comparable_cycle)
        result = {"period": args.period, "scope": args.scope, "metrics": metrics,
                  "notes": notes, "evidence": evidence}
        if args.compare_period:
            if args.compare_period == args.period:
                raise ValueError("对照期与报告期相同")
            prior, prior_evidence = read_metrics(csv_text, args.compare_period, args.scope)
            prior_metrics, prior_notes = calculate(prior, prior_evidence)
            result["comparison"] = {"period": args.compare_period, "metrics": prior_metrics,
                                    "notes": prior_notes, "evidence": prior_evidence}
            if all("used" in row and row.get("eligible") for row in (values, prior)):
                change = values["used"] / values["eligible"] - prior["used"] / prior["eligible"]
                metrics["采用率较对照期变化（百分点）"] = display(100 * change)
            else:
                notes.append("两期均有采用数和非零合格任务数时才能比较采用率")
    except (OSError, ValueError, csv.Error, DecimalException) as error:
        parser.exit(2, f"无法计算：{error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
