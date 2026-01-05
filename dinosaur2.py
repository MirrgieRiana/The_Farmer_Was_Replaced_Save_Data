import util
def calculate_table(apple_pos):
	table = {}
	for pos in self:
		table[pos] = 1
	table[apple_pos] = 2
	return table
def concat(list1, list2):
	list3 = []
	for item in list1:
		list3.append(item)
	for item in list2:
		list3.append(item)
	return list3
def check(waitings):
	if len(waitings) == 0:
		return None
	for waiting in waitings:
		if waiting[0] in table and table[waiting[0]] == 2:
			return waiting[1]
	waitings2 = {}
	for waiting in waitings:
		pos2 = (waiting[0][0], waiting[0][1] + 1)
		waitings2[pos2] = concat(waiting[1], [North])
		pos2 = (waiting[0][0] + 1, waiting[0][1])
		waitings2[pos2] = concat(waiting[1], [East])
		pos2 = (waiting[0][0], waiting[0][1] - 1)
		waitings2[pos2] = concat(waiting[1], [South])
		pos2 = (waiting[0][0] - 1, waiting[0][1])
		waitings2[pos2] = concat(waiting[1], [West])
	waitings3 = []
	for pos in waitings2:
		if pos[0] < 0:
			continue
		if pos[1] < 0:
			continue
		if pos[0] >= get_world_size():
			continue
		if pos[1] >= get_world_size():
			continue
		if pos in table and table[pos] == 1:
			continue
		if pos in table2:
			continue
		table2[pos] = None
		waitings3.append((pos, waitings2[pos]))
	return check(waitings3)

clear()
change_hat(Hats.Dinosaur_Hat)
self = [util.get_pos()]
table = calculate_table(measure())
table2 = {}
result = check([(util.get_pos(), [])])
print(result)
