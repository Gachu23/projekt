from deep_translator import GoogleTranslator
from waluty import rates

def translate(text, target):  
    return GoogleTranslator(source="auto", target=target).translate(text)

def translate_with_rate(text, target):
    translated_txt = translate(text, target)
    currency, rate = rates(target)
    return translated_txt, currency, rate


