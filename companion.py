import util
def main():
	while True:
		util.move_offset((random() * 2, random() * 3 - 1))
		if get_entity_type() == None:
			util.make_random_companion_plant()
			util.make_water()
			continue
		while not can_harvest():
			use_item(Items.Fertilizer)
		companion = get_companion()
		if companion == None:
			util.make_random_companion_plant()
			util.make_water()
			continue
		entity, target_pos = companion
		current_pos = util.get_pos()
		util.move_to(target_pos)
		util.try_harvest()
		util.make_plant(entity)
		util.make_water()
		util.move_to(current_pos)
		util.force_harvest()
		util.make_random_companion_plant()
		util.make_water()
clear()
for i in range(max_drones() - 1):
	spawn_drone(main)
main()
