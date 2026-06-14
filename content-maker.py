from openai import OpenAI
from docx import Document
import datetime

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
api_key="your-api-key-here")

def ask_ai(system_prompt, user_message):
    response = client.chat.completions.create(
      model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ]
    )
    return response.choices[0].message.content

def make_post(topic):
    return ask_ai("یک پست اینستاگرام جذاب فارسی بنویس با ۳ هشتگ", topic)

def make_email(topic):
    return ask_ai("یک ایمیل بازاریابی حرفه‌ای فارسی بنویس", topic)

def make_title(topic):
    return ask_ai("۵ عنوان جذاب فارسی بنویس — هر عنوان یک خط", topic)

def save_word(topic, post, email, titles):
    doc = Document()
    doc.add_heading(f"محتوای تولیدشده — {topic}", 0)
    doc.add_paragraph(f"تاریخ: {datetime.datetime.now().strftime('%Y-%m-%d')}")
    doc.add_heading("پست اینستاگرام", level=1)
    doc.add_paragraph(post)
    doc.add_heading("ایمیل بازاریابی", level=1)
    doc.add_paragraph(email)
    doc.add_heading("عناوین پیشنهادی", level=1)
    doc.add_paragraph(titles)
    filename = f"content_{datetime.datetime.now().strftime('%H%M%S')}.docx"
    doc.save(filename)
    print(f"\n✓ فایل Word ذخیره شد: {filename}")

topic = input("موضوع محتوات چیه؟ ")
print("\nدر حال تولید محتوا...\n")

post = make_post(topic)
email = make_email(topic)
titles = make_title(topic)

print("📱 پست اینستاگرام:\n", post)
print("\n📧 ایمیل:\n", email)
print("\n✍️ عناوین:\n", titles)

save_word(topic, post, email, titles)
git add .
git commit -m "feat: content maker with OpenRouter and Word export"
git push
