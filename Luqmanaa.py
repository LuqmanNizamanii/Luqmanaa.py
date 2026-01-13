import requests
import random
import time

# 1. Proxies ki list (IP block hone se bachne ke liye)
proxy_list = [
    "http://101.202.1.5:8080",
    "http://157.245.1.2:3128",
    # Asal bot mein hazaron proxies hoti hain
]

def auto_vote(target_url, vote_id):
    # Session maintain karne ke liye (Cookies handle karta hai)
    session = requests.Session()

    for i in range(1, 11): # 10 baar vote karne ki koshish
        try:
            # Har baar nayi IP uthana
            proxy = {"http": random.choice(proxy_list)}
            
            # Har baar naya Browser/Device dikhana (User-Agent)
            headers = {
                'User-Agent': f'Mozilla/5.0 (Windows NT 10.0; Win64; x64) {random.random()}',
                'Referer': 'https://facebook.com/'
            }

            # STEP 1: Pehle page load karke hidden CSRF token nikalna
            # (Security researchers ise 'Scraping' kehte hain)
            response = session.get(target_url, headers=headers, proxies=proxy)
            # Farz karein token yahan se nikal liya gaya (logic: extract 'fb_dtsg')
            token = "fake_token_123" 

            # STEP 2: Asal Vote Request bhejna (POST request)
            data = {
                'vote_id': vote_id,
                'fb_dtsg': token,  # Token ke bina Facebook reject kar dega
                'action': 'submit'
            }

            post_response = session.post(target_url, data=data, headers=headers, proxies=proxy)

            if post_response.status_code == 200:
                print(f"Vote {i} Success!")
            
            # STEP 3: Random Delay (Insan ki tarah behave karna)
            time.sleep(random.uniform(5, 10))

        except Exception as e:
            print(f"Error on vote {i}: {e}")

# Target example
# auto_vote("https://example.com/poll", "option_A")
              
