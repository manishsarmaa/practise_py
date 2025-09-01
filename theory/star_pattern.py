from loguru import logger  

# logger.info("This is an info message")

# # star pattern
# for i in range(1, 8,1):
#     logger.info("* "* i)


# # # reverse star pattern
# for i in range(7, 0, -1):
#     logger.info("* "* i)
  

paragraph = """ Ralph Kimball founded the Kimball Group. Since the mid-1980s, he has been the 
data warehouse and business intelligence industry’s thought leader on the dimen
sional approach. He has educated tens of thousands of IT professionals. The Toolkit 
books written by Ralph and his colleagues have been the industry’s best sellers 
since 1996. Prior to working at Metaphor and founding Red Brick Systems, Ralph 
coinvented the Star workstation, the fi rst commercial product with windows, icons, 
and a mouse, at Xerox’s Palo Alto Research Center (PARC). Ralph has a PhD in 
electrical engineering from Stanford University """

graph = paragraph.lower().split(" ")
the_count = 0


logger.info(graph)
for i in graph:
    if i == "the":
        the_count +=1
    else:
        continue
logger.info(f"The word 'the' appears {the_count} times in the paragraph.")
# logger.info(the_count)