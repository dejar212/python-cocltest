from typing import Iterable, List, Union


Number = Union[int, float]


class Polynomial:
    def __init__(self, *coefs: Number):
        self._coefs: List[Number] = list(coefs)

    @property
    def coefs(self) -> List[Number]:
        return self._coefs

    @coefs.setter
    def coefs(self, value: Iterable[Number]) -> None:
        if not isinstance(value, (list, tuple)):
            raise TypeError("coefs must be a list or tuple")
        self._coefs = list(value)

    def __call__(self, x: Number) -> Number:
        result: Number = 0
        power: Number = 1
        for coef in self._coefs:
            result += coef * power
            power *= x
        return result

    def __getitem__(self, item):
        return self._coefs[item]

    def __setitem__(self, key, value) -> None:
        if isinstance(key, slice):
            self._coefs[key] = list(value)
        else:
            self._coefs[key] = value


class IntegerPolynomial(Polynomial):
    def __init__(self, *coefs: Number):
        super().__init__(*map(round, coefs))

    @Polynomial.coefs.setter
    def coefs(self, value: Iterable[Number]) -> None:
        if not isinstance(value, (list, tuple)):
            raise TypeError("coefs must be a list or tuple")
        self._coefs = [round(v) for v in value]

    def __setitem__(self, key, value) -> None:
        if isinstance(key, slice):
            self._coefs[key] = [round(v) for v in value]
        else:
            self._coefs[key] = round(value)
