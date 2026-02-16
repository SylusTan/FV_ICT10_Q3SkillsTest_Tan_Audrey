from js import document
from pyscript import when

# This will check if this is in alphabetical order (uppercase or lowercase).
def has_letter(text):
    for char in text:
        if char.isalpha():
            return True
    return False

# This will check if all characters are in numbers. This will be considered "True".
def has_number(text):
    for char in text:
        if char.isdigit():
            return True
    return False

@when("click", "#signup")
def check_account(event):
    username = document.getElementById("username").value
    password = document.getElementById("password").value
    message = document.getElementById("message")

    # Username below 7 characters is not allowed. So this is to check if it is above 7 characters long.
    if len(username) < 7:
        message.innerHTML = "Username must be at least 7 characters long."
        message.style.color = "red"
        return

    # This is to check if the user has a minimum password of 10 characters. 
    if len(password) < 10:
        message.innerHTML = "Password must be at least 10 characters long."
        message.style.color = "red"
        return
    
    # This is to check if the user has a password with at least one letter.
    if not has_letter(password):
        message.innerHTML = "Password must contain at least one letter."
        message.style.color = "red"
        return

    # This will check if the user has a pass with at least one number.
    if not has_number(password):
        message.innerHTML = "Password must contain at least one number."
        message.style.color = "red"
        return

    # An account will successfully be created if it meets both conditions.
    message.innerHTML = "Account successfully created!"
    message.style.color = "green"
