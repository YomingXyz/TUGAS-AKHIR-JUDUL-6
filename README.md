A. PROGRAM SISTEM PENCARIAN DATA MAHASISWA MENGGUNAKAN HASH TABLE (SEPARATE CHAINING)

B. Deskripsi Singkat

Program ini berfungsi sebagai sistem penyimpanan dan pencarian data mahasiswa berdasarkan Nomor Induk Mahasiswa (NIM). Program ini memanfaatkan struktur data Hash Table dengan metode penyelesaian bentrok (*collision*) berupa *Separate Chaining*. Prinsip kerjanya mirip seperti rak atau laci penyimpanan bernomor; jika ada beberapa data NIM yang hasil perhitungannya menunjuk ke laci yang sama, data tersebut tidak akan ditolak, melainkan dirangkai memanjang ke belakang di dalam laci tersebut menggunakan struktur *Linked List*.

Program ini dilengkapi dengan fitur utama yaitu insert (untuk menambah data mahasiswa baru atau memperbarui nama jika NIM sudah ada), search (untuk mencari detail mahasiswa secara spesifik), remove_key (untuk menghapus data mahasiswa tertentu dari sistem), dan display (untuk memvisualisasikan keseluruhan isi laci beserta rantai datanya).

C. Source Code
<img width="368" height="472" alt="Cuplikan layar 2026-06-08 211742" src="https://github.com/user-attachments/assets/ca7ad943-75a4-4b5c-b921-4f72c83ee40f" />
<img width="493" height="469" alt="Cuplikan layar 2026-06-08 211755" src="https://github.com/user-attachments/assets/41d7d6c5-8713-4caf-af2a-a47513b49c04" />
<img width="365" height="386" alt="Cuplikan layar 2026-06-08 211803" src="https://github.com/user-attachments/assets/576f210c-a88d-4b89-a050-7643ee67b65b" />

* membuat class Node: sebagai cetak biru untuk membuat kotak penyimpan data yang memuat NIM dan Nama
* membuat fungsi inisialisasi def **init**(self, key, value): yang pertama kali jalan saat Node baru dibuat
* menyimpan nilai NIM ke dalam self.key dan Nama ke dalam self.value
* menyiapkan penunjuk ke data berikutnya (cabang rantai) dengan self.next = None yang awalnya kosong
* membuat class HashMapSeparateChaining: sebagai kerangka utama untuk struktur Hash Table
* membuat fungsi inisialisasi awal tabel def **init**(self, size=10): untuk menyiapkan rak/laci kosong sebanyak ukuran yang ditentukan (dalam hal ini 10 laci)
* membuat fungsi penentu laci def hash_function(self, key): menggunakan operasi modulus `(key % self.SIZE)` agar letak data diproses secara matematis sesuai kapasitas laci
* membuat fungsi tambah data def insert(self, key, value):
* menentukan indeks laci tujuan dengan memanggil fungsi hash_function(key)
* menggunakan perulangan while current is not None: untuk menelusuri isi laci dan mengecek apakah NIM tersebut sudah ada
* jika NIM sudah ada (if current.key == key:), maka cukup perbarui namanya dengan current.value = value lalu berhenti (return)
* jika belum ada, buat node baru (new_node = Node(key, value)) dan sisipkan di posisi paling depan laci (head) dengan new_node.next = self.table[index]
* membuat fungsi pencarian inti def search(self, key):
* melompat langsung ke laci sesuai hasil hash, lalu menelusuri rantai data menggunakan perulangan while
* mengembalikan data node tersebut jika NIM cocok (if current.key == key:), atau mengembalikan None jika sampai ujung rantai tetap tidak ditemukan
* membuat fungsi hapus data def remove_key(self, key):
* mencari letak data seperti fungsi search, namun sambil mengingat node sebelumnya di dalam variabel prev
* jika data yang mau dihapus berada di paling depan (if prev is None:), langsung pindahkan kepala laci ke data urutan kedua
* jika letak datanya di tengah atau belakang rantai, lewati node tersebut dengan menyambungkan prev.next = current.next, lalu kembalikan nilai True
* membuat fungsi tampilkan layar def display(self):
* melakukan perulangan for untuk mencetak visualisasi setiap laci dari awal sampai akhir, dan menampilkan panah `->` untuk memperlihatkan ikatan *Linked List*-nya
* membuat fungsi utama simulasi def main():
* membuat objek hash table baru dengan sistem_kampus = HashMapSeparateChaining(size=10)
* memasukkan data simulasi (NIM 101, 111, 121, dan 105) menggunakan sistem_kampus.insert
* mencetak keseluruhan isi laci penyimpanan dengan memanggil sistem_kampus.display()
* memanggil fungsi search untuk menguji pencarian data NIM 111 dan mencetak hasilnya dengan percabangan if-else
* memanggil fungsi remove_key untuk menghapus NIM 111, kemudian mencetak kembali isi laci untuk membuktikan rantai data telah diperbarui
* memastikan program langsung dieksekusi otomatis jika dijalankan dari terminal menggunakan if **name** == "**main**": main()

D. Output Program
<img width="374" height="396" alt="Cuplikan layar 2026-06-08 211824" src="https://github.com/user-attachments/assets/bb79e9d3-c66f-44ef-9660-66e921575384" />

Penjelasan Output:
Saat program dijalankan, program akan langsung menampilkan visualisasi "Laci Penyimpanan Data Mahasiswa". Terlihat bahwa data NIM 101 (Andi), 111 (Budi), dan 121 (Citra) secara berurutan menempati Laci 1 karena hasil *hash*-nya berujung pada angka yang sama (kolisi). Data tersebut tidak error, melainkan sukses dirangkai menyamping seperti rantai memanjang: [121 : Citra] -> [111 : Budi] -> [101 : Andi] -> NULL akibat proses *insert* yang diselipkan di bagian depan. Sementara itu, NIM 105 (Dewi) masuk dengan aman ke Laci 5.

Selanjutnya, program mensimulasikan proses pencarian terhadap NIM 111. Program sukses merespons dengan tulisan "Data ditemukan: Budi", membuktikan bahwa sistem bisa menelusuri tumpukan *Linked List* dengan baik. Setelah itu, program menguji penghapusan untuk NIM 111. Ketika isi laci ditampilkan kembali untuk kedua kalinya, rantai di Laci 1 berubah menjadi [121 : Citra] -> [101 : Andi] -> NULL. Data Budi berhasil dibuang tanpa merusak atau memutus ikatan data milik Citra dan Andi yang berada di dalam satu laci yang sama.

E. Link YouTube:
https://youtu.be/eFc-l7MaC10?si=6amiMmlHxdSj6csF
