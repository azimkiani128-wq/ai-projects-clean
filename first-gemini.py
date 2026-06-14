import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

response = model.generate_content("سلام! یک جمله انگیزشی برای یادگیری AI بگو")

print(response.text)
سلام یک جمله انگیزشی برای یادگیری AI بگو
سلام! یادگیری AI مانند کاوش در یک دنیای بی‌پایان است، هر قدمی که برمی‌داری، دروازه‌ای جدید به سوی امکانات بی‌نهایت باز می‌شود. پس با اشتیاق و کنجکاوی به این سفر ادامه بده!  