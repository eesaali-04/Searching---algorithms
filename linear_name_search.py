def linear_search(list,n,x):
    for i in range(0,n):
        if list[i] == x:
            return i
    return -1

list = ['alice','bob','charlie','daneil','mike','zakariya']
n = len(list)
x = input('Who are you looking for: ')
result = linear_search(list,n,x)
if result == -1:
    print('Name not found')
else:
    print(f'Name found at index number {result}')
