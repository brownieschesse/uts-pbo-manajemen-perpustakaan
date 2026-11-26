class Buku:
    def __init__(self, kode, judul, penulis, tahun):
        self.__kode = kode
        self.__judul = judul
        self.__penulis = penulis
        self.__tahun = tahun
        self.__status = "Tersedia"

    def get_kode(self):
        return self.__kode

    def get_judul(self):
        return self.__judul

    def get_penulis(self):
        return self.__penulis

    def get_tahun(self):
        return self.__tahun

    def get_status(self):
        return self.__status

    def get_kategori(self):
        return "Umum"

    def set_judul(self, judul):
        self.__judul = judul

    def set_penulis(self, penulis):
        self.__penulis = penulis

    def set_tahun(self, tahun):
        self.__tahun = tahun

    def set_status(self, status):
        self.__status = status

    def info(self):
        return (f"[{self.__kode}] {self.__judul} - {self.__penulis} ({self.__tahun}) "
                f"| Kategori: {self.get_kategori()} | Status: {self.__status}")