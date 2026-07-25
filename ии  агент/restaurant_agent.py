import os
import dotenv
import openai

dotenv.load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("MODEL", "gpt-4o-mini")
DEFAULT_CITY = os.getenv("DEFAULT_CITY", "Москва")

if not OPENAI_API_KEY:
    raise ValueError("Добавь OPENAI_API_KEY в файл .env")

client = openai.OpenAI(api_key=OPENAI_API_KEY)


def ask_user_preferences():
    print("Привет! Я помогу выбрать ресторан.\n")

    city = input(f"Город [{DEFAULT_CITY}]: ").strip() or DEFAULT_CITY
    cuisine = input("Какая кухня интересует? Например: итальянская, японская, грузинская: ").strip()
    budget = input("Бюджет на человека? Например: до 2000, 3000-5000, без ограничений: ").strip()
    occasion = input("Повод? Например: свидание, встреча с друзьями, семейный ужин: ").strip()
    location = input("Район или метро, если важно: ").strip()
    atmosphere = input("Какая атмосфера нужна? Например: тихо, красиво, модно, весело: ").strip()

    return {
        "city": city,
        "cuisine": cuisine,
        "budget": budget,
        "occasion": occasion,
        "location": location,
        "atmosphere": atmosphere,
    }


def recommend_restaurant(preferences):
    prompt = f"""
Ты — ресторанный AI-консьерж.

Подбери пользователю ресторан по параметрам:

Город: {preferences["city"]}
Кухня: {preferences["cuisine"]}
Бюджет: {preferences["budget"]}
Повод: {preferences["occasion"]}
Район/метро: {preferences["location"]}
Атмосфера: {preferences["atmosphere"]}

Ответь на русском языке.

Формат ответа:

1. Лучший вариант
- Название ресторана
- Почему подходит
- Что заказать
- Примерный чек
- Кому особенно понравится

2. Еще 2 альтернативы
- Название
- Кратко почему

3. На что обратить внимание перед бронированием

Если ты не уверен в актуальности конкретных заведений, честно скажи, что стоит проверить рейтинг, меню и наличие мест в картах.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "Ты эксперт по ресторанам и помогаешь выбрать место для ужина.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content


def main():
    preferences = ask_user_preferences()
    result = recommend_restaurant(preferences)

    print("\n" + "=" * 50)
    print("Рекомендация:")
    print("=" * 50)
    print(result)


if __name__ == "__main__":
    main()