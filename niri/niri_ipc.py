import json
import os
import socket


SOCKET = os.environ["NIRI_SOCKET"]


def connect():
    client = socket.socket(socket.AF_UNIX)
    client.connect(SOCKET)
    return client


def request(message):
    with connect() as client, client.makefile("rb") as stream:
        client.sendall(json.dumps(message).encode() + b"\n")
        reply = json.loads(stream.readline())
        if "Err" in reply:
            raise RuntimeError(reply["Err"])
        return reply["Ok"]
