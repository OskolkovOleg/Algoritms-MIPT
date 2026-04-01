def sift_up(h, i):
    while i > 0:
        p = (i-1) // 2
        if h[p]>h[i]:
            h[p],h[i] = h[i],h[p]
            i=p
        else:
            break


def sift_down(h, i):
    n = len(h)
    while True:
        s = i
        l = 2*i + 1
        r = 2*i + 2
        if l < n and h[l] < h[s]: 
            s = l
        if r < n and h[r] < h[s]: 
            s = r
        if s==i: break
        h[i],h[s] = h[s], h[i]
        i = s


n = int(input())
h = list(map(int, input().split()))

heap = []
for x in h:
    heap.append(x)
    sift_up(heap, len(heap) - 1)

res = 0
while len(heap) > 1:
    heap[0],heap[-1] = heap[-1],heap[0]
    a = heap.pop()
    if heap: sift_down(heap, 0)

    heap[0],heap[-1] = heap[-1],heap[0]
    b = heap.pop()
    if heap: 
        sift_down(heap, 0)


    s = a + b
    res += s
    heap.append(s)
    sift_up(heap, len(heap) - 1)

print(res)
