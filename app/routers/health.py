"""健康检查接口：服务是否在线。"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
