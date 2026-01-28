import os
import time
import random
import chardet
import hashlib
import numpy as np
from PIL import Image

MAX_LEN = 16777215
PIX_ON_LEN = 24
EXTENSION_LEN = 80  # bit


# Функция для чтения файла с автоматическим определением кодировки
def auto_encoding(raw_data):
    result = chardet.detect(raw_data)
    return result['encoding'] if result['encoding'] else 'utf-8'


# Функция генерирует ключ на основе onePassword
def generate_key(seed, length):
    rng = np.random.default_rng(seed)  # Создаем новый генератор случайных чисел на основе seed
    return rng.integers(0, 2, size=length).tolist()


# Функция записывает бинарное сообщение в изображение с паролем.
def password_encrypt_message_in_image(pix, bin_message, encrptDlg):
    onePassword, twoPassword = encrptDlg.password_input.text().split()

    start_time = time.time()

    hash_object = hashlib.sha256((onePassword + twoPassword).encode())  # т.к np.random.seed() принимает только числа.
    hash_hex = hash_object.hexdigest()  # Получаем хеш в виде 64-символьной строки (256 бит)

    # Используем первые 32 символов хеша для генерации XOR
    seed_XOR = int(hash_hex[:32], 16)

    # Используем вторые 32 символов хеша для генерации случайных позиций
    seed_Pos = int(hash_hex[32:], 16)

    print(seed_XOR, seed_Pos)

    h, w, c = pix.shape  # Получает высоту, ширину и количество цветовых каналов изображения
    pix_flat = pix.flatten()  # Превращает 3D-массив (высота, ширина, каналы) в одномерный для удобной работы с пикселями

    # Шифрование с использованием XOR с ключом и изменение четности битов
    key = generate_key(seed_XOR, len(bin_message) - PIX_ON_LEN - EXTENSION_LEN)
    bin_message[PIX_ON_LEN + EXTENSION_LEN:] = bin_message[PIX_ON_LEN + EXTENSION_LEN:] ^ key

    # Получение случайных позиций для записи сообщения
    rng = np.random.default_rng(seed_Pos)
    random_positions = rng.permutation(len(pix_flat))[:len(bin_message)]

    # Изменение четности битов для случайных позиций
    pix_flat[random_positions] = (pix_flat[random_positions] & ~1) | bin_message

    # Восстанавливает изображение из одномерного массива обратно в форму (высота, ширина, с канала)
    pix = pix_flat.reshape((h, w, c))

    end_time = time.time()

    im = Image.fromarray(pix)
    im.save(encrptDlg.SaveFileName)

    print(f"--- Encryption time: {end_time - start_time:.6f} seconds ---")


# Функция записывает бинарное сообщение в изображение.
def encrypt_message_in_image(pix, bin_message, encrptDlg):
    start_time = time.time()
    h, w, c = pix.shape  # Получает высоту, ширину и количество цветовых каналов изображения
    pix_flat = pix.flatten()  # Превращает 3D-массив (высота, ширина, каналы) в одномерный для удобной работы с пикселями

    # Изменение четности битов для скрытия сообщения: меняет младший бит каждого пикселя на бит из сообщения

    pix_flat[:len(bin_message)] = (pix_flat[:len(bin_message)] & ~1) | bin_message
    # Восстанавливает изображение из одномерного массива обратно в форму (высота, ширина, с канала)
    pix = pix_flat.reshape((h, w, c))

    end_time = time.time()

    im = Image.fromarray(pix)  # Создает изображение из массива пикселей
    im.save(encrptDlg.SaveFileName)

    print(f"--- Encryption time: {end_time - start_time:.6f} seconds ---")


def randomImage(bin_message):
    ran_len = len(bin_message) // 3 + PIX_ON_LEN + EXTENSION_LEN

    files = os.listdir(os.getcwd())
    image_extensions = ('.png', '.jpg', '.jpeg', '.bmp')
    image_files = [file for file in files if file.lower().endswith(image_extensions)]
    images = []
    for im in image_files:
        image = Image.open(im)
        x, y = image.size
        image.close()
        if x * y > ran_len:
            images.append(im)
    if False and random.randint(0, 1) and len(images) != 0:
        result = Image.open(random.choice(images))
    else:
        x = random.randint(round(ran_len ** 0.5) + 1, round(ran_len ** 0.5) * 2)
        y = random.randint(round(ran_len ** 0.5) + 1, round(ran_len ** 0.5) * 2)
        if 1 or random.randint(0, 1):
            clr = np.random.randint(0, 255, size=3)
            result = Image.fromarray(np.full((x, y, 3), clr, dtype=np.uint8)).convert('RGB')
        else:
            result = Image.fromarray(np.random.randint(0, 256, (x, y, 3), dtype=np.uint8)).convert('RGB')
    return result


# Функция преобразования сообщения в бинарное
def encode_message_to_binary(encrptDlg):
    try:
        if encrptDlg.message_file_radio.isChecked():
            extension = encrptDlg.TextName.split('.')[-1]  # Расширение файла
            print(extension, encrptDlg.TextName.split('.'))
            if len(extension) > 10:
                return "Превышено допустимое количество символов для расширения."

            with open(encrptDlg.TextName, 'rb') as file:
                file_content = file.read()
                length = len(file_content)
                bin_message = ''.join(f'{byte:08b}' for byte in file_content)  # Переводим набор байт в биты

            extension = ''.join(map(lambda c: format(ord(c), '08b'), extension))
            # print(extension)
            bin_message = '0' * (80 - len(extension)) + extension + bin_message
        else:
            message = encrptDlg.text_input.toPlainText()
            length = len(message)
            extension = ''.join(map(lambda c: format(ord(c), '08b'), 'mytxt'))
            # print(extension)
            bin_message = '0' * (80 - len(extension)) + extension + ''.join(
                map(lambda c: format(ord(c), '021b'), message))
            # print(bin_message[:80])

        if encrptDlg.image_select_radio.isChecked():
            image = Image.open(encrptDlg.ImageName)
        else:
            image = randomImage(bin_message)

        pix = np.array(image, dtype=np.uint8)
        h, w, c = pix.shape  # Получает высоту, ширину и количество цветовых каналов изображения
        Maximum = h * w * c  # кол-во доступных бит

        if Maximum <= len(
                bin_message) + PIX_ON_LEN + EXTENSION_LEN:  # необходимо еще PIX_ON_LEN бит, чтобы записать размер сообщения
            return (
                f"Количество символов превышает доступный размер для кодировки, измените картинку или сократите текст. "
                f"\nДоступно: {Maximum // c} пикселей.\nИспользовали: {round((len(bin_message) + PIX_ON_LEN + EXTENSION_LEN) // c) + 1}")
        if length > MAX_LEN:
            return "Превышено допустимое количество символов."
        if len(bin_message) == 80:
            return "Вы ничего не ввели, попробуйте снова."

        print("...Процесс шифрования запущен...")

        # Добавляет в начало длину сообщения (PIX_ON_LEN бит, чтобы указать, сколько символов зашифровано)
        bin_message = format(length, f"0{PIX_ON_LEN}b") + bin_message
        # Преобразует строку в массив из 0 и 1 (тип uint8 для экономии памяти)
        bin_message = np.array([int(b) for b in bin_message], dtype=np.uint8)

        print(f"Длина текста: {length} символа.")
        print(f"Длина двоичного сообщения: {bin_message.size} символа.")
        if encrptDlg.password_checkbox.isChecked():
            password_encrypt_message_in_image(pix, bin_message, encrptDlg)
        else:
            encrypt_message_in_image(pix, bin_message, encrptDlg)

    except Exception:
        return "Неизвестная ошибка."


# Функция извлечения сообщения из изображения
def decode_message_from_image(ImageName):
    try:
        image = Image.open(ImageName)
        pix_flat = np.array(image, dtype=np.uint8).flatten()  # Преобразует изображение в одномерный массив

        start_time = time.time()

        # Декодирование длины сообщения: читает первые PIX_ON_LEN бит, чтобы узнать длину закодированного сообщения
        length = int(''.join(map(str, pix_flat[:PIX_ON_LEN] % 2)), 2)

        extension = ''.join(map(str, pix_flat[PIX_ON_LEN:PIX_ON_LEN + EXTENSION_LEN] % 2))
        extension = ''.join(
            [chr(int(extension[i:i + 8], 2)) for i in range(0, len(extension), 8) if '1' in extension[i:i + 8]])

        for e in extension:
            if not (e.isalnum() or e in "_ -."):
                return [False, f"Невозможно расшифровать.\nНеверное расширение файла: {extension}."]
        if extension == 'mytxt' and (len(pix_flat) <= length * 21 + PIX_ON_LEN + EXTENSION_LEN):
            return [False, "Невозможно расшифровать."]
        if extension != 'mytxt' and (len(pix_flat) <= length * 8 + PIX_ON_LEN + EXTENSION_LEN):
            return [False, "Невозможно расшифровать."]
        if length > MAX_LEN:
            return [False, "Невозможно расшифровать."]

        start = PIX_ON_LEN + EXTENSION_LEN
        if extension == 'mytxt':
            # Декодирование самого сообщения: читает из изображения (каждый бит символа находится в младших битах пикселей)
            bin_message = pix_flat[start:start + length * 21] % 2
            bin_message = ''.join(map(str, bin_message))  # Преобразуем массив битов в строку

            # Преобразует каждую группу из 21 бита обратно в символ и объединяем их в исходное сообщение
            message = ''.join(chr(int(bin_message[i:i + 21], 2)) for i in range(0, len(bin_message), 21))

            end_time = time.time()
            print(f"--- Decryption time: {end_time - start_time:.6f} seconds ---")
            return [True, message, extension]
        else:
            bin_message = pix_flat[start:start + length * 8] % 2
            bit_message = ''.join(map(str, bin_message))
            message = bytearray(int(bit_message[i:i + 8], 2) for i in range(0, len(bit_message), 8))
            return [True, message, extension]

    except Exception:
        return [False, "Невозможно расшировать."]


# Функция извлечения сообщения из изображения с паролем
def password_decode_message_from_image(ImageName, password):
    try:
        image = Image.open(ImageName)
        pix_flat = np.array(image, dtype=np.uint8).flatten()  # Преобразует изображение в одномерный массив

        onePassword, twoPassword = password.split()
        print(onePassword, twoPassword)

        start_time = time.time()

        hash_object = hashlib.sha256(
            (onePassword + twoPassword).encode())  # т.к np.random.seed() принимает только числа.
        hash_hex = hash_object.hexdigest()  # Получаем хеш в виде 64-символьной строки (256 бит)

        # Используем первые 32 символов хеша для генерации XOR
        seed_XOR = int(hash_hex[:32], 16)

        # Используем вторые 32 символов хеша для генерации случайных позиций
        seed_Pos = int(hash_hex[32:], 16)

        # Получение случайных позиций для восстановления сообщения
        rng = np.random.default_rng(seed_Pos)
        random_positions = rng.permutation(len(pix_flat))
        bin_length_exten = pix_flat[random_positions[:PIX_ON_LEN + EXTENSION_LEN]] % 2

        length = int(''.join((map(str, bin_length_exten[:PIX_ON_LEN]))), 2)

        extension = ''.join(map(str, bin_length_exten[PIX_ON_LEN:]))
        extension = ''.join(
            [chr(int(extension[i:i + 8], 2)) for i in range(0, len(extension), 8) if '1' in extension[i:i + 8]])

        for e in extension:
            if not (e.isalnum() or e in "_ -."):
                return [False, f"Невозможно расшифровать.\nНеверное расширение файла: {extension}."]
        if extension == 'mytxt' and (len(pix_flat) <= length * 21 + PIX_ON_LEN + EXTENSION_LEN):
            return [False, "Невозможно расшифровать: несоответствие длине контейнера."]
        if extension != 'mytxt' and (len(pix_flat) <= length * 8 + PIX_ON_LEN + EXTENSION_LEN):
            return [False, "Невозможно расшифровать: несоответствие длине контейнера."]
        if length > MAX_LEN:
            return [False, "Невозможно расшифровать: несоответствие длине."]

        if extension == 'mytxt':
            positions_Mess = random_positions[PIX_ON_LEN + EXTENSION_LEN: length * 21 + PIX_ON_LEN + EXTENSION_LEN]
            encrypted_message = pix_flat[positions_Mess] % 2

            key = generate_key(seed_XOR, length * 21)
            bin_message = encrypted_message ^ key

            bin_message = ''.join(map(str, bin_message))  # Преобразует массив битов в строку

            # Преобразует каждую группу из 21 бита обратно в символ и объединяем их в исходное сообщение
            message = ''.join(chr(int(bin_message[i:i + 21], 2)) for i in range(0, len(bin_message), 21))

            end_time = time.time()
            print(f"--- Decryption time: {end_time - start_time:.6f} seconds ---")
            return [True, message, extension]
        else:
            positions_Mess = random_positions[PIX_ON_LEN + EXTENSION_LEN: length * 8 + PIX_ON_LEN + EXTENSION_LEN]
            encrypted_message = pix_flat[positions_Mess] % 2

            key = generate_key(seed_XOR, length * 8)
            bit_message = encrypted_message ^ key

            bit_message = ''.join(map(str, bit_message))
            message = bytearray(int(bit_message[i:i + 8], 2) for i in range(0, len(bit_message), 8))
            return [True, message, extension]
    except Exception:
        return [False, "Невозможно расшировать."]
