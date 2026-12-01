# advance sorted
listq=['d','z','s','m','u']
# listq.sort()
print(sorted(listq))
listw=(8,23,22,10,3,5,14)
print(sorted(listw))
liste={'was','mas','irf'}
print(sorted(liste))
print(listq)

cars=[
    {'type':'cc','model':'az1','price':22000},
    {'type':'zz','model':'az6','price':55000},
    {'type':'gg','model':'az3','price':52000},
    {'type':'aa','model':'az9','price':27000}
]
print(sorted(cars,key=lambda d:d['type']))