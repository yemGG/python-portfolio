followingset = set()
followersset = set()

with open("followers.txt", "r", encoding = "utf-8") as file:
    
    for i in file.readlines():
        followersset.add(i)
        
with open("following.txt", "r", encoding = "utf-8") as file:
    
    for i in file.readlines():
        followingset.add(i)
        
with open("takipetmeyenler.txt", "w", encoding = "utf-8") as file:
    file.writelines(followingset- followersset)
    
with open("takipetmedigim.txt", "w", encoding = "utf-8") as file:
    file.writelines(followersset - followingset)