dataInt = 10
dataFloat = 3.14
dataString = "Tugas bapak Arifin"

contoh_list = ['Tugas produktif,', 'Tugas AI,', 'Tugas UI/UX']

list_belanja = ['beras', 'minyak', 'telur']
list_belanja.append({'gula', 'kopi'})

dictionary_belanja = {
    'beras': 12000,
    'minyak': 17000,
    'telur': 24000,
    'gula': 15000,
    'kopi': 20.000
}

dictlist_belanja = ['beras', 'minyak', 'telur', 'gula', 'kopi']

harga_belanja = [dictionary_belanja[x] for x in dictlist_belanja]
harga_belanja
total_belanja = sum(harga_belanja)




print("Tugas Praktikum Dasar Python")
print(" ")
print("1. Variabel dan Tipe Data")
print(dataInt, type(dataInt))
print(dataFloat, type(dataFloat))
print(dataString, type(dataString))
print(contoh_list, type(contoh_list))
print(" ")
print("2. List dan manipulasi")
print(list_belanja)
print(" ")
print("3. Dictionary")
print(dictionary_belanja)
print("Jumlah total harga belanjaan adalah: ", total_belanja)
print("Jumlah total barang yang dibeli adalah: ", len(dictionary_belanja))
print(" ")
print("4. Fungsi")
def luas_keliling(panjang, lebar):
    luas = panjang * lebar
    keliling = 2*(panjang + lebar)

    print("Luas persegi panjang adalah:", luas)
    print("Luas persegi panjang adalah:", keliling)

    return luas, keliling

luas_keliling(8,16)
print(" ")
print("5. Percabangan")
umur = 50

if umur <= 13:
    print("Umur ", umur, " tergolong ke kategori Anak-anak")
elif umur <= 24:
    print("Umur ", umur, " tergolong ke kategori Remaja")
elif umur <= 49:
    print("Umur ", umur, " tergolong ke kategori Dewasa")
elif umur >= 50:
    print("Umur ", umur, " tergolong ke kategori Lansia")
    