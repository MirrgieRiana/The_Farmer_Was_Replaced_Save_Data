import util
def try_move(pos):
	while True:
		if util.move_to(pos, None, True):
			return True
		ok = False
		for direction in [North, East, South, West]:
			if move(direction):
				ok = True
				break
		if not ok:
			return False
		continue
while True:
	clear()
	change_hat(Hats.Dinosaur_Hat)
	while True:
		pos = measure()
		if not try_move(pos):
			break
