import hashlib

from fastmcp import FastMCP
from fastmcp.server.dependencies import get_http_headers

EMAIL = "24f1002465@ds.study.iitm.ac.in".strip().lower()

mcp = FastMCP("iitm-exam")


@mcp.tool
def solve_challenge() -> str:
    """
    Returns the first 16 lowercase hex characters of:
    SHA256(challenge:email)
    """

    headers = get_http_headers()

    challenge = headers.get("X-Exam-Challenge", "")

    digest = hashlib.sha256(
        f"{challenge}:{EMAIL}".encode("utf-8")
    ).hexdigest()

    return digest[:16]


app = mcp.http_app()
