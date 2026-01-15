f = open("my_file.txt", "r")
print(f.read())
f.close()

f = open("my_file.txt", "w")
print(f.writelines())
f.close()

f = open("my_file.txt", "r")
print(f.readlines())
f.close()

