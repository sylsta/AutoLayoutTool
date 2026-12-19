#! python3  # noqa: E265

"""Upload the plugin zip to plugins.qgis.org (XML-RPC "plugin.upload").

Run by the GitHub workflow .github/workflows/release.yml (the GitLab Huma-Num
runners cannot reach plugins.qgis.org). Same request as qgis-plugin-ci release,
but sent with urllib, which uses the HTTP(S)_PROXY variables (xmlrpc.client
does not), and with a report of the network to diagnose a failure.

    OSGEO_USER_NAME=... OSGEO_USER_PASSWORD=... \\
        python scripts/upload_plugins_qgis.py AutoLayoutTool.2.6.0.zip

The zip must be the one built by "qgis-plugin-ci package" (CI job "package").
"""

import argparse
import base64
import os
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
import xmlrpc.client
from pathlib import Path

SERVER_URL = "https://plugins.qgis.org/plugins/RPC2/"
PROXY_VARIABLES = (
    "https_proxy",
    "HTTPS_PROXY",
    "http_proxy",
    "HTTP_PROXY",
    "all_proxy",
    "ALL_PROXY",
    "no_proxy",
    "NO_PROXY",
)


def build_request(archive: bytes, username: str, password: str, server_url: str = SERVER_URL) -> urllib.request.Request:
    """Return the XML-RPC request uploading the archive."""
    body = xmlrpc.client.dumps((xmlrpc.client.Binary(archive),), methodname="plugin.upload").encode("utf-8")
    auth = base64.b64encode(f"{username}:{password}".encode()).decode("ascii")
    return urllib.request.Request(
        server_url,
        data=body,
        method="POST",
        headers={"Content-Type": "text/xml", "Authorization": f"Basic {auth}", "User-Agent": "AutoLayoutTool-ci"},
    )


def upload(archive: bytes, username: str, password: str, server_url: str = SERVER_URL, timeout: float = 120) -> tuple:
    """Upload the archive; return (plugin_id, version_id). Raise xmlrpc.client.Fault on a server refusal."""
    request = build_request(archive, username, password, server_url)
    with urllib.request.urlopen(request, timeout=timeout) as response:  # noqa: S310 (fixed https URL)
        (result,), _method = xmlrpc.client.loads(response.read())
    return tuple(result)


def network_report(server_url: str = SERVER_URL) -> str:
    """Describe what may block the connection: proxy variables set and addresses of the server."""
    lines = []
    names = [name for name in PROXY_VARIABLES if os.environ.get(name)]
    lines.append("Proxy variables set: " + (", ".join(names) if names else "none"))
    host = urllib.parse.urlsplit(server_url).hostname
    try:
        addresses = sorted({info[4][0] for info in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)})
        lines.append(f"Addresses of {host}: {', '.join(addresses)}")
    except OSError as err:
        lines.append(f"Name resolution of {host} failed: {err}")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("archive", type=Path, help="plugin zip built by qgis-plugin-ci package")
    parser.add_argument("--server-url", default=SERVER_URL)
    args = parser.parse_args(argv)

    username = os.environ.get("OSGEO_USER_NAME", "")
    password = os.environ.get("OSGEO_USER_PASSWORD", "")
    if not username or not password:
        print(
            "OSGEO_USER_NAME and OSGEO_USER_PASSWORD are empty. On GitHub, they are secrets of the "
            "environment plugins.qgis.org (Settings > Environments): see PUBLISHING.md.",
            file=sys.stderr,
        )
        return 2
    if not args.archive.is_file():
        print(f"{args.archive}: no such file (artifact of the job package?)", file=sys.stderr)
        return 2

    print(network_report(args.server_url))
    print(f"Uploading {args.archive} ({args.archive.stat().st_size} bytes) to {args.server_url}")
    try:
        plugin_id, version_id = upload(args.archive.read_bytes(), username, password, args.server_url)
    except xmlrpc.client.Fault as err:
        print(f"Refused by the server: {err.faultString}", file=sys.stderr)
        return 1
    except urllib.error.HTTPError as err:
        hint = " (wrong user name or password?)" if err.code in (401, 403) else ""
        print(f"HTTP error {err.code} {err.reason}{hint}", file=sys.stderr)
        return 1
    except (urllib.error.URLError, OSError) as err:
        print(f"Connection failed: {getattr(err, 'reason', err)}", file=sys.stderr)
        return 1
    print(f"Uploaded: plugin {plugin_id}, version {version_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
