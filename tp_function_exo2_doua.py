def analyze_expenses(*args,**kwargs):
    sum_expenses=sum(args)+sum(kwargs.values())
    args_count=len(args)
    kwargs_count=len(kwargs)
    print("Details :")
    for key,values in kwargs.items():
        print(key,values,)
        
analyze_expenses(100,200,150,food=300,transport=100)