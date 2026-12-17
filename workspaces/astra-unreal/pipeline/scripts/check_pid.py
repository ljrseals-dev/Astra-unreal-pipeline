"""Report whether a detached PID is still alive and tail its log."""
import argparse
import os
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pidfile", required=True)
    parser.add_argument("--log", required=True)
    parser.add_argument("--tail", type=int, default=40)
    args = parser.parse_args()

    pid = int(Path(args.pidfile).read_text().strip())
    alive = True
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        alive = False
    except PermissionError:
        alive = True  # exists, owned by another user

    print(f"PID {pid}: {'ALIVE' if alive else 'EXITED'}")
    lines = Path(args.log).read_text(errors="replace").splitlines()
    for line in lines[-args.tail:]:
        print(line)
    return 0 if alive else 1


if __name__ == "__main__":
    raise SystemExit(main())
