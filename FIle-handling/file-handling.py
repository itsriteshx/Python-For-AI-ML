 
# ============================================================================
# PART 1: BASIC FILE WRITING
# ============================================================================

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

# Using append mode instead of write mode to add content without overwriting
f=open("sample1.txt","a")
f.write("\nI am fine")
f.close()

# Using writelines() to write multiple lines at once
L = ['hello\n', 'hi\n', 'how are you\n', 'I am fine']
f=open("sample.txt","w")
f.writelines(L)
f.close()



# ============================================================================
# PART 2: BASIC FILE READING
# ============================================================================
 # Reading entire file using read()
f = open('sample.txt', 'r')
s = f.read()
print(s)
f.close()
 

# Reading up to n characters
f = open('sample.txt', 'r')
s = f.read(10)
print(s)
f.close()
 
# Reading line by line using readline()
f = open('sample.txt', 'r')
print(f.readline(), end='')
print(f.readline(), end='')
f.close()
 
# Reading entire file using readline() with loop
f = open('sample.txt', 'r')
while True:
    data = f.readline()
    if data == '':
        break
    else:
        print(data, end='')
f.close()



# ============================================================================
# PART 3: CONTEXT MANAGER (WITH STATEMENT)
# ============================================================================

# With statement automatically closes the file after usage
with open('sample1.txt', 'w') as f:
    f.write('selmon bhai')
 
# File is automatically closed, so this would cause error:
# f.write('hello')  # Would fail
 
# Reading with context manager
with open('sample.txt', 'r') as f:
    print(f.readline())
 
# Moving within a file - reading chunks
with open('sample.txt', 'r') as f:
    print(f.read(10))
    print(f.read(10))
    print(f.read(10))
    print(f.read(10))

# Loading large files in memory efficiently using chunks
big_L = ['hello world ' for i in range(1000)]
with open('big.txt', 'w') as f:
    f.writelines(big_L)
 
with open('big.txt', 'r') as f:
    chunk_size = 10
    while len(f.read(chunk_size)) > 0:
        print(f.read(chunk_size), end='***')
        f.read(chunk_size)
 
# seek() and tell() functions
with open('sample.txt', 'r') as f:
    f.seek(15)
    print(f.read(10))
    print(f.tell())
    
    print(f.read(10))
    print(f.tell())
 
# seek during write
with open('sample.txt', 'w') as f:
    f.write('Hello')
    f.seek(0)
    f.write('Xa')
 