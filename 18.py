def student_detail(*args,**kwargs):
    sum=0
    for data in args:
        sum = sum + data
    for value in kwargs.keys():
        print(f"{value}:{kwargs[value]}")
    print(f"Total Marks:{sum}")
    return

student_detail(10,20,30,40,50,name="Aman",sec="A")