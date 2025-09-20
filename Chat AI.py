print("Hello! I am AI Bot. What is your name? : ")

name = input()

print(f"Nice to meet you, {name}!")

print("how are you feeling today? (good/bad/okay/excited/tired) :")
mood = input().lower()

if mood == "good":
    print("I'm glad to here that!")

elif mood == "bad":
    print("I'm sorry to hear. Hope thing get better soon ")

elif mood =="okay":
    print("That's fine. Hope your day gets better!")

elif mood == "exicted":
    print("Wow! That souds amazing!")

elif mood == "tired":
    print("You should take some rest. Helth comes first") 
else:
    print("Humm, I'm not sure how to respod to that, but I hope you're doing well")

print(f"It was nice chatting with you {name}. Goodbye!")
