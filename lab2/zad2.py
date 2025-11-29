#Mateusz Wójcicki
#Algorytm rozpoczyna się od posortowania quicksortem pierwszych p elemnentów tablicy i zapisaniu ich w tabeli pomocnicznej. Następnie wyciągamy szukany k-największy elemnent, a później dzięki funckji delete() usuwamy odpowiedni elemnt uzywając binsearcha.
#Potem znów używając binsearcha dodajemy kolejny element do T_pom z T przez funckję ins(). Powtarzamy te operacje, aż nie przejdziemy po wszystkich elemntach pierwotnej tabeli. Złożoność tego algorytmu to np, ponieważ przechodzimy po n elemntach,
#a funkcja insert ma złożoność liniową, czyli  w naszym przypadku p.

from zad2testy import runtests
def partition(T, a, b):
  p = T[b]
  i = a - 1
  for j in range(a, b):
    if T[j] >= p:
      i = i + 1
      (T[i], T[j]) = (T[j], T[i])
  (T[i + 1], T[b]) = (T[b], T[i + 1])
  return i + 1

def quickSort(T, a, b):
    if a < b:
        p = partition(T, a, b)
        quickSort(T, a, p - 1)
        quickSort(T, p + 1, b)

def ins(k,T):
    n = len(T)
    a = 0
    b = n - 1
    while T[a] != k and T[b] != k and b - a != 1:
        c = (a + b) // 2
        if T[c] > k:
            a = c
        else:
            b = c
    if T[a] == k: T.insert(a,k)
    elif T[b] == k: T.insert(b,k)
    else:
        if T[a]>k: T.insert(a+1,k)
        else: T.insert(a,k)
    return T

def delete(T,k):
    n = len(T)
    a = 0
    b = n - 1
    while T[a] != k and T[b] != k:
        c = (a + b)//2
        if T[c] > k: a = c
        else: b = c
    if T[a] == k: T.pop(a)
    else: T.pop(b)
    return T

def ksum(T, k, p):
    n = len(T)
    T_pom=[[0] for j in range(p)]
    for i in range(p):
        T_pom[i]=T[i]
    quickSort(T_pom,0,p-1)
    suma = T_pom[k-1]
    for g in range(n-p):
        T_pom = delete(T_pom,T[g])
        T_pom = ins(T[p+g],T_pom)
        suma+=T_pom[k-1]
    return suma

T=[51, 56, 45, 6, 75, 52, 49, 58, 71, 36]

runtests( ksum, all_tests=True )
