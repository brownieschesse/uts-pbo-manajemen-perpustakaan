class Anggota:
    def __init__(self, id_anggota, nama, prodi, no_hp):
        self.__id_anggota = id_anggota
        self.__nama = nama
        self.__prodi = prodi
        self.__no_hp = no_hp

    def get_id_anggota(self):
        return self.__id_anggota

    def get_nama(self):
        return self.__nama

    def get_prodi(self):
        return self.__prodi

    def get_no_hp(self):
        return self.__no_hp

    def set_nama(self, nama):
        self.__nama = nama

    def set_prodi(self, prodi):
        self.__prodi = prodi

    def set_no_hp(self, no_hp):
        self.__no_hp = no_hp

    def info(self):
        return f"[{self.__id_anggota}] {self.__nama} | Prodi: {self.__prodi} | No. HP: {self.__no_hp}"