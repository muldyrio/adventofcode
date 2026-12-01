from math import prod

def solution(puzzle_input: str) -> None:
	# Process input
	ids = list(map(int, puzzle_input.split('\n')))
	ids_sorted = sorted(set(ids), key=lambda x: ids.count(x))

	# Part 1
	print(prod(ids_sorted[-3:]))

	# Part 2
	print(prod(ids_sorted[:3]))

def main():
	with(open('1.txt', 'r') as input_file):
		puzzle_input = input_file.read()[:-1]
		solution(puzzle_input)

if __name__ == '__main__':
	main()
	