import time


# ---------- 1) Binomický koeficient ----------
def binomial(k, n):
    """(n choose k) using (n k) = (n-1 k) + (n-1 k-1)"""
    if k == 0 or k == n:
        return 1
    if k == 1 or k == n - 1:
        return n
    return binomial(k, n - 1) + binomial(k - 1, n - 1)


# ---------- 2) Fibonacci - rekurzivně (pomalé) ----------
call_count = 0

def fib(n):
    global call_count
    call_count += 1
    if n < 2:               # F0 = 0, F1 = 1
        return n
    return fib(n - 1) + fib(n - 2)


# ---------- 3) Fibonacci - rychlejší (memoizace) ----------
hint = [0, 1]               # už spočítané hodnoty, hint[i] = F(i)

def fibFast(n):
    if n < len(hint):       # už známe -> rovnou vrátíme
        return hint[n]
    value = fibFast(n - 1) + fibFast(n - 2)
    hint.append(value)      # fibFast(n-1) už doplnilo hint až do n-1, takže hint[n] = value
    return value


# Lepší alokace hint: jednou předem celé pole o velikosti n+1 (None = ještě nevím)
def fibFastPrealloc(n, known=None):
    if known is None:
        known = [None] * (n + 1)
        known[0] = 0
        if n > 0:
            known[1] = 1
    if known[n] is None:
        known[n] = fibFastPrealloc(n - 1, known) + fibFastPrealloc(n - 2, known)
    return known[n]


# ---------- 4) Narovnání (flatten) ----------
def flatten(array):
    result = []
    for item in array:
        if type(item) is list:
            result.extend(flatten(item))    # vnořený list -> rekurze
        else:
            result.append(item)
    return result


# ---------- 5) Hanojské věže ----------
def hanoi(n, source="A", helper="B", target="C"):
    """Move n disks from source to target.
    1) move n-1 disks out of the way to helper
    2) move the biggest disk to target
    3) move n-1 disks from helper onto it"""
    if n == 0:
        return 0
    moves = hanoi(n - 1, source, target, helper)
    print(f"disk {n}: {source} -> {target}")
    moves += 1
    moves += hanoi(n - 1, helper, source, target)
    return moves


# Varianta s vizualizací - věže jako listy (zásobníky z minula!)
def hanoiVisual(n, towers, source="A", helper="B", target="C"):
    """Move n disks from source to target.
    1) move n-1 disks out of the way to helper
    2) move the biggest disk to target
    3) move n-1 disks from helper onto it"""
    if n == 0:
        return
    hanoiVisual(n - 1, towers, source, target, helper)
    towers[target].append(towers[source].pop())
    print(f"{source} -> {target}   ", towers)
    hanoiVisual(n - 1, towers, helper, source, target)


# ---------- 6) Řazení karet ----------
CARD_ORDER = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

def cardKey(card):
    color, value = card
    return (color, CARD_ORDER.index(value))     # nejdřív barva, pak pořadí hodnoty

def sortCards(cards):
    return sorted(cards, key=cardKey)


# Bez sorted(): vlastní Bubble sort se stejným porovnáním
def cardLess(a, b):
    return cardKey(a) < cardKey(b)

def bubbleSortCards(cards):
    cards = cards[:]                            # nekazit původní pole
    for i in range(len(cards)):
        for j in range(len(cards) - 1 - i):
            if cardLess(cards[j + 1], cards[j]):
                cards[j], cards[j + 1] = cards[j + 1], cards[j]
    return cards


# Rekurzivní třídění - Merge sort (spojí rekurzi a třídění)
def merge(left, right):
    """Merge two SORTED lists of cards into one sorted list."""
    result = []
    i = 0                                       # index do left
    j = 0                                       # index do right
    while i < len(left) and j < len(right):
        if cardKey(left[i]) <= cardKey(right[j]):   # menší z obou "prvních" karet
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # jeden list došel -> zbytek druhého přidáme na konec
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result


def mergeSort(cards):
    if len(cards) <= 1:                         # 0 nebo 1 karta je už setříděná
        return cards
    middle = len(cards) // 2
    left = mergeSort(cards[:middle])            # setřiď levou polovinu
    right = mergeSort(cards[middle:])           # setřiď pravou polovinu
    return merge(left, right)                   # spoj je dohromady


# ---------- Procvičení: Expanze polynomu (x + y)^n ----------
def polynomialExpansion(n):
    terms = []
    for k in range(n + 1):
        coefficient = binomial(k, n)
        x_part = "" if n - k == 0 else ("x" if n - k == 1 else f"x^{n - k}")
        y_part = "" if k == 0 else ("y" if k == 1 else f"y^{k}")
        number = "" if coefficient == 1 and x_part + y_part != "" else str(coefficient)
        terms.append(number + x_part + y_part)
    return " + ".join(terms)


# ---------- Procvičení: Determinant (rozvoj podle 1. řádku) ----------
def minor(matrix, row, col):
    """Matrix without row 'row' and column 'col'."""
    return [r[:col] + r[col + 1:] for i, r in enumerate(matrix) if i != row]

def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    if len(matrix) == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    total = 0
    for j in range(len(matrix)):
        cofactor = (-1) ** j * determinant(minor(matrix, 0, j))
        total += matrix[0][j] * cofactor
    return total


if __name__ == "__main__":
    print("===== Binomial =====")
    print("(5 2) =", binomial(2, 5))            # 10

    print("\n===== Fibonacci =====")
    print([fib(i) for i in range(15)])

    for n in (20, 25, 30):
        call_count = 0
        start = time.perf_counter()
        result = fib(n)
        elapsed = time.perf_counter() - start
        print(f"fib({n}) = {result}, calls = {call_count}, time = {elapsed:.3f} s")
    # fib(100) by trvalo věky: počet volání roste zhruba 1.6^n

    start = time.perf_counter()
    result = fibFast(100)
    print(f"fibFast(100) = {result}, time = {time.perf_counter() - start:.6f} s")
    print("fibFastPrealloc(100) =", fibFastPrealloc(100))

    print("\n===== Flatten =====")
    a = [1, 2, [3, [4, 5], 6, [7]], [8, 9], 10]
    print(flatten(a))

    print("\n===== Hanoi =====")
    print("moves:", hanoi(3))                   # 2^n - 1 = 7
    towers = {"A": [3, 2, 1], "B": [], "C": []}
    print("start      ", towers)
    hanoiVisual(3, towers)

    print("\n===== Cards =====")
    cards = [[3, "A"], [3, "Q"], [0, "2"], [1, "10"]]
    print(sortCards(cards))

    cards = [[0, 'Q'], [2, '10'], [1, 'K'],
             [1, '8'], [2, '10'], [2, '4'],
             [3, '4'], [0, '4'], [1, '3'],
             [2, '5'], [0, 'K'], [3, '4'],
             [1, 'J'], [0, '3'], [0, '9']]
    print("sorted:", sortCards(cards))
    print("bubble same:", bubbleSortCards(cards) == sortCards(cards))
    print("merge  same:", mergeSort(cards) == sortCards(cards))

    print("\n===== Polynomial expansion =====")
    for n in range(5):
        print(f"(x + y)^{n} =", polynomialExpansion(n))

    print("\n===== Determinant =====")
    print(determinant([[1, 2, 3], [4, 0, 5], [7, -1, 2]]))     # matice z cvičení 5 -> 47
    print(determinant([[2, 0, 0, 0], [0, 3, 0, 0], [0, 0, 4, 0], [0, 0, 0, 5]]))   # 120
