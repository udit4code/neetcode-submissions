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

        pattern_to_neighbors_map = { }
        wordList.append(beginWord)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1 :]
                if pattern not in pattern_to_neighbors_map:
                    pattern_to_neighbors_map[pattern] = [ ]
                pattern_to_neighbors_map[pattern].append(word)

        visited = set([ ])
        Q = deque([ ])
        Q.append(beginWord)
        visited.add(beginWord)
        steps = 1
        while Q:
            q_len = len(Q)
            for _ in range(q_len):
                curr_word = Q.popleft()
                if curr_word == endWord:
                    return steps
                for jdx in range(len(curr_word)):
                    pattern = curr_word[:jdx] + "*" + curr_word[jdx+1:]
                    for neiWord in pattern_to_neighbors_map[pattern]:
                        if neiWord not in visited:
                            visited.add(neiWord)
                            Q.append(neiWord)
            steps += 1
        return 0
