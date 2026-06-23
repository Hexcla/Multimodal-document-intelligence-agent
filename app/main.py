from fastapi import FastAPI

from fastapi.staticfiles import (
    StaticFiles
)

from app.api.routes import (
    router
)

from app.config.settings import (
    settings
)

app = FastAPI(
    title=settings.APP_NAME
)

app.mount(
    "/static",
    StaticFiles(
        directory="static"
    ),
    name="static"
)

app.include_router(
    router
)