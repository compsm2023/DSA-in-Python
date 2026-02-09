words=['ball','apple','carrot','dog']
sorted_words=sorted(words,key=lambda x:x[-1])
print(sorted_words)

# Why -1?
# In Python:

# x[0] = first character

# x[1] = second character

# x[-1] = last character