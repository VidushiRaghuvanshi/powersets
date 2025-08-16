def powerSet(arr):
    n=len(arr)
    total_subsets = 1<<n
    result=[]
    for subset_index in range(total_subsets):
        subset=[]
        for bit_position in range(n):
            if subset_index & (1<<bit_position):
                subset.append (arr[bit_position])
        result.append(subset)
    print(result)
powerSet(["a","b","c"])               