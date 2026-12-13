class PrefixTree:

    def __init__(self):
        self.trie = {}

    def insert(self, word: str) -> None:
        trie = self.trie
        for c in word:
            if not c in trie:
                trie[c] = { "isEnd": False }
            trie = trie[c]
        trie["isEnd"] = True

    def search(self, word: str) -> bool:
        trie = self.trie
        for c in word:
            if not c in trie:
                return False
            trie = trie[c]
        return trie["isEnd"]

    def startsWith(self, prefix: str) -> bool:
        trie = self.trie
        for c in prefix:
            if not c in trie:
                return False
            trie = trie[c]
        return True