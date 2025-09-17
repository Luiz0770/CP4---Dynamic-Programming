# Função SEM memoization
def vence(n: int) -> bool:
    if n == 0:
        return False
    
    if not vence(n - 1):
        return True
    if n >= 2 and not vence(n - 2):
        return True
    if n >= 3 and not vence(n - 3):
        return True
    
    return False

print(vence(17))

# Função com regra matemática
'''
def vence_regra_4(n: int) -> bool:
    return n % 4 != 0
'''
