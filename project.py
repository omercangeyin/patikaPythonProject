list1 = [[1,'a',['cat'],2],[[[3]],2],'dog',4,5]
# İstenilen => output: [1,'a','cat',2,3,'dog',4,5]
list2 = [[1, 2], [3, 4], [5, 6, 7]]
# İstenilen => output: [[[7, 6, 5], [4, 3], [2, 1]]

def flatten(liste):
    sonuc = []
    for eleman in liste:
        if isinstance(eleman, list):
            sonuc.extend(flatten(eleman))
        else:
            sonuc.append(eleman)
    return sonuc

def tersine_dondurme(liste):
    sonuc = []
    for eleman in reversed(liste):
        if isinstance(eleman, list):
            sonuc.append(tersine_dondurme(eleman))
        else:
            sonuc.append(eleman)
    return sonuc

# Görev 1:
print("Girdi 1: ", list1)
print("Flatten: ", flatten(list1))

# Görev 2:
print("Girdi 2: ",list2)
print("Tersine Döndürme: ", tersine_dondurme(list2))