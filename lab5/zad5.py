#Mateusz Wójcicki
#Na początku zmieniam graf na wersje listową oraz dodaję krawędzie o długości 0 pomiędzy planetami blisko osobliwości.
#Następnie za pomocą algorytmu Dijkstry znjaduję najkrótszą ściężkę między planetami a i b.
#Ponieważ odległość między planetami blisko osobliwości wynosi 0 jesteśmy w stanie podróżować między nimi nie zwiększając kosztu.

from zad5testy import runtests
import math
from queue import PriorityQueue

def convert(E,S,n):
    T=[[] for _ in range(n)]
    for a in E:
        T[a[0]].append([a[1],a[2]])
        T[a[1]].append([a[0],a[2]])
    g = len(S)
    for i in range(g):
        for j in range(i+1,g):
            T[S[i]].append([S[j],0])
            T[S[j]].append([S[i],0])
    return T


def spacetravel( n, E, S, a, b ):
    E = convert(E,S,n)
    T = [math.inf]*n
    T[a] = 0
    q = PriorityQueue()
    visited = [False]*n
    q.put((T[a],a))
    while not q.empty():
        cur,v= q.get()
        if visited[v] != True:
            visited[v] = True
            T[v] = cur
            for i in E[v]:
                if visited[i[0]] == False: 
                    q.put((cur+i[1],i[0]))
                elif cur + i[1] < T[i[0]]: T[i[0]] = cur + i[1] 
    if T[b] != math.inf: return T[b]
    else: return None

# zmien all_tests na True zeby uruchomic wszystkie testy
runtests( spacetravel, all_tests = True)