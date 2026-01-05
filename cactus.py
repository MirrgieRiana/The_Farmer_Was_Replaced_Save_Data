import util
def make_cactus_line():
	for x in range(get_world_size()):
		util.make_plant(Entities.Cactus)
		util.make_water()
		util.move_offset(1, 0)
def sort(axis):
	def main():
		while True:
			if util.get_pos(axis) == get_world_size() - 1:
				break
			if measure() <= measure(util.get_direction(1, axis)):
				util.move_offset(1, axis)
				continue
			swap(util.get_direction(1, axis))
			while True:
				if util.get_pos(axis) == 0:
					break
				if measure(util.get_direction(-1, axis)) <= measure():
					break
				swap(util.get_direction(-1, axis))
				util.move_offset(-1, axis)
	return main
clear()
util.reset()
while True:
	for y in range(get_world_size()):
		while spawn_drone(make_cactus_line) == None:
			do_a_flip()
		util.move_offset(1, 1)
	while num_drones() > 1:
		do_a_flip()
	for axis in range(2):
		for i in range(get_world_size()):
			while spawn_drone(sort(axis)) == None:
				do_a_flip()
			util.move_offset(1, 1 - axis)
		while num_drones() > 1:
			do_a_flip()
	do_a_flip()
	harvest()

print(1 / 0)


while True:
	util.reset()
	for y in range(get_world_size()):
		for x in range(get_world_size()):
			if get_entity_type() != Entities.Cactus:
				harvest()
				util.make_soil()
				plant(Entities.Cactus)
				util.make_water()
			move(East)
		move(North)
	ok = False
	while not ok:
		ok = True
		util.reset()
		for y in range(get_world_size()):
			util.reset_x()
			for x in range(get_world_size() - 1):
				if measure() > measure(East):
					ok = False
					swap(East)
				move(East)
			move(North)
		util.reset()
		for x in range(get_world_size() ):
			util.reset_y()
			for y in range(get_world_size() - 1):
				if measure() > measure(North):
					ok = False
					swap(North)
				move(North)
			move(East)
	util.reset()
	util.force_harvest()
