import os

file=open('pid.txt','r')
pid=str(file.read())
os.system('sudo kill '+pid)

print('TASK WITH ID = '+pid+' HAS TERMINATED')
print('CHECK THE PROCESSES BY TYPING :- ps ax | grep main.py')
