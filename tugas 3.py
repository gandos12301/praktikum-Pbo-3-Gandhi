class Person:
    def __init__(self, nama: str, umur: int):
        self.nama = nama
        self.umur = umur

    def __str__(self) -> str:
        return (f"Nama          : {self.nama}\n"
                f"Umur          : {self.umur} tahun")


class Employee(Person):
    def __init__(self, nama: str, umur: int, id_karyawan: str, gaji_dasar: float):
        super().__init__(nama, umur)
        self.id_karyawan = id_karyawan
        self.gaji_dasar = gaji_dasar

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"ID Karyawan   : {self.id_karyawan}\n"
                f"Gaji Dasar    : Rp{self.gaji_dasar:,.0f}")


class Manager(Employee):
    def __init__(self, nama: str, umur: int, id_karyawan: str,
                 gaji_dasar: float, tunjangan: float, departemen: str):
        super().__init__(nama, umur, id_karyawan, gaji_dasar)
        self.tunjangan = tunjangan
        self.departemen = departemen

    def total_salary(self) -> float:
        return self.gaji_dasar + self.tunjangan

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"Departemen    : {self.departemen}\n"
                f"Tunjangan     : Rp{self.tunjangan:,.0f}")


class Engineer(Employee):
    def __init__(self, nama: str, umur: int, id_karyawan: str,
                 gaji_dasar: float, bidang_kerja: str):
        super().__init__(nama, umur, id_karyawan, gaji_dasar)
        self.bidang_kerja = bidang_kerja

    def total_salary(self) -> float:
        return self.gaji_dasar

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"Bidang Kerja  : {self.bidang_kerja}")


class SoftwareEngineer(Engineer):
    BONUS = {"junior": 0, "middle": 2_500_000, "senior": 5_000_000}

    def __init__(self, nama: str, umur: int, id_karyawan: str,
                 gaji_dasar: float, bidang_kerja: str, level: str):
        super().__init__(nama, umur, id_karyawan, gaji_dasar, bidang_kerja)
        self.level = level

    def total_salary(self) -> float:
        return self.gaji_dasar + self.BONUS[self.level]

    def __str__(self) -> str:
        return (f"{super().__str__()}\n"
                f"Level         : {self.level.capitalize()}")



manajer = Manager(
    nama="Dadang", umur=40,
    id_karyawan="DADANG-001", gaji_dasar=8_000_000,
    tunjangan=3_000_000, departemen="IT"
)

software_engineer = SoftwareEngineer(
    nama= "Dono", umur=28,
    id_karyawan="DONO-123", gaji_dasar=9_000_000,
    bidang_kerja="Backend Development", level="senior"
)

for jabatan, karyawan in [("MANAGER", manajer), ("SOFTWARE ENGINEER", software_engineer)]:
    print("─" * 44)
    print(f"  {jabatan}")
    print("─" * 44)
    print(karyawan)
    print(f"Total Gaji    : Rp{karyawan.total_salary():,.0f}")

print("─" * 44)