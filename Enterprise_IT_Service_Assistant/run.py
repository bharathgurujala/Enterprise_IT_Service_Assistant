"""Local entry point for the Enterprise IT Service Assistant.

Run from this folder with ``python run.py``. Set the ``HOST`` and
``PORT`` environment variables to override the defaults below
(127.0.0.1:8000), e.g. when port 8000 is already in use.
"""

import os

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8000")),
        reload=False
    )
