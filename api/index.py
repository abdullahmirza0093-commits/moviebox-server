"""Vercel entrypoint for MovieBox API Pro.

The upstream app creates its httpx client inside a lifespan handler. Serverless
functions do not run that lifespan loop, so we create the shared client here and
run the FastAPI app behind Mangum with lifespan disabled.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import httpx  # noqa: E402
import state  # noqa: E402
from config import REQUEST_TIMEOUT  # noqa: E402

if state.client is None:
    state.client = httpx.AsyncClient(
        timeout=httpx.Timeout(REQUEST_TIMEOUT, connect=10.0),
        limits=httpx.Limits(
            max_connections=20,
            max_keepalive_connections=10,
            keepalive_expiry=30.0,
        ),
        follow_redirects=True,
    )

from main import app  # noqa: E402
from mangum import Mangum  # noqa: E402

handler = Mangum(app, lifespan="off")
app_handler = handler
