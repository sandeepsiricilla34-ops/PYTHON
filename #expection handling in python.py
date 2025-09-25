#expection handling in python
try:
 f=open("data.txt")
except Exception as e:
  print("error:",e)
finally:
  print("file handling attempted")

