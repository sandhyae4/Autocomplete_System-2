import utils.transport
import utils.session
# ==========================================
# AUTOCOMPLETE SYSTEM (MODIFIED VERSION)
# ==========================================

class Node:
    def __init__(self):
        self.next_chars = {}   # stores child characters
        self.word_end = False  # marks end of word
        self.count = 0         # frequency of word


class AutoComplete:
    def __init__(self, top_k=2):
        self.head = Node()
        self.prefix = ""
        self.limit = top_k

    # Insert word into Trie
    def add_word(self, word, frequency):
        temp = self.head
        for ch in word:
            if ch not in temp.next_chars:
                temp.next_chars[ch] = Node()
            temp = temp.next_chars[ch]
        temp.word_end = True
        temp.count += frequency

    # DFS to collect words
    def collect_words(self, node, word, result):
        if node.word_end:
            result.append((word, node.count))

        for ch in node.next_chars:
            self.collect_words(node.next_chars[ch], word + ch, result)

    # Search words with prefix
    def find(self, pref):
        temp = self.head
        for ch in pref:
            if ch not in temp.next_chars:
                return []
            temp = temp.next_chars[ch]

        result = []
        self.collect_words(temp, pref, result)

        # Sort by frequency descending
        result.sort(key=lambda x: (-x[1], x[0]))

        return [w for w, _ in result[:self.limit]]

    # Input character
    def type_char(self, ch):
        if ch == '#':
            self.add_word(self.prefix, 1)
            self.prefix = ""
            return []

        self.prefix += ch
        return self.find(self.prefix)


# ==========================================
# DRIVER CODE (MODIFIED)
# ==========================================

# ==========================================
# DRIVER CODE (NEW OUTPUT VERSION)
# ==========================================

if __name__ == "__main__":
    system = AutoComplete(top_k=2)

    # Insert new words
    system.add_word("car", 5)
    system.add_word("card", 3)
    system.add_word("cart", 4)
    system.add_word("carbon", 2)
    system.add_word("dog", 6)

    print(system.type_char('c'))
    print(system.type_char('a'))
    print(system.type_char('r'))
