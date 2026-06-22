from deep_translator import GoogleTranslator
text = input("Enter text: ")
destination = input("Enter destination language (hi, en, mr): ")
translated = GoogleTranslator(source='auto', target=destination).translate(text)
print("Translated Text:", translated)
