from langdetect import detect, detect_langs, DetectorFactory #imports language detection
from gtts import gTTS #imports text to speech
from deep_translator import GoogleTranslator #imports translator

print("Hello, this a text to speech language translator\n") #explains program to user
languages_dict = GoogleTranslator().get_supported_languages(as_dict=True) #gets dictionary of supported languages with its keys and values ex: english : en 
original_text = input("Please enter your sentence(s)(the more words the better):") # asks user for phrase it wants to translate
language = input("What language do you want to translate it to? ").lower() # asks user what language does it want to translate phrase to

if language in languages_dict:
    lang1 = languages_dict[language] # if user enters the full word for the language it will create variable with its abbreviation ex: french:fr
elif language in languages_dict.values():
    lang1 = language  # if user enters abbreviation for language it will create variable that is the same
else: # if user enters anything else, prints message and supported languages then exits program
    print("Please try again and check that you wrote the language or abbreviation correctly, below is a list of the languages that are supported:")
    print(languages_dict)
    exit()

translated_text = GoogleTranslator(source = 'auto', target=lang1).translate(original_text) #translates text entered

tts_original = gTTS(text=original_text, lang = detect(original_text)) # detects language original text is in and does the text to speech of it
tts_original.save("original_text.mp3") #creates file for the text to speech of the original text
print("Text to Speech of Original text is Saved!") #prints to user that tts is saved

tts_translated = gTTS(text=translated_text, lang = lang1) # Does the text to speech to the translated text in the language given by user 
tts_translated.save("translated_text.mp3") # creates file for the text to speech of the translated text
print("Text to Speech of Translated text is Saved!") #prints to user that tts is saved
