from collections import deque


class Solution:
    def alienOrder(self, words: List[str]) -> str:

        #make graph

        words_graph = {}
        visited = {}
        result = []

        for word in words:
            for char in word:
                words_graph[char] = []
                visited[char] = 0
        
        for i in range(len(words) - 1):
            
            word1 = words[i]
            word2 = words[i + 1]

            min_len = min(len(word1) , len(word2))

            # abcd -> abc
            if( word1[:min_len] == word2[:min_len] and len(word1) > len(word2)):
                return ""

            for j in range(min_len):

                if(word1[j] != word2[j]):
                    words_graph[word1[j]] = words_graph[word1[j]] + [word2[j]]
                    break


        #make dfs to order

        queue = deque()

        for char in words_graph:

            nei_chars = words_graph[char]

            if( visited[char] == 0):
                queue.append([char, False])

            while(queue):

                current_char, state = queue.pop()

                if(state == False):

                    if(visited[current_char] == 1):
                        return ""
                    
                    if(visited[current_char] == 2):
                        continue
                  
                    visited[current_char] = 1

                    nei_chars = words_graph[current_char]

                    queue.append([current_char, True])
                    
                    for nei in reversed(nei_chars):
                        if(visited[nei] == 1):
                            return ""
                        
                        if(visited[nei] == 0):
                            queue.append([nei, False])
                        
                #returning
                else:
                    visited[current_char] = 2
                    result.append(current_char)

        return "".join(list(reversed(result)))
  