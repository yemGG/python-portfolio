file1 = open("Birlesik.txt", "r", encoding = "utf-8")
file2 = open("Birlesikcopy.txt", "r+", encoding = "utf-8")


list1 = list()


for i in file1.readlines():
    
    list1.append(i.split("/")[6])

list1.sort()
   
print(list1)



























file1.close()
file2.close()