print(7 + 5)
"""
Funksiyalar parametrinə görə:
parametrli və parametrsiz olur.
Qiymət qaytarmasına görə:
1.qiymət qaytaran və qiymət qaytarmayan olur.
"""
# Bu funksiya qiymət qaytarmayan, parametrlər funksiyasıdır.

def cemleme(a=1, b=1):  # Bu funksiyanın yaradılmasıdır
    print(a + b)

cemleme(6, 9)    # Bu funksiyanın çağırılmasıdır
cemleme(-78, 25)
# cemleme(10)
cemleme(10, 6)
def cemleme2(lst):
    summary = 0
    for i in lst:
        summary += i
    print(summary)
lst1 = [5, 7, 6, -4, 10]
cemleme2(lst1)
# 2. qiymet qaytarnmayan parametirsiz funksiya
def salamlama():
  print("salam")



#3 Parametrsiz qiymət qaytaran funksiya
def reqem_oturen():
    return 5

a = 7 * reqem_oturen()
print(a)


def araliq_cemi():
    cem = 0
    for i in range(11):
        cem += i
    return cem

print(araliq_cemi())


# 4. parametirli qiymet qatran funksiya
def ededin_kvadrati(eded):
    c = eded **2
    return c 
    number = int(input("bir eded daxil edin:"))
    a = ededin_kvadrati(number)
    print(a + 5)
    print(a + 15)
