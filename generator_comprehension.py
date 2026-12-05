# generator comprehension
generator_comprehension=(i**2 for i in range(1,30,4))
# for x in generator_comprehension:
print(next(generator_comprehension))
print(next(generator_comprehension))
print(next(generator_comprehension))