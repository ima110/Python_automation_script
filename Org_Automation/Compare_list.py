raw = ["V1_abcd","V2_cejn","V300_dnmewx","V300_cenjc","V301_ceiknce"]
tags=[]
def file_read():
    if raw:
        for i in raw:
            k=i.split("_")
            tags.append(k[0])
        #return tags   
    else:
        print("list is empty")
file_read()

if tags:
    seen= set()
    duplicates=set()
    for tag in tags:
        if tag in seen:
            duplicates.add(tag)
        else:
            seen.add(tag)
    if duplicates:
        print("There are some duplicate tags in the list, duplicate tags are mentioned in below list")
        print(duplicates)
else:
    print("tags list is empty")                    

 

