from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# Функция для извлечения младших значащих битов
def extract_lsb(image_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    img_arr = np.array(img)

    # Извлекаем младшие значащие биты для каждого канала
    lsb_r = img_arr[:, :, 0] & 1  # для канала R
    lsb_g = img_arr[:, :, 1] & 1  # для канала G
    lsb_b = img_arr[:, :, 2] & 1  # для канала B

    # Объединяем каналы для создания нового изображения
    lsb_img = (lsb_r * 255, lsb_g * 255, lsb_b * 255)
    combined_lsb = np.stack(lsb_img, axis=-1)

    return Image.fromarray(combined_lsb.astype('uint8'))

image_path = 'C:\\Users\\_I_\\Desktop\\Akimov_KW_DP\\Result\\Statistic\\Mix_Fox_4_enc.png'

lsb_image = extract_lsb(image_path)

plt.imshow(lsb_image)
plt.axis('off')


print((2**32) - 1, int('FFFFFFFF', 16))




"""#print(chr(int('01110100', 2)))
x = (80 - 40)* '0' + '0110110101111001011101000111100001110100'
#x = ''.join('0 1 1 0 1 1 0 1 0 1 1 1 1 0 0 1 0 1 1 1 0 1 0 0 0 1 1 1 1 0 0 0 0 1 1 1 0 1 0 0'.split())

s = "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 1 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 1 0 1 1 0 1 0 0 1 1 1 1 0 0 1 0 1 1 1 0 1 0 0 0 1 1 1 1 0 0 0 0 1 1 1 0 1 0 0"

s = ''.join(s.split())[24:]
print(len(s))
print(x == s)
print(x)
print(s)

print(x, len(x))
for i in range(0, len(s), 8):
    print(chr(int(s[i:i+8], 2)))


"""

"""1 2
 3
 ¶̐        ֎
2̖ 1̐
ö 9ࣵ  ࣢ ಊ  ⏰ ⏓ ⏾ ☕ ☔ シ ⏿ ⏿
🚄 🛳
🚂🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃🚃"""

"""
import numpy as np
print(len('00000000000000000000000000000000000000001101101011110010111010001111000011101000'))
from randimage import get_random_image, show_array
img_size = (128,128)
img = get_random_image(img_size)  #returns numpy array
pix = np.array(img, dtype=np.uint8)
show_array(pix) #shows the image
print(pix)"""
"""
x1 = [5113, 684, 2377, 3491, 4341, 5186, 933, 3038, 662, 1704, 4052, 1247, 3862, 5062, 24, 3633, 137, 1220, 3315, 5979, 417, 2272, 5904, 3480, 3341, 3031, 518, 4991, 4608, 5992, 62, 1859, 3780, 5136, 5118, 528, 5587, 2342, 3765, 1944, 4147, 4334, 101, 349, 6061, 5422, 1173, 1366, 4793, 2775, 3840, 2570, 2349, 1365, 5719, 5542, 1675, 4409, 1149, 605, 2614, 565, 2879, 2226, 3436, 4022, 3578, 3658, 1390, 5046, 3497, 2779, 177, 5985, 2406, 2176, 2110, 1472, 2368, 1348, 4267, 4778, 5273, 2972, 4951, 3544, 3376, 3646, 5522, 2521, 2153, 5909, 4316, 482, 1158, 1903, 982, 5884, 1276, 2789, 3216, 1038, 5537, 2683, 4830]
x2 = [5113, 684, 2377, 3491, 4341, 5186, 933, 3038, 662, 1704, 4052, 1247, 3862, 5062, 24, 3633, 137, 1220, 3315, 5979, 417, 2272, 5904, 3480, 3341, 3031, 518, 4991, 4608, 5992, 62, 1859, 3780, 5136, 5118, 528, 5587, 2342, 3765, 1944, 4147, 4334, 101, 349, 5422, 1173, 1366, 4793, 2775, 3840, 2570, 2349, 1365, 5719, 5542, 1675, 4409, 1149, 605, 2614, 565, 2879, 2226, 3436, 4022, 3578, 3658, 1390, 5046, 3497, 2779, 177, 5985, 2406, 2176, 2110, 1472, 2368, 1348, 4267, 4778, 5273, 2972, 4951, 3544, 3376, 3646, 5522, 2521, 2153, 5909, 4316, 482, 1158, 1903, 982, 5884, 1276, 2789, 3216, 1038, 5537, 2683, 4830]


import os
import time
import random
import chardet
import numpy as np
from PIL import Image
import string

def generate_password():  # Генерация пароля (например, случайный 8-значный пароль)
    length = 8
    letters = string.ascii_letters  # Все буквы (a-z, A-Z)
    digits = string.digits  # Цифры (0-9)
    symbols = string.punctuation  # Специальные символы (!@#$, и т.д.)
    all_characters = letters + digits + symbols
    # Генерирует пароль, выбирая случайные символы из всех доступных
    passwordOne = ''.join(random.choice(all_characters) for _ in range(length))
    passwordTwo = ''.join(random.choice(all_characters) for _ in range(length))
    password = passwordTwo
    return password
"""

"""k = 24
pas = generate_password()
random.seed(pas)
random_positions1 = random.sample(range(44*28*3), 1868)
print(random_positions1)
random.seed(pas)
random_positions2 = random.sample(range(44*28*3), 104)
print(random_positions2)
ar = []
for i in range(100):
    pas = generate_password()
    random.seed(pas)
    random_positions1 = random.sample(range(44 * 28 * 3), 1868)
    random.seed(pas)
    random_positions2 = random.sample(range(44 * 28 * 3), k)
    ar.append(random_positions1[:k] == random_positions2)

ar = np.array(ar)
print(ar)
print(all(ar))"""
"""
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


# Функция для извлечения младших значащих битов
def extract_lsb(image_path):
    # Открываем изображение
    img = Image.open(image_path)
    img = img.convert('RGB')  # Преобразуем в RGB, если не в RGB
    img_arr = np.array(img)  # Преобразуем в массив

    # Извлекаем младшие значащие биты для каждого канала
    lsb_r = img_arr[:, :, 0] & 1  # LSB для канала R
    lsb_g = img_arr[:, :, 1] & 1  # LSB для канала G
    lsb_b = img_arr[:, :, 2] & 1  # LSB для канала B

    # Объединяем каналы для создания нового изображения
    lsb_img = (lsb_r * 255, lsb_g * 255, lsb_b * 255)
    combined_lsb = np.stack(lsb_img, axis=-1)

    # Возвращаем новое изображение с LSB
    return Image.fromarray(combined_lsb.astype('uint8'))


# Функция для построения гистограммы распределения МЗБ
def plot_lsb_histogram(image_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    img_arr = np.array(img)

    # Извлекаем МЗБ для каждого канала
    lsb_r = img_arr[:, :, 0] & 1
    lsb_g = img_arr[:, :, 1] & 1
    lsb_b = img_arr[:, :, 2] & 1

    # Строим гистограммы распределения МЗБ для каждого канала
    plt.figure(figsize=(10, 6))

    plt.subplot(1, 3, 1)
    plt.hist(lsb_r.ravel(), bins=2, color='red', alpha=0.7)
    plt.title("LSB Red Channel")

    plt.subplot(1, 3, 2)
    plt.hist(lsb_g.ravel(), bins=2, color='green', alpha=0.7)
    plt.title("LSB Green Channel")

    plt.subplot(1, 3, 3)
    plt.hist(lsb_b.ravel(), bins=2, color='blue', alpha=0.7)
    plt.title("LSB Blue Channel")

    plt.tight_layout()
    plt.show()


# Функция для анализа частоты появления битов
def lsb_bit_frequency(image_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    img_arr = np.array(img)

    # Извлекаем МЗБ для каждого канала
    lsb_r = img_arr[:, :, 0] & 1
    lsb_g = img_arr[:, :, 1] & 1
    lsb_b = img_arr[:, :, 2] & 1

    # Анализ частоты появления нулей и единиц
    freq_r = np.sum(lsb_r == 1) / lsb_r.size
    freq_g = np.sum(lsb_g == 1) / lsb_g.size
    freq_b = np.sum(lsb_b == 1) / lsb_b.size

    print(f"Red channel LSB frequency (1s): {freq_r:.4f}")
    print(f"Green channel LSB frequency (1s): {freq_g:.4f}")
    print(f"Blue channel LSB frequency (1s): {freq_b:.4f}")


# Функция для расчета коэффициента избыточности МЗБ
def calculate_lsb_redundancy(image_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    img_arr = np.array(img)

    # Извлекаем МЗБ для каждого канала
    lsb_r = img_arr[:, :, 0] & 1
    lsb_g = img_arr[:, :, 1] & 1
    lsb_b = img_arr[:, :, 2] & 1

    # Рассчитываем коэффициент избыточности на основе распределения битов
    total_bits = lsb_r.size + lsb_g.size + lsb_b.size
    num_zeros = np.sum((lsb_r == 0)) + np.sum((lsb_g == 0)) + np.sum((lsb_b == 0))
    num_ones = total_bits - num_zeros

    redundancy = 1 - (min(num_zeros, num_ones) / total_bits)
    print(f"LSB Redundancy: {redundancy:.4f}")


# Путь к изображению
image_path = 'C:\\Users\\_I_\\Desktop\\Akimov_KW_DP\\Result\\Statistic\\Fox_4_enc.png'

# Визуализируем МЗБ
lsb_image = extract_lsb(image_path)

# Показываем результат
plt.imshow(lsb_image)
plt.axis('off')
plt.show()

# Гистограмма распределения МЗБ
plot_lsb_histogram(image_path)

# Анализ частоты появления битов
lsb_bit_frequency(image_path)

# Расчет коэффициента избыточности
calculate_lsb_redundancy(image_path)

# Путь к изображению
image_path = 'C:\\Users\\_I_\\Desktop\\Akimov_KW_DP\\Result\\Statistic\\Fox_4.png'


"""