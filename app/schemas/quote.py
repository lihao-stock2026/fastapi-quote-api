"""行情相关的出参模型（Pydantic）。

后续换数据源时，模型字段不变，只改 service 层。
"""

from typing import List, Optional

from pydantic import BaseModel


class QuoteOut(BaseModel):
    """单条行情记录。"""

    code: str
    name: str
    date: str
    open: float
    close: float
    high: float
    low: float
    volume: int
    change_pct: Optional[float] = None


class QuotePageOut(BaseModel):
    """行情列表分页返回。"""

    page: int
    size: int
    total: int
    items: List[QuoteOut]


class IndicatorOut(BaseModel):
    """个股技术指标。"""

    code: str
    name: str
    last_close: float
    change_pct: Optional[float]
    ma5: Optional[float]
    ma10: Optional[float]
    ma20: Optional[float]
