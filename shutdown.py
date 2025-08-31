x = input("Do you want to shut down: ")
y = x.lower()

if y == "yes" or y == "y":
    print("Shutting down")
elif y == "no" or y == "n":
    print("Aborting shut down")
else:
    print("Sorry")