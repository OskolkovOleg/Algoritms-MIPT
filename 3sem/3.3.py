def alg(n, m, a, b):
    ans = []
    
    # Находим элемент k
    prev = 1
    cur = 1
    while a[prev-1] <= a[cur-1]:    
        if cur*2 > b[-1]:
            break
        prev = cur
        cur *= 2
    l, r = prev, cur
    
    mid = (l+r)//2
    while l-r == 1:
        mid = (l+r)//2
        if a[mid] > a[mid+1]:
            l = mid
        elif a[mid] < a[mid+1]:
            r = mid+1
        else:
            ans.append(a[mid])
            break
    
    for i in range(m-1, 0, -1):
        mid = (l+r)//2
    
        while l-r == 1:
            mid = (l+r)//2
            if a[mid] > a[mid+1]:
                l = mid
            elif a[mid] < a[mid+1]:
                r = mid+1
            else:
                ans.append(a[mid])
                break
    
    print(prev, cur)
    return ans
    
n = 5
m = 3
#a = [1,2,3,4,5]
b = [1,3,5]

# print(alg(n, m, a, b))


def bin_search(a, x, n):
    l = 0
    r = n    
    while r-l > 1:
        mid = (l+r)//2
        if a[mid] < x:
            l = mid
        elif a[mid] > x:
            r = mid+1    
        return mid
    return -1
a = [1,2,3,4,5]
print(bin_search(a, 1, len(a)))
