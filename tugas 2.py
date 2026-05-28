import math

class Transportasi:
    def __init__(self, nama: str, kecepatan_maks: float, efisiensi_bahan_bakar: float):
        self.nama = nama
        self.kecepatan_maks = kecepatan_maks
        self.efisiensi_bahan_bakar = efisiensi_bahan_bakar

    def __str__(self) -> str:
        return (f"Nama                  : {self.nama}\n"
                f"Kecepatan maksimal    : {self.kecepatan_maks} km/jam\n"
                f"Efisiensi BbM         : {self.efisiensi_bahan_bakar} km/liter")


class TransportasiDarat(Transportasi):
    def __init__(self, nama: str, kecepatan_maks: float, efisiensi_bahan_bakar: float,
                 biaya_tol: float, ada_ac: bool):
        super().__init__(nama, kecepatan_maks, efisiensi_bahan_bakar)
        self.biaya_tol = biaya_tol
        self.ada_ac = ada_ac

    def hitung_biaya(self, jarak: float) -> float:
        biaya_dasar = (jarak / self.efisiensi_bahan_bakar) * 5000 + self.biaya_tol
        if self.ada_ac:
            biaya_dasar += biaya_dasar * 0.10
        return biaya_dasar

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"Biaya tol             : Rp{self.biaya_tol:,.0f}\n"
                f"AC                    : {'Ada' if self.ada_ac else 'Tidak Ada'}")


class TransportasiLaut(Transportasi):
    def __init__(self, nama: str, kecepatan_maks: float, efisiensi_bahan_bakar: float,
                 jumlah_kru: int, kelas_kabin: str):
        super().__init__(nama, kecepatan_maks, efisiensi_bahan_bakar)
        self.jumlah_kru = jumlah_kru
        self.kelas_kabin = kelas_kabin

    def hitung_biaya(self, jarak: float) -> float:
        biaya_dasar = (jarak / self.efisiensi_bahan_bakar) * 3000
        biaya_dasar += self.jumlah_kru * 200_000

        if self.kelas_kabin == "bisnis":
            biaya_dasar += biaya_dasar * 0.20
        elif self.kelas_kabin == "mewah":
            biaya_dasar += biaya_dasar * 0.50

        return biaya_dasar

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"Jumlah kru            : {self.jumlah_kru} orang\n"
                f"Kelas kabin           : {self.kelas_kabin.capitalize()}")



bus        = TransportasiDarat("Bus",       100, 8,  50_000, True)
jeep       = TransportasiDarat("Jeep",      140, 12, 30_000, False)
kapal_pesiar = TransportasiLaut("Kapal Pesiar", 40, 5, 20, "mewah")

daftar_kendaraan = [bus, jeep, kapal_pesiar]
jarak_tempuh = 200

print("========== SIMULASI SISTEM TRANSPORTASI ==========")

for kendaraan in daftar_kendaraan:
    total_biaya = kendaraan.hitung_biaya(jarak_tempuh)
    print("\n" + "─" * 44)
    print(kendaraan)
    print(f"Jarak tempuh          : {jarak_tempuh} km")
    print(f"Total biaya prjalanan: Rp{total_biaya:,.0f}")

print("\n" + "─" * 44)