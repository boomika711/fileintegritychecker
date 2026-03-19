import hashlib

def calculate_hash(file_path):
    hash_obj = hashlib.sha256()

    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(4096):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()
    except FileNotFoundError:
        return None

file_path = input("Enter file path: ")

original_hash = calculate_hash(file_path)

if original_hash:
    print("Original Hash:", original_hash)

    input("Make changes to file and press Enter to recheck...")

    new_hash = calculate_hash(file_path)

    print("New Hash:", new_hash)

    if original_hash == new_hash:
        print("File NOT changed")
    else:
        print("File has been modified!")
else:
    print("File not found")