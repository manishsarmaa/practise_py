from loguru import logger  


# Question = we've to insert a new number in lst and after adding that numer list will be in sorted form

lst = [5,10,15,50,75]

number_to_insert = 25
index = 0

# step 1 Find index

for i in range(len(lst)):
    if lst[i] > number_to_insert:
        index = index
        break
    else:
        index +=1

# step 2 empty space add

lst.append(" ")

# step 3 overwrite and index 3 ko khali krna

for i in range(len(lst)-1,index,-1):
    lst[i] = lst[i-1]
lst[index] = number_to_insert

# final output

logger.info(lst)




# Question 2 : Descending Order 

lst1 = [202,165,89,76,12]

index1= 0
number = 15

for i in range(len(lst1)):
    if lst1[i] > number:
        index1 += 1
        # break
    else:
        index1 = index1
        break


lst1.append(" ")

for i in range(len(lst1)-1,index1-1,-1):
    lst1[i]=lst1[i-1]

lst1[index1] = number 

logger.info(lst1)


