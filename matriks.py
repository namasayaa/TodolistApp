# suhu = int(input('masukin suhunya berapa= '))

# if suhu < 10:
#     print('Sangat Dingin')
# elif suhu < 20:
#     print('Dingin')
# elif suhu < 30:
#     print('Sejuk')
# else:
#     print('Panas') 

# angka = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# hasil_genap = []
# for a in range(len(angka)):
#     if angka[a] % 2 == 0:
#         hasil_genap.append(angka[a])

# print(hasil_genap)


# nama_buah = ['Semangka','Apel','Pisang','Duku','Sirsak']

# terpanjang = []
# for i in range(len(nama_buah)):
#     if len(nama_buah[i]) > 5:
#         terpanjang.append(nama_buah[i])

# print(terpanjang)


matriks = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

result = []
for i in range(len(matriks)):

    result.append(matriks[i][0])

print(sum(result))
