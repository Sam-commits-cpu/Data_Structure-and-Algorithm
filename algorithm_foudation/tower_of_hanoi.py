# 1. Move only one disk at a time.
# 2. You can only move the topmost disk.
# 3. Never place a larger disk on top of a smaller disk.



def towerofhonai(n,source,temp,destination):
    if n==1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    towerofhonai(n-1,source,destination,temp)
    print(f"Move disk {n} from {source} to {destination}")

    towerofhonai(n-1,temp,source,destination)

towerofhonai(3,"A","B","C")