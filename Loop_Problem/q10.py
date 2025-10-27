import time
waiting_time=1
max_retries=5
attempts=0
while attempts<max_retries:
    print("Attempt",attempts,+1,"-waittime",waiting_time)
    time.sleep(waiting_time)
    waiting_time*=2
    attempts+=1
    
    
    