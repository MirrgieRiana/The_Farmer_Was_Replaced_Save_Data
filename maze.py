import util
directions = [North, East, South, West]
direction_to_id = {North:0, East:1, South:2, West:3}
dead = False
def check(checking_directions):
	global dead
	if dead:
		return
	elif get_entity_type() == Entities.Treasure:
		harvest()
		util.reset()
		spawn_drone(start)
		dead = True
		return
	elif get_entity_type() != Entities.Hedge:
		dead = True
		return
	checking_directions2 = []
	for checking_direction in checking_directions:
		if can_move(checking_direction):
			checking_directions2.append(checking_direction)
	for i in range(len(checking_directions2)):
		checking_direction = checking_directions2[i]
		if i == len(checking_directions2) - 1:
			walk(checking_direction)()
		elif spawn_drone(walk(checking_direction)) == None:
			walk(checking_direction)()		
def walk(to_direction):
	def main():
		util.move(to_direction)
		checking_directions = []
		for direction in directions:
			if direction == directions[(direction_to_id[to_direction] + 2) % 4]:
				continue
			checking_directions.append(direction)
		check(checking_directions)
	return main
def start():
	clear()
	util.make_plant(Entities.Bush)
	amount = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, amount)
	check([North, East])
start()
