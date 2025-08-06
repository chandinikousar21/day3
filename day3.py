####unique####
#list_1 = [3,6,5,-1,5,6,3]
#first_sum= sum(list_1)
#second_sum = sum(set(list_1))*2
#res = second_sum-first_sum
#print(res)

####factorial####
#n = int(input("enter input :"))
#fact = 1
#for i in range(n,1,-1):
#    fact = fact * i
#print(fact)
#### print sum of 1st 10 multiples of given number ####
#num = 5
#sum_multiples = sum(num * i for i in range(1,11))
#print("sum of first 10 multiples of",num,"is:",sum_multiples)

#or else#
#n = int(input())
#s = 0
#for i in range(1,11):
 #   s+=n*i
    ###linear search##
  # list__1 = [1,7,9,4,6,2]
   # target = 7
    #for i in range(len(list_1)):
        #if target==list_1[i]:
            #print(i)
            #break
###binary search###
#list_1 = [1,2,3,4,5,6,7,8,9,10]
#target = 8
#start = 10
#end = 9
#index = -1
#while(start<=end):
 #   middle = (start+end)//2
  #  if list_1[middle]==target:
   #     index =(middle)
    #elif list_1[middle]>target:
     #   end = middle-1
    #elif list_1[middle]<target:
     #   start=middle+1
#print(index)


##right angle triangle##
#n = 4
#for i in range(1,n+1):
 #   print("* "*i)

##inverted  angle triangle##
#n = 4
#for i in range(n,0,-1):
 #   print("* "*i)

##NUMBER TRIANGLE##
#n = 8
#for i in range(1,n+1):
 #   for j in range(1,i+1):
  #      print(j,end=" ")
   # print()
##INVERSE NUMBER TABLE##
#n=int(input())
#for i in range(n,0,-1):
 #   for j in range(1,i+1):
  #      print(j,end=" ")
   # print()    

##PYRAMID TRIANGLE##
n=int(input())
for i in range(1,n+1):
    print(" "* (n-i)+"* "*i)