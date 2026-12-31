def max_array(arr):
    mx = 0
    for i in range(len(arr)):
        if arr[i] > mx:
            mx = arr[i]
    return mx
dictionary = {"Me":4,"You":10}
for key,value in dictionary.items():
    print(key,value)
test = [100,104,102,109,106,112]
print(max_array(test))