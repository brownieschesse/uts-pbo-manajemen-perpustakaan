from buku import Buku

class BukuNonFiksi(Buku):
    def __init__(self, kode, judul, penulis, tahun, bidang_ilmu, edisi):
        super().__init__(kode, judul, penulis, tahun)
        self.__bidang_ilmu = bidang_ilmu
        self.__edisi = edisi

    def get_bidang_ilmu(self):
        return self.__bidang_ilmu

    def get_edisi(self):
        return self.__edisi

    def set_bidang_ilmu(self, bidang_ilmu):
        self.__bidang_ilmu = bidang_ilmu

    def set_edisi(self, edisi):
        self.__edisi = edisi

    def get_kategori(self):
        return f"Non-Fiksi ({self.__bidang_ilmu})"

    def info(self):
        base_info = super().info()
        return f"{base_info} | Bidang: {self.__bidang_ilmu} | Edisi: {self.__edisi}"