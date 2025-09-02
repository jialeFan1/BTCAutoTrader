import pandas as pd
import talib

# 加载市场数据
data = pd.read_csv('btc_15m_data_2018_to_2024-2024-10-10.csv')

# 去除列名中的空格
data.columns = data.columns.str.strip()

# 计算移动平均线
data['MA_7'] = data['Close'].rolling(window=7).mean()
data['MA_50'] = data['Close'].rolling(window=50).mean()

# 计算指数移动平均线
data['EMA_7'] = data['Close'].ewm(span=7, adjust=False).mean()
data['EMA_50'] = data['Close'].ewm(span=50, adjust=False).mean()

# 计算RSI
data['RSI_14'] = talib.RSI(data['Close'], timeperiod=14)

# 计算MACD
data['MACD'], data['MACD_signal'], _ = talib.MACD(data['Close'], fastperiod=12, slowperiod=26, signalperiod=9)

# 计算布林带
data['bollinger_upper'], data['bollinger_middle'], data['bollinger_lower'] = talib.BBANDS(data['Close'], timeperiod=20)

# 计算ATR
data['ATR'] = talib.ATR(data['High'], data['Low'], data['Close'], timeperiod=14)

# 保存技术指标到CSV文件
technical_indicators = data[['Open time', 'MA_7', 'MA_50', 'EMA_7', 'EMA_50', 'RSI_14', 'MACD', 'MACD_signal', 'bollinger_upper', 'bollinger_lower', 'ATR']]
technical_indicators.to_csv('technical_indicators_btc_15m_data_2018_to_2024-2024-10-10.csv', index=False)

print("技术指标数据已成功保存")