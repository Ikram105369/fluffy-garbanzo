with open('Ikram.txt') as fp:
    data1 = fp.read()

with open('Ikram2.txt') as fp:
    data2 = fp.read()
data1 += "\n"
data1 += data2
print("Soup")
with open('Merged_File.txt', 'w') as fp:
    fp.write(data1)
  