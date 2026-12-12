hash_table = [[] for _ in range(10)]
print (hash_table)
def hash_function(key):
    return key % 10

# Menyimpan data
def insert(key, value):
    index = hash_function(key)

    for i, (existing_key, _) in enumerate(hash_table[index]):
        if existing_key == key:
            hash_table[index][i] = (key, value)
            return

    hash_table[index].append((key, value))


# Mencari data
def search(key):
    index = hash_function(key)

    for existing_key, value in hash_table[index]:
        if existing_key == key:
            return value

    return "Data tidak ditemukan"


insert(101, "Andi")
insert(111, "Budi")
insert(121, "Citra")

print(hash_table[1])
print(search(111))