"""Test-process-only socket guard; loaded by tools/run_offline_tests.py."""

import os
import socket


if os.environ.get("DESK_OFFLINE_TESTS") == "1":
    def refuse(*args, **kwargs):
        raise RuntimeError("Offline test process attempted a network call")

    socket.socket.connect = refuse
    socket.socket.connect_ex = refuse
    socket.socket.sendto = refuse
    socket.create_connection = refuse
    socket.getaddrinfo = refuse
    socket.gethostbyname = refuse
    socket.gethostbyname_ex = refuse
