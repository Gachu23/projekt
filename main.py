from files import open_file, save_file
from translator import translate_with_rate


text = open_file('./text_to_translate.txt')
txt_to_translate = str(input("wprowadz"))
target = str(input("Na jaki tlumaczyc"))
        #button translate
save_file('./text_to_translate.txt', txt_to_translate)
        #translation
translated_txt, currency, rate = translate_with_rate(txt_to_translate, target)
save_file('./translated_text.txt', translated_txt)
if(currency == "PLN"):
        print("1PLN = 1PLN")
else:    
        print(f"kurs: 1{currency} = {rate}PLN")