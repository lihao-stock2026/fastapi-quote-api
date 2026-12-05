"""行情业务逻辑：分页、查最新、计算技术指标。

路由层只做参数接收和返回，所有数据处理集中在这里。
"""

from typing import Dict, List, Optional, Tuple

from app.services.mock_quotes import MOCK_QUOTES


def list_quotes(page: int, size: int) -> Tuple[List[Dict], int]:
    """分页返回全部行情记录，按代码、日期排序。"""
    ordered = sorted(MOCK_QUOTES, key=lambda r: (r["code"], r["date"]))
    total = len(ordered)
    start = (page - 1) * size
    end = start + size
    return ordered[start:end], total


def get_latest(code: str) -> Optional[Dict]:
    """返回某只股票最新一条行情；不存在返回 None。"""
    rows = [r for r in MOCK_QUOTES if r["code"] == code]
    if not rows:
        return None
    return sorted(rows, key=lambda r: r["date"])[-1]


def get_indicators(code: str) -> Optional[Dict]:
    """计算均线和涨跌幅；股票不存在返回 None。"""
    rows = sorted(
        [r for r in MOCK_QUOTES if r["code"] == code],
        key=lambda r: r["date"],
    )
    if not rows:
        return None

    closes = [r["close"] for r in rows]
    last = rows[-1]
    prev = rows[-2] if len(rows) >= 2 else None

    change_pct = (
        round((last["close"] - prev["close"]) / prev["close"] * 100, 2)
        if prev is not None
        else None
    )

    def _ma(n: int) -> Optional[float]:
        if len(closes) < n:
            return None
        return round(sum(closes[-n:]) / n, 2)

    return {
        "code": code,
        "name": last["name"],
        "last_close": last["close"],
        "change_pct": change_pct,
        "ma5": _ma(5),
        "ma10": _ma(10),
        "ma20": _ma(20),
    }
