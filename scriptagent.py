name = input("Enter your real name, agent:")
gadget = input("Enter Your favourite gadget:")
agent_number = 7
speed_rating = 9.5
mission_count = 12
height_m = 1.65
is_active = True
print("Name:", name, "-> type:", type(name))
print("Gadget:", gadget, "-> type:", type(gadget))
print("agent_number:", agent_number, "-> type:", type(agent_number))
print("speed_rating:", speed_rating, "-> type:", type(speed_rating))
print("mission_count:", mission_count, "-> type:", type(mission_count))
print("height_m:", height_m, "-> type:", type(height_m))
print("is_active:", is_active, "-> type:", type(is_active))
agent_number_text = str(agent_number)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

print("agent_number_text:", agent_number_text, "-> type:", type(agent_number_text))
print("mission_count_text:",mission_count_text , "-> type:", type(mission_count_text))
print("speed_rating_text:",speed_rating_text,"-> type:", type(speed_rating_text))
print("status_text:", status_text, "-> type:", type(status_text))

first_three = name[0:3]
last_letter = name[-1:]
codename = first_three + last_letter
print("first three letters of name:", first_three)
print("last letter of name:", last_letter)
print("secret code name:", codename)

reversed_gadget = gadget[::-1]
print("Reversed gadget name:", reversed_gadget)

badge_line1 = "AGENT" + codename.upper()
badge_line2 = "ID:" + agent_number_text + "| MISSION" + mission_count_text
badge_line3 = "SPEED:" + speed_rating_text + "| ACTIVE:" + status_text
badge_line4 = "SECRET GADGET CODE:" + reversed_gadget.upper()

print("")
print("====SECRET AGENT BADGE====")
print(badge_line1)
print(badge_line2)
print(badge_line3)
print(badge_line4)
print("===========================")
