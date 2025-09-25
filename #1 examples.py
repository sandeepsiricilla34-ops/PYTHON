#1 examples
import array
arr=array.array('i',[1,2,3,4,5,6,7,8,9])
print("first element",arr[0])
print("last element",arr[-1])

#2
import array
arr=array.array('i',[10,20,30,40,50,60,70])
slice_arr=arr[2:5]
print("sliced array:",slice_arr)

#3
import array
arr=array.array('i',[10,20,30,40,50,60,70])
slice_arr=arr[-5:-2]
print("sliced array with negative indices:",slice_arr)

#4
import array
arr=array.array('i',[1,2,3,4,5])
sliced_arr=arr[1::2]
print("every second element:",slice_arr)

#5
import array
arr=array.array('i',[5,10,15,20,25,30])
slice_arr=(arr[:4])
total=0
for num in slice_arr:
    total+=num
    print("sliced array:",slice_arr)
    print("sum:",total)

#6
import array
numbers=array.array('i',[1,2,3,4,5])
reversed_arr=numbers[::-1]
print("reversed array:",reversed_arr)