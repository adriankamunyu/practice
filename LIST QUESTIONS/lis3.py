list1 = ['p', 'q']
n = 5
result = []
for i in range(1, n + 1):
    for item in list1:
        result.append(item + str(i))
print(result)