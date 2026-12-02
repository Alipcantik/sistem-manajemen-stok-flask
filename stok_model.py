class ValidasiStokError(ValueError):
    """Error khusus jika input stok atau data barang tidak valid."""


class StokBarang:
    """Class induk untuk mengelola data dan jumlah stok barang."""

    def __init__(
        self,
        kode: str,
        nama: str,
        harga: float,
        jumlah_stok: int,
        batas_menipis: int = 5,
    ):
        if not kode.strip() or not nama.strip():
            raise ValidasiStokError("Kode dan nama barang wajib diisi.")
        if isinstance(batas_menipis, bool) or not isinstance(batas_menipis, int) or batas_menipis < 0:
            raise ValidasiStokError("Batas menipis harus bilangan bulat >= 0.")

        self.kode = kode.strip().upper()
        self.nama = nama.strip()
        self.batas_menipis = batas_menipis

        # Encapsulation: atribut privat agar tidak diubah sembarangan dari luar
        self.__harga = 0.0
        self.__jumlah_stok = 0

        self.harga = harga
        self.jumlah_stok = jumlah_stok

    @property
    def harga(self) -> float:
        return self.__harga

    @harga.setter
    def harga(self, nilai: float) -> None:
        if isinstance(nilai, bool) or not isinstance(nilai, (int, float)) or nilai <= 0:
            raise ValidasiStokError("Harga harus berupa angka lebih dari 0.")
        self.__harga = float(nilai)

    @property
    def jumlah_stok(self) -> int:
        return self.__jumlah_stok

    @jumlah_stok.setter
    def jumlah_stok(self, nilai: int) -> None:
        if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai < 0:
            raise ValidasiStokError("Jumlah stok harus bilangan bulat dan tidak boleh negatif.")
        self.__jumlah_stok = nilai

    def tambah_stok(self, masuk: int) -> int:
        if isinstance(masuk, bool) or not isinstance(masuk, int) or masuk <= 0:
            raise ValidasiStokError("Jumlah stok masuk harus lebih dari 0.")
        self.jumlah_stok = self.jumlah_stok + masuk
        return self.jumlah_stok

    def kurangi_stok(self, keluar: int) -> int:
        if isinstance(keluar, bool) or not isinstance(keluar, int) or keluar <= 0:
            raise ValidasiStokError("Jumlah stok keluar harus lebih dari 0.")
        if keluar > self.jumlah_stok:
            raise ValidasiStokError(
                f"Stok tidak cukup. Sisa stok {self.nama}: {self.jumlah_stok}."
            )
        self.jumlah_stok = self.jumlah_stok - keluar
        return self.jumlah_stok

    def status_stok(self) -> str:
        # Percabangan & operator perbandingan
        if self.jumlah_stok == 0:
            return "HABIS"
        elif self.jumlah_stok <= self.batas_menipis:
            return "MENIPIS"
        else:
            return "AMAN"

    # Polymorphism: method ini bisa berbeda pada class turunan
    def info_tambahan(self) -> str:
        return "Barang stok standar"

    def ke_dictionary(self) -> dict:
        return {
            "kode": self.kode,
            "nama": self.nama,
            "jenis_class": self.__class__.__name__,
            "harga": self.harga,
            "jumlah_stok": self.jumlah_stok,
            "batas_menipis": self.batas_menipis,
            "status_stok": self.status_stok(),
            "info_tambahan": self.info_tambahan(),
        }


class StokBarangElektronik(StokBarang):
    """Turunan StokBarang untuk barang elektronik (ada garansi)."""

    def __init__(
        self,
        kode: str,
        nama: str,
        harga: float,
        jumlah_stok: int,
        garansi_bulan: int = 12,
    ):
        if isinstance(garansi_bulan, bool) or not isinstance(garansi_bulan, int) or garansi_bulan < 0:
            raise ValidasiStokError("Garansi harus bilangan bulat >= 0.")
        self.garansi_bulan = garansi_bulan
        super().__init__(
            kode=kode,
            nama=nama,
            harga=harga,
            jumlah_stok=jumlah_stok,
            batas_menipis=3,
        )

    def info_tambahan(self) -> str:
        return f"Elektronik - Garansi {self.garansi_bulan} bulan"


class StokBarangHabisPakai(StokBarang):
    """Turunan StokBarang untuk barang habis pakai (ada tanggal kedaluwarsa)."""

    def __init__(
        self,
        kode: str,
        nama: str,
        harga: float,
        jumlah_stok: int,
        exp_date: str,
    ):
        if not exp_date.strip():
            raise ValidasiStokError("Tanggal kedaluwarsa wajib diisi.")
        self.exp_date = exp_date.strip()
        super().__init__(
            kode=kode,
            nama=nama,
            harga=harga,
            jumlah_stok=jumlah_stok,
            batas_menipis=10,
        )

    def info_tambahan(self) -> str:
        return f"Habis pakai - Kedaluwarsa {self.exp_date}"


class DaftarStokBarang:
    """Mengelola kumpulan objek StokBarang menggunakan list dan dictionary."""

    def __init__(self):
        self.data_barang: list[StokBarang] = []
        self.riwayat_stok: list[dict] = []

    def tambah_barang(self, barang: StokBarang) -> None:
        for item in self.data_barang:
            if item.kode == barang.kode:
                raise ValidasiStokError(f"Kode barang '{barang.kode}' sudah ada.")
        self.data_barang.append(barang)

    def cari_barang(self, kode: str) -> StokBarang | None:
        kode_bersih = kode.strip().upper()
        for item in self.data_barang:
            if item.kode == kode_bersih:
                return item
        return None

    def ubah_stok(self, kode: str, aksi: str, jumlah: int) -> StokBarang:
        barang = self.cari_barang(kode)
        if barang is None:
            raise KeyError(f"Barang dengan kode '{kode.strip().upper()}' tidak ditemukan.")

        aksi_bersih = aksi.strip().lower()
        if aksi_bersih == "masuk":
            stok_baru = barang.tambah_stok(jumlah)
        elif aksi_bersih == "keluar":
            stok_baru = barang.kurangi_stok(jumlah)
        else:
            raise ValidasiStokError("Aksi harus 'masuk' atau 'keluar'.")

        self.riwayat_stok.append(
            {
                "kode": barang.kode,
                "nama": barang.nama,
                "aksi": aksi_bersih,
                "jumlah": jumlah,
                "sisa_stok": stok_baru,
            }
        )
        return barang