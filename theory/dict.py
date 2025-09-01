from loguru import logger

labour_with_cost = {"Mahesh": 500, "Mithilesh": 400, "Ramesh": 400, "Sumesh": 300,"Jagmohan": 1000,"Rampyare": 800}

logger.info("Labour costs: {}", labour_with_cost)
logger.info("Labour costs (items): {}", labour_with_cost.items())
logger.info("Labour costs (keys): {}", labour_with_cost.keys())
logger.info("Labour costs (values): {}", labour_with_cost.values())

name = "Manish Sharma"

letter_count = {}

for char in name:
    if char in letter_count:
        letter_count[char] += 1
    else:
        letter_count[char] = 1

logger.info("Letter count: {}", letter_count)
