from collections import deque


class Solution:
    def isValid(self, s: str) -> bool:

        """
        Para cada char.

        se for start coloco na pilha

        se for fim.
        desempilho e checo se bate com o membro correspondente de um dict de pairs ( "(" : ")" )

        se nao tiver pilha retorna erro
        se o membro do topo nao bater com o par retorna erro

        final do loop se tiver pilha eh erro

        senao eh sucesso
        """

        stack = deque()

        start = ["(", "[" , "{"]
        end =   [")", "]", "}"]

        pairs = {  "(" : ")",
                   "[" :  "]",
                   "{" : "}"
        }

        for char in s:
            
            if(char in start):
                stack.appendleft(char)
            
            if(char in end):

                if not stack:
                    return False

                char_top = stack.popleft()
                pair_char_top = pairs[char_top]

                if not (pair_char_top == char):
                    return False

        
        if(stack):
            return False

        return True