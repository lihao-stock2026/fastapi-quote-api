"""行情接口路由。

- /quotes        行情列表（分页）
- /quotes/{code} 单只股票最新行情
- /stocks/{code}/indicators 个股均线与涨跌幅
"""

from fastapi import APIRouter, HTTPException, Path, Query

from app.schemas.quote import IndicatorOut, QuoteOut, QuotePageOut
from app.services import quote_service

quotes_router = APIRouter(prefix="/quotes", tags=["quotes"])
stocks_router = APIRouter(prefix="/stocks", tags=["stocks"])

# 股票代码：6 位数字，格式不对由 FastAPI 自动返回 422
_CODE_VALIDATOR = Path(..., pattern=r"^\d{6}$", description="6 位股票代码")


@quotes_router.get("", response_model=QuotePageOut)
def list_quotes(
    page: int = Query(1, ge=1, description="页码，从 1 开始"),
    size: int = Query(10, ge=1, le=100, description="每页条数，最大 100"),
):
    items, total = quote_service.list_quotes(page, size)
    return {"page": page, "size": size, "total": total, "items": items}


@quotes_router.get("/{code}", response_model=QuoteOut)
def get_quote(code: str = _CODE_VALIDATOR):
    quote = quote_service.get_latest(code)
    if quote is None:
        raise HTTPException(status_code=404, detail=f"未找到股票 {code} 的行情")
    return quote


@stocks_router.get("/{code}/indicators", response_model=IndicatorOut)
def get_indicators(code: str = _CODE_VALIDATOR):
    indicator = quote_service.get_indicators(code)
    if indicator is None:
        raise HTTPException(status_code=404, detail=f"未找到股票 {code} 的指标数据")
    return indicator
