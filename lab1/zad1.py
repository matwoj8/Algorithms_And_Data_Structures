#Mateusz Wójcicki
#Algorytm polega na wyciaganiu po jednym elemencie z listy odsylaczowej. Wyciagniete elementy po kolei sortuje w nowej liście. Następnie od k+2 elementu
#pierwotnej listy, nowo wyciagniety elementy wrzucamy/sortujemy z k ostatnimi elementami posortowaniej listy az dojdziemy do konca. W taki sposob nasz algorytm ma zlozonosc nk,
#poniewaz rozpatrujemy kazdy element po kolei czyli n i wrzucamy go do posortowanej listy dlugosci k. kiedy K jest rzedu 1 to zlozonsc algorytmu wynosi n, gdy k jest rzedu logn
#to zlozonosc wynosi nlogn, a kiedy k jest rzedu n to zlozonosc wynosi n*n.
#merge(p,q) - funkcja ktora do posortowaniej listy odsylaczowaej z poczatkiem w p dodaje element q
#split(a)- wyciaga pierwszy element z listy odsylaczowej i wyrzuca takze nowy poczatek pozostalej listy
from zad1testy import Node, runtests
def merge(p,q):
    r = p
    if p.val > q.val:
        q.next = p
        return q
    while p.next is not None:
        if p.next.val > q.val:
            mem = p.next
            p.next = q
            q.next = mem
            return r
        p=p.next
    p.next = q
    return r
def split(a): #zawsze niepusta
    if a.next is None: return a
    b = a.next
    a.next = None
    return a,b

def SortH(p,k):
    if k == 0: return p
    if p is None: return None
    if p.next is None: return p
    res = p
    p = p.next
    res.next = None
    ind = 1
    flag = False
    while p.next is not None:
        if ind > k + 1:
            if flag is False:
                result = res
            res=res.next
            flag = True
        (p, q) = split(p)
        res = merge(res, p)
        p = q
        ind += 1
    res = merge(res, p)
    if flag is False: result = res
    return result

# zmien all_tests na True zeby uruchomic wszystkie testy
runtests( SortH, all_tests = True )
