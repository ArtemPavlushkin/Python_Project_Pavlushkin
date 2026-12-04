#2.Дан целочисленный список размера N. Найти количество различных элементов в
#данном списке.
import random
Listok=[]
N = int(input("Введите размер списка: "))
if N < 1:
  print("Ошибка ввода!")
else:
  for i in range(N):
    Listok.append(random.randint(1,N))
  print(Listok)
  Uniq=[]
  for x in Listok:
    if x not in Uniq:
      Uniq.append(x)
  print("Кол-во различных: ", len(Uniq))