import os
import shutil
import time
import hashlib

dictionary = {
    ".txt": "Text",
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "PDF"
}

def duplicate_check(destination_folder, file_hash):
    files = os.listdir(destination_folder)
    duplicate_found = False

    for file in files:
        path = os.path.join(destination_folder, file)

        try:
            current_hash = create_hash(path)
        except Exception as e:
            print(e)
            continue

        if file_hash == current_hash:
            duplicate_found = True
            break

    return duplicate_found


def create_hash(path):
    with open(path, "rb") as f:
        hash_object = hashlib.sha256()

        while True:
            chunk = f.read(4096)

            if not chunk:
                break

            hash_object.update(chunk)

    return hash_object.hexdigest()


def create_folder(destination_folder):
    os.makedirs(destination_folder, exist_ok=True)


source_folder = "C:/Users/Lacika/Desktop/elso proba projektek/teszt_mappa"
destination_root = "C:/Users/Lacika/Desktop/fajlok/"

while True:
    permission = True

    try:
        files = os.listdir(source_folder)
    except Exception as e:
        print(e)
        permission = False

    if permission:
        for file in files:
            src = os.path.join(source_folder, file)
            file_lower = file.lower()
            path = src

            try:
                file_hash = create_hash(path)
            except Exception as e:
                print(e)
                print()
                continue

            extension_found = False

            for rule in dictionary:
                if file_lower.endswith(rule):
                    folder_name = dictionary[rule]
                    destination_folder = os.path.join(destination_root + folder_name)
                    create_folder(destination_folder)
                    extension_found = True
                    break

            if extension_found == False:
                folder_name = "Other"
                destination_folder = destination_root + folder_name
                create_folder(destination_folder)

            duplicate = duplicate_check(destination_folder, file_hash)

            if duplicate:
                destination_folder = os.path.join(destination_root + "Duplicates")
                create_folder(destination_folder)

            dst = os.path.join(destination_folder, file)

            if os.path.isfile(src):
                try:
                    shutil.move(src, dst)
                except Exception as e:
                    print(e)
                    print()
                    continue

                print(f"Moved: {file}")

    print()

    folders = os.listdir(destination_root)

    for folder in folders:
        print(f"The '{folder}' folder contains {len(os.listdir(destination_root + folder))} files.")

    time.sleep(900)