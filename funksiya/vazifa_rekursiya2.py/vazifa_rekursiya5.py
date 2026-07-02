def sonlar_kopaytmasi(royxat):
    if len(royxat)==0:
        return 1
    if len(royxat)==1:
        return royxat[0]
    return royxat[0] * sonlar_kopaytmasi(royxat[1:1])
print(sonlar_kopaytmasi([2,3,4]))
print(sonlar_kopaytmasi([1,5,2]))