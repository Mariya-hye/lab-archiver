import tarfile
import bz2
import lzma  # Используем lzma как стандартную замену для высокоэффективного сжатия
import argparse
import os
import sys

def compress(source, output):
    # Если директория — упаковываем в tar
    if os.path.isdir(source):
        temp_tar = source + ".tar"
        with tarfile.open(temp_tar, "w") as tar:
            tar.add(source, arcname=os.path.basename(source))
        source = temp_tar
        is_temp = True
    else:
        is_temp = False

    with open(source, 'rb') as f_in:
        data = f_in.read()
        
    if output.endswith('.bz2'):
        with bz2.open(output, 'wb') as f_out:
            f_out.write(data)
    elif output.endswith('.zst') or output.endswith('.xz'):
        # Используем lzma (стандартная библиотека)
        with lzma.open(output, 'wb', format=lzma.FORMAT_XZ) as f_out:
            f_out.write(data)
    else:
        print("Ошибка: поддерживаются только расширения .bz2 и .zst (через lzma)")
        return

    if is_temp: os.remove(source)
    print(f"Файл {output} успешно создан.")

def decompress(source, output):
    if source.endswith('.bz2'):
        with bz2.open(source, 'rb') as f_in:
            data = f_in.read()
    elif source.endswith('.zst') or source.endswith('.xz'):
        with lzma.open(source, 'rb') as f_in:
            data = f_in.read()
    
    with open(output, 'wb') as f_out:
        f_out.write(data)
    print(f"Распаковка завершена: {output}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Консольный архиватор (только стандартные библиотеки)")
    parser.add_argument("action", choices=["compress", "decompress"], help="Действие")
    parser.add_argument("source", help="Исходный файл или папка")
    parser.add_argument("output", help="Целевой файл архива")
    
    args = parser.parse_args()
    
    if args.action == "compress":
        compress(args.source, args.output)
    else:
        decompress(args.source, args.output)