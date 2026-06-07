

# Case 1: If file is not present, it will be created
f=open("sample.txt","w")
f.write("Hello World")
f.close()

# Note: After closing, further writes won't work
# f.write('hello')  # This would cause an error

# Case 2: Write multiline strings
f = open('sample1.txt', 'w')
f.write('hello world')
f.write('\nhow are you?')
f.close()


# Case 3: If file already exists, it will be overwritten
f=open("sample.txt","w")
f.write("salman Khan")
f.close