def factorial(son):
    faktorial = 1
    for i in range(1, son + 1):
        faktorial *= i
    return faktorial
def r_faktorial(son):
    if son == 1:
        return 1
    return son * r_faktorial(son-1)
son= int(input("son: "))
print(f"{son}! {r_faktorial(son)}")