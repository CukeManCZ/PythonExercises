# Cvičení 11: Objekty, halda, asociativní pole
#
#   1) Přelévání nádob          -> BFS (prohledávání do šířky) přes stavy (a, b, c)
#   2) Kůň na šachovnici        -> BFS přes políčka, cestu poskládáme z "odkud jsem přišel"
#   3) Binární halda + delete   -> MinHeap z přednášky + metoda delete(i)
#   4) Karty v haldě            -> stejná halda, jen porovnáváme přes klíč karty
#   5) Římská čísla             -> asociativní pole (dict) + pravidlo odčítání
#
# BFS = fronta. Co do fronty vložím dřív, to dřív zpracuji -> první nalezené
# řešení je vždy to s nejmenším počtem kroků.

from collections import deque


# ---------- 1) Přelévání nádob ----------
CAPACITY = (2, 5, 9)

def nextStates(state):
    """All states reachable in one step, together with the step name."""
    result = []
    n = len(state)
    for x in range(n):
        s = list(state)                         # Nx: napusť nádobu x
        s[x] = CAPACITY[x]
        result.append((tuple(s), f"N{x}"))

        s = list(state)                         # Vx: vylij nádobu x
        s[x] = 0
        result.append((tuple(s), f"V{x}"))

        for y in range(n):                      # xPy: přelij x do y
            if x == y:
                continue
            s = list(state)
            amount = min(s[x], CAPACITY[y] - s[y])   # kolik se vejde
            s[x] -= amount
            s[y] += amount
            result.append((tuple(s), f"{x}P{y}"))
    return result


def solveJugs(target=6):
    start = (0, 0, 0)
    previous = {start: None}                    # stav -> (předchozí stav, akce)
    queue = deque([start])
    while queue:
        state = queue.popleft()
        if state[-1] == target:                 # v poslední nádobě je target
            steps = []
            while previous[state] is not None:  # jdeme pozpátku ke startu
                state, action = previous[state][0], previous[state][1]
                steps.append(action)
            return steps[::-1]
        for new, action in nextStates(state):
            if new not in previous:             # tento stav ještě neznáme
                previous[new] = (state, action)
                queue.append(new)
    return None


# ---------- 2) Kůň na šachovnici ----------
board = [[0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 4, 0],
         [0, 0, 0, 0, 1, 0, 0, 0],
         [1, 1, 1, 0, 1, 1, 0, 0],
         [0, 0, 0, 1, 0, 1, 0, 0],
         [0, 2, 0, 0, 0, 1, 0, 0],
         [0, 0, 0, 0, 0, 1, 0, 0],
         [0, 0, 0, 0, 0, 1, 0, 0]]

KNIGHT_MOVES = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                (1, -2), (1, 2), (2, -1), (2, 1)]

def findValue(m, value):
    for r in range(len(m)):
        for c in range(len(m[r])):
            if m[r][c] == value:
                return (r, c)


def knightPath(m):
    start, goal = findValue(m, 2), findValue(m, 4)
    previous = {start: None}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if (r, c) == goal:
            path = []
            pos = goal
            while pos is not None:
                path.append(pos)
                pos = previous[pos]
            return path[::-1]
        for dr, dc in KNIGHT_MOVES:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(m) and 0 <= nc < len(m[0]) \
                    and m[nr][nc] % 2 == 0 and (nr, nc) not in previous:
                previous[(nr, nc)] = (r, c)
                queue.append((nr, nc))
    return None


# ---------- 3) Binární halda (z přednášky) + delete ----------
#
#   index:      0
#             /   \
#            1     2          rodič i     -> potomci 2i+1, 2i+2
#           / \   / \         potomek i   -> rodič (i-1)//2
#          3   4 5   6
#
# key = funkce, podle které porovnáváme (pro čísla x -> x, pro karty viz bod 4)

class MinHeap:
    def __init__(self, key=lambda x: x):
        self.heap = []
        self.key = key

    def __repr__(self):
        return f"MinHeap({self.heap})"

    def less(self, i, j):
        return self.key(self.heap[i]) < self.key(self.heap[j])

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def bubbleUp(self, i):
        """Move element i up while it is smaller than its parent."""
        while i > 0:
            parent = (i - 1) // 2
            if not self.less(i, parent):
                break
            self.swap(i, parent)
            i = parent

    def bubbleDown(self, i):
        """Move element i down while a child is smaller."""
        n = self.size()
        while 2 * i + 1 < n:
            j = 2 * i + 1                       # levý potomek
            if j + 1 < n and self.less(j + 1, j):
                j += 1                          # pravý je menší
            if not self.less(j, i):
                break                           # halda je v pořádku
            self.swap(i, j)
            i = j

    def insert(self, k):
        self.heap.append(k)
        self.bubbleUp(len(self.heap) - 1)

    def peek(self):
        return self.heap[0]

    def size(self):
        return len(self.heap)

    def isEmpty(self):
        return self.size() == 0

    def pop(self):
        return self.delete(0)                   # pop je jen delete kořene

    def delete(self, i):
        """Remove the element at index i. Returns it, or None if i is invalid."""
        if i < 0 or i >= self.size():           # i prázdná halda (size == 0)
            return None
        element = self.heap[i]
        last = self.heap.pop()                  # vyjmeme poslední prvek
        if i < self.size():                     # nemazali jsme právě poslední
            self.heap[i] = last                 # poslední dáme na místo díry
            self.bubbleUp(i)                    # může být menší než rodič...
            self.bubbleDown(i)                  # ...nebo větší než potomci
        return element


def isHeap(h):
    """Check the min-heap property: every parent <= its children."""
    return all(not h.less(i, (i - 1) // 2) for i in range(1, h.size()))


# ---------- 4) Karty v haldě ----------
# barva 0..3, hodnota podle pořadí v asociativním poli -> klíč = barva * 100 + hodnota
VALUE_ORDER = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8,
               '9': 9, '10': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14}

def cardKey(card):
    color, value = card
    return color * 100 + VALUE_ORDER[value]     # barva má větší váhu než hodnota


# ---------- 5) Římská čísla ----------
conv = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

def romanToInt(s):
    """If a smaller numeral stands before a bigger one, it is subtracted (IV = 4)."""
    total = 0
    for i in range(len(s)):
        value = conv[s[i]]
        if i + 1 < len(s) and value < conv[s[i + 1]]:
            total -= value
        else:
            total += value
    return total


if __name__ == "__main__":
    print("===== 1) Nádoby =====")
    steps = solveJugs(6)
    print(len(steps), "kroků:", steps)
    state = (0, 0, 0)
    for step in steps:                          # vypíšeme průběh
        state = dict((a, s) for s, a in nextStates(state))[step]
        print(f"  {step:4} -> {state}")

    print("\n===== 2) Kůň =====")
    path = knightPath(board)
    print(len(path) - 1, "tahů:", path)

    print("\n===== 3) Halda + delete =====")
    pole = [10, 21, 7, 11, 31, 6, 1, -11, 31, 42, -12, 80, 25, -7, -12, 9, 14]
    h = MinHeap()
    for x in pole:
        h.insert(x)
    print(h, "ok:", isHeap(h))
    # Pozor: po delete(i) se prvky přeskupí (a přesunutý prvek může vybublat
    # i nahoru), proto vždy znovu hledáme první sudé číslo od začátku.
    def firstEven(h):
        for i in range(h.size()):
            if h.heap[i] % 2 == 0:
                return i
        return None

    i = firstEven(h)
    while i is not None:
        h.delete(i)
        i = firstEven(h)
    print("bez sudých:", h, "ok:", isHeap(h))
    print("delete(100):", h.delete(100), "| prázdná:", MinHeap().delete(0))
    print("pop postupně:", [h.pop() for _ in range(h.size())])

    print("\n===== 4) Karty v haldě =====")
    cards = [[0, 'Q'], [2, '6'], [1, 'K'],
             [1, '8'], [2, '10'], [2, '4'],
             [3, '4'], [0, '4'], [1, '3'],
             [2, '5'], [0, 'K'], [3, 'A'],
             [1, 'J'], [0, '3'], [0, '9']]
    ch = MinHeap(key=cardKey)
    for card in cards:
        ch.insert(card)
    print(ch.heap)
    print("seřazeno:", [ch.pop() for _ in range(ch.size())])

    print("\n===== 5) Římská čísla =====")
    for r in ["MCMXCIX", "XIV", "MMXXVI", "CDXLIV"]:
        print(r, "=", romanToInt(r))
