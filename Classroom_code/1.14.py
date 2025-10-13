def maxe(a, n):
    maxi = 0
    for i in range(1, n):
        if a[i] > a[maxi]:
            maxi = i
    return a[maxi]
