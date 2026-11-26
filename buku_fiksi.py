from buku import Buku

class BukuFiksi(Buku):
    def __init__(self, kode, judul, penulis, tahun, genre, tokoh_utama, jumlah_bab):
        super().__init__(kode, judul, penulis, tahun)
        self.__genre = genre
        self.__tokoh_utama = tokoh_utama
        self.__jumlah_bab = jumlah_bab

    def get_genre(self):
        return self.__genre

    def get_tokoh_utama(self):
        return self.__tokoh_utama

    def get_jumlah_bab(self):
        return self.__jumlah_bab

    def set_genre(self, genre):
        self.__genre = genre

    def set_tokoh_utama(self, tokoh_utama):
        self.__tokoh_utama = tokoh_utama

    def set_jumlah_bab(self, jumlah_bab):
        self.__jumlah_bab = jumlah_bab

    def get_kategori(self):
        return f"Fiksi ({self.__genre})"

    def info(self):
        base_info = super().info()
        return f"{base_info} | Tokoh Utama: {self.__tokoh_utama} | Bab: {self.__jumlah_bab}"