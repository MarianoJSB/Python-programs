import winshell

try:
    winshell.recycle_bin().empty()
    print("Recycle bin emptied correctly! ✅")
    input()
except:
    print("An error has occurred! ❌")
    input()