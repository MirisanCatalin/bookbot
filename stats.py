def get_num_words(text):
    words = text.split()
    return len(words)

def printter(number,path):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"    Found {number} total words")
    print("--------- Character Count -------")

def sort_on(item):
    sorted_dict = dict(sorted(item.items(), key=lambda x: x[1], reverse=True))

    for k,v in sorted_dict.items():
        print(f"{k}: {v}")

def count_characters(text):
    dic = {}
    text =text.lower()
    for char in text:
        if char.isalpha():  # Check if the character is a letter
            if char in dic:
                dic[char] += 1
            else:
                dic[char] = 1
    return dic



