from itertools import permutations
 
def hitung_jarak_total(rute, matriks_jarak):
    total = 0
    for i in range(len(rute) - 1):
        total += matriks_jarak[rute[i]][rute[i + 1]]
    total += matriks_jarak[rute[-1]][rute[0]]
    return total
 
 
def tsp_brute_force(matriks_jarak, nama_kota):
    n = len(matriks_jarak)
    kota_list = list(range(n))
    rute_terbaik = None
    jarak_terbaik = float('inf')
 
    print("\n" + "=" * 55)
    print("  PROSES PENCARIAN SEMUA RUTE (BRUTE FORCE)")
    print("=" * 55)
 
    semua_permutasi = permutations(kota_list[1:])
    nomor = 1
 
    for perm in semua_permutasi:
        rute = [0] + list(perm)
        jarak = hitung_jarak_total(rute, matriks_jarak)
        nama_rute = " -> ".join([nama_kota[k] for k in rute]) + " -> " + nama_kota[0]
        print(f"  Rute {nomor:2d}: {nama_rute}")
        print(f"          Jarak Total = {jarak}")
        nomor += 1
 
        if jarak < jarak_terbaik:
            jarak_terbaik = jarak
            rute_terbaik = rute
 
    return rute_terbaik, jarak_terbaik
 
 
def input_jumlah_kota():
    while True:
        try:
            n = int(input("\nMasukkan jumlah kota (minimal 3): "))
            if n < 3:
                print("  [!] Jumlah kota minimal 3. Coba lagi.")
            else:
                return n
        except ValueError:
            print("  [!] Input tidak valid. Masukkan bilangan bulat.")
 
 
def input_nama_kota(n):
    print()
    nama_kota = []
    for i in range(n):
        nama = input(f"  Masukkan nama kota ke-{i + 1}: ")
        nama_kota.append(nama)
    return nama_kota
 
 
def input_matriks_jarak(n, nama_kota):
    print("\n  Masukkan jarak antar kota (angka bulat positif).\n")
    matriks_jarak = []
    for i in range(n):
        baris = []
        for j in range(n):
            if i == j:
                baris.append(0)
            else:
                while True:
                    try:
                        jarak = int(input(f"  Jarak dari {nama_kota[i]} ke {nama_kota[j]}: "))
                        if jarak < 0:
                            print("  [!] Jarak tidak boleh negatif.")
                        else:
                            baris.append(jarak)
                            break
                    except ValueError:
                        print("  [!] Input tidak valid. Masukkan bilangan bulat.")
        matriks_jarak.append(baris)
    return matriks_jarak
 
 
def tampilkan_matriks(matriks_jarak, nama_kota):
    n = len(nama_kota)
    print("\n" + "=" * 55)
    print("  MATRIKS JARAK ANTAR KOTA")
    print("=" * 55)
    header = "        " + "  ".join(f"{nama_kota[j]:>8}" for j in range(n))
    print(header)
    for i in range(n):
        baris_str = f"  {nama_kota[i]:>6}: " + "  ".join(
            f"{matriks_jarak[i][j]:>8}" for j in range(n)
        )
        print(baris_str)
 
 
def main():
    print("=" * 55)
    print("  BRUTE FORCE - TRAVELLING SALESMAN PROBLEM (TSP)")
    print("=" * 55)
    print("  Nama  : Triyoga Setya Ramadhan")
    print("  NIM   : 24533863")
    print("=" * 55)
 
    n = input_jumlah_kota()
    nama_kota = input_nama_kota(n)
    matriks_jarak = input_matriks_jarak(n, nama_kota)
 
    tampilkan_matriks(matriks_jarak, nama_kota)
 
    rute_terbaik, jarak_terbaik = tsp_brute_force(matriks_jarak, nama_kota)
 
    print("\n" + "=" * 55)
    print("  HASIL RUTE TERBAIK")
    print("=" * 55)
    rute_str = " -> ".join([nama_kota[k] for k in rute_terbaik]) + " -> " + nama_kota[0]
    print(f"  Rute Terbaik : {rute_str}")
    print(f"  Jarak Total  : {jarak_terbaik}")
    print("=" * 55)
    print("\n  Program selesai. Terima kasih!")
    print(f"  Nama  : Triyoga Setya Ramadhan | NIM: 24533863")
    print("=" * 55)
 
 
if __name__ == "__main__":
    main()