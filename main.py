file = open ('output.txt', 'w' )
file.write ('First file\n')
file.close ()

file = open ('output.txt', 'a' )
file.write ('Second file\n')
file.close ()

file = open ('output.txt')
text = file.read ()
file.close ()
print (text)
