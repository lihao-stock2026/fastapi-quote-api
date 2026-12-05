"""应用入口：初始化 FastAPI、挂载路由、启动日志。"""

from fastapi import FastAPI

from app.config import settings
from app.logger_config import logger
from app.routers.health import router as health_router
from app.routers.quotes import quotes_router, stocks_router

app = FastAPI(title=settings.app_name)

app.include_router(health_router)
app.include_router(quotes_router)
app.include_router(stocks_router)


@app.on_event("startup")
def on_startup() -> None:
    logger.info("服务启动完成：%s", settings.app_name)


@app.on_event("shutdown")
def on_shutdown() -> None:
    logger.info("服务已关闭：%s", settings.app_name)
