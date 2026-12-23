import random
moves=("paper","rock","scissors")
def choices(user):
    computer=random.choice(moves)
    if user not in moves:
        return "invalid choice,please try again!"
    elif user==computer:
        return f"🧑‍🎤{user}:🤖{computer} Match draw"
    if (user =="rock" and computer =="scissors") or  (user =="scissors" and computer =="paper") or(user =="paper" and computer =="rock"):
        return f"🧑‍🎤{user}:🤖{computer} user win"
    else:
        return f"🧑‍🎤{user}:🤖{computer} Ai win"
print("🎮 RPS game")
print("🫱 paper\n🤜 rock\n✌️ scissors")
while True:
    user=input('Enter choice:').lower().strip()
    if user=="exit":
        print("Game exit 👋")
        break
    else:
        print(choices(user))
