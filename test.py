import os

file_name='Kotigobba 3 _ Pataki Poriyo _ 4K Video Song _ Sudeepa _ Ashika _ Arjun Janya _ShivaKarthik _S.P.Babu [q4NGBp2Tcxw].mp3'
start_time='00:01:15'
end_time='00:01:25'
cmd="ffmpeg -i \""+file_name+"\" -ss "+start_time+" -to "+end_time+" -c copy temp2willdelete.mp3"

os.system(cmd)