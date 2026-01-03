
for i in range(70):
    print("iterations:", i)
for i in "Alex":
    print("characters:", i)
count = 0
while count < 5:
    print("Count is:", count)
    count += 1
    
# Infinite loop with break
while True:
    user_input = input("Type 'exit' to quit the loop: ")
    if user_input == "exit":
        break
    else:
        print("You typed:", user_input)  

