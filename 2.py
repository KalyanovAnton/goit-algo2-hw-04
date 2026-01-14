class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key, value=None):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for put: key = {key} must be a non-empty string")

        current = self.root
        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        if current.value is None:
            self.size += 1
        current.value = value

class Homework(Trie):
    def count_words_with_suffix(self, pattern: str) -> int:
        if not isinstance(pattern, str):
            raise TypeError(f"Pattern must be a string, got {type(pattern).__name__}")
        if not pattern and self.size > 0:
            return self.size

        count = 0

        def dfs(node: TrieNode, current_word: str):
            nonlocal count
            
            if node.value is not None:
                if current_word.endswith(pattern):
                    count += 1
        
            for char, next_node in node.children.items():
                dfs(next_node, current_word + char)

        dfs(self.root, "")
        return count

    def has_prefix(self, prefix: str) -> bool:
        if not isinstance(prefix, str):
            raise TypeError(f"Prefix must be a string, got {type(prefix).__name__}")
        
        if not prefix:
            return True

        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
        return True

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    assert trie.count_words_with_suffix("e") == 1  
    assert trie.count_words_with_suffix("ion") == 1  
    assert trie.count_words_with_suffix("a") == 1 
    assert trie.count_words_with_suffix("at") == 1  
    print("Тести для суфіксів пройдено!")

    assert trie.has_prefix("app") == True  
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True 
    assert trie.has_prefix("ca") == True
    print("Тести для префіксів пройдено!")