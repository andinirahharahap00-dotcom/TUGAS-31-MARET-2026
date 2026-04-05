def jumlah(n):
    if n == 0:
        return 0
    return n % 10 + jumlah(n // 10)

print(jumlah(123))