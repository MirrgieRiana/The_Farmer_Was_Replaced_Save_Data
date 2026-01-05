import util
def make_pumplin_line():
	for x in range(get_world_size()):
		util.make_plant(Entities.Pumpkin)
		util.make_water()
		util.move_offset(1, 0)
	ok = False
	while not ok:
		ok = True
		for x in range(get_world_size()):
			if not can_harvest():
				ok = False
			if get_entity_type() != Entities.Pumpkin:
				ok = False
				util.make_plant(Entities.Pumpkin)
				util.make_water()
			util.move_offset(1, 0)
clear()
while True:
	for y in range(get_world_size()):
		while spawn_drone(make_pumplin_line) == None:
			do_a_flip()
		util.move_offset(1, 1)
	while num_drones() > 1:
		do_a_flip()
	do_a_flip()
	harvest()
	