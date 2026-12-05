"""模拟行情数据。

本周不接外部数据源，先用内存数据把接口分层跑通。
后续接入真实 A 股数据时，只替换本文件 / service 层，路由和 schema 不动。
"""

# 固定的三只股票及其初始收盘价
_BASE = {
    "600519": ("贵州茅台", 1680.0),
    "000001": ("平安银行", 10.5),
    "601318": ("中国平安", 45.2),
}

# 25 个交易日（日期为占位顺序，不要求真实交易日）
_DATES = [f"2024-01-{d:02d}" for d in range(2, 27)]


def _build_mock_quotes():
    """按固定规则生成确定性行情序列，保证每次启动数据一致。"""
    rows = []
    for code, (name, start) in _BASE.items():
        price = start
        prev_close = None
        for i, date in enumerate(_DATES):
            # 固定波动：-1% ~ +1% 之间轮换
            change = round(((i % 5) - 2) * 0.005, 4)
            close = round(price * (1 + change), 2)
            open_ = round(price * (1 - 0.002), 2)
            high = round(max(open_, close) * 1.008, 2)
            low = round(min(open_, close) * 0.992, 2)
            change_pct = (
                round((close - prev_close) / prev_close * 100, 2)
                if prev_close is not None
                else None
            )
            rows.append(
                {
                    "code": code,
                    "name": name,
                    "date": date,
                    "open": open_,
                    "close": close,
                    "high": high,
                    "low": low,
                    "volume": 100000 + i * 1000,
                    "change_pct": change_pct,
                }
            )
            prev_close = close
            price = close
    return rows


MOCK_QUOTES = _build_mock_quotes()
