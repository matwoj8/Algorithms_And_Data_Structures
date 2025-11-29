#Mateusz Wójcicki 419974
#Aby rozwiązać problem tworzę funkcję pomocniczą dwóch zmiennych f, która dla f(i,j) zwraca minimalne odległości do parkingów przy użyciu i pierwszych biurowców
#oraz j pierwszych parkingów. Najpierw uzupełniam tablicę pomocniczą mxn o skrajne przypadki, czyli wtedy gdy i == j oraz gdy i == 0
#Następnie za pomocą rekurencji f[i][j] = min(f[i-1][j-1]+abs(Y[j]-X[i]),f[i][j-1]) na f(i,j) uzupełniam wartości funkcji
#(Przy rozpatrywaniu pierwszych i biurowców i j parkingów albo i-ty biurowiec jest połączony z j-tym parkingiem a reszta oznaczona jest jako f(i-1)(j-1)
#lub nie są połączone, więc f(i,j) to po prostu f(i,j-1))
#Na sam koniec sprawdzam minimalną wartość, dla wszystkich f(m,g) gdzie g>=m. W taki sposób otrzymuję wynik
#Złożoność czasowa to mxn
from zad8testy import runtests

def parking(X,Y):
    m = len(X)
    n = len(Y)
    F = [[float('inf') for _ in range(n)] for _ in range(m)]
    suma = 0
    for i in range(m):
        suma += abs(X[i] - Y[i])
        F[i][i] = suma
    mn = float('inf')
    mem = float('inf')
    for i in range(n):
        if abs(Y[i] - X[0]) < mn:
            mn = abs(Y[i] - X[0])
            mem = i
    for j in range(mem):
        F[0][j] = abs(Y[j] - X[0])
    for j in range(mem,n):
        F[0][j] = mn
    for i in range(1,m):
        for j in range(i+1,n):
            F[i][j] = min(F[i-1][j-1]+abs(Y[j]-X[i]),F[i][j-1])
    res = float('inf')
    for i in range(m-1,n):
        res = min(res, F[m-1][i])
    return res

runtests( parking, all_tests = True )
