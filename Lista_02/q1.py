n1,n2,n3,n4 = input().split()
for i in n1,n2,n3,n4:
    if i % 2 == 0:
        par = par + 1
    else:       impar = impar + 1
print(par, "valor(es) par(es)")
print(impar, "valor(es) impar(es)")