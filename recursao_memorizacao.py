# Função COM memoization
from functools import lru_cache

@lru_cache(maxsize=None)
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

print(vence(10000))