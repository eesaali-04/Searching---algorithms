def binary_search(array, targetValue):
    left = 0
    right = len(array) - 1

    while left <= right:
        mid = (left + right) // 2
        if array[mid] == targetValue:
            return mid
        if array[mid] < targetValue:
            left = mid + 1
        else:
            right = mid - 1

    return -1

array = [1,5,7,14,19,26,42,48,57,69,72]
targetValue = int(input('What is the number you are searching for? '))
result = binary_search(array,targetValue)
if result == -1:
    print('Number not found')
else:
    print(f'Number {targetValue} found at index number {result}')
