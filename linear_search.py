def linear_search(array,n,x):
    for i in range(0,n):
        if array[i] == x:
            return i
    return -1

array = [7,10,5,1,3,2]
n = len(array)
x = int(input('Enter the number to be searched: '))
result = linear_search(array,n,x)
if result == -1:
    print('Number not found')
else:
    print(f'Number found at index number {result}')


