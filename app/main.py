from fastapi import FastAPI

from app.db.session import Base, engine

from app.api.router import api_router
from app.core.config import settings

from starlette.responses import RedirectResponse

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
app.include_router(api_router, prefix="/api")


@app.get("/", include_in_schema=False)
async def root() -> RedirectResponse:
    # Convenience redirect for local runs.
    return RedirectResponse(url="/docs")


@app.on_event("startup")
def on_startup() -> None:
    # Ensure required tables exist for a "runs out-of-the-box" submission.
    Base.metadata.create_all(bind=engine)


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
