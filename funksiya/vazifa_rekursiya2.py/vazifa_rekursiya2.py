def royxat_max(royxat):
    if len(royxat)==1:
        return royxat[0]
    katta = royxat_max(royxat[1:])
    if royxat[0]>katta:
        return royxat[0]
    else:
        return katta
    print(royxat_max([4,9,2,7,5]))