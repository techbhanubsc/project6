import random
word_list=["apple","ball","cat","dog","elephant","frog","goat","helicopter"]
choosen_word=random.choice(word_list)
print(choosen_word)
lives=6
blanks=""
for position in range(len(choosen_word)):
    blanks+="_"
print(blanks)
correct_letter=[]
game_over=False
while not game_over:
    user_guess=input("Guess any letter:").lower()
    display=""
    for letter in choosen_word:
        if user_guess==letter:
            display+=letter
            correct_letter.append(letter)
        elif letter in correct_letter :
            display+=letter
        else:
            display+="_"
    print(display)



    if user_guess not in choosen_word:
        lives-=1
        if lives ==0:
            game_over=True

    if "_" not in display:
        game_over=True
        print("You win")

    
