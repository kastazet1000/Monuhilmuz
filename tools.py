#!/usr/bin/env python3
# ============================================================
#  SIMULASI "HACK TOOLS" - HANYA TAMPILAN / PRANK
#  Tidak ada koneksi internet, tidak ada data yang dikirim atau
#  disimpan, semua nama/email/sandi diacak. Aman dijalankan.
#  Jalankan: python hack_tools.py
# ============================================================
import random, sys, time, string, os, hashlib
from getpass import getpass

G = "\033[92m"; R = "\033[91m"; Y = "\033[93m"; C = "\033[96m"
M = "\033[95m"; B = "\033[1m"; X = "\033[0m"
MULT = 1.0  # pengali durasi (bisa diatur dari menu)

NAMA = ["Muhammad Rian", "Siti Nurfadhilah", "Andi Pratama", "Dewi Lestari", "Rizky Maulana",
        "Putri Putri", "Ahmad Alif", "Nur", "Dimas Jr", "Sylvianaja", "Fajar", "Ayu",
        "Bayu Jr", "Intan", "M.Ibnu", "Wulandari", "MuhamadYusuf", "Neng Gelis",
        "Asep Salafy", "Randika", "Gung", "Mala", "Ray Saputra", "Wapa Hidayat",
        "Serenade", "Ratu tantik", "Kastrol Hideng", "Rahmawati wati", "Nonaktural",
        "Kurnaesih", "Alamsyah", "Mohammad"]

# nama akun untuk email (@example.com)
USERNAMES = ["rahayu12", "pandeglangbntn10", "harisnugraha001", "santrisalafy098",
             "rmavvcc1", "angasep99", "teh.neng123", "yusufalfarizi08", "ibnumuhammad02",
             "wulan.dari11", "putrimanis007", "bayuprasetyo5", "alifahmad2004",
             "mala_cantik88", "dedeksukabumi77", "budakbandung21", "rizalmaulana045",
             "ratutantik_17", "zhraofficial", "serenade141007"]
KATA = ["Lihat Kata Sandi : ************"]


# ---------- helper ----------
def zz(s):
    time.sleep(s * MULT)


def out(s="", d=0.0):
    print(s, flush=True)
    zz(d)


def typing(s, color=G, d=0.02):
    for ch in s:
        sys.stdout.write(color + ch + X)
        sys.stdout.flush()
        time.sleep(d)
    print()


def bar(label, secs, color=G, w=28):
    for i in range(101):
        f = int(w * i / 100)
        sys.stdout.write(f"\r{C}{label:<26}{X} [{color}{'█' * f}{X}{'░' * (w - f)}] {i:3d}%")
        sys.stdout.flush()
        zz(secs / 100 * random.uniform(0.4, 1.6))
    print()


def ask(prompt, default=""):
    v = input(f"{Y}{prompt}{X}").strip()
    return v or default


def nama():
    return random.choice(NAMA)


def email(n):
    # sebagian akun pakai email, sebagian pakai nomor HP (acak & disensor)
    if random.random() < 0.35:
        prefix = random.choice(["812", "813", "857", "778", "852", "877", "895", "896"])
        return f"0{prefix}-XXXX-{random.randint(1000, 9999)}"
    return random.choice(USERNAMES) + "@gmail.com"


def sandi():
    return random.choice(KATA) + random.choice(["", "_", "."]) + str(random.randint(1, 9999))


def ip():
    return ".".join(str(random.randint(11, 223)) for _ in range(4))


def kotak(judul, rows):
    lines = [f"{k:<10}: {v}" for k, v in rows]
    w = max(len(l) for l in lines + [judul]) + 4
    out(G + B + "╔" + "═" * w + "╗")
    out("║" + judul.center(w) + "║")
    out("╠" + "═" * w + "╣")
    for l in lines:
        out("║  " + l.ljust(w - 2) + "║", 0.1)
    out("╚" + "═" * w + "╝" + X)


def banner(sub=""):
    os.system("clear")
    out(G + B + r"""
  _  _   _   ___ _  __ _____ ___   ___  _    ___
 | || | /_\ / __| |/ /|_   _/ _ \ / _ \| |  / __|
 | __ |/ _ \ (__| ' <   | || (_) | (_) | |__\__ \
 |_||_/_/ \_\___|_|\_\  |_| \___/ \___/|____|___/""" + X)
    out(Y + "   [BY : MONUHILMUZ ACKERMAN]" + X)
    if sub:
        out(M + B + f"\n   >> {sub}" + X)
    out()


def jeda():
    input(f"\n{C}Tekan Enter untuk kembali ke menu...{X}")


# ---------- akun: FB / Gmail / Instagram ----------
def akun(platform, label):
    banner(f"TOOL {platform.upper()}")
    target = ask(f"Masukkan {label}: ", "target")
    getpass(f"{Y}Masukkan kata sandi : {X}")
    out(f"\n{C}Mode:{X}\n  [1] Tunggal\n  [2] Massal")
    mode = ask("Pilih mode (1/2): ", "1")
    print()
    if mode == "2":
        try:
            n = int(ask("Jumlah akun (default 8): ", "8"))
        except ValueError:
            n = 8
        typing(f"[*] Menghubungkan ke server {platform}...", C)
        bar("Bypass keamanan", 6, Y)
        bar("Mengumpulkan akun", 6, R)
        out()
        for i in range(1, n + 1):
            bar(f"Akun #{i}", 2.5, G, 16)
            nm = nama()
            out(f"{G}[+] {nm:<20} {email(nm):<34} {sandi()}{X}", 0.3)
        out(G + B + f"\n[✔] {n} akun {platform} berhasil diambil!" + X)
    else:
        typing(f"[*] Menghubungkan ke server {platform}...", C)
        bar("Bypass keamanan", 5, Y)
        bar("Melewati verifikasi 2 langkah", 6, Y)
        bar("Mengambil token sesi", 5, R)
        bar("Dump kredensial", 6, R)
        nm = nama()
        out(G + B + "\n[+] AKSES DITERIMA\n" + X, 1)
        kotak(f"DATA {platform.upper()}", [
            ("Nama", nm), (label.title(), target if "@" in target else email(nm)),
            ("Sandi", sandi()), ("IP login", ip()), ("Status", "Aktif")])
    jeda()


def fb(): akun("Facebook", "email/ID Facebook")
def gmail(): akun("Gmail", "alamat Gmail")
def ig(): akun("Instagram", "username Instagram")


# ---------- faucet ----------
def faucet():
    banner("FAUCET CLAIM BOT")
    ask("Masukkan alamat dompet: ", "1FakeWalletXXXXXXXXXXXXXXXXXXXX")
    try:
        n = int(ask("Jumlah klaim (default 10): ", "10"))
    except ValueError:
        n = 10
    typing("[*] Menjalankan bot faucet...", C)
    total = 0.0
    for i in range(1, n + 1):
        bar(f"Menyelesaikan captcha #{i}", 3, Y, 16)
        got = random.uniform(0.000001, 0.00009)
        total += got
        out(f"{G}[+] Klaim #{i:<3} +{got:.8f} BNB  | total {total:.8f} BNB{X}", 0.4)
    out(G + B + f"\n[✔] Selesai! Total saldo: {total:.8f} BTC (palsu)" + X)
    jeda()


# ---------- bot WhatsApp ----------
def wa():
    banner("BOT WHATSAPP")
    ask("Masukkan nomor target (contoh 628xxx): ", "62812xxxxxxx")
    ask("Isi pesan: ", "halo")
    try:
        n = int(ask("Jumlah pesan (default 15): ", "15"))
    except ValueError:
        n = 15
    typing("[*] Memindai QR code sesi...", C)
    bar("Menautkan perangkat", 5, Y)
    bar("Inject sesi WhatsApp Web", 5, R)
    out(G + "[+] Bot aktif\n" + X, 1)
    for i in range(1, n + 1):
        st = random.choice([G + "TERKIRIM ✓✓", G + "TERKIRIM ✓✓", Y + "PENDING ✓"])
        out(f"[{i:>3}] +62 8{random.randint(10,99)}-XXXX-{random.randint(1000,9999)}  {st}{X}", 0.5)
    out(G + B + f"\n[✔] {n} pesan diproses." + X)
    jeda()


# ---------- phishing ----------
def phishing():
    banner("PHISHING PAGE")
    plat = ask("Template (facebook/instagram/gmail): ", "facebook")
    rid = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    typing("[*] Membuat halaman login palsu...", C)
    bar("Clone template", 5, Y)
    bar("Menyalakan server lokal", 4, G)
    out(G + B + f"\n[+] Link: https://example.com/{plat}/login-{rid}" + X)
    out(C + "[*] Menunggu korban membuka link..." + X)
    for _ in range(3):
        for _ in range(random.randint(3, 6)):
            sys.stdout.write(Y + "." + X)
            sys.stdout.flush()
            zz(1)
        print()
        nm = nama()
        out(f"{R}[!] Korban masuk dari {ip()}{X}", 1)
        out(f"{G}[+] {nm:<18} {email(nm):<32} {sandi()}{X}", 1)
    out(G + B + "\n[✔] 3 kredensial berhasil ditangkap." + X)
    jeda()


# ---------- build trojan ----------
def trojan():
    banner("BUILD TROJAN")
    f = ask("Nama file output (default update): ", "update")
    pl = ask("Platform (android/windows): ", "android").lower()
    ext = "apk" if pl.startswith("a") else "exe"
    ask("IP listener (default 192.168.1.5): ", "192.168.1.5")
    typing("[*] Menyiapkan payload...", C)
    for lb, s in [("Generate payload", 5), ("Kompilasi", 7), ("Enkripsi & obfuscate", 6),
                  ("Bypass antivirus", 7), ("Menandatangani file", 4)]:
        bar(lb, s, Y)
    size = round(random.uniform(1.8, 6.5), 1)
    out(G + B + f"\n[✔] Build sukses: {f}.{ext} ({size} MB)" + X)
    out(Y + "    (file palsu - tidak ada file yang benar-benar dibuat)" + X)
    jeda()


# ---------- DDOS ----------
def ddos():
    banner("BUILD DDOS")
    tg = ask("Masukkan target (URL/IP): ", "example.com")
    try:
        dur = int(ask("Durasi serangan detik (default 30): ", "30"))
    except ValueError:
        dur = 30
    typing(f"[*] Menyiapkan botnet untuk {tg}...", C)
    bar("Merekrut bot", 6, Y)
    out(R + B + "\n[!] SERANGAN DIMULAI\n" + X, 1)
    end = time.time() + dur * MULT
    pkt = 0
    while time.time() < end:
        pps = random.randint(80000, 450000)
        pkt += pps
        resp = random.choice(["200 OK", "503 Service Unavailable", "504 Timeout", "TIMEOUT"])
        sys.stdout.write(f"\r{R}[FLOOD]{X} {pps:>7,} pkt/s | total {pkt:>12,} | {Y}{resp:<24}{X}")
        sys.stdout.flush()
        time.sleep(0.25)
    print()
    out(G + B + f"\n[✔] {tg} DOWN. Total {pkt:,} paket (palsu)." + X)
    jeda()


# ---------- brute force sosmed ----------
def brute():
    banner("BRUTE FORCE SOSMED")
    out(C + "  [1] Facebook  [2] Instagram  [3] Twitter/X  [4] TikTok  [5] Telegram" + X)
    p = ask("Pilih platform (1-5): ", "1")
    plat = {"1": "Facebook", "2": "Instagram", "3": "Twitter/X", "4": "TikTok",
            "5": "Telegram"}.get(p, "Facebook")
    user = ask("Username/email target: ", "target")
    typing(f"[*] Memuat wordlist untuk {plat}...", C)
    bar("Load wordlist (14jt)", 4, Y)
    chars = string.ascii_letters + string.digits
    end = time.time() + 30 * MULT
    n = 0
    while time.time() < end:
        g = "".join(random.choice(chars) for _ in range(random.randint(7, 11)))
        n += random.randint(500, 6000)
        sys.stdout.write(f"\r{G}[{n:>10,}]{X} {user}:{g:<12} {C}{hashlib.md5(g.encode()).hexdigest()[:12]}{X} {R}✗{X}  ")
        sys.stdout.flush()
        time.sleep(0.03)
    print()
    out(G + B + f"\n[+] DITEMUKAN -> {user} : {sandi()}" + X)
    jeda()


# ---------- WiFi ----------
def wifi():
    banner("WIFI PASSWORD")
    typing("[*] Mengaktifkan mode monitor...", C)
    bar("Scanning jaringan", 6, Y)
    ssids = ["Indihome-" + "".join(random.choices("ABCDEF0123456789", k=4)),
             "TP-LINK_" + "".join(random.choices("ABCDEF0123456789", k=4)),
             "WiFi_Kos_Melati", "Warkop_Free", "Rumah_Pak_RT", "Biznet-" + str(random.randint(100, 999))]
    out(f"\n{B}  NO  SSID                 SINYAL  ENKRIPSI{X}")
    for i, s in enumerate(ssids, 1):
        out(f"  {i:<3} {s:<20} -{random.randint(35, 85)}dBm  WPA2", 0.3)
    try:
        pick = ssids[int(ask("\nPilih target (nomor): ", "1")) - 1]
    except (ValueError, IndexError):
        pick = ssids[0]
    bssid = ":".join("%02X" % random.randint(0, 255) for _ in range(6))
    typing(f"[*] Target: {pick} ({bssid})", C)
    bar("Deauth klien", 5, R)
    bar("Menangkap handshake", 7, Y)
    out(G + "[+] Handshake WPA2 tertangkap!\n" + X, 1)
    end = time.time() + 25 * MULT
    while time.time() < end:
        g = random.choice(KATA) + str(random.randint(1000, 9999))
        sys.stdout.write(f"\r{G}[{random.randint(1500, 9000):>5} key/s]{X} mencoba: {g:<16}{R}✗{X}  ")
        sys.stdout.flush()
        time.sleep(0.05)
    print()
    out(G + B + f"\n[+] KEY FOUND! [ {pick} ] -> {random.choice(KATA)}{random.randint(1000, 9999)}" + X)
    jeda()


MENU = [("Hack Facebook", fb), ("Hack Gmail", gmail), ("Hack Instagram", ig),
        ("Faucet Bot", faucet), ("Bot WhatsApp", wa), ("Phishing", phishing),
        ("Build Trojan", trojan), ("DDOS", ddos), ("Brute Force Sosmed", brute),
        ("Hack Sandi WiFi", wifi)]


def main():
    global MULT
    while True:
        banner("MENU UTAMA")
        for i, (n, _) in enumerate(MENU, 1):
            out(f"  {G}[{i:>2}]{X} {n}")
        out(f"  {Y}[ D]{X} Atur durasi (sekarang x{MULT})")
        out(f"  {R}[ 0]{X} Keluar\n")
        p = input(f"{C}tools@termux:~# {X}").strip().lower()
        if p == "0":
            out(R + "Keluar..." + X)
            break
        if p == "d":
            try:
                MULT = max(0.1, float(ask("Pengali durasi (0.5=cepat, 1=normal, 2=lama): ", "1")))
            except ValueError:
                pass
        elif p.isdigit() and 1 <= int(p) <= len(MENU):
            try:
                MENU[int(p) - 1][1]()
            except KeyboardInterrupt:
                out(R + "\n[!] Dibatalkan." + X, 1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(R + "\nKeluar." + X)
