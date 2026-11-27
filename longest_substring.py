class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Sliding Window: left..right ist der aktuelle Substring ohne Wiederholung.
        # last_index merkt sich für jedes Zeichen, wo es zuletzt vorkam -> O(1)-Lookup.
        last_index = {}
        left = 0
        length_longest = 0
        for right, char in enumerate(s):
            # Duplikat innerhalb des Fensters: left hinter das letzte Vorkommen schieben
            if char in last_index and last_index[char] >= left:
                left = last_index[char] + 1
            last_index[char] = right
            length_longest = max(length_longest, right - left + 1)
        return length_longest


string = "zxyzxyz"
result = Solution().lengthOfLongestSubstring(string)
print(f"longest substring {result}")
