def biner(n):
    if n < 0:
        return "Harus angka positif"
    
    in n == 0:
        return "0"
    in n == 1:
        return "1"

    return biner (n // 2) + str(n % 2)

print(biner(5))
