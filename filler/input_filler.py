import random
import time

def human_type(element, text):
    element.click()
    element.fill("")
    time.sleep(0.2)

    for ch in str(text):
        element.type(ch)
        time.sleep(random.uniform(0.03, 0.09))
        
def fill_text(element, value):
    if element.is_disabled() or element.get_attribute("readonly"):
        return False
    human_type(element, value)
    return True
