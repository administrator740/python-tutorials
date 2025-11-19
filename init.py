import base64

username = input("Enter your name: ")
password = input("Enter your password: ")

encoded_password = base64.b64encode(password.encode("utf-8")).decode("utf-8")

print(encoded_password)
print("Login Success!")

# Write the encoded password to a file
with open("encrypted_passwords.txt", 'a') as file:
    file.write(encoded_password + "\n")
