def sift_up(h, i):
    while i > 0:
        p = (i-1) // 2
        if h[p][0]<h[i][0]:
            h[p], h[i] = h[i], h[p]
            i = p
        else:
            break

def sift_down(h, i):
    n = len(h)
    while True:
        lg = i
        l = 2*i + 1
        r = 2*i + 2
        if l < n and h[l][0] > h[lg][0]: 
            lg = l
        if r < n and h[r][0] > h[lg][0]: 
            lg = r
        if lg ==i: break
        h[i],h[lg] = h[lg],h[i]
        i=lg

n = int(input())
a = list(map(int, input().split()))
k = int(input())

h = []
res = []

for i in range(n):
    h.append((a[i], i))
    sift_up(h, len(h)-1)

    if i >= k-1:
        
        while h[0][1] < i-k + 1:
            h[0],h[-1] = h[-1],h[0]
            h.pop()
            if h: sift_down(h, 0)
        res.append(h[0][0])

print(res)
