from buku_fiksi import BukuFiksi
from buku_nonfiksi import BukuNonFiksi
from anggota import Anggota
from peminjaman import Peminjaman

buku1 = BukuFiksi("B001", "Laskar Pelangi", "Andrea Hirata", 2005, "Drama", "Ikal", 26)
buku2 = BukuNonFiksi("B002", "Clean Code", "Robert C. Martin", 2008, "Pemrograman", "Edisi 1")
anggota1 = Anggota("A001", "Reni Febrianti", "Teknik Informatika", "081234567890")

daftar_buku = [buku1, buku2]
daftar_anggota = [anggota1]
daftar_peminjaman = []

print("=== DATA AWAL ===")
print(buku1.info())
print(buku2.info())
print(anggota1.info())
print()

print("=== PEMINJAMAN BUKU ===")
pinjam1 = Peminjaman("P001", anggota1, buku1, "26-11-2026")
daftar_peminjaman.append(pinjam1)
print(pinjam1.info())
print("Status buku1 setelah dipinjam:", buku1.get_status())
print()

print("=== CARI DATA (B002) ===")
for b in daftar_buku:
    if b.get_kode() == "B002":
        print(b.info())
print()

print("=== UBAH DATA ===")
buku2.set_judul("Clean Code (Revisi)")
anggota1.set_no_hp("089876543210")
print("Setelah diubah:", buku2.info())
print("Setelah diubah:", anggota1.info())
print()

print("=== KEMBALIKAN BUKU ===")
pinjam1.kembalikan_buku()
print(pinjam1.info())
print("Status buku1 setelah dikembalikan:", buku1.get_status())