"""
6-DARS: REKURSIYA VA ALGORITMLAR
Mavzu: Rekursiv funksiyalar, qidiruv va saralash algoritmlari,
       vaqt murakkabligi haqida tushuncha

Vazifa: Turli klassik algoritmlarni rekursiya va iteratsiya orqali
amalga oshiruvchi va ularni solishtiruvchi dastur.
"""

import time
import random


def faktorial_rekursiv(n):
    """n! ni rekursiya orqali hisoblaydi"""
    if n < 0:
        raise ValueError("Manfiy sondan faktorial olib bo'lmaydi")
    if n in (0, 1):
        return 1
    return n * faktorial_rekursiv(n - 1)


def faktorial_iterativ(n):
    """n! ni oddiy sikl orqali hisoblaydi"""
    if n < 0:
        raise ValueError("Manfiy sondan faktorial olib bo'lmaydi")
    natija = 1
    for i in range(2, n + 1):
        natija *= i
    return natija


def fibonachi_rekursiv(n, xotira=None):
    """Fibonachchi sonini rekursiya + memoizatsiya bilan hisoblaydi"""
    if xotira is None:
        xotira = {}
    if n in xotira:
        return xotira[n]
    if n <= 1:
        return n
    natija = fibonachi_rekursiv(n - 1, xotira) + fibonachi_rekursiv(n - 2, xotira)
    xotira[n] = natija
    return natija


def fibonachi_ketma_ketlik(n):
    """Birinchi n ta Fibonachchi sonini ro'yxat qilib qaytaradi"""
    return [fibonachi_rekursiv(i) for i in range(n)]


def raqamlar_yigindisi(son):
    """Sonning raqamlari yig'indisini rekursiya orqali topadi"""
    son = abs(son)
    if son < 10:
        return son
    return son % 10 + raqamlar_yigindisi(son // 10)


def palindrom_tekshirish(matn):
    """Matn palindrom ekanligini rekursiya orqali tekshiradi"""
    matn = matn.lower().replace(" ", "")
    if len(matn) <= 1:
        return True
    if matn[0] != matn[-1]:
        return False
    return palindrom_tekshirish(matn[1:-1])


def binar_qidiruv(royxat, qidirilayotgan, past=0, yuqori=None):
    """Saralangan ro'yxatda elementni rekursiv binar qidiruv orqali topadi"""
    if yuqori is None:
        yuqori = len(royxat) - 1
    if past > yuqori:
        return -1
    orta = (past + yuqori) // 2
    if royxat[orta] == qidirilayotgan:
        return orta
    elif royxat[orta] < qidirilayotgan:
        return binar_qidiruv(royxat, qidirilayotgan, orta + 1, yuqori)
    else:
        return binar_qidiruv(royxat, qidirilayotgan, past, orta - 1)


def tanlov_saralash(royxat):
    """Selection sort algoritmi - eng kichigini topib joyiga qo'yish"""
    royxat = royxat.copy()
    n = len(royxat)
    for i in range(n):
        eng_kichik = i
        for j in range(i + 1, n):
            if royxat[j] < royxat[eng_kichik]:
                eng_kichik = j
        royxat[i], royxat[eng_kichik] = royxat[eng_kichik], royxat[i]
    return royxat


def tez_saralash(royxat):
    """Quick sort algoritmi - rekursiv bo'lib-bo'lib saralash"""
    if len(royxat) <= 1:
        return royxat
    pivot = royxat[len(royxat) // 2]
    chapdagilar = [x for x in royxat if x < pivot]
    tengdagilar = [x for x in royxat if x == pivot]
    ondagilar = [x for x in royxat if x > pivot]
    return tez_saralash(chapdagilar) + tengdagilar + tez_saralash(ondagilar)


def vaqtni_olchash(funksiya, *args):
    """Berilgan funksiyaning ishlash vaqtini o'lchaydi"""
    boshlanish = time.perf_counter()
    natija = funksiya(*args)
    tugash = time.perf_counter()
    return natija, (tugash - boshlanish) * 1000  # millisekundlarda


def sonlarni_kiritish(xabar):
    while True:
        try:
            return int(input(xabar))
        except ValueError:
            print("❌ Iltimos, faqat butun son kiriting.")


def menyuni_korsatish():
    print("\n========== REKURSIYA VA ALGORITMLAR ==========")
    print("1. Faktorial (rekursiv vs iterativ)")
    print("2. Fibonachchi ketma-ketligi")
    print("3. Raqamlar yig'indisi")
    print("4. Palindrom tekshirish")
    print("5. Binar qidiruv")
    print("6. Saralash algoritmlarini solishtirish")
    print("0. Chiqish")
    print("=================================================")


def asosiy():
    while True:
        menyuni_korsatish()
        tanlov = input("Tanlang (0-6): ").strip()

        if tanlov == "0":
            print("Dastur yakunlandi. Xayr!")
            break

        elif tanlov == "1":
            n = sonlarni_kiritish("Son kiriting: ")
            try:
                natija_r, vaqt_r = vaqtni_olchash(faktorial_rekursiv, n)
                natija_i, vaqt_i = vaqtni_olchash(faktorial_iterativ, n)
                print(f"Rekursiv: {n}! = {natija_r}  ({vaqt_r:.4f} ms)")
                print(f"Iterativ: {n}! = {natija_i}  ({vaqt_i:.4f} ms)")
            except ValueError as xato:
                print(f"❌ {xato}")

        elif tanlov == "2":
            n = sonlarni_kiritish("Nechta son kerak: ")
            if n <= 0:
                print("❌ Musbat son kiriting.")
                continue
            ketma_ket = fibonachi_ketma_ketlik(n)
            print(f"Fibonachchi ({n} ta): {ketma_ket}")

        elif tanlov == "3":
            son = sonlarni_kiritish("Son kiriting: ")
            print(f"'{son}' raqamlari yig'indisi: {raqamlar_yigindisi(son)}")

        elif tanlov == "4":
            matn = input("Matnni kiriting: ").strip()
            agar_palindrom = palindrom_tekshirish(matn)
            natija_matni = "Ha, bu palindrom! ✅" if agar_palindrom else "Yo'q, bu palindrom emas ❌"
            print(natija_matni)

        elif tanlov == "5":
            hajm = sonlarni_kiritish("Ro'yxat hajmini kiriting: ")
            royxat = sorted(random.sample(range(1, hajm * 3), hajm))
            print(f"Yaratilgan saralangan ro'yxat: {royxat}")
            qidirilayotgan = sonlarni_kiritish("Qaysi sonni qidiramiz: ")
            joyi = binar_qidiruv(royxat, qidirilayotgan)
            if joyi == -1:
                print(f"'{qidirilayotgan}' ro'yxatda topilmadi.")
            else:
                print(f"'{qidirilayotgan}' {joyi}-indeksda topildi.")

        elif tanlov == "6":
            hajm = sonlarni_kiritish("Nechta tasodifiy son yaratamiz: ")
            royxat = [random.randint(1, 10000) for _ in range(hajm)]

            natija1, vaqt1 = vaqtni_olchash(tanlov_saralash, royxat)
            natija2, vaqt2 = vaqtni_olchash(tez_saralash, royxat)
            natija3, vaqt3 = vaqtni_olchash(sorted, royxat)

            print(f"\nTanlov (selection) sort: {vaqt1:.4f} ms")
            print(f"Tez (quick) sort:        {vaqt2:.4f} ms")
            print(f"Python sorted():         {vaqt3:.4f} ms")
            print(f"Natijalar bir xilmi: {natija1 == natija2 == natija3}")

        else:
            print("❌ Noto'g'ri tanlov!")


if __name__ == "__main__":
    asosiy()