import requests
import time
import pandas as pd
from tqdm import tqdm  # 用于显示进度条
from concurrent.futures import ThreadPoolExecutor, as_completed
import datetime

api_key = "58af8c197382b688bfc3eed853d7a50086229140e060e2d1ec4c7c7cd563bfa8"
base_url = "https://min-api.cryptocompare.com/data/v2/histominute"
fsym = "BTC"
tsym = "USD"
limit = 2000  # 每次最多请求 2000 条数据

# 获取数据的结束时间戳（从当前时间开始）
to_timestamp = int(time.time())

all_data = []

# 预估需要请求的次数
estimated_requests = 10 * 525600 // limit  # 假设有 10 年的数据

start_time = time.time()

# 定义函数来获取数据
def fetch_data(to_timestamp):
    params = {
        "fsym": fsym,
        "tsym": tsym,
        "limit": limit,
        "toTs": to_timestamp,
        "api_key": api_key
    }
    response = requests.get(base_url, params=params)
    if response.status_code == 200:
        data = response.json()
        if data["Response"] == "Success":
            return data["Data"]["Data"]
    return []

with ThreadPoolExecutor(max_workers=5) as executor, tqdm(total=estimated_requests, desc="Fetching Bitcoin Historical Minute Data") as pbar:
    futures = []
    for _ in range(estimated_requests):
        futures.append(executor.submit(fetch_data, to_timestamp))
        # 获取更早的数据时间戳
        to_timestamp -= limit * 60

    for future in as_completed(futures):
        result = future.result()
        if result:
            all_data.extend(result)
        pbar.update(1)

        # 计算并显示预估剩余时间
        elapsed_time = time.time() - start_time
        completed = len(all_data) / (estimated_requests * limit)
        remaining_time = (elapsed_time / completed) * (1 - completed) if completed > 0 else 0
        eta = datetime.timedelta(seconds=int(remaining_time))
        pbar.set_postfix(ETA=str(eta))

# 将数据转换为 Pandas DataFrame
df = pd.DataFrame(all_data)
df["time"] = pd.to_datetime(df["time"], unit='s')  # 将时间戳转换为可读日期

# 保存到 CSV 文件
df.to_csv("bitcoin_minute_data.csv", index=False)
print("数据已保存到 'bitcoin_minute_data.csv'")
