class Peminjaman:
    def __init__(self, kode_pinjam, anggota, buku, tanggal_pinjam):
        self.__kode_pinjam = kode_pinjam
        self.__anggota = anggota
        self.__buku = buku      
        self.__tanggal_pinjam = tanggal_pinjam
        self.__status_pinjam = "Dipinjam"
        self.__buku.set_status("Dipinjam")

    def get_kode_pinjam(self):
        return self.__kode_pinjam

    def get_anggota(self):
        return self.__anggota

    def get_buku(self):
        return self.__buku

    def get_tanggal_pinjam(self):
        return self.__tanggal_pinjam

    def get_status_pinjam(self):
        return self.__status_pinjam

    def kembalikan_buku(self):
        self.__status_pinjam = "Dikembalikan"
        self.__buku.set_status("Tersedia")

    def info(self):
        return (f"[{self.__kode_pinjam}] Peminjam: {self.__anggota.get_nama()} ({self.__anggota.get_id_anggota()}) "
                f"| Buku: {self.__buku.get_judul()} ({self.__buku.get_kode()}) "
                f"| Tgl: {self.__tanggal_pinjam} | Status: {self.__status_pinjam}")