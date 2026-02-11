# 14-mashq
class Result:
    def __init__(self, ok, message):
        self.ok = ok
        self.message = message

class Wallet:
    def __init__(self, balance):
        self.__balance = balance

    def pay(self, amount):
        if amount <= 0:
            return Result(False, "amount 0 dan katta bo'lsin")
        if amount > self.__balance:
            return Result(False, "pul yetarli emas")
        self.__balance -= amount
        return Result(True, "to'lov muvaffaqiyatli")

w = Wallet(50)
res = w.pay(100)
print(res.ok, res.message)
# 15-mashq
class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    @property
    def age(self):
        return self._age

p = Person("Sara", 20)
print(p.age)
