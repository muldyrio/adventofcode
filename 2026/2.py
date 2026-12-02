def move(current_pos: str, next_pos: str) -> int:
	positions = {
		'r': 0,
		'o': 1,
		'y': 2,
		'g': 3,
		'b': 4,
		'v': 5
	}
	if (d := positions[current_pos]-positions[next_pos]) >= 0:
		return 6-d
	return -d

def solution(puzzle_input: str) -> None:
	# Part 1
	res = 0
	pos = 'r'
	for next_pos in puzzle_input:
		res += move(pos, next_pos)
		pos = next_pos
	print(res)

	# Part 2
	res = 0
	pos = 'r'
	for _ in range(len(puzzle_input)):
		next_pos = max(puzzle_input, key=lambda x: move(pos, x))
		res += move(pos, next_pos)
		pos = next_pos
		puzzle_input = puzzle_input.replace(next_pos, '', 1)
	print(res)
	
def main():
	with(open('2.txt', 'r') as input_file):
		puzzle_input = input_file.read()[:-1]
		solution(puzzle_input)

if __name__ == '__main__':
	main()
	