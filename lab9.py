import hashlib

def compute_hash(filename):
    """Вычисляет хеш содержимого файла."""
    hasher = hashlib.md5()
    with open(filename, 'rb') as f:
        hasher.update(f.read())
    return hasher.hexdigest()

def find_duplicates(file_list):
    """Находит дубликаты файлов по хешу содержимого."""
    hashes = {}
    duplicates = []
    
    for file_path in file_list:
        file_hash = compute_hash(file_path)
        
        if file_hash in hashes:
            duplicates.append(file_path)
        else:
            hashes[file_hash] = file_path
    
    return duplicates

if __name__ == "__main__":
    # Пример использования
    file_list = ["file1.txt", "file2.txt", "file3.txt", "file4.txt"]
    
    duplicates = find_duplicates(file_list)
    
    print(f"Найдено дубликатов: {len(duplicates)}")
    for dup in duplicates:
        print(f"- {dup}")
