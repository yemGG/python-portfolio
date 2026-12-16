import random

x = 0
y = int(input("Kişi sayısı: "))

for i in range(10000):
	l1 = []
	for i in range(y):
		l1.append(random.randint(1,365))

	for i in l1:
		if l1.count(i) >= 2:
			l1.remove(i)
			l1.remove(i)
			for j in l1:
				if l1.count(j) >= 2:
					x+=1
					break
			
			
print(x/100)