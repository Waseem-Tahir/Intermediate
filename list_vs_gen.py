# generator vs list.
# list take more memory and more time.
# generator take less memory and less time.
import time

t1=time.time()
list1=[n**1 for n in range(1,100000000)]
t2=time.time()
print(f"from list {t2-t1}")   # you can see the memory taken by the list easily from task manager while it running.

t3=time.time()
gene=(i**1 for i in range(1,100000000))
t4=time.time()
print(f"form generator {t4-t3}")