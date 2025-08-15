
user_sum = int(input("Введите сколько вы ложете денег "))

user_ear = int(input("Ведите на сколько лет "))

user_dep = int(input("Введите процентную ставку "))

#S=P×(1+r) ^N формула
itog_sum = user_sum*(1+(user_dep/100))**user_ear

print(f"ваша конечная сумма начислетса через {user_ear} в размере {itog_sum}")