#Mateusz Wójcicki
#Najpierw konwertuję Listę L na Tablicę tablic, w której i-temu indeksowi przypisuje sąsiadów i-tego wierzchołka oraz optymalny pułap przelotu pomiędzy tymi wierzchołkami.
#Następnie za pomocą DGS-u przehodzą od wierzchołka x tylko po tych krawędziach, które różnią się maksymalnie o 2*t (czyli przechowuję mina i maxa, które różnić się mogą tylko o 2t)
#Jeżeli w jakimkolwiek momencie pojaiwę się w wierzchołku y to ustawiam flaga na True i zwracam końcowo True, jeżeli nie to zwracam False
#Złożoność czasowo jest rzędu n, gdzie n to liczba krawędzi, czyli długość pierwotnej tablicy

from zad4testy import runtests

def convert(L):
  mx = 0
  for g in L:
    if g[0] > mx:
      mx = g[0]
    if g[1] > mx:
      mx = g[1]
  T = [[] for _ in range(mx+1)]
  for a in L:
    T[a[0]].append([a[1],a[2]])
    T[a[1]].append([a[0],a[2]])
  return T

def Flight(L,x,y,t):
  L = convert(L)
  n = len(L)
  visited = [False for _ in range(n)]
  flag = False

  def DFSVisit(L,a, mn, mx):
    nonlocal y,flag,t
    if a == y:
      flag = True
      return
    visited[a] = True
    for b in L[a]:
      if (visited[b[0]] == False) and (b[1] - mn <= 2*t) and (mx - b[1] <= 2*t):
        mn = min(mn, b[1])
        mx = max(mx, b[1])
        DFSVisit(L,b[0],mn,mx)
    return

  visited[x] = True
  for a in L[x]:
    mn = a[1]
    mx = a[1]
    DFSVisit(L, a[0], mn, mx)

  if flag: return True
  else: return False




# zmien all_tests na True zeby uruchomic wszystkie testy
runtests( Flight, all_tests = True )
