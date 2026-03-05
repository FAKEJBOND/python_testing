import os

folder = r"C:\Users\cjdj_\Desktop\psp 2000\PSP uploaded photos"

files = os.listdir(folder)

for count, filename in enumerate(files):
    old_path = os.path.join(folder, filename)
    new_name = f"PSPimage_{count}.jpg"
    new_path = os.path.join(folder, new_name)

    os.rename(old_path, new_path)
    