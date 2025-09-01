from loguru import logger

test_tuple = ([5,6],[6,7,8],[3])

result =()

for i in test_tuple:
    new_tuple = tuple(i)
    result += new_tuple

logger.info(result)

#  Assign -2 
# dono tuple ki power aani chaiye
tuple1 = (10,2,3,5)
tuple2 = (3,6,4,3)

result= ()
for i in range(len(tuple1)):
    result += (tuple1[i] ** tuple2[i],)

logger.info(result)