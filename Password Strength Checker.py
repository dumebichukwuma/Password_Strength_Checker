import re
import math
import customtkinter
from data_password_entropy import password_entropy

def check_length(password):
    '''Checks the length of the password and assigns a score based on it.'''
    
    length = len(password)
    if length >= 8 and length <= 11:
        return 10
    elif length >=12 and length <= 15:
        return 15
    elif length >= 16:
        return 20
    else:
        return 0


def check_character_type(password):
    '''Checks the password for the presence of uppercase letters, lowercase letters, numbers, and special characters.'''
    pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^a-zA-Z0-9]).{8,}$"
    result = re.search(pattern, password)
    if result:
        return 20
    else:
        return  0


def check_common_passwords(password):
    '''Checks if the password is in a list of common passwords and assigns a score accordingly.'''
    common_passwords = [
    "123456", "123456789", "12345", "qwerty", "password", "12345678", "111111", 
    "123123", "1234567890", "1234567", "000000", "abc123", "admin", "1234", "123", 
    "UNKNOWN", "1111111", "Iloveyou", "Aa123456", "Admin123", "********", "user",
    "654321", "1234567891", "qwer123", "qwertyuiop", "letmein", "p@ssword", 
    "admin123", "password123", "pass123", "guest", "secret", "trustno1",

    
    "chelsea", "arsenal", "liverpool", "manchester", "pokemon", "princess", 
    "football", "london", "sunshine", "dragon", "monkey", "shadow", "master", 
    "bailey", "flower", "starwars", "metallica", "slipknot", "onedirection", 
    "ferrari", "porsche", "dolphins", "google", "superman", "batman", "spiderman",

    
    "jennifer", "michelle", "emmanuel", "samuel", "damilola", "temitope", 
    "michael", "ashley", "favour", "blessing", "sunday", "lovely", "pastor", 
    "church", "jesusislord", "heaven", "godisgood", "divine", "goodness", 
    "jesus1", "blessed", "jesuschrist", "prayer", "success", "mylove", "mother",

    
    "zag12wsx", "asdfghjk", "123321", "987654321", "555555", "101010", "121212",
    "asdfasdf", "hello", "picture1", "myspace1", "welcome", "login", "access",

   
    "cookie", "chocolate", "coffee", "pizza", "orange", "apple", "banana",
    "summer", "winter", "spring", "autumn", "monday", "friday", "saturday",
    "happy", "smile", "peace", "freedom", "justice", "warrior", "hero",
    "legend", "killer", "sniper", "hunter", "scorpio", "leo", "gemini",
    "aries", "taurus", "libra", "pisces", "aquarius", "virgo", "sagittarius",
    "capricorn", "cancer", "black", "white", "blue", "red", "green",
    "yellow", "purple", "silver", "gold", "diamond", "crystal", "magic",

    
    "lucky", "money", "rich", "boss", "king", "queen", "prince", "angel",
    "devil", "ghost", "vampire", "zombie", "alien", "robot", "ninja",
    "pirate", "cowboy", "scout", "pilot", "driver", "gamer", "hacker",
    "coder", "player", "winner", "champion", "star", "moon", "earth",
    "ocean", "forest", "mountain", "river", "bridge", "house", "car",
    "bike", "phone", "music", "dance", "movie", "book", "game", "life"
    ]
    

    if password.lower() in common_passwords: 
        return 0
    return 20

def pattern_detection(password):
    '''Detects patterns in the password such as repeated characters, sequential characters, and common keyboard patterns.'''
    pattern1 = r'(.)\1{2,}'
    pattern2 = r'(abc|bcd|cde|123|234|345|456|789)'  
    pattern3 = r'(qwerty|asdfgh|zxcvbn|123456)'
    pattern_list = [pattern1,pattern2,pattern3]
    result_list = []

    for pattern in pattern_list:
        result = re.search(pattern,password)
        result_list.append(result)

    for result in result_list:
        if result != None:
            return 0
    return 20
           
def calculate_entropy(password):
    '''Calculates the entropy of the password and assigns a score based on it.'''
    entropy=password_entropy(password)
    score = entropy*(20/60)
    final_score = min(20, round(score))
    return final_score



def evaluate_password(password):
    '''Evaluates the password by calling the various functions and summing up their scores to get a final score out of 100.'''
    
    s1 = check_length(password)
    s2 = check_character_type(password)
    s3 = check_common_passwords(password)
    s4 = calculate_entropy(password)
    s5 = pattern_detection(password)
         
    result = s1+s2+s3+s4+s5

    return result
    

def UI():
    '''Creates a user interface using customtkinter to allow users to input their password and see the strength evaluation results.'''
    
    customtkinter.set_appearance_mode("dark")
    customtkinter.set_default_color_theme("dark-blue")

    root = customtkinter.CTk()
    root.geometry("650x400")

    frame = customtkinter.CTkFrame(master=root)
    frame.pack(pady=10, padx=10, fill="both", expand=True)
    
    
    label = customtkinter.CTkLabel(master=frame, text="Password Strength Checker", font=("Segoe UI",15))
    label.pack(pady=12, padx=10)


    entry1 = customtkinter.CTkEntry(master=frame, placeholder_text="Password", show="*")
    entry1.pack(pady=12, padx=10)

    def on_button_click():
        password = entry1.get()
        if password == "":
            result_label.configure(text="Please enter a password to evaluate.")
            my_progress_bar.set(0.0)
            return
        result = evaluate_password(password)
        my_progress_bar.set( result/100 )

        if result >= 0 and result <= 30:
            result_label.configure(text=f"Password is Very Weak with a score of {result}.\nTry adding more characters, using a mix of uppercase and lowercase letters, numbers, and special characters.")
        elif result >= 31 and result <= 50:
            result_label.configure(text=f"Password is Weak with a score of {result}.\nConsider using a longer password with a mix of character types and avoiding common passwords.")   
        elif result >= 51 and result <= 70:
            result_label.configure(text=f"Password is Moderate with a score of {result}.\nYour password is decent, but you can make it stronger by adding more characters and using a mix of character types.")
        elif result >= 71 and result <= 85:
            result_label.configure(text=f"Password is Strong with a score of {result}.")
        else:
            result_label.configure(text=f"Password is Very Strong with a score of {result}")
        

        

    button = customtkinter.CTkButton(master=frame, text="Login", command=on_button_click)
    button.pack(pady=12, padx=10)


    result_label = customtkinter.CTkLabel(master=frame, text="")
    result_label.pack(pady=0, padx=0)


    my_progress_bar = customtkinter.CTkProgressBar(master=frame,orientation="horizontal", width=400, height=30)
    my_progress_bar.pack(pady=30)
    my_progress_bar.set(0.0)

    root.mainloop()


if __name__ == "__main__":
    UI()
