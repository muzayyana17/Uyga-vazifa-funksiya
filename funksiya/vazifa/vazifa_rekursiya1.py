def juft_sonlar_yegindisi(n):
    if n<=0:
        return 0
    if n % 2 ==0:
        return n+juft_sonlar_yegindisi(n-2)
    else:
        return juft_sonlar_yegindisi(n-1)
    print(juft_sonlar_yegindisi(10))