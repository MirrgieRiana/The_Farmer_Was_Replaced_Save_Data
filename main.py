import util
while True:
	if can_harvest():
		harvest()
	if num_items(Items.Wood) < num_items(Items.Carrot) and (get_pos_x() + get_pos_y()) % 2 == 0:
		plant(Entities.Tree)
	elif num_items(Items.Hay) < num_items(Items.Carrot):
		plant(Entities.Grass)
	else:
		util.make_soil()
		plant(Entities.Carrot)
	util.water()
	move(East)
	if get_pos_x() == 0:
		move(South)
