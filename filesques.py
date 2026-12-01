f=open("poem.txt")
content=f.read()
if("twinle" in content):
    print("twinkle is present")
else:
    print("twinle is not present")
    
f.close()        