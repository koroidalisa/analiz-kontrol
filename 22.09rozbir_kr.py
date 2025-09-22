#1
# a = [float(i) for i in input("Введіть 7 чисел: ").split()]
# ser_t = sum(a)/len(a)
# print(ser_t)
# b = []
# for i in a:
#     if i > ser_t:
#         b += [i]
# print(f"Температура вище avg: {b}")

#2
# row = input("введіть речення ")
# clean = ""
# r = ".,!?;:/"
# for i in row :
#     if i not in r :
#         clean += i
#
# clear = clean.split()
# print(len(clear))
#
# a = list(map(lambda x: len(x), clear))
# print(clear[a.index(max(a))])


#################################


#3
# items = [("bread", 25), ("milk", 30), ("cheese", 80), ("apple", 15)]
# min_price = list(map(lambda x: x[1], items))
# print(min(min_price))
# name = list(map(lambda x: x[0], items))
# print(name)

#4
# results = {"Ivan": 12, "Olena": 8, "Petro": 6, "Oksana": 10, "Andriy": 4}
# for key, value in results.items():
#     if value >= 6:
#         print(key, value)
# print(sum(results.values())/len(results.values()))
# a = sorted(results, key=lambda x: x[1], reverse=True)
# print(a[0])

#5
# prices = [100, 250, 75, 300]
# a = list(map(lambda x: round(x/42.5, 2), prices))
# print(a)

#6
# numbers = [12, 5, 7, 20, 33, 40, 55, 60]
# a = list(filter(lambda x: x % 10 == 0, numbers))
# print(a)

#7
# data = ["Ivan 25 Kyiv", "Olena 30 Lviv", "Petro 19 Odesa", "Oksana 22 Kharkiv"]
# info  = []
#
# for i in data:
#     k = i.split()
#     info_norm = {}
#     info_norm.setdefault("name", k[0])
#     info_norm.setdefault("age", int(k[1]))
#     info_norm.setdefault("city", k[2])
#     info.append(info_norm)
# print(info)
# for i in info:
#     if i["age"] > 21:
#         print(i["name"])

#8
# grades = [("Ivan", 85), ("Olena", 92), ("Petro", 74), ("Oksana", 88)]
# a = sorted(grades, key=lambda x: x[1], reverse=True)
# print(a[0][0])