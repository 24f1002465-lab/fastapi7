import hashlib
import os

from fastmcp import FastMCP
from starlette.requests import Request

EMAIL = "24f1002465@ds.study.iitm.ac.in".strip().lower()

mcp = FastMCP("exam-server")


@mcp.tool
async def solve_challenge(request: Request) -> str:
    challenge = request.headers.get("X-Exam-Challenge", "")

    answer = hashlib.sha256(
        f"{challenge}:{EMAIL}".encode()
    ).hexdigest()[:16]

    return answer


app = mcp.http_app()