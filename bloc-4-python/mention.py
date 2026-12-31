def mention(note):
    
    if note >= 16:
        return "tres bien "
    elif note >= 14:
        return "bien"
    elif note >= 12:
        return "assez bien"
    elif note >= 10:
        return "passable"
    else :
        return "echec"
    
assert mention(15) == "bien"
print("all good")