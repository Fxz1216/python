def Find(a, n, x):
    i = 0
    while i < n:
        if a[i] == x:
            break
        i += 1
    if i < n:
        return True
    else:
        return False
