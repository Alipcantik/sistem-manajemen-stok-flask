class StokBarang:
    def __init__(
        self,
        kode,
        nama,
        harga,
        jumlah_stok,
        batas_menipis=5,
        jenis="standar",
        info_tambahan="Barang stok standar",
    ):
        self.kode = kode
        self.nama = nama
        self.harga = float(harga)
        self.jumlah_stok = int(jumlah_stok)
        self.batas_menipis = int(batas_menipis)
        self.jenis = jenis
        self.info_tambahan = info_tambahan

    def status_stok(self):
        if self.jumlah_stok <= 0:
            return "HABIS"
        if self.jumlah_stok <= self.batas_menipis:
            return "MENIPIS"
        return "AMAN"

    def to_dict(self):
        return {
            "kode": self.kode,
            "nama": self.nama,
            "jenis": self.jenis,
            "jenis_class": self.__class__.__name__,
            "harga": self.harga,
            "jumlah_stok": self.jumlah_stok,
            "batas_menipis": self.batas_menipis,
            "status_stok": self.status_stok(),
            "info_tambahan": self.info_tambahan,
        }


class StokBarangElektronik(StokBarang):
    def __init__(
        self,
        kode,
        nama,
        harga,
        jumlah_stok,
        batas_menipis=3,
        info_tambahan="Elektronik - Garansi 12 bulan",
    ):
        super().__init__(
            kode,
            nama,
            harga,
            jumlah_stok,
            batas_menipis=batas_menipis,
            jenis="elektronik",
            info_tambahan=info_tambahan,
        )


class StokBarangHabisPakai(StokBarang):
    def __init__(
        self,
        kode,
        nama,
        harga,
        jumlah_stok,
        batas_menipis=10,
        info_tambahan="Habis pakai",
    ):
        super().__init__(
            kode,
            nama,
            harga,
            jumlah_stok,
            batas_menipis=batas_menipis,
            jenis="habis_pakai",
            info_tambahan=info_tambahan,
        )


def buat_model_barang(data):
    jenis = (data.get("jenis") or "standar").strip().lower()
    kode = str(data["kode"]).strip()
    nama = str(data["nama"]).strip()
    harga = data["harga"]
    jumlah_stok = data["jumlah_stok"]
    info = data.get("info_tambahan")

    if jenis == "elektronik":
        return StokBarangElektronik(
            kode,
            nama,
            harga,
            jumlah_stok,
            info_tambahan=info or "Elektronik - Garansi 12 bulan",
        )
    if jenis in ("habis_pakai", "habispakai"):
        return StokBarangHabisPakai(
            kode,
            nama,
            harga,
            jumlah_stok,
            info_tambahan=info or "Habis pakai",
        )
    return StokBarang(
        kode,
        nama,
        harga,
        jumlah_stok,
        info_tambahan=info or "Barang stok standar",
    )