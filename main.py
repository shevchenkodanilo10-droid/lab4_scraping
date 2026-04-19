import requests
from bs4 import BeautifulSoup

def get_nbu_rates():
    url = "https://bank.gov.ua/ua/markets/exchangerates"
    try:
        # Зчитування курсу валют (п.3 завдання)
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table', id='exchangeRates')
        rows = table.find('tbody').find_all('tr')

        # Форматований вивід (п.4 завдання)
        header = f"| {'Код цифр.':<12} | {'Код літ.':<10} | {'Назва валюти':<35} | {'Курс':<10} |"
        print("-" * len(header))
        print(header)
        print("-" * len(header))

        for row in rows:
            cols = row.find_all('td')
            if len(cols) > 0:
                d_code = cols[0].text.strip() # Код цифровий
                l_code = cols[1].text.strip() # Код літерний
                name = cols[3].text.strip()   # Назва
                rate = cols[4].text.strip()   # Курс
                print(f"| {d_code:<12} | {l_code:<10} | {name:<35} | {rate:<10} |")
    except Exception as e:
        print(f"Помилка: {e}")

if __name__ == "__main__":
    get_nbu_rates()