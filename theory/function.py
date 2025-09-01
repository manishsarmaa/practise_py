# def grassing_cost(length_land, breadth_land, length_garden, breadth_garden, length_home, breadth_home, per_sqft_cost):
#     area_land = length_land * breadth_land
#     area_garden = length_garden * breadth_garden
#     area_home = length_home * breadth_home
#     return ((area_land - area_home) - area_garden) * per_sqft_cost
    
# grass_kharcha = print(grassing_cost(100,100,100,20,80,60,10))

def fina_amount(*args,discount):
    result =0
    for amount in args:
        result+=amount
    print(result)

    amount_after_discount = result - (result*discount)

    return amount_after_discount


final_amount_to_be_paid = fina_amount(100,500,200,300,400,discount=0.5)

print(final_amount_to_be_paid)