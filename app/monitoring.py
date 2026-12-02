from time import perf_counter

from fastapi import FastAPI, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

REQUESTS = Counter(
    "taskflow_http_requests",
    "Requisições HTTP por rota e status.",
    ("method", "route", "status"),
)
DURATION = Histogram(
    "taskflow_http_request_duration_seconds",
    "Duração das requisições HTTP por rota.",
    ("method", "route"),
)


def configure_monitoring(app: FastAPI) -> None:
    @app.get("/healthz", include_in_schema=False)
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/metrics", include_in_schema=False)
    async def metrics() -> Response:
        return Response(generate_latest(), headers={"Content-Type": CONTENT_TYPE_LATEST})

    @app.middleware("http")
    async def observe_request(request: Request, call_next):
        if request.url.path in {"/metrics", "/healthz"}:
            return await call_next(request)

        started = perf_counter()
        status_code = 500
        try:
            response = await call_next(request)
            status_code = response.status_code
            return response
        finally:
            route = getattr(request.scope.get("route"), "path", "unmatched")
            REQUESTS.labels(request.method, route, str(status_code)).inc()
            DURATION.labels(request.method, route).observe(perf_counter() - started)
