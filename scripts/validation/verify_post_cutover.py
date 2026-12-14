"""Post-cutover HTTP health and latency verification script."""

import argparse
import sys
import time
import urllib.error
import urllib.request


def verify_endpoint(url: str, timeout: int) -> tuple[bool, int, float]:
    """Probe an HTTP/HTTPS endpoint and return (ok, status_code, latency_ms)."""
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            return 200 <= resp.status < 400, resp.status, elapsed_ms
    except urllib.error.HTTPError as exc:
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        return False, exc.code, elapsed_ms
    except Exception:
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        return False, 0, elapsed_ms


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify migrated endpoints post-cutover.")
    parser.add_argument("--endpoints", nargs="+", required=True, help="Health check URLs")
    parser.add_argument("--timeout", type=int, default=5, help="Request timeout in seconds")
    args = parser.parse_args()

    failures = 0
    for url in args.endpoints:
        ok, status, latency_ms = verify_endpoint(url, args.timeout)
        state = "PASS" if ok else "FAIL"
        print(f"[{state}] {url} | status={status} | latency={latency_ms:.1f}ms")
        if not ok:
            failures += 1

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
