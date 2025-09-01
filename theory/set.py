from loguru import logger

# set1 = [1,2,3,4,5,6]
# set2 = [4,5,6,7,8]

# # missing value in list1
# logger.info(set(set2).difference(set(set1)))

# # additional values in list 1
# logger.info(set(set1).difference(set(set2)))


# # missing values in list 2
# logger.info(set(set1).difference(set(set2)))

# # additional values in list2
# logger.info(set(set2).difference(set(set1)))


# question 2 
ar1= [1,5,10,20,40,80]
ar2= [6,7,20,80,100]
ar3 = [3,4,15,20,30,70,80,120] 

lst =[]

for i in ar3:
    if i in ar1 and i in ar2:
        lst.append(i)
    else:
        continue

# logger.info(set(ar1).intersection(set(ar2).intersection(ar3)))
logger.info(lst)