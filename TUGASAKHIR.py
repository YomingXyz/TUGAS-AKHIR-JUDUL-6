class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class HashMapSeparateChaining:
    def __init__(self, size=10):
        self.SIZE = size
        self.table = [None] * self.SIZE

    def hash_function(self, key):
        return (key % self.SIZE + self.SIZE) % self.SIZE

    def insert(self, key, value):
        index = self.hash_function(key)
        current = self.table[index]
        
        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next
            
        new_node = Node(key, value)
        new_node.next = self.table[index]
        self.table[index] = new_node

    def search(self, key):
        index = self.hash_function(key)
        current = self.table[index]
        while current is not None:
            if current.key == key:
                return current
            current = current.next
        return None

    def remove_key(self, key):
        index = self.hash_function(key)
        current = self.table[index]
        prev = None
        while current is not None:
            if current.key == key:
                if prev is None:
                    self.table[index] = current.next
                else:
                    prev.next = current.next
                return True
            prev = current
            current = current.next
        return False

    def display(self):
        print("\nLaci Penyimpanan Data Mahasiswa (Hash Table)")
        for i in range(self.SIZE):
            print(f"Laci {i}: ", end="")
            current = self.table[i]
            if current is None:
                print("KOSONG")
            else:
                while current is not None:
                    print(f"[{current.key} : {current.value}] -> ", end="")
                    current = current.next
                print("NULL")

def main():
    sistem_kampus = HashMapSeparateChaining(size=10)
    sistem_kampus.insert(101, "Andi")
    sistem_kampus.insert(111, "Budi")
    sistem_kampus.insert(121, "Citra")
    sistem_kampus.insert(105, "Dewi") 

    sistem_kampus.display()

    nim_cari = 111
    print(f"\n[Mencari NIM {nim_cari}]")
    hasil = sistem_kampus.search(nim_cari)
    if hasil is not None:
        print(f"✅ Data ditemukan: {hasil.value}")
    else:
        print("❌ Data tidak ditemukan.")

    nim_hapus = 111
    print(f"\n[Menghapus NIM {nim_hapus}]")
    sistem_kampus.remove_key(nim_hapus)
    
    sistem_kampus.display()


if __name__ == "__main__":
    main()
