def min_max(royxat):
    kichik=royxat[0]
    katta=royxat[0]
    for i in royxat:
        if i < kichik:
            kichik=i
        if i > katta:
            katta=i
    return(kichik, katta)
print(min_max([10,5,20,8,15]))