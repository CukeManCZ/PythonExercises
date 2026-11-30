import sys

# Rekurze = funkce volá sama sebe
# Vždy potřebuje UKONČOVACÍ PODMÍNKU, jinak nekonečné volání (RecursionError)
#
# def funkce(promenna):
#     if not (ukoncovaci podminka):
#         funkce(zmenena_promenna)


# ---------- Rekurze místo for cyklu ----------
def recursivePrint(index, array):
    if index < len(array):                  # ukončovací podmínka
        print(array[index], end=' ')        # cestou "dolů"
        recursivePrint(index + 1, array)
        print(array[index], end=' ')        # cestou "nahoru" (po návratu z volání) -> pozpátku


a = []
for i in range(10):
    a.append(i * i)

print("List je", a)
recursivePrint(0, a)
print()


# ---------- Faktoriál: n! = n * (n-1)! ----------
def factorial(n):
    if n <= 1:                              # base case
        return 1
    return n * factorial(n - 1)             # recursive case

print("5! =", factorial(5))                 # 5 * 4 * 3 * 2 * 1 = 120


# ---------- Zásobník volání (call stack) ----------
# Každé volání si pamatuje svoje lokální proměnné -> ukážeme odsazením
def factorialVerbose(n, depth=0):
    indent = "    " * depth
    print(f"{indent}factorial({n})")
    if n <= 1:
        print(f"{indent}-> 1")
        return 1
    result = n * factorialVerbose(n - 1, depth + 1)
    print(f"{indent}-> {result}")
    return result

factorialVerbose(4)


# ---------- Limit rekurze ----------
print("Recursion limit:", sys.getrecursionlimit())   # typicky 1000
try:
    factorial(5000)
except RecursionError as error:
    print("RecursionError:", error)
# sys.setrecursionlimit(10000)  # lze zvýšit, ale opatrně


# ---------- Typ prvku: je to list? (pro flatten) ----------
x = [1, [2, 3]]
for item in x:
    if type(item) is list:          # nebo isinstance(item, list)
        print(item, "je list")
    else:
        print(item, "neni list")


# ---------- Třídění (sorting) ----------
numbers = [5, 2, 9, 1]
print(sorted(numbers))                  # vrací NOVÝ list, původní se nemění
numbers.sort()                          # třídí PŘÍMO v listu (in-place), vrací None
print(numbers)
print(sorted(numbers, reverse=True))    # sestupně

# key = funkce, podle jejíhož výsledku se třídí
words = ["banan", "kiwi", "jablko", "hruska"]
print(sorted(words, key=len))           # podle délky

def lastLetter(word):
    return word[-1]
print(sorted(words, key=lastLetter))    # podle posledního písmene

# lambda = krátká nepojmenovaná funkce
print(sorted(words, key=lambda word: word[-1]))

# Listy (a tuple) se porovnávají prvek po prvku -> třídění podle více kritérií
pairs = [[1, 5], [0, 9], [1, 2]]
print(sorted(pairs))                    # [[0, 9], [1, 2], [1, 5]]

# POZOR: stringy se porovnávají abecedně, ne číselně!
print(sorted(["10", "9", "2", "A", "K"]))   # ['10', '2', '9', 'A', 'K']
