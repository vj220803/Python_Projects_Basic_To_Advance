#METHOD 1
'''def calculate_love_score(name1, name2):
    # Combine the two names and convert to lowercase to ensure case-insensitivity
    combined_names = (name1 + name2).lower()

    # Count occurrences of letters in "TRUE"
    # Iterate over each letter in "TRUE" and count its occurrences in the combined names
    true_count = sum(combined_names.count(char) for char in "true")

    # Count occurrences of letters in "LOVE"
    # Iterate over each letter in "LOVE" and count its occurrences in the combined names
    love_count = sum(combined_names.count(char) for char in "love")

    # Combine the counts to form a 2-digit number
    # Use string formatting to concatenate the counts into a single number
    love_score = int(f"{true_count}{love_count}")

    # Print the result in the specified format
    print(f"Love score between {name1} and {name2} is {love_score}")

# Example usage:
name1 = "Angela Yu"
name2 = "Jack Bauer"
calculate_love_score(name1, name2)
'''

#METHOD 2
def calculate_love_score(name1, name2):
    combined_names = name1 + name2
    lower_names = combined_names.lower()
    
    t = lower_names.count("t")
    r = lower_names.count("r")
    u = lower_names.count("u")
    e = lower_names.count("e")
    first_digit = t + r + u + e
    
    l = lower_names.count("l")
    o = lower_names.count("o")
    v = lower_names.count("v")
    e = lower_names.count("e")
    second_digit = l + o + v + e
    
    
    score = int(str(first_digit) + str(second_digit))
    print(f'Love score is :{score}')
    
calculate_love_score("Kanye West", "Kim Kardashian")
