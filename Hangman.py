import random 
#selecting words from the words list
words_list=['Vintage','Antique','Modern','Cool']
lives=6

chosen_word=random.choice(words_list)
print(chosen_word)

#for creating blanks for the words
placeholder=""
word_length=len(chosen_word)
for position in range(word_length):
    placeholder+="_"
print("Word to guess:"+placeholder)

game_over=False
correct_letters=[]

while not game_over:

#update the  code below to tell user how many lives they have left

   print("*********{lives}/6 LIVES LEFT**********")
   guess=input("Guess a letter:").lower()

   #if user enters a letter already entered 
   if guess in correct_letters:
       print(f"You've already guessed {guess}")
   display=""
   for letter in chosen_word:
       if letter == guess:
           display+=letter
           correct_letters.append(guess)
       elif letter in correct_letters:
           display+=letter
       else:
           display+= "_"
           print("Word to guess:"+display)
    #if the letter is not in the chosen_words
       if guess not in chosen_word:
          lives-=1
          print(f"You guessed {guess}, that's not in the word. You lose a life")

          if  lives==0:
              game_over=True

    #Update the print statement to make the user aware about the corret answer

          print(f"******* IT WAS {chosen_word}! YOU LOOSE********")
          if "_" not in display:
              game_over=True
              print("****** YOU WIN **********")
          print(stages[lives])
   