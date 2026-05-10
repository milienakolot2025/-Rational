from math import gcd

class Rational:
    def __init__(self, *args):
        if len(args) == 1:
            if isinstance(args[0], str):
                n, d = args[0].split('/')
                self._n = int(n)
                self._d = int(d)
            elif isinstance(args[0], Rational):
                self._n = args[0]._n
                self._d = args[0]._d
            elif isinstance(args[0], int):
                self._n = args[0]
                self._d = 1
            else:
                raise TypeError("Неправильний тип")

        elif len(args) == 2:
            self._n = int(args[0])
            self._d = int(args[1])
        else:
            raise TypeError("Помилка аргументів")

        if self._d == 0:
            raise ZeroDivisionError("Знаменник = 0")

        self._reduce()

    def _reduce(self):
        g = gcd(self._n, self._d)
        self._n //= g
        self._d //= g
        if self._d < 0:
            self._n *= -1
            self._d *= -1

    def __str__(self):
        return f"{self._n}/{self._d}"

    def _to_rational(self, other):
        if isinstance(other, Rational):
            return other
        elif isinstance(other, int):
            return Rational(other)
        else:
            raise TypeError("Операція неможлива")

    def __add__(self, other):
        other = self._to_rational(other)
        return Rational(self._n * other._d + other._n * self._d,
                        self._d * other._d)

    def __sub__(self, other):
        other = self._to_rational(other)
        return Rational(self._n * other._d - other._n * self._d,
                        self._d * other._d)

    def __mul__(self, other):
        other = self._to_rational(other)
        return Rational(self._n * other._n,
                        self._d * other._d)

    def __truediv__(self, other):
        other = self._to_rational(other)
        if other._n == 0:
            raise ZeroDivisionError("Ділення на 0")
        return Rational(self._n * other._d,
                        self._d * other._n)

    def __radd__(self, other):
        return self + other

    def __rsub__(self, other):
        return Rational(other) - self

    def __rmul__(self, other):
        return self * other

    def __rtruediv__(self, other):
        return Rational(other) / self

    def __call__(self):
        return self._n / self._d

    def __getitem__(self, key):
        if key == "n":
            return self._n
        elif key == "d":
            return self._d
        else:
            raise KeyError("Ключ має бути 'n' або 'd'")

    def __setitem__(self, key, value):
        if key == "n":
            self._n = int(value)
        elif key == "d":
            if value == 0:
                raise ZeroDivisionError("Знаменник = 0")
            self._d = int(value)
        else:
            raise KeyError("Ключ має бути 'n' або 'd'")
        self._reduce()