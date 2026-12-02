#!/usr/bin/env python3
"""Monuhilmuz - toolkit jaringan sederhana (tanpa dependency)."""
import itertools
import json
import os
import random
import socket
import sys
import threading
import time
import urllib.request
from urllib.parse import urlparse

VERSION = "1.0"
BASE = "https://speed.cloudflare.com"
UA = {"User-Agent": "monuhilmuz/1.0"}

# ---------- Warna ----------
USE_COLOR = sys.stdout.isatty()


def c(code, text):
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def cyan(t): return c("96", t)
def green(t): return c("92", t)
def yellow(t): return c("93", t)
def red(t): return c("91", t)
def magenta(t): return c("95", t)
def bold(t): return c("1", t)
def dim(t): return c("2", t)


# ---------- Banner (gaya hacker) ----------
FONT = {
    "M": ["█   █", "██ ██", "█ █ █", "█   █", "█   █"],
    "O": ["███", "█ █", "█ █", "█ █", "███"],
    "N": ["█  █", "██ █", "█ ██", "█  █", "█  █"],
    "U": ["█ █", "█ █", "█ █", "█ █", "███"],
    "H": ["█ █", "█ █", "███", "█ █", "█ █"],
    "I": ["███", " █ ", " █ ", " █ ", "███"],
    "L": ["█  ", "█  ", "█  ", "█  ", "███"],
    "Z": ["███", "  █", " █ ", "█  ", "███"],
}
GREENS = [28, 34, 40, 46, 82]  # gradasi hijau matrix
GLITCH = "01#$%&@*<>/\\|"


def g(n, text):
    """Warna 256-color."""
    return f"\033[38;5;{n}m{text}\033[0m" if USE_COLOR else text


def banner_lines(word="MONUHILMUZ"):
    return [" ".join(FONT[ch][row] for ch in word) for row in range(5)]


def _render(lines, glitch):
    out = []
    for row, line in enumerate(lines):
        s = "".join(
            random.choice(GLITCH)
            if ch != " " and random.random() < glitch
            else ch
            for ch in line
        )
        out.append(" " + g(GREENS[row], s))
    return out


def banner(animate=False):
    lines = banner_lines()
    print()
    if animate and USE_COLOR:
        sys.stdout.write("\033[?25l")  # sembunyikan kursor
        steps = 16
        for i in range(steps):
            frame = _render(lines, 1 - i / steps)
            sys.stdout.write("\n".join(frame) + "\n")
            sys.stdout.write(f"\033[{len(frame)}A")
            sys.stdout.flush()
            time.sleep(0.07)
        sys.stdout.write("\033[?25h")
    for row in _render(lines, 0):
        print(row)
    print(g(34, f" [ Network Toolkit v{VERSION} | by monuhilmuzy ]"))
    print(g(22, " " + "─" * 44))


def typewriter(text, delay=0.012):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)


def intro():
    """Animasi boot ala hacker saat program dibuka."""
    clear()
    print()
    steps = [
        "Booting Monuhilmuz Server",
        "Memuat modul jaringan",
        "Menyiapkan Roko",
        "Menyeduh Kopi",
    ]
    for step in steps:
        typewriter(g(40, f" [*] {step}"))
        for _ in range(3):
            time.sleep(0.15)
            sys.stdout.write(g(34, "."))
            sys.stdout.flush()
        time.sleep(0.1)
        print(" " + g(46, "[ OK ]"))
    time.sleep(0.5)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ---------- Spinner ----------
class Spinner:
    FRAMES = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"

    def __init__(self, text="Mohon tunggu..."):
        self.text = text
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._spin, daemon=True)

    def _spin(self):
        for frame in itertools.cycle(self.FRAMES):
            if self._stop.is_set():
                break
            sys.stdout.write(f"\r {green(frame)} {self.text}")
            sys.stdout.flush()
            time.sleep(0.08)

    def __enter__(self):
        self._thread.start()
        return self

    def __exit__(self, *exc):
        self._stop.set()
        self._thread.join()
        sys.stdout.write("\r" + " " * (len(self.text) + 6) + "\r")
        sys.stdout.flush()


def run_with_spinner(text, fn, *args):
    with Spinner(text):
        return fn(*args)


# ---------- Tool 1: Tes kecepatan ----------
def _ping(n=5):
    times = []
    for _ in range(n):
        req = urllib.request.Request(f"{BASE}/__down?bytes=0", headers=UA)
        start = time.perf_counter()
        urllib.request.urlopen(req, timeout=10).read()
        times.append((time.perf_counter() - start) * 1000)
    return min(times), sum(times) / len(times)


def _download(size_mb=25):
    req = urllib.request.Request(
        f"{BASE}/__down?bytes={size_mb * 1_000_000}", headers=UA
    )
    start = time.perf_counter()
    total = 0
    with urllib.request.urlopen(req, timeout=60) as r:
        while chunk := r.read(65536):
            total += len(chunk)
    return total * 8 / (time.perf_counter() - start) / 1_000_000


def _upload(size_mb=10):
    data = b"0" * (size_mb * 1_000_000)
    req = urllib.request.Request(
        f"{BASE}/__up", data=data, headers={**UA, "Content-Type": "text/plain"}
    )
    start = time.perf_counter()
    urllib.request.urlopen(req, timeout=60).read()
    return len(data) * 8 / (time.perf_counter() - start) / 1_000_000


def tool_speedtest():
    print(bold("\n Tes Kecepatan Jaringan\n"))
    best, avg = run_with_spinner("Mengukur ping... Mohon tunggu", _ping)
    print(f" {green('✔')} Ping     : {best:.0f} ms (rata-rata {avg:.0f} ms)")
    dl = run_with_spinner("Mengukur download... Mohon tunggu", _download)
    print(f" {green('✔')} Download : {dl:.2f} Mbps")
    ul = run_with_spinner("Mengukur upload... Mohon tunggu", _upload)
    print(f" {green('✔')} Upload   : {ul:.2f} Mbps")


# ---------- Tool 2: Cek IP & lokasi ----------
def _fetch_ipinfo():
    req = urllib.request.Request("https://ipinfo.io/json", headers=UA)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)


def tool_ipinfo():
    print(bold("\n Cek IP & Lokasi\n"))
    d = run_with_spinner("Mengambil info IP... Mohon tunggu", _fetch_ipinfo)
    rows = [
        ("IP", d.get("ip")),
        ("Kota", d.get("city")),
        ("Wilayah", d.get("region")),
        ("Negara", d.get("country")),
        ("Koordinat", d.get("loc")),
        ("Provider", d.get("org")),
        ("Zona waktu", d.get("timezone")),
    ]
    for label, val in rows:
        if val:
            print(f" {green('✔')} {label:<11}: {val}")


# ---------- Helper input domain ----------
def ask_host(prompt=" Masukkan domain/website (contoh: google.com): "):
    raw = input(prompt).strip()
    if not raw:
        return None
    if "://" not in raw:
        raw = "//" + raw
    return urlparse(raw).hostname


# ---------- Tool 3: Ping website ----------
def _tcp_ping(host, port=443, n=4):
    results = []
    for _ in range(n):
        start = time.perf_counter()
        try:
            with socket.create_connection((host, port), timeout=5):
                results.append((time.perf_counter() - start) * 1000)
        except OSError:
            results.append(None)
        time.sleep(0.3)
    return results


def tool_ping():
    print(bold("\n Ping Website\n"))
    host = ask_host()
    if not host:
        print(red(" Domain kosong."))
        return
    results = run_with_spinner(f"Ping {host}... Mohon tunggu", _tcp_ping, host)
    for i, ms in enumerate(results, 1):
        if ms is None:
            print(f" {red('✘')} #{i}: timeout / gagal")
        else:
            print(f" {green('✔')} #{i}: {ms:.0f} ms")
    ok = [m for m in results if m is not None]
    if ok:
        print(dim(f"\n Min {min(ok):.0f} / Rata-rata {sum(ok)/len(ok):.0f} / "
                  f"Maks {max(ok):.0f} ms  ({len(ok)}/{len(results)} berhasil)"))
        print(dim(" (Diukur via koneksi TCP port 443, bukan ICMP)"))


# ---------- Tool 4: Cek DNS ----------
def _dns_lookup(host):
    start = time.perf_counter()
    infos = socket.getaddrinfo(host, None)
    elapsed = (time.perf_counter() - start) * 1000
    v4 = sorted({i[4][0] for i in infos if i[0] == socket.AF_INET})
    v6 = sorted({i[4][0] for i in infos if i[0] == socket.AF_INET6})
    rev = None
    if v4:
        try:
            rev = socket.gethostbyaddr(v4[0])[0]
        except OSError:
            rev = None
    return v4, v6, rev, elapsed


def tool_dns():
    print(bold("\n Cek DNS / Info Domain\n"))
    host = ask_host()
    if not host:
        print(red(" Domain kosong."))
        return
    v4, v6, rev, ms = run_with_spinner(
        f"Mencari DNS {host}... Mohon tunggu", _dns_lookup, host
    )
    print(f" {green('✔')} Domain      : {host}")
    print(f" {green('✔')} Waktu resolve: {ms:.0f} ms")
    for ip in v4:
        print(f" {green('✔')} IPv4        : {ip}")
    for ip in v6:
        print(f" {green('✔')} IPv6        : {ip}")
    if rev:
        print(f" {green('✔')} Reverse DNS : {rev}")


# ---------- Menu ----------
MENU = {
    "1": ("Tes Kecepatan (ping, download, upload)", tool_speedtest),
    "2": ("Cek IP & Lokasi", tool_ipinfo),
    "3": ("Ping Website", tool_ping),
    "4": ("Cek DNS / Info Domain", tool_dns),
}


def main():
    first = "--fast" not in sys.argv
    while True:
        if first and USE_COLOR:
            intro()
            clear()
            banner(animate=True)
        else:
            clear()
            banner()
        first = False
        print()
        for key, (name, _) in MENU.items():
            print(f"  {g(46, '[' + key + ']')} {name}")
        print(f"  {g(46, '[0]')} Keluar\n")
        try:
            choice = input(f" {g(46, 'root@monuhilmuz')}{g(34, ':~#')} ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if choice == "0":
            print(green("\n Sampai jumpa!\n"))
            break
        if choice not in MENU:
            print(red("\n Pilihan tidak valid."))
            time.sleep(1)
            continue
        try:
            MENU[choice][1]()
        except KeyboardInterrupt:
            print(yellow("\n Dibatalkan."))
        except Exception as e:  # noqa: BLE001
            print(red(f"\n ✘ Gagal: {e}"))
        try:
            input(dim("\n Tekan Enter untuk kembali ke menu..."))
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
