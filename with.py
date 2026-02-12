with open("chrome.txt", "x") as file:
    file.write("Python programming")

#read
with open("chrome.txt","r") as x:
    print(x.read())