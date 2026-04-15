# slicing
text = "Nurafsa Samar"

print(len(text))

print(text[0])
print(text[-1])
# print(text[::-1])


# text[idx]
# text[start:end]
# text[start:end:step]

print(text[5:13])
print(text[0:13:2])
s="hello world"
print(s[0:5])
s1="pythonprogramming"
print(s1[6:13])
s3="developer"
print(s3[6:9])
s4="python"
print(s4[::-1])
s5="ABCDEFGHIJ"
print(s5[0::2])
s6="datascience"
print(s6[-7:])
s7="machine"
print(s7[1:6])
s8="123456789"
print(s8[::-2])
s9="madam"
print(s9[::-1])
ss="artificialintelligence"
print(ss[10::])
#use of string functions
text="my name is noor"
print(text.upper())
print(text.isalnum())
print(text.isdigit())
print(text.count("noor"))
print(text.find("y"))
print(text.islower())
print(text.capitalize())
print(text.title())