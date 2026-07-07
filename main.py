from stats import  count_words, counter, chars_dict_to_sorted_list
import sys

def print_report(book_path, wordtotal, counting, sorting):
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {book_path}")
	print("----------- Word Count ----------")
	print(f"Found {wordtotal} total words")
	print("--------- Character Count -------")
	for i in sorting:
		if i[0].isalpha():
			print(f"{i[0]}: {i[1]}")
	print("============= END ===============")

def main():
	if len(sys.argv) < 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	book_path = sys.argv[1]

	with open(book_path) as f:
		file_contents = f.read()

	wordtotal = count_words(file_contents)
	counting = counter(file_contents)
	sorting = chars_dict_to_sorted_list(counting)
	print_report(book_path, wordtotal, counting, sorting)


main()
