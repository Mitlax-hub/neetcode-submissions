class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i, j = 0, 0
        n, m = len(word), len(abbr)

        while i < n and j < m:
            if abbr[j].isdigit():
                if abbr[j] == "0":
                    return False
                s_a = 0
                while j < m and abbr[j].isdigit():
                    s_a = s_a * 10 + int(abbr[j])
                    j += 1
                i += s_a
            else:
                if word[i] != abbr[j]:
                    return False
                i += 1
                j += 1

        return i == n and j == m
