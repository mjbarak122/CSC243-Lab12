from Hall import Hall
from Guest import Guest
from Reserve import reserve

# 1.a Hall
hall = Hall("A", 40)
print(hall)
hall.set_seats(-5)
print(hall.get_seats())
hall.set_seats(150)
print(hall.get_seats())
hall.set_seats(0)
print(hall)

# 1.b Guest
maya = Guest("Maya", 8)
print(maya)
maya.add_tickets(-2)
print(maya.get_tickets())
maya.add_tickets(3)
print(maya)

# 1.c reserve
print(hall.has_seats())
reserve(hall, maya, 5)
print(maya.get_tickets())
hall.set_seats(40)
reserve(hall, maya, 5)
print(maya)
print(hall)
