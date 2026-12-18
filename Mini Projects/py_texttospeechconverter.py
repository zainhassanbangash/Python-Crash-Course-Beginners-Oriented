# importing the library
import pyttsx3 as tts
# initializing the library for running commands
is_controller=tts.init()
print("___WELCOME TO PYTHON TEXT TO SPEECH CONVERTER___")


while True:
    text_=input("Enter the text to be converted to speech OR press 'q' to exit directly:-")

# creating the stopping condition for the generator 
    if text_=='q':
        is_controller.say("BYE BYE")
        is_controller.runAndWait()
        break

# now converting text to speech
    is_controller.say(text_)
    is_controller.runAndWait()

print("Engine working stopped")
