# def mencari_luas_segitiga(alas, tinggi):
#     luas_segitiga = alas * tinggi / 2
#     return luas_segitiga

# nilai = mencari_luas_segitiga(10, 5)
# print(nilai)



# def adalah_genap(a):
#     if a % 2 == 0:
#         return True
#     else: 
#         return False
    
# nilai = adalah_genap(3)
# print(nilai)


# def nilai_terbesar(a, b, c):
#     if a >= b  and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c
    
# nilai = nilai_terbesar(10,7,5)
# print(nilai)


def harga_barang(harga,diskon):
    harga_diskon = harga - (harga * diskon/100)
    return harga_diskon

nilai = harga_barang(10000, 10)
print(nilai)