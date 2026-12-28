#!/usr/bin/python3 -I
"""ACEMAGIC CHIPSEA RGB control via /dev/port."""
import argparse
import os
import time

CMD, DATA, RGB = 0x66, 0x62, 0xFC
IBF, OBF = 0x02, 0x01
MODES = ("off", "auto", "rainbow", "breathe", "color-cycle")


def control(action):
    if action == "color":
        action = "color-cycle"
    mode = None if action == "status" else MODES.index(action)

    with open("/dev/port", "r+b", buffering=0) as port:
        fd = port.fileno()

        def read(address):
            data = os.pread(fd, 1, address)
            if not data:
                raise OSError("Empty port read")
            return data[0]

        def wait(mask, expected):
            deadline = time.monotonic() + 0.1
            while (read(CMD) & mask) != expected:
                if time.monotonic() >= deadline:
                    raise TimeoutError("EC did not become ready")
                time.sleep(0.00005)

        def send(address, byte):
            wait(IBF, 0)
            if os.pwrite(fd, bytes([byte]), address) != 1:
                raise OSError("Incomplete port write")
            time.sleep(0.00004)

        send(CMD, 0x80 if mode is None else 0x81)
        send(DATA, RGB)
        if mode is None:
            wait(IBF | OBF, OBF)
            value = read(DATA)
            name = MODES[value] if value < len(MODES) else "unknown"
            print(f"EC[0xFC] = 0x{value:02X} ({name})")
        else:
            send(DATA, mode)
            wait(IBF, 0)
            print(f"Sent {action} (0x{mode:02X})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", nargs="?", default="status",
                        choices=("status", *MODES, "color"))
    try:
        control(parser.parse_args().mode)
    except OSError as error:
        parser.exit(1, f"s3a: {error}\n")
