#!/usr/bin/env python3
"""netspeed - tes kecepatan jaringan sederhana (tanpa dependency)."""
import argparse
import time
import urllib.request

BASE = "https://speed.cloudflare.com"
UA = {"User-Agent": "netspeed/0.1"}


def ping(n=5):
    times = []
    for _ in range(n):
        req = urllib.request.Request(f"{BASE}/__down?bytes=0", headers=UA)
        start = time.perf_counter()
        urllib.request.urlopen(req, timeout=10).read()
        times.append((time.perf_counter() - start) * 1000)
    return min(times), sum(times) / len(times)


def download(size_mb=25):
    size = size_mb * 1_000_000
    req = urllib.request.Request(f"{BASE}/__down?bytes={size}", headers=UA)
    start = time.perf_counter()
    total = 0
    with urllib.request.urlopen(req, timeout=60) as r:
        while chunk := r.read(65536):
            total += len(chunk)
    elapsed = time.perf_counter() - start
    return total * 8 / elapsed / 1_000_000


def upload(size_mb=10):
    data = b"0" * (size_mb * 1_000_000)
    req = urllib.request.Request(
        f"{BASE}/__up", data=data, headers={**UA, "Content-Type": "text/plain"}
    )
    start = time.perf_counter()
    urllib.request.urlopen(req, timeout=60).read()
    elapsed = time.perf_counter() - start
    return len(data) * 8 / elapsed / 1_000_000


def main():
    p = argparse.ArgumentParser(description="Tes kecepatan jaringan")
    p.add_argument("--size", type=int, default=25, help="ukuran tes download (MB)")
    p.add_argument("--no-upload", action="store_true", help="lewati tes upload")
    args = p.parse_args()

    print("Mengukur ping...")
    best, avg = ping()
    print(f"  Ping: {best:.0f} ms (rata-rata {avg:.0f} ms)")

    print("Mengukur download...")
    print(f"  Download: {download(args.size):.2f} Mbps")

    if not args.no_upload:
        print("Mengukur upload...")
        print(f"  Upload: {upload():.2f} Mbps")


if __name__ == "__main__":
    main()
