import numpy as np
def format_memory(num_bytes):
 
    if num_bytes >= 1024 * 1024:
        mb = num_bytes / (1024 * 1024)
        return f"{mb:.2f} MB"   
    
    kb = num_bytes / 1024
    return f"{kb:.2f} KB"

def array_profile(arr):
    print("Shape     :", arr.shape)
    print("Dimensions:", arr.ndim)
    print("Total size:", arr.size, "elements")
    print("dtype     :", arr.dtype)
    print("Memory    :", format_memory(arr.nbytes))
    print("-" * 35)
    
arr_1d = np.arange(10)                        
arr_2d = np.arange(12).reshape(3, 4)          
arr_3d = np.ones((2, 3, 4))                   
arr_4d = np.zeros((2, 2, 3, 3), dtype="int32")
arr_5d = np.ones((2, 2, 2, 2, 2))             

print("--- 1D Array ---")
array_profile(arr_1d)

print("--- 2D Array ---")
array_profile(arr_2d)

print("--- 3D Array ---")
array_profile(arr_3d)

print("--- 4D int32 Array ---")
array_profile(arr_4d)

print("--- 5D Array ---")
array_profile(arr_5d)