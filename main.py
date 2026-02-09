import heapq
from collections import Counter


class Node:
    def __init__(self, char=None, freq=0):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Needed so heapq can compare Nodes
    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(text: str) -> Node:
    freq = Counter(text)

    #build heap using single letter frequencies
    heap = []
    for char, f in freq.items():
        heapq.heappush(heap, Node(char, f))

    #build tree after combining letters
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(freq=left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]


def generate_codes(node: Node, prefix="", codes=None):
    if codes is None:
        codes = {}

    #if leaf store codes
    if node.char is not None:
        codes[node.char] = prefix
        return codes

    # Traverse left and right
    generate_codes(node.left, prefix + "0", codes)
    generate_codes(node.right, prefix + "1", codes)

    return codes


def huffman_encode(text: str):
    root = build_huffman_tree(text)
    codes = generate_codes(root)

    encoded = "".join(codes[char] for char in text)
    return encoded, codes


# Example usage
text = "Yabba dabba doo"
encoded_text, huffman_codes = huffman_encode(text)

print("Huffman Codes:")
for char, code in huffman_codes.items():
    print(f"{repr(char)}: {code}")

print("\nEncoded string:")
print(encoded_text)
print("\nASCII Encoded string:")
for letter in text:
    print(format(ord(letter), '08b'), end="")
print("")

letters_in_order = "zqxjkvbpgyfmwculdrhsnioate"
frequency_letter = ""
for i in range(len(letters_in_order)):
    for j in range(i+1):
        frequency_letter += letters_in_order[i]

print("")
encoded_text, huffman_codes = huffman_encode(letters_in_order)
print("Huffman Codes for all letters:")
for char, code in huffman_codes.items():
    print(f"{repr(char)}: {code}")
