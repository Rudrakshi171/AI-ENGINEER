# Q-1: Write a function get_final_line(filename), which takes filename as input and return final line of the file.

# def get_final_line(filename):
#     with open(filename,'r') as f:
#         lines = f.readlines()
#         if lines:
#             return lines[-1].strip()  # Return the last line without leading/trailing whitespace
#         else:
#             return None  # Return None if the file is empty

# print(get_final_line('sample.txt'))

# Q-2: Read through a text file, line by line. Use a dict to keep track of how many times each vowel (a, e, i, o, and u) appears in the file. Print the resulting tabulation -- dictionary.

# d={
#     'a':0,
#     'e':0,
#     'i':0,
#     'o':0,
#     'u':0
# }


# with open('sample.txt','r') as f:
    
#         for line in f:
#             for char in line:
#                 if char in d:
#                     d[char]+=1
# print(d)                


    








             
                 
