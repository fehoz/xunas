"""xunas: compact sql utility for explain scan (python)"""
import sys

def run(args: list[str]) -> int:
    print("xunas: explain-scan ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
