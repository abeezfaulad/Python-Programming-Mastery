"""Run an argument-list command with a strict timeout and captured output."""

import subprocess
from collections.abc import Sequence


def run_command(
    arguments: Sequence[str], timeout_seconds: float = 10.0
) -> subprocess.CompletedProcess[str]:
    """Run without a shell; raise ValueError for invalid arguments or timeout."""
    if not arguments or any(not isinstance(arg, str) for arg in arguments):
        raise ValueError("arguments must be a non-empty sequence of strings")
    if timeout_seconds <= 0:
        raise ValueError("timeout_seconds must be positive")
    return subprocess.run(
        list(arguments),
        check=False,
        capture_output=True,
        text=True,
        timeout=timeout_seconds,
    )


if __name__ == "__main__":
    result = run_command(["python", "--version"])
    print(result.stdout or result.stderr)
