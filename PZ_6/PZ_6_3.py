#3.Дан список размера N, все элементы которого, кроме последнего, упорядочены по
#возрастанию. Сделать список упорядоченным, переместив последний элемент на
#новую позицию.
import random
Listok=[]
N = int(input("Введите размер списка: "))
if N < 2:
  print("Ошибка ввода!")
else:
  for i in range(N-1):
    Listok.append(random.randint(1,N))
  Listok.sort()
  Listok.append(random.randint(1,N))
  print(Listok)
  x = Listok.pop()
  pos = len(Listok)
  for i in range(len(Listok)):
      if Listok[i] > x:
        pos = i
        break
  Listok.insert(pos, x)
  print(Listok)