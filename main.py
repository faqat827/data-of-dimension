import numpy as np
def format_memory(num_bytes):
 
    if num_bytes >= 1024 * 1024:
        mb = num_bytes / (1024 * 1024)
        return f"{mb:.2f} MB"   
    
    kb = num_bytes / 1024
    return f"{kb:.2f} KB"