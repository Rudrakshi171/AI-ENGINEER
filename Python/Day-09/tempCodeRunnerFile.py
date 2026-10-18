l=['hello \n','hi\n','how are you \n','I am fine ']

f=open('sample.txt','w')

f.writelines(l)

f.close()