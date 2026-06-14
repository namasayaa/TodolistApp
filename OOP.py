# class Motor:
#     def __init__(self, Warna, Jenis,Bensin, Kecepatan):
#         self.Warna = Warna
#         self.Jenis = Jenis
#         self.Bensin= Bensin
#         self.Kecepatan = Kecepatan
    
#     def tambah_kecepatan(self):
#         self.Kecepatan += 20



# Motor_1 = Motor('Merah', 'Ducatti', 'Pertamax', 200)


# # print(Motor_1.Bensin)
# # print(Motor_2.Bensin)

# # Motor.Bensin = 'Pertalite'

# print(f'warna : {Motor_1.Warna}')
# print(f'jenis : {Motor_1.Jenis}')
# print(f'Bensin : {Motor_1.Bensin}')
# print(f'kecepatan : {Motor_1.Kecepatan} km/jam' )

# print('\nSetelah tambah kecepatan')
# Motor_1.tambah_kecepatan()
# print(f'kecepatan : {Motor_1.Kecepatan} km/jam')
# # print(Motor_2)



class Vehicle:
    def __init__(self, merek, tahun, kecepatan):
        self.merek = merek
        self.tahun = tahun
        self.kecepatan = kecepatan
    def info(self):
        return f"{self.merek} keluaran tahun {self.tahun} dengan kecepatan {self.kecepatan} km/jam"

class Car(Vehicle):
    def tambah_kecepatan(self):
        self.kecepatan += 20

    def info(self):
        return f"Mobil {self.merek} keluaran tahun {self.tahun} sekarang melaju {self.kecepatan} km/jam"

myCar = Car('Toyota',2020,100)
print(myCar.info())

myCar.tambah_kecepatan()
print(myCar.info())