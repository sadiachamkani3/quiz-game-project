score = 0
while True:
    answer  = input("what is the capital of France? ")

    if answer == "paris":
        print("you win")
        score += 1
        break
    elif answer == "china":
        print("you are wrong")
        score -= 1
    elif answer == "france":
        print("you are wrong")
        score -= 1
    else:
        print("you lose")

print("score is",score)
