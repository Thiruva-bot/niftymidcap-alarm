import yfinance as yf
import requests
import pandas as pd  # 복잡한 데이터 구조를 해결하기 위해 추가
from datetime import datetime

# 1. 텔레그램 메시지 전송 함수
def send_telegram(text):
    token = "8554617786:AAH24mK4mZ7NTk1jK_EpgElJIMGtUN5gWCk"
    chat_id = "8324101961"
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    params = {'chat_id': chat_id, 'text': text}
    try:
        requests.get(url, params=params)
    except Exception as e:
        print(f"텔레그램 전송 중 오류 발생: {e}")

# 2. 야후 파이낸스에서 니프티 지수 가져오는 함수
def get_nifty_data():
    ticker_symbol = "NIFTY_MIDCAP_100.NS" 
    
    try:
        # 안전하게 최근 5일치 데이터를 가져옵니다.
        df = yf.download(ticker_symbol, period="5d", progress=False)
        
        if df.empty:
            raise ValueError(f"데이터가 비어있습니다. 티커({ticker_symbol})를 확인하세요.")
            
        # [핵심] 2중 구조로 변해버린 컬럼을 예전처럼 깔끔하게 한 줄로 정리합니다.
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.droplevel(1)
            
        # 구조가 정리되었으므로 이제 가장 최신(마지막 행) 종가를 정확히 가져옵니다.
        last_price = float(df['Close'].iloc[-1])
        return last_price

    except Exception as e:
        error_msg = f"❌ [Nifty-Alarm] 에러 발생!\n내용: {e}"
        send_telegram(error_msg) 
        return None

# 3. 실행 및 메시지 조합 함수
def send_message():
    price = get_nifty_data()
    now = datetime.now().strftime('%Y-%m-%d %H:%M')
    
    if price:
        text = f"📊 [Nifty Midcap 100]\n날짜: {now}\n현재 지수: {price:,.2f}"
        send_telegram(text)
    
    print(f"실행 완료: {now}")

if __name__ == "__main__":
    send_message()
