# import eCommerce.shipping
# eCommerce.shipping.ship()
#
# from eCommerce import shipping
# shipping.ship()
#
# from eCommerce.shipping import ship
# ship()

import random
import math

for i in range(3):
    print("Random number is : " + str(math.floor(random.random()*10)))
    print(random.randint(10, 20)) # random number between 10 and 20

list = ["sam", "adam", "lucy"]
print(random.choice())
