# generator exercise
# this exercise one no and print all the even no less then this no.
def gen(n):
    # for u in range(1,n+1):
    #   if u%2==0:
    #     yield u
    # 2nd method
    for u in range(2,n+1,2):
       yield u

for y in gen(8):
  print (y)
  