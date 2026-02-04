import time
import requests as req
from datetime import datetime, timedelta
import threading
from configdata import *
import mysql.connector
import os
import random


pidd=str(os.getpid())
file=open('pid.txt','w')
file.write(pidd)
file.close()

try:
    file=open('last_update_id.txt','r')
    contt=file.read()
    update_id=int(contt)
    file.close()
except:
    update_id=0


print("The Bot is UP and Running ....\n")

def get_post_update(what=0):
    global update_id
    base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/getUpdates?offset=-1'
    try:
        res=req.get(base_link)
        a=res.json()
        try:
            latest_post=a['result'][-1]
            #print(latest_post['update_id'])

            
            if update_id==latest_post['update_id']:
                pass
            else:
                update_id=latest_post['update_id']
                file=open('last_update_id.txt','w')
                file.write(str(update_id))
                file.close()
                
                cid=latest_post['message']['chat']['id']
                

                if str(cid)==CHAT_ID:

                    if 'pinned_message' in latest_post['message']:
                        pass
                    elif what==1:
                        text=latest_post['message']['text']
                        text=text.replace('@Audio_nikal_re_bot','')
                        cmd_list=['/getvideo','/getaudio','/trim']
                        
                        if text in cmd_list:
                            return text
                        else:
                            pass
                     
                    else:
                        if 'text' in latest_post['message']:
                            try:
                                text=latest_post['message']['text']
                            except:
                                text=None
                        elif 'audio' in latest_post['message']:
                            try:
                                text=[]
                                
                                file_id=latest_post['message']['audio']['file_id']
                                file_name=latest_post['message']['audio']['file_name']
                                text.append(file_name)

                                base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/getFile'
                                para={'file_id':file_id}
                                try:
                                    res=req.get(base_link,data=para)
                                    a=res.json()                                    
                                    path=a['result']['file_path']
                                    text.append(path)
                                except:
                                    text=None
                            except:
                                text=None
                        return text        
                else:
                    pass

        except:
            pass
    except:
        pass

    #print(latest_post)


def send_maal(file_name,formate):
    if formate=='a':
        base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendAudio'
        para={'chat_id':CHAT_ID,'caption':'~~~ Le theraa Maal ~~~'}
        my_file=open(file_name,'rb')
        files={'audio':my_file}
    else:
        base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendVideo'
        para={'chat_id':CHAT_ID,'caption':'~~~ Le theraa Maal ~~~'}
        my_file=open(file_name,'rb')
        files={'video':my_file}

    try:
        res=req.post(base_link,data=para,files=files)
        #print(res.json())
        base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendMessage'
        para={'chat_id':CHAT_ID,'text':'😈'}
        res=req.post(base_link,data=para)
    except Exception as e:
        print(str(e))
    os.remove(file_name)


def download(link,formate,retn=0):
    
    if formate=='a':
        cmd="sudo yt-dlp -f 'ba' -x --audio-format mp3 "+link
    else:
        cmd="sudo yt-dlp -f 'mp4' "+link
    
    l=os.popen('ls').read()
    l=l.split('\n')
    old_list=l
    l=len(l)
    
    os.system(cmd)

    while True:
        time.sleep(0.002)
        l2=os.popen('ls').read()
        l2=l2.split('\n')
        file_list=l2
        l2=len(l2)
        for i in file_list:
            if i not in old_list:
                time.sleep(2)
                if retn==0:
                    send_maal(i,formate)
                
                break
        break
    return i

def tell_download(data):
    path=data[1]
    link='https://api.telegram.org/file/bot'+BOT_API_KEY+'/'+path
    r=req.get(link,allow_redirects=True)
    file_name=data[0]
    open(file_name, 'wb').write(r.content)
    return(file_name)


def trim_and_send(url,start_time,end_time):  
    if "<class \'list\'>"!=str(type(url)):
        file_name=download(url,'a',1)
    else:
        file_name=tell_download(url)
    
    try:
        if end_time!=None:
            cmd="ffmpeg -i \""+file_name+"\" -ss "+start_time+" -to "+end_time+" -c copy temp2willdelete.mp3"
        else:
            cmd="ffmpeg -i \""+file_name+"\" -ss "+start_time+" -c copy temp2willdelete.mp3"

        os.system(cmd)
        l=os.popen('ls').read()
        l=l.split('\n')
        if 'temp2willdelete.mp3' in l:
            new_file='c_'+file_name
            os.system("mv temp2willdelete.mp3 \'"+new_file+"\'")
            send_maal(new_file,'a')
            os.remove(file_name)
            return True
        else:
            os.remove(file_name)
            return False
    except:
        return False

    
    

def start_task(cmd):

    def send_stick():
        try:
            sst_id=['CAACAgIAAxkBAAMeYm6LCpM1_lx4UxwiazzgfBtosOkAAukAA_cCyA8ZW7FFiI_OiyQE','CAACAgIAAxkBAAMdYm6IzLevLBPD_3trwWXwihYRmeIAAtQAA_cCyA_2v4u6o5Vx9SQE','CAACAgIAAxkBAAMUYm5O0qwNeranJn43AUACKrPuP0AAAtwAA_cCyA9Q2LwGe73wfCQE']
            st_id=random.choice(sst_id)

            base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendSticker'
            para={'chat_id':CHAT_ID,'sticker':st_id}
            res=req.post(base_link,data=para)
        except:
            pass

    base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendMessage'
    
    if cmd!='/trim':
        para={'chat_id':CHAT_ID,'text':'Link send kar re kuthe \nkam se kam ye kam tho kar alsi kahika'}
    else:
        para={'chat_id':CHAT_ID,'text':'Link ya Koi Audio send kar re kuthe \nkam se kam ye kam tho kar alsi kahika'}

    try:
        res=req.post(base_link,data=para)
        while True:
            time.sleep(0.002)
            url=None
            url=get_post_update()

            try:
                if "<class \'list\'>"==str(type(url)):
                    pass
                else:
                    res=req.get(url)
                    if cmd!='/trim':
                        para['text']='Ruko thodider\nOGC nikal raha hu'
                        base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendMessage'
                        res=req.post(base_link,data=para)

                if cmd=='/getaudio':
                    formate='a'
                elif cmd=='/getvideo':
                    formate='v'
                elif cmd=='/trim':
                    base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendMessage'
                    para={'chat_id':CHAT_ID,'text':'Start and end time send kar in the formate MM:SS or HH:MM:SS \neg:- 1>     00:00 to 01:30 \n       2>     01:50 to 02:50 \n       3>     01:50 \n   ( give only start time if end time is full length )'}
                    try:
                        res=req.post(base_link,data=para)
                        c=0
                        while True:
                            time_stamp=None
                            time.sleep(0.002)
                            time_stamp=get_post_update()
                            if time_stamp==None:
                                continue
                            else:                                
                            
                                time_stamp=time_stamp.split()
                                
                                start_time=time_stamp[0]
                                start_time=start_time.strip()
                                if len(time_stamp)==1:
                                    end_time=None
                                else:
                                    end_time=time_stamp[-1]
                                    end_time=end_time.strip()

                                send_stick()
                                reslt=trim_and_send(url,start_time,end_time)
                                if reslt==True:
                                    break
                                else:
                                    c+=1
                                    base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendMessage'
                                    if c>2:
                                        para={'chat_id':CHAT_ID,'text':'Bohuth hogaya ab kud kar ....'}
                                        try:
                                            res=req.post(base_link,data=para)
                                            break
                                        except:
                                            break
                                    else:    
                                        para={'chat_id':CHAT_ID,'text':'send start and end time properly ,nahi tho kud karna padega....'}
                                        try:
                                            res=req.post(base_link,data=para)
                                        except:
                                            break                                          

                    except:
                        pass
                    break

                send_stick()

                download(url,formate)
                
                break
            except Exception as e:
                if 'None' in str(e):
                    pass
                else:
                    para['text']='Ank kolke link copy past kar\ngalath link detha hai 😠....\nab thu phir shuru se start kar'
                    base_link='https://api.telegram.org/bot'+BOT_API_KEY+'/sendMessage'
                    try:
                        res=req.post(base_link,data=para)
                        break
                    except:
                        pass


            
        
        
    except:
        pass

while True:
    time.sleep(0.002)
    text=None
    text=get_post_update(1)
    if text!=None:
        start_task(text)
