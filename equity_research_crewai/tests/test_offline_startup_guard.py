"""Check the Windows socketpair fallback while refusing ordinary connections."""

import os
from pathlib import Path
import subprocess
import sys


def test_socketpair_is_allowed_but_network_and_direct_loopback_are_blocked():
    root = Path(__file__).parents[2]
    env = os.environ.copy()
    env["DESK_OFFLINE_TESTS"] = "1"
    env["PYTHONPATH"] = str(root / "tools/ci")
    code = """
import socket
import sitecustomize
sitecustomize._original_socketpair = socket._fallback_socketpair
left, right = socket.socketpair()
left.sendall(b'synthetic')
assert right.recv(9) == b'synthetic'
left.close()
right.close()
for address in [('127.0.0.1', 1), ('192.0.2.1', 443)]:
    with socket.socket() as connection:
        try:
            connection.connect(address)
        except RuntimeError as error:
            assert 'Offline test process' in str(error)
        else:
            raise AssertionError('Ordinary connection was not refused')
try:
    socket.getaddrinfo('example.test', 443)
except RuntimeError:
    pass
else:
    raise AssertionError('DNS lookup was not refused')
"""
    result = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, timeout=15)
    assert result.returncode == 0, result.stderr
