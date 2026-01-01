'''
13. Get a string from an input string where all occurrences of first character replaced
with '$', except first character. [eg: onion -&gt; oni$n]
'''

user_input = input("Enter a string: ")

if len(user_input) > 0:
    first_char = user_input[0]
    
    rest_of_string = user_input[1:]
    
    modified_rest = rest_of_string.replace(first_char, '$')
    
    final_string = first_char + modified_rest
    
    # Print the result
    print(f"Original string: {user_input}")
    print(f"Modified string: {final_string}")
    
else:
    print("The input string is empty.")



