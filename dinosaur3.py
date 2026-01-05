import util

world_size = get_world_size()
other_directions_table = {
	West:[North, South, East],
	East:[North, South, West],
	South:[West, East, North],
	North:[West, East, South]
}
direction_to_dx = { West:-1, East:1, South:0 , North:0}
direction_to_dy = { West:0, East:0, South:-1, North:1 }

def add_self():
	pos = (x, y)
	self.append(pos)
	table[pos] = None
def remove_self():
	pos = self.pop(0)
	table.pop(pos)
def on_move():
	if get_entity_type() != Entities.Apple:
		remove_self()
	add_self()
def move_to(to_pos):
	to_x = to_pos[0]
	to_y = to_pos[1]
	def move_x():
		global x
		global y
		while x > to_x:
			if not move(West):
				return West
			x -= 1
			on_move()
		while x < to_x:
			if not move(East):
				return East
			x += 1
			on_move()
		return None
	def move_y():
		global x
		global y
		while y > to_y:
			if not move(South):
				return South
			y -= 1
			on_move()
		while y < to_y:
			if not move(North):
				return North
			y += 1
			on_move()
		return None
	if abs(to_x - x) > abs(to_y - y):
		result = move_x()
		if result != None:
			return result
		return move_y()
	else:
		result = move_y()
		if result != None:
			return result
		return move_x()

def can_move_pos(pos):
	if pos in table:
		return False
	if pos[0] < 0:
		return False
	if pos[0] >= world_size:
		return False
	if pos[1] < 0:
		return False
	if pos[1] >= world_size:
		return False
	return True

def determine_direction(failed_direction):
	limit = len(self)
	options = []
	for direction in other_directions_table[failed_direction]:
		dx = direction_to_dx[direction]
		dy = direction_to_dy[direction]
		pos = (x + dx, y + dy)
		if not can_move_pos(pos):
			continue
		options.append({
			"direction":direction,
			"pos":pos
		})
	max_area = 0
	max_direction = None
	while len(options) > 0:
		option = options.pop(0)
		def calculate_area():
			accepted = {}
			waitings = [option["pos"]]
			def check(pos):
				if pos in accepted:
					return
				if not can_move_pos(pos):
					return
				accepted[pos] = None
				if len(accepted) >= limit:
					return True
				for i in range(len(options)):
					if options[i]["pos"] == pos:
						options.pop(i)
						i -= 1
				if len(options) == 0 and len(accepted) > max_area:
					return True
				waitings.append((pos[0] - 1, pos[1]))
				waitings.append((pos[0] + 1, pos[1]))
				waitings.append((pos[0], pos[1] - 1))
				waitings.append((pos[0], pos[1] + 1))
			while len(waitings) > 0:
				waitings2 = waitings
				waitings = []
				for waiting in waitings2:
					if check(waiting):
						return len(accepted)
			return len(accepted)
		area = calculate_area()
		if area >= limit:
			return option["direction"]
		if area > max_area:
			max_area = area
			max_direction = option["direction"]
	return max_direction
	
def walk_to(to_pos):
	global x
	global y
	while True:
		failed_direction = move_to(to_pos)
		if failed_direction == None:
			return True
		direction = determine_direction(failed_direction)
		if direction == None:
			return False
		move(direction)
		x = get_pos_x()
		y = get_pos_y()
		on_move()

while True:
	clear()
	change_hat(Hats.Dinosaur_Hat)
	x = get_pos_x()
	y = get_pos_y()
	self = []
	table = {}
	add_self()
	while True:
		if not walk_to(measure()):
			break
