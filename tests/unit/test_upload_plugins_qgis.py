#! python3  # noqa: E265

"""Tests of scripts/upload_plugins_qgis.py (no network)."""

import base64
import io
import unittest
import urllib.error
import xmlrpc.client
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

from scripts import upload_plugins_qgis as up


class _Response(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _reply(*values):
    return _Response(xmlrpc.client.dumps((list(values),), methodresponse=True).encode())


class TestUploadPluginsQgis(unittest.TestCase):
    def test_request_is_plugin_upload(self):
        request = up.build_request(b"PK\x03\x04zip", "user", "p@ss:word")
        params, method = xmlrpc.client.loads(request.data)
        self.assertEqual(method, "plugin.upload")
        self.assertEqual(params[0].data, b"PK\x03\x04zip")
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(request.full_url, up.SERVER_URL)
        auth = request.get_header("Authorization").split()[1]
        self.assertEqual(base64.b64decode(auth).decode(), "user:p@ss:word")

    def test_upload_goes_through_urllib(self):
        # urllib (unlike xmlrpc.client) uses the HTTP(S)_PROXY variables
        with mock.patch.object(up.urllib.request, "urlopen", return_value=_reply(12, 345)) as urlopen:
            self.assertEqual(up.upload(b"zip", "u", "p"), (12, 345))
        self.assertIsInstance(urlopen.call_args[0][0], up.urllib.request.Request)

    def test_main(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "AutoLayoutTool.9.9.9.zip"
            archive.write_bytes(b"zip")
            env = {"OSGEO_USER_NAME": "u", "OSGEO_USER_PASSWORD": "p"}
            with mock.patch.dict(up.os.environ, env), mock.patch.object(up, "network_report", return_value=""):
                with mock.patch.object(up.urllib.request, "urlopen", return_value=_reply(1, 2)):
                    self.assertEqual(up.main([str(archive)]), 0)
                fault = xmlrpc.client.Fault(1, "version already exists")
                with mock.patch.object(up.urllib.request, "urlopen", side_effect=fault):
                    self.assertEqual(up.main([str(archive)]), 1)
                unreachable = urllib.error.URLError(OSError(101, "Network is unreachable"))
                with mock.patch.object(up.urllib.request, "urlopen", side_effect=unreachable):
                    self.assertEqual(up.main([str(archive)]), 1)
            with mock.patch.dict(up.os.environ, {"OSGEO_USER_NAME": "", "OSGEO_USER_PASSWORD": ""}):
                self.assertEqual(up.main([str(archive)]), 2)


if __name__ == "__main__":
    unittest.main()
