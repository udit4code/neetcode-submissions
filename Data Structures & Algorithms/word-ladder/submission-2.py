from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # Can we pregenerate neighbors for each word ? 
        # Eg : beginWord = "cat", endWord = "sag", wordList = ["bat","bag","sag","dag","dot"]
        # Here, cat -> $at , c$t, ca$ -
        #  bat -> $at, b$t, ba$ 
        #  sag -> $ag, s$g, sa$
        #  dag -> $ag, d$g, da$
        #  dot -> $ot, d$t, do$ 
        #  bag -> $ag, b$g, ba$
        # So, $at -> {bat, cat} , $ag -> {dag, bag, sag} and so on -> We need to come up with pattern_to_words_map map
        if endWord not in wordList:
            return 0

        nei = collections.defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1 :]
                nei[pattern].append(word)

        visit = set([beginWord])
        q = deque([beginWord])
        res = 1
        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1 :]
                    for neiWord in nei[pattern]:
                        if neiWord not in visit:
                            visit.add(neiWord)
                            q.append(neiWord)
            res += 1
        return 0
