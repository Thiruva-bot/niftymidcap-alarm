import yfinance as yf
import requests
from datetime import datetime

def send_telegram(text):
    token = "8554617786:AAH24mK4mZ7NTk1jK_EpgElJIMGtUN5gWCk"
    chat_id = "8324101961"
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    params = {'chat_id': chat_id, 'text': text}
    try:
        requests.get(url, params=params)
    except Exception as e:
        print(f"텔레그램 전송 중 오류 발생: {e}")

# 7월 3일 일기장을 안 보고, 야후 메인 전광판의 진짜 최신 숫자를 가져옵니다.
def get_nifty_data():
    ticker_symbol = "NIFTY_MIDCAP_100.NS" 
    
    try:
        # yf.Ticker를 쓰면 메인 화면 전광판에 바로 접근합니다.
        ticker = yf.Ticker(ticker_symbol)
        
        # 'regularMarketPrice'는 웹사이트 메인 화면에 크게 떠 있는 실시간 가격입니다.
        last_price = ticker.info.get('regularMarketPrice')
        
        # 만약 전광판 데이터가 주말이라 비어있다면, 직전 마감 가격(previousClose)을 가져옵니다.
        if not last_price:
            last_price = ticker.info.get('previousClose')
            
        if not last_price:
            raise ValueError(f"야후 전광판에서 가격 데이터를 찾을 수 없습니다.")
            
        return float(last_price)

    except Exception as e:
        error_msg = f"❌ [Nifty-Alarm] 에러 발생!\n내용: {e}"
        send_telegram(error_msg) 
        return None

def send_message():
    price = get_nifty_data()
    now = datetime.now().strftime('%Y-%m-%d %H:%M')
    
    if price:
        text = f"📊 [Nifty Midcap 100]\n날짜: {now}\n현재 지수: {price:,.2f}"
        send_telegram(text)
    
    print(f"실행 완료: {now}")

if __name__ == "__main__":
    send_message()
