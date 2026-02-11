from functions.get_files_info import get_files_info

# Test 1: Current directory
print("get_files_info('calculator', '.'):")
print("Result for current directory:")
print(f"{get_files_info('calculator', '.')}")
print() # Empty line for readability

# Test 2: 'pkg' directory
print("get_files_info('calculator', 'pkg'):")
print("Result for 'pkg' directory:")
print(f"{get_files_info('calculator', 'pkg')}")
print()

# Test 3: '/bin' directory (Should fail)
print("get_files_info('calculator', '/bin'):")
print("Result for '/bin' directory:")
print(f"{get_files_info('calculator', '/bin')}")
print()

# Test 4: '../' directory (Should fail)
print("get_files_info('calculator', '../'):")
print("Result for '../' directory:")
print(f"{get_files_info('calculator', '../')}")