# def show(n):
#     if(n == 0):
#       return  
#     print(n)
#     show(n-1)

# show(5)


def paras(list, index=0):
   if(index == len(list)):
        return 
   print(list[index])
   paras(list, index+1)
        
        
        
name=["paras","honashetti"]
paras(name)      