from math import gcd
class Rational:
    def __init__(self, n=0, d=1):
        # Конструктор з рядка
        if isinstance(n, str):
            if '/' in n:
                n, d = map(int, n.split('/'))
            else:
                n = int(n)
                d = 1
        # Конструктор копіювання
        if isinstance(n, Rational):
            self.n = n.n
            self.d = n.d
            return
        if d == 0:
            raise ValueError("Знаменник не може дорівнювати 0")
        # Скорочення дробу
        g = gcd(n, d)
        n //= g
        d //= g
        # Нормалізація знака
        if d < 0:
            n = -n
            d = -d
        self.n = n
        self.d = d
    #Арифметичні оператори
    def __add__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if isinstance(other, Rational):
            return Rational(
                self.n * other.d + other.n * self.d,
                self.d * other.d
            )
        raise TypeError("Непідтримуваний тип")
    def __sub__(self, other):
        if isinstance(other, int):
            other = Rational(other)

        if isinstance(other, Rational):
            return Rational(
                self.n * other.d - other.n * self.d,
                self.d * other.d
            )
        raise TypeError("Непідтримуваний тип")
    def __mul__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if isinstance(other, Rational):
            return Rational(
                self.n * other.n,
                self.d * other.d
            )
        raise TypeError("Непідтримуваний тип")
    def __truediv__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if isinstance(other, Rational):
            if other.n == 0:
                raise ZeroDivisionError("Ділення на 0")
            return Rational(
                self.n * other.d,
                self.d * other.n
            )
        raise TypeError("Непідтримуваний тип")
    #()
    def __call__(self):
        return self.n / self.d
    #[]
    def __getitem__(self, key):
        if key == "n":
            return self.n
        elif key == "d":
            return self.d
        else:
            raise KeyError("Доступні ключі: 'n', 'd'")
    def __setitem__(self, key, value):
        if key == "n":
            self.n = value
        elif key == "d":
            if value == 0:
                raise ValueError("Знаменник не може бути 0")
            self.d = value
        else:
            raise KeyError("Доступні ключі: 'n', 'd'")

    #Порівняння
    def __lt__(self, other):
        # Для сортування:
        # спадання знаменника,
        # при рівності — спадання чисельника
        if self.d != other.d:
            return self.d > other.d
        return self.n > other.n
    #Вивід
    def __str__(self):
        if self.d == 1:
            return str(self.n)
        return f"{self.n}/{self.d}"
    def __repr__(self):
        return str(self)
# Клас RationalList
class RationalList:
    def __init__(self):
        self.data = []
    # Додавання елемента
    def append(self, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise TypeError("Можна додавати лише Rational")
        self.data.append(value)
    #[]
    def __getitem__(self, index):
        return self.data[index]
    def __setitem__(self, index, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise TypeError("Можна зберігати лише Rational")
        self.data[index] = value
    #len()
    def __len__(self):
        return len(self.data)
    #+
    def __add__(self, other):
        result = RationalList()
        result.data = self.data.copy()
        if isinstance(other, RationalList):
            result.data.extend(other.data)
        elif isinstance(other, Rational):
            result.data.append(other)
        elif isinstance(other, int):
            result.data.append(Rational(other))
        else:
            raise TypeError("Непідтримуваний тип")
        return result
    #+=
    def __iadd__(self, other):
        if isinstance(other, RationalList):
            self.data.extend(other.data)
        elif isinstance(other, Rational):
            self.data.append(other)
        elif isinstance(other, int):
            self.data.append(Rational(other))
        else:
            raise TypeError("Непідтримуваний тип")
        return self
    # ІТЕРАЦІЙНИЙ ПРОТОКОЛ
    def __iter__(self):
        # Сортування:
        # 1) спадання знаменника
        # 2) при рівності — спадання чисельника
        self._sorted = sorted(
            self.data,
            key=lambda x: (-x.d, -x.n)
        )
        self._index = 0
        return self
    def __next__(self):
        if self._index >= len(self._sorted):
            raise StopIteration

        value = self._sorted[self._index]
        self._index += 1
        return value
    #Вивід
    def __str__(self):
        return "[" + ", ".join(map(str, self.data)) + "]"
# Зчитування з input02.txt
def read_rational_list(filename):
    rlist = RationalList()
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            numbers = line.split()
            for item in numbers:
                rlist.append(Rational(item))
    return rlist
# Головна програма
rlist = read_rational_list("input02.txt")
print("Початковий список:")
print(rlist)
print("\nЕлементи у порядку спадання знаменників:")
for x in rlist:
    print(x)
# Обчислення суми
total = Rational(0)
for x in rlist.data:
    total += x
print("\nСума елементів:")
print(total)
print("Десятковий вигляд:", total())
