#Описать функцию ShiftLeft3(A, B, C), выполняющую левый циклический сдвиг: значение А переходит в C
#значение С - в В, значение В - в А(A B C - вещественные параметры, являющиеся одновременно входными
#и выходными). С помощью этой функции выполнить левый циулический сдвиг для двух данных наборов из трех
#чисел: (A1, B1, C1) и (A2, B2, C2).
from binascii import a2b_qp

from random import randint

def ShiftLeft3(a,b,c):
    c, b, a = a,c,b
    return a,b,c
a1 = randint(0,10)
b1 = randint(0,10)
c1 = randint(0,10)
print("Первый набор",a1,b1,c1)
a2 = randint(0,10)
b2 = randint(0,10)
c2 = randint(0,10)
print("второй набор",a2,b2,c2)
print(ShiftLeft3(a1,b1,c1),ShiftLeft3(a2,b2,c2))
#всё работает