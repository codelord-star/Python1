#open(filename,mode)
#mode- w-write, r-read, a-append, x-create

#Read
x=open("example.txt","r")
print(x.read())
x.close()

#Write
y=open("demo.txt","w")
y.write("This is python")
y.close()

#Append
z=open("example.txt","a")
z.write("\n This is some appended text")
z.close()

