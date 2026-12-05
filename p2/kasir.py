# kasir.py
# tugas 1: kasir dengan diskon yang diketik pengguna dalam persen

# input
nama = input("nama barang:")
harga = int(input("harga satuan:"))
jumlah = int(input("jumlah beli:"))
persen = float(input("Diskon (&):"))

# proses 
total = harga * jumlah
diskon = total * persen/100
bayar = total - diskon

# output 
printf(f"{nama} x{jumlah}")
printf(f"total  : Rp{total:,.0f}")
printf(f"diskon : Rp{total:,.0f}")
printf(f"bayar  : Rp{total:,.0f}")
