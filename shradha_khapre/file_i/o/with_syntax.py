# with open("shradha_khapre/file_i/o/raju.txt", "r+")as f:
#     data= f.read()
#     data = data.replace("paras", "rohit")
#     f.seek(0)
#     f.write(data)
#     f.truncate()
#     print(data)

def find():
    line_no = 1
    data = True
    word= "akkol"
    with open("shradha_khapre/file_i/o/raju.txt", "r") as f:
        while data:
          data = f.readline()
          if word in data:
              print(line_no)
              return 
          line_no+=1
    return -1       


find()