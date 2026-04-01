


def alg(n, a):
    prev = 1
    cur = 1
    m = 0
    
    
    while a[prev-1] <= a[cur-1]:    
        if cur*2 > n:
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
    
    print(prev, cur)
    return mid
    
n = 10
#    1  2   4       8
a = [1, 2,3,4,5,6,7,6,5,4]

print(alg(n, a))