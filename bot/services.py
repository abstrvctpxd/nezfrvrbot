import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def call_loggy3(action):
    base_url = os.getenv("LOGGY3_API_URL", "").rstrip("/")
    if not base_url:
        raise RuntimeError("LOGGY3_API_URL is not configured")

    endpoint = action.endpoint.lstrip("/")
    request = Request(
        f"{base_url}/{endpoint}",
        data=(
            json.dumps(action.payload).encode("utf-8")
            if action.method == "POST"
            else None
        ),
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Bearer {os.getenv('LOGGY3_API_TOKEN', '')}",
        },
        method=action.method,
    )

    try:
        with urlopen(request, timeout=30) as response:
            body = response.read().decode("utf-8", errors="replace")
            return response.status, body
    except HTTPError as error:
        body = error.read().decode("utf-8", errors="replace")
        return error.code, body
    except URLError as error:
        raise RuntimeError(f"Could not reach Loggy3 API: {error.reason}") from error
