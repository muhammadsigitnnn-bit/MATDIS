"""Relasi - Matematika Diskret (versi terminal, menu per halaman)
Jalankan: python relasi.py
"""
import re


# ---------- Parsing ----------
def parse_himpunan(teks):
    hasil = []
    for x in teks.replace("{", "").replace("}", "").split(","):
        x = x.strip()
        if x and x not in hasil:
            hasil.append(x)
    return hasil


def parse_relasi(teks):
    hasil = []
    for p in re.findall(r"\(\s*([^,()]+?)\s*,\s*([^,()]+?)\s*\)", teks):
        if p not in hasil:
            hasil.append(p)
    return hasil


# ---------- Perhitungan ----------
def sifat_relasi(himpunan, r):
    s = set(r)
    refleksif = all((a, a) in s for a in himpunan)
    irefleksif = all((a, a) not in s for a in himpunan)
    simetris = all((y, x) in s for x, y in s)
    antisimetris = all(not ((y, x) in s and x != y) for x, y in s)
    asimetris = all((y, x) not in s for x, y in s)
    transitif = all((x, w) in s for x, y in s for z, w in s if y == z)
    return {
        "Refleksif": refleksif,
        "Irefleksif": irefleksif,
        "Simetris": simetris,
        "Anti-simetris": antisimetris,
        "Asimetris": asimetris,
        "Transitif": transitif,
        "Relasi ekuivalen": refleksif and simetris and transitif,
        "Relasi urutan parsial": refleksif and antisimetris and transitif,
    }


def analisis(a, b, r):
    s = set(r)
    return {
        "domain": [x for x in a if any(p[0] == x for p in r)],
        "daerah_hasil": [y for y in b if any(p[1] == y for p in r)],
        "matriks": [[1 if (x, y) in s else 0 for y in b] for x in a],
        "invers": [(y, x) for x, y in r],
        "fungsi": all(sum(1 for p in r if p[0] == x) == 1 for x in a),
        "total": len(a) * len(b),
        "sifat": sifat_relasi(a, r) if set(a) == set(b) else None,
    }


def fmt_set(arr):
    return "{" + ", ".join(arr) + "}"


def fmt_pairs(arr):
    return "{" + ", ".join(f"({x}, {y})" for x, y in arr) + "}"


# ---------- Halaman ----------
def garis(judul):
    print("\n" + "=" * 52)
    print(judul.center(52))
    print("=" * 52)


def halaman_pengertian():
    garis("PENGERTIAN RELASI")
    print("""
Relasi dari himpunan A ke himpunan B adalah himpunan bagian
dari hasil kali kartesius A x B. Anggotanya berupa pasangan
terurut (a, b) dengan a di A dan b di B.

    R subset A x B     (a, b) di R  <=>  a R b

- Domain       : anggota A yang muncul sebagai elemen pertama.
- Kodomain     : himpunan B.
- Daerah hasil : anggota B yang muncul sebagai elemen kedua.
- Jika |A| = m dan |B| = n, ada 2^(m*n) relasi yang mungkin.
- Relasi pada himpunan A berarti R subset A x A.
""")


def halaman_contoh():
    garis("CONTOH RELASI")
    print("""
Contoh 1: "habis membagi"
  A = {1, 2, 3, 4}
  R = {(1,1), (1,2), (1,3), (1,4), (2,2), (2,4), (3,3), (4,4)}
  Refleksif, anti-simetris, transitif -> urutan parsial.

Contoh 2: siswa dan mata pelajaran
  A = {Ani, Budi}, B = {Fisika, Kimia, Biologi}
  R = {(Ani, Fisika), (Ani, Kimia), (Budi, Biologi)}
  Domain = {Ani, Budi}
  Daerah hasil = {Fisika, Kimia, Biologi}

Contoh 3: matriks relasi
  A = {1, 2, 3}, B = {x, y}
  R = {(1,x), (2,y), (3,x), (3,y)}
        x  y
     1  1  0
     2  0  1
     3  1  1
""")


def halaman_sifat():
    garis("SIFAT RELASI PADA SATU HIMPUNAN")
    print("""
- Refleksif         : (a, a) di R untuk setiap a di A.
- Irefleksif        : (a, a) tidak di R untuk setiap a di A.
- Simetris          : jika (a, b) di R maka (b, a) di R.
- Anti-simetris     : jika (a, b) dan (b, a) di R maka a = b.
- Asimetris         : jika (a, b) di R maka (b, a) tidak di R.
- Transitif         : jika (a, b) dan (b, c) di R maka (a, c) di R.
- Relasi ekuivalen  : refleksif, simetris, dan transitif.
- Urutan parsial    : refleksif, anti-simetris, dan transitif.
""")


def langkah(a, b, r, h):
    s = set(r)
    P = lambda x, y: f"({x}, {y})"
    ada = lambda x, y: "ada" if (x, y) in s else "TIDAK ada"

    def kotak(judul, rumus, baris, simpulan):
        print(f"\n[{judul}]")
        print("  Rumus     :", rumus)
        print("  Langkah   :")
        for x in baris:
            print("    -", x)
        print("  Kesimpulan:", simpulan)

    garis("PENJELASAN LANGKAH DEMI LANGKAH")
    kotak("Domain", "Domain(R) = {a di A | ada b, (a, b) di R}",
          [f"{x}: " + (", ".join(P(*p) for p in r if p[0] == x) or "tidak ada pasangan")
           + (" -> masuk" if any(p[0] == x for p in r) else " -> tidak masuk") for x in a],
          f"Domain = {fmt_set(h['domain'])}")
    kotak("Daerah hasil", "Daerah hasil(R) = {b di B | ada a, (a, b) di R}",
          [f"{y}: " + (", ".join(P(*p) for p in r if p[1] == y) or "tidak ada pasangan")
           + (" -> masuk" if any(p[1] == y for p in r) else " -> tidak masuk") for y in b],
          f"Daerah hasil = {fmt_set(h['daerah_hasil'])}")
    kotak("Invers", "R^-1 = {(b, a) | (a, b) di R}",
          [f"{P(x, y)} dibalik menjadi {P(y, x)}" for x, y in r],
          f"R^-1 = {fmt_pairs(h['invers'])}")
    kotak("Fungsi?", "fungsi jika setiap a di A punya tepat satu b dengan (a, b) di R",
          [f"{x}: {sum(1 for p in r if p[0] == x)} pasangan" for x in a],
          "Ya, setiap anggota A punya tepat satu pasangan." if h["fungsi"]
          else "Bukan fungsi, ada anggota A dengan 0 atau lebih dari 1 pasangan.")
    kotak("Banyak relasi yang mungkin", "2^(|A| x |B|)",
          [f"|A| = {len(a)}, |B| = {len(b)}, |A x B| = {h['total']}"],
          f"2^{h['total']} = {2 ** h['total']}")
    if not h["sifat"]:
        return
    sf = h["sifat"]
    hampa = "R kosong, jadi syaratnya terpenuhi secara hampa."

    kurang = [x for x in a if (x, x) not in s]
    kotak("Refleksif", "untuk setiap a di A, (a, a) di R",
          [f"{P(x, x)}: {ada(x, x)}" for x in a],
          f"Semua {len(a)} anggota A punya (a, a), maka refleksif." if sf["Refleksif"]
          else f"{', '.join(P(x, x) for x in kurang)} tidak ada, maka tidak refleksif.")

    ada_ = [x for x in a if (x, x) in s]
    kotak("Irefleksif", "untuk setiap a di A, (a, a) tidak di R",
          [f"{P(x, x)}: {ada(x, x)}" for x in a],
          "Tidak ada (a, a) di R, maka irefleksif." if sf["Irefleksif"]
          else f"{', '.join(P(x, x) for x in ada_)} ada di R, maka tidak irefleksif.")

    g = next(((x, y) for x, y in r if (y, x) not in s), None)
    kotak("Simetris", "jika (a, b) di R maka (b, a) di R",
          [f"{P(x, y)} ada, butuh {P(y, x)}: {ada(y, x)}" for x, y in r],
          ("Semua pasangan punya kebalikannya, maka simetris." if r else hampa) if sf["Simetris"]
          else f"{P(*g)} di R tetapi {P(g[1], g[0])} tidak, maka tidak simetris.")

    g = next(((x, y) for x, y in r if x != y and (y, x) in s), None)
    kotak("Anti-simetris", "jika (a, b) dan (b, a) di R maka a = b",
          [f"{P(x, y)}: kebalikan {'ada' if (y, x) in s else 'tidak ada'}, a = b {'ya' if x == y else 'tidak'}"
           f" -> {'memenuhi' if (y, x) not in s or x == y else 'MELANGGAR'}" for x, y in r],
          "Tidak ada dua anggota berbeda yang saling berpasangan, maka anti-simetris." if sf["Anti-simetris"]
          else f"{P(*g)} dan {P(g[1], g[0])} sama-sama ada padahal {g[0]} != {g[1]}, maka tidak anti-simetris.")

    g = next(((x, y) for x, y in r if (y, x) in s), None)
    kotak("Asimetris", "jika (a, b) di R maka (b, a) tidak di R",
          [f"{P(x, y)}: kebalikan {P(y, x)} {ada(y, x)}" for x, y in r],
          ("Tidak ada pasangan yang kebalikannya juga ada, maka asimetris." if r else hampa) if sf["Asimetris"]
          else f"{P(*g)} dan kebalikannya sama-sama ada, maka tidak asimetris.")

    rantai = [(x, y, w) for x, y in r for z, w in r if y == z]
    gagal = [t for t in rantai if (t[0], t[2]) not in s]
    tampil = (gagal + [t for t in rantai if t not in gagal])[:60]
    baris = [f"{P(x, y)} dan {P(y, w)} -> butuh {P(x, w)}: {ada(x, w)}" for x, y, w in tampil]
    if len(rantai) > 60:
        baris.append(f"(ditampilkan 60 dari {len(rantai)} rantai, yang gagal lebih dulu)")
    kotak("Transitif", "jika (a, b) dan (b, c) di R maka (a, c) di R",
          baris or ["tidak ada pasangan yang bisa dirantai"],
          (f"Dari {len(rantai)} rantai, semua (a, c) ada, maka transitif." if rantai else hampa) if sf["Transitif"]
          else f"{P(gagal[0][0], gagal[0][1])} dan {P(gagal[0][1], gagal[0][2])} ada, tetapi "
               f"{P(gagal[0][0], gagal[0][2])} tidak ada. Gagal {len(gagal)} dari {len(rantai)} rantai, maka tidak transitif.")

    lihat, kelas = set(), []
    for x in a:
        if x not in lihat:
            k = [y for y in a if (x, y) in s]
            lihat.update(k)
            kelas.append(f"[{x}] = {fmt_set(k)}")
    kotak("Relasi ekuivalen", "refleksif, simetris, dan transitif",
          [f"Refleksif: {'ya' if sf['Refleksif'] else 'tidak'}", f"Simetris: {'ya' if sf['Simetris'] else 'tidak'}",
           f"Transitif: {'ya' if sf['Transitif'] else 'tidak'}"],
          "Ketiganya terpenuhi, maka ekuivalen. Kelas ekuivalen: " + "; ".join(kelas)
          if sf["Relasi ekuivalen"] else "Ada syarat yang tidak terpenuhi, maka bukan relasi ekuivalen.")
    kotak("Relasi urutan parsial", "refleksif, anti-simetris, dan transitif",
          [f"Refleksif: {'ya' if sf['Refleksif'] else 'tidak'}", f"Anti-simetris: {'ya' if sf['Anti-simetris'] else 'tidak'}",
           f"Transitif: {'ya' if sf['Transitif'] else 'tidak'}"],
          "Ketiganya terpenuhi, maka urutan parsial." if sf["Relasi urutan parsial"]
          else "Ada syarat yang tidak terpenuhi, maka bukan urutan parsial.")


def halaman_kalkulator():
    garis("KALKULATOR RELASI")
    print("Contoh: A = 1, 2, 3, 4   R = (1,1), (1,2), (2,2), (3,3), (4,4)")
    while True:
        a = parse_himpunan(input("\nHimpunan A: "))
        if not a:
            print("Himpunan A tidak boleh kosong.")
            continue
        b = parse_himpunan(input("Himpunan B (kosong = sama dengan A): ")) or a
        r = parse_relasi(input("Relasi R: "))

        luar = [p for p in r if p[0] not in a or p[1] not in b]
        if luar:
            print("Pasangan di luar A x B:", fmt_pairs(luar))
            continue

        h = analisis(a, b, r)
        print("\n--- Hasil ---")
        print("A            :", fmt_set(a))
        print("B            :", fmt_set(b))
        print("R            :", fmt_pairs(r))
        print(f"|R|          : {len(r)} dari {h['total']} pasangan di A x B")
        print("Domain       :", fmt_set(h["domain"]))
        print("Kodomain     :", fmt_set(b))
        print("Daerah hasil :", fmt_set(h["daerah_hasil"]))
        print("Invers R^-1  :", fmt_pairs(h["invers"]))
        print("Fungsi?      :", "Ya" if h["fungsi"] else "Tidak")
        print(f"Relasi yang mungkin: 2^{h['total']} = {2 ** h['total']}")

        print("\nMatriks relasi:")
        lebar = max(len(x) for x in a + b) + 2
        print(" " * lebar + "".join(y.ljust(lebar) for y in b))
        for x, baris in zip(a, h["matriks"]):
            print(x.ljust(lebar) + "".join(str(v).ljust(lebar) for v in baris))

        if h["sifat"]:
            print("\nSifat relasi:")
            for nama, nilai in h["sifat"].items():
                print(f"  {nama:<22}: {'Ya' if nilai else 'Tidak'}")
        else:
            print("\nSifat relasi hanya diperiksa jika A = B.")

        langkah(a, b, r, h)

        if input("\nHitung lagi? (y/n): ").strip().lower() != "y":
            break


# ---------- Menu utama ----------
MENU = {
    "1": ("Pengertian relasi", halaman_pengertian),
    "2": ("Contoh relasi", halaman_contoh),
    "3": ("Sifat relasi", halaman_sifat),
    "4": ("Kalkulator relasi", halaman_kalkulator),
}


def main():
    while True:
        garis("RELASI - MATEMATIKA DISKRET")
        for kode, (nama, _) in MENU.items():
            print(f"  [{kode}] {nama}")
        print("  [0] Keluar")
        pilih = input("\nPilih halaman: ").strip()
        if pilih == "0":
            print("Sampai jumpa!")
            break
        if pilih in MENU:
            MENU[pilih][1]()
            input("\nTekan Enter untuk kembali ke menu...")
        else:
            print("Pilihan tidak ada, coba lagi.")


if __name__ == "__main__":
    main()