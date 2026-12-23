"""Shared helpers: read .env and make one HTTP request. Standard library only."""
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_env():
    path = ROOT / ".env"
    if not path.exists():
        raise SystemExit("No .env file. Copy .env.example to .env and fill it.")
    env = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            env[key.strip()] = value.strip().strip("\"'")
    return env


def save_env_value(name, value):
    path = ROOT / ".env"
    text = path.read_text()
    line = "%s=%s" % (name, value)
    pattern = re.compile(r"^%s=.*$" % re.escape(name), re.M)
    if pattern.search(text):
        text = pattern.sub(lambda _: line, text)
    else:
        text = text.rstrip("\n") + "\n" + line + "\n"
    path.write_text(text)


def request(method, url, token=None, body=None, timeout=30):
    """Returns (status, parsed JSON or text, milliseconds). Never prints the token."""
    headers = {"User-Agent": "warranty-agent-scripts/1.0", "Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    start = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status, raw = resp.status, resp.read()
    except urllib.error.HTTPError as err:
        status, raw = err.code, err.read()
    except (urllib.error.URLError, OSError) as err:
        status, raw = 0, str(err).encode()
    ms = round((time.monotonic() - start) * 1000)
    try:
        parsed = json.loads(raw.decode())
    except ValueError:
        parsed = raw.decode(errors="replace")
    return status, parsed, ms
