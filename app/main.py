from fastapi import FastAPI
import logging
import sys
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()

# --- Logging setup ---
logger = logging.getLogger("app")
logger.setLevel(logging.INFO)

handler = logging.StreamHandler(sys.stdout)
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)
handler.setFormatter(formatter)
logger.addHandler(handler)

# --- Instrumentator (Prometheus metrics) ---
Instrumentator().instrument(app).expose(app)


@app.get("/info")
def info():
    logger.info("Info endpoint called")
    return {"app": "fastapi-monitoring-app", "version": "1.0.0"}


@app.get("/status")
def status():
    logger.info("Status endpoint called")
    return {"status": "ok"}


@app.get("/live")
def liveness():
    return {"status": "alive"}


@app.get("/ready")
def readiness():
    # اینجا بعداً می‌تونی چک دیتابیس و… رو اضافه کنی
    return {"status": "ready"}

