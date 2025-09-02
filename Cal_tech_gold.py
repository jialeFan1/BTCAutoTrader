import pandas as pd
import talib

# 加载黄金市场数据
data = pd.read_csv('XAU_15m_data_2004_to_2024-20-09.csv')

# 将日期和时间合并为一个 datetime 列
data['Datetime'] = pd.to_datetime(data['Date'] + ' ' + data['Time'], format='%Y.%m.%d %H:%M')

# 筛选时间范围从 2018-01-01 到 2024-10-10
start_date = '2018-01-01'
end_date = '2024-10-10'
data = data[(data['Datetime'] >= start_date) & (data['Datetime'] <= end_date)]

# 重命名列以符合 talib 的要求
data.rename(columns={'Open': 'open', 'High': 'high', 'Low': 'low', 'Close': 'close', 'Volume': 'volume'}, inplace=True)

# 计算移动平均线
data['MA_7'] = data['close'].rolling(window=7).mean()
data['MA_50'] = data['close'].rolling(window=50).mean()

# 计算指数移动平均线
data['EMA_7'] = data['close'].ewm(span=7, adjust=False).mean()
data['EMA_50'] = data['close'].ewm(span=50, adjust=False).mean()

# 计算RSI
data['RSI_14'] = talib.RSI(data['close'], timeperiod=14)

# 计算MACD
data['MACD'], data['MACD_signal'], _ = talib.MACD(data['close'], fastperiod=12, slowperiod=26, signalperiod=9)

# 计算布林带
data['bollinger_upper'], data['bollinger_middle'], data['bollinger_lower'] = talib.BBANDS(data['close'], timeperiod=20)

# 计算ATR
data['ATR'] = talib.ATR(data['high'], data['low'], data['close'], timeperiod=14)

# 保存技术指标到CSV文件
technical_indicators = data[['Datetime', 'MA_7', 'MA_50', 'EMA_7', 'EMA_50', 'RSI_14', 'MACD', 'MACD_signal', 'bollinger_upper', 'bollinger_lower', 'ATR']]
technical_indicators.to_csv('technical_indicators_gold.csv', index=False)

print("技术指标数据已成功保存到 'technical_indicators_gold.csv'")
