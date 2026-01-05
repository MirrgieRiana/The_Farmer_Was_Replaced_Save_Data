
def get_direction(sign, axis):
	if axis == 0:
		if sign > 0:
			return East
		else:
			return West
	else:
		if sign > 0:
			return North
		else:
			return South
def get_pos(axis = -1):
	if axis == -1:
		return (get_pos(0), get_pos(1))
	if axis == 0:
		return get_pos_x()
	else:
		return get_pos_y()
def move_offset(diff, axis = -1):
	if axis == -1:
		for axis in range(2):
			if not move_offset(diff[axis], axis):
				return False
		return True
	while diff > 0:
		if not move(get_direction(1, axis)):
			return False
		diff -= 1
	while diff < 0:
		if not move(get_direction(-1, axis)):
			return False
		diff += 1
	return True
def move_to(pos, axis = None, no_wrap = None):
	if axis == None:
		for axis in range(2):
			if not move_to(pos[axis], axis, no_wrap):
				return False
		return True
	if no_wrap == True:
		d = pos - get_pos(axis)
	else:
		d = (pos - get_pos(axis) + get_world_size()) % get_world_size()
		if d > get_world_size() / 2:
			d -= get_world_size()
	while d > 0:
		if not move_offset(1, axis):
			return False
		d -= 1
	while d < 0:
		if not move_offset(-1, axis):
			return False
		d += 1
	return True
def reset(axis = -1):
	if axis == -1:
		for axis in range(2):
			if not reset(axis):
				return False
		return True
	return move_to(0, axis)

def make_soil():
	if get_ground_type() != Grounds.Soil:
		till()
def make_plant(entity):
	if get_entity_type() == entity:
		return
	if entity in [Entities.Carrot, Entities.Pumpkin, Entities.Cactus]:
		make_soil()
	if entity in [Entities.Grass, Entities.Bush, Entities.Tree, Entities.Carrot, Entities.Pumpkin, Entities.Cactus]:
		plant(entity)
	else:
		print("Error")
def make_random_companion_plant():
	make_plant([Entities.Grass, Entities.Bush, Entities.Tree, Entities.Carrot][random() * 4])
def make_water():
	if get_water() < 0.5:
		use_item(Items.Water)
def try_harvest():
	if can_harvest():
		harvest()
def force_harvest():
	while not can_harvest():
		do_a_flip()
	harvest()
