# generator
# every generator is iterator but every iterator is not generator.
# iterator access the eter values but generator generates values.
# to access generator yield key is used and next() func is used.
# purpose of generator used is to in complex program that takes more memory and time 
#                      because of store in one varieble so generator is used to access fast.

def gen():
    yield 4
    yield 'mas'
    yield [2,3,4]
result_gen=gen()

# print(next(result_gen) )
# print(next(result_gen))

for result in result_gen:
    print(result)

# for y in result_gen:
    # print(y)

# print(result_gen)

# 2nd method --> it say that every generator is iterable
def gen2():
    yield 2
    yield 'was'
    yield (3,6,9)
g=gen2()
h=iter(g)
for result2 in h:  # --> in this line you can understand that every generator is iterable.
    print(result2)



