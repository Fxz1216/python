def separate_odd_even(lst):
    odd = [x for x in lst if x % 2 != 0]
    even = [x for x in lst if x % 2 == 0]
    return odd + even
