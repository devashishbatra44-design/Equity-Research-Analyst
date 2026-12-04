"""Test-process-only socket guard; loaded by tools/run_offline_tests.py."""

import os
import socket
import threading


if os.environ.get("DESK_OFFLINE_TESTS") == "1":
    _context = threading.local()
    _original_connect = socket.socket.connect
    _original_socketpair = socket.socketpair

    def refuse(*args, **kwargs):
        raise RuntimeError("Offline test process attempted a network call")

    def guarded_connect(sock, address):
        # Windows implements socketpair with one authenticated loopback TCP
        # connection. Permit it only while the standard-library factory runs.
        if getattr(_context, "socketpair", False) and isinstance(address, tuple) and address[0] in {"127.0.0.1", "::1"}:
            return _original_connect(sock, address)
        return refuse()

    def local_socketpair(*args, **kwargs):
        previous = getattr(_context, "socketpair", False)
        _context.socketpair = True
        try:
            return _original_socketpair(*args, **kwargs)
        finally:
            _context.socketpair = previous

    socket.socket.connect = guarded_connect
    socket.socketpair = local_socketpair
    socket.socket.connect_ex = refuse
    socket.socket.sendto = refuse
    socket.create_connection = refuse
    socket.getaddrinfo = refuse
    socket.gethostbyname = refuse
    socket.gethostbyname_ex = refuse
