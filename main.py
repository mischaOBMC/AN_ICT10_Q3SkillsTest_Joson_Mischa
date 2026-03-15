from pyscript import document

def SignUp(event):
    username = str(document.getElementById("input1").value)
    password = str(document.getElementById("input2").value)

    error = document.getElementById("error")
    error.innerText = ""

    if len(username) < 7:
        error.innerText = "Username must contain at least 7 characters."
    else:
        has_letter = False
        has_number = False

        for char in password:
            if char >= 'a' and char <= 'z':
                has_letter = True
            elif char >= 'A' and char <= 'Z':
                has_letter = True
            elif char >= '0' and char <= '9':
                has_number = True


            if len(password) >= 10:
                if has_letter == True:
                    if has_number == True:
                        error.innerText = "Account successfully created!"
                        document.getElementById("input1").value = ""
                        document.getElementById("input2").value = ""
                    else:
                        error.innerText = "Password must contain at least one number."
                else:
                    error.innerText = "Password must contain at least one letter."
            else:
                error.innerText= "Password must be at least 10 characters long."