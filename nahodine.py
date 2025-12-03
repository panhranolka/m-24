vstup = input("Zadaj mi co mam heslovat:") # "maturujeme v pythone"
kluc = input("Zadaj mi kluc:")   # "abc"
# novy kluc
novy_kluc = kluc*(len(vstup)//len(kluc))+kluc[:len(vstup)%len(kluc):]
print (len(novy_kluc), len(vstup))
vystup = " "
for i in range(len(vstup)):
    if 97<=ord(vstup[i]) and ord(vstup[i])<=122:     # ak to co idem sifrovat je mala abeceda
        posun = ord(novy_kluc[i])-96
        # vstup[i] idem posunut o posun
        vystup+=chr((ord(vstup[i])-97 + posun)%26+97)
    else:
        vystup += vstup[i]
print(vystup)