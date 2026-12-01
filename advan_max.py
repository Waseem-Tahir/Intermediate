# advance max and min.
students_record={
    'irfan' :  {'isl':34,'pst':45,'math':45},
    'waseem' : {'isl':33,'pst':43,'math':55},
    'maisum' : {'isl':55,'pst':49,'math':66}
}

print(min(students_record,key=lambda item:students_record[item]['pst']))


students_record1=[
    {'name':'maisum','age':23, 'college':'dac'},
    {'name':'waseem','age':21,'college':'bup'},
    {'name':'irfan','age':21,'collge':'tem'}
]
print(max(students_record1,key=lambda item:item.get('age')))


records={'Muhammad Maisum','Waseem Tahir','Irfan Khan'}
print(max(records,key=lambda i:len(i)))