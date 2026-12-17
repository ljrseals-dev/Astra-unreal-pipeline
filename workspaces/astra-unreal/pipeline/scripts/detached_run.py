"""Start a long-running job detached from the agent's run_command timeout."""
import argparse
import os
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--log", required=True)
    parser.add_argument("--pidfile", required=True)
    parser.add_argument("child", nargs=argparse.REMAINDER)
    args = parser.parse_args()

    argv = args.child
    if argv and argv[0] == "--":
        argv = argv[1:]
    if not argv:
        print("no child command given", file=sys.stderr)
        return 2

    log_path = Path(args.log)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    with log_path.open("wb") as log:
        proc = subprocess.Popen(
            argv,
            stdout=log,
            stderr=subprocess.STDOUT,
            start_new_session=True,  # detach from the sandbox's process group
            close_fds=True,
        )

    Path(args.pidfile).write_text(str(proc.pid))
    print(f"STARTED pid={proc.pid} log={log_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
