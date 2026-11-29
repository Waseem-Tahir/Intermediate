# return average.
# ave=[]
# def retur_ave(l1,l2):
#     for pair in zip(l1,l2):
#         print(pair)
#         # ave.append(sum(pair)/len(pair))
#     # return ave
# print(retur_ave([1,2,3],[3,4,5]))


one_linel=lambda *args:[sum(pair)/len(pair) for pair in zip(*args)]
print(one_linel([1,2,3,4],[5,6,7,8],[9,10,11,12]))