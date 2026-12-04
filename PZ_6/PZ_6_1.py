#1.Дан список размера N и целые числа K и L (1 < K < L < N). Найти сумму элементов
#списка с номерами от K до L включительно.
import random
Listok=[]
N = int(input("Введите размер списка: "))
if N < 4:
  print("Ошибка ввода!")
else:
  for i in range(N):
    Listok.append(random.randint(1,N))
  print(Listok)
  K = int(input("Введите число K от 2 до N: "))
  L = int(input("Введите число L > K хотя-бы на единицу: "))
  if 1 < K < L < N:
    s = 0
    for i in range(K-1, L):
      s = s + Listok[i]
    print(s)
  else:
    print("Ошибка!")