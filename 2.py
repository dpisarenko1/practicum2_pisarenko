def cntry(country):
    words=country.split()
    sl=[]
    for part in words:
        sl.append(part)
    return sl
country=input()
print(cntry(country)[0])
print(cntry(country)[1])