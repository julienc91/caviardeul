import os
import subprocess
import sys


def test_sentry_init():
    result = subprocess.run(
        [sys.executable, "-c", "import caviardeul.sentry"],
        env={**os.environ, "SENTRY_DSN": "https://key@localhost/1"},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
