print("Hello! I am AI Bot. What is your name? : ")

name = input()

print(f"Nice to meet you, {name}!")

print("how are you feeling today? (good/bad) :")
mood = input().lower()

if mood == "good":
    print("I'm glad to here that!")

elif mood == "bad":
    print("I'm sorry to hear. Hope thing get better soon ")
else:
    print("I see. sometimes it's hard to put feelings into words")

print(f"It was nice chatting with you {name}. Goodbye!")