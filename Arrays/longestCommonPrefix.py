class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        common = ""

        char_diff = False

        min_len =  len(min(strs, key=len))
        
        if(len(strs) == 1):
            return strs[0]

        #varro ate o menor comprimento
        for i in range(min_len):
            
            # varro pares de palavras, - 1 para nao ultrapassar
            for j in range(len(strs) - 1):
                if not( strs[j][i] == strs[j + 1][i]):
                    char_diff = True
                    break
   
            if(char_diff):
                break
            
            common += strs[j][i]
        
        return common