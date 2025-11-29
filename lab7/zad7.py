# Mateusz Wójcicki
# Najpierw tworzę tablicę pomocniczą, w której będę przetrzymywał największą ilość pomieszczeń, które Jonasz mógł odwiedzić przed wejściem do tej komnaty włącznie z nią
# Wypełniam pierwszą kolumnę tej tablicy kolejnymi liczbami naturalnymi od 0 aż nie natrafię na "#"
# Teraz wyliczam wartości kolejnych kolumn w następujący sposób:
# 1) Ustawiam wartość T[j][i] na [-1,-1] jeżeli nie możemy odwiedzić tego pomieszczenia w żaden sposób
# 2) Ustawiam wartość T[j][i] na T[j][i-1]+1 jeżeli możemy je odwiedzić
# 3) Ustawiam wartości od góry do dołu kolumny na maksa z aktualnej wartości i wartości o 1 wiekszej gdybyśmy przeszli do tego pomieszczenia z góry: T[j][i][0] = max(T[j][i][0],T[j-1][i])
# 4) Ustawiam wartości od dołu do góry kolumny na maksa z aktualnej wartości i wartości o 1 wiekszej gdybyśmy przeszli do tego pomieszczenia z góry: T[j][i][1] = max(T[j][i][1],T[j-1][i])
# 5) Na koniec ustawiam wartość T[j][i] na maksa z T[j][i][0],T[j][i][1]
# W taki sposób odwołując się do poprzednio zliczonych wartości dochodzimy do T[n-1][n-1], w którym otrzymujemy wynik
# Złożoność czasowa to n^2, bo wypełniam tablicę nxn.

from zad7testy import runtests

def maze( L ):
    n = len (L)
    T = [[-1 for _ in range(n)] for _ in range(n)]
    i = 0
    while i < n and L[i][0] == ".":
        T[i][0] = i
        i+=1
    for i in range(1,n):
        j = 0
        while j < n:
            if T[j][i-1] != -1 and L[j][i] != "#": T[j][i] = [T[j][i-1]+1,T[j][i-1]+1]
            else: T[j][i]=[-1,-1]
            if L[j][i] != "#" and j-1 >= 0 and L[j-1][i] != "#" and T[j-1][i] != [-1,-1] :
                T[j][i][0] = max(T[j][i][0],T[j-1][i][0]+1)
            j+=1
        j-=1
        while j >= 0:
            if L[j][i] != "#" and j+1 <= n-1 and L[j+1][i] != "#" and T[j+1][i][1] != -1:
                    T[j][i][1] = max(T[j][i][1],T[j+1][i][1]+1)
            j-=1
        for g in range(n):
            T[g][i] = max(T[g][i][0],T[g][i][1])
    return T[n-1][n-1]

# zmien all_tests na True zeby uruchomic wszystkie testy
runtests( maze, all_tests = True )
