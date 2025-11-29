#Mateusz Wójcicki
#Na początku konwertuje tablicę początkową na tablice, w której w weirszu i-tym i kolumnie j-tej jest przechowywana tablica, w której pierwsza wartość to odległość pomiędzy wierzchołkami i,j, a druga wartość,
#jeżeli takowa występuje to  minimalna odległość między wierzchołkami i,j korzystając z dwumilowych butów (czyli przeskakując dwie krawędzie)
#Następnie tworzę tablicę pomocniczą T, w której przehowywuje wagi danego wierzchołka. Pierwsza wartość to aktualna minimalna waga wierzchołka, którą otrzymamy po bezpośrednim dostaniu się do tego wierzchołka,
#korzystając z dwumilowych butów, a druga wartość to aktualna minimalna waga wierzchołka, którą otrzymamy po bezpośrednim dostaniu się do tego wierzchołka bez korzystania z dwumilowych butów.
#Następnie za pomocą zmodyfikowanego algorytmu Dijkstry aktualizu tablicę T oraz dodaję wierzchołki z danymi wagami z tablicy T oraz flagą, która wskazuje an to czy mogę skorzystać z dwumilowych butów czy nie.
#Na sam koniec zwracam minimalną wartość z T[w][0] lub T[w][1] w zależnośći, które jest mniejsze.

from zad6testy import runtests
from queue import PriorityQueue

def convert(G):
    n = len(G)
    for i in range(n):
        for j in range(n):
            G[i][j]=[G[i][j]]
    for i in range(n):
        for j in range(n):
            if i != j:
                tmp = float('inf')
                for h in range(n):
                    if h != i and h != j:
                        if G[i][h][0] != 0 and G[h][j][0] != 0:
                            tmp = min(tmp,max(G[i][h][0], G[h][j][0]))
                if tmp != float('inf'): G[i][j].append(tmp)
    return G
def jumper( G, s, w ):
    G = convert(G)
    n = len(G)
    T = [[float('inf'),float('inf')] for _ in range(n)]
    T[s] = [0,0]
    q = PriorityQueue()
    flag = True
    q.put((T[s][0], s, flag))
    while not q.empty():
        cur, v, f = q.get()
        for i in range(n):
            if i != v:
                if G[v][i][0] != 0:
                    if cur + G[v][i][0] < T[i][1]:
                        T[i][1] = cur + G[v][i][0]
                        q.put((T[i][1],i,True))
                if len(G[v][i]) == 2 and f is True:
                    if cur + G[v][i][1] < T[i][0]:
                        T[i][0] = cur + G[v][i][1]
                        q.put((T[i][0],i,False))
    if T[w][0] != float('inf') or T[w][1] != float('inf'): return min(T[w][0],T[w][1])
    return None

# zmien all_tests na True zeby uruchomic wszystkie testy
runtests( jumper, all_tests = True )