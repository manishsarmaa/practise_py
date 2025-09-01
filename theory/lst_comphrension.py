from loguru import logger

new_lst =[]
for i in range(1,11):
    if i % 2== 0:
        new_lst.append("Even")
    else:
        new_lst.append("Odd")

logger.info(new_lst)


# lst _comphrension ke benefit ye h ki phele hme 5-6 loc write krna pdta tha now u can see niche vala example
# lst_Comphrension

new_lst1 = ["Even" if i%2==0 else "Odd" for i in range(1,11)]

logger.info(new_lst1)

