import requests
from datetime import datetime, timedelta
from tabulate import tabulate
import argparse

# ---------- 函數區 ----------

def index_info(days=10):
    """抓取大盤資料"""
    results = []
    today = datetime.today()
    count = 0

    while count < days:
        date_str = today.strftime("%Y%m%d")
        url = f"https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK?date={date_str}&response=json"
        try:
            r = requests.get(url)
            r.raise_for_status()
            data = r.json()
            if "data" in data and data["data"]:
                for row in reversed(data["data"]):
                    results.append([row[0], row[1], row[2], row[3], row[4]])
                    count += 1
                    if count >= days:
                        break
        except Exception as e:
            pass
        # 往前一天
        today -= timedelta(days=1)

    headers = ["日期", "大盤指數", "漲跌", "漲跌幅", "成交量"]
    print(tabulate(results[:days], headers=headers, tablefmt="grid"))


def stock_price(stock_no, days=10):
    """抓取個股股價資料"""
    results = []
    today = datetime.today()
    count = 0

    while count < days:
        date_str = today.strftime("%Y%m%d")
        url = f"https://www.twse.com.tw/rwd/zh/afterTrading/STOCK_DAY?date={date_str}&stockNo={stock_no}"
        try:
            r = requests.get(url)
            r.raise_for_status()
            data = r.json()
            if "data" in data and data["data"]:
                for row in reversed(data["data"]):
                    results.append([row[0], row[1], row[2], row[3], row[4], row[5]])
                    count += 1
                    if count >= days:
                        break
        except Exception as e:
            pass
        today -= timedelta(days=1)

    headers = ["日期", "成交股數", "成交金額", "開盤價", "最高價", "最低價", "收盤價", "漲跌"]
    print(tabulate(results[:days], headers=headers, tablefmt="grid"))


def stock_value(stock_no, days=10):
    """抓取個股基本面資料"""
    results = []
    today = datetime.today()
    count = 0

    while count < days:
        date_str = today.strftime("%Y%m%d")
        url = f"https://www.twse.com.tw/rwd/zh/afterTrading/BWIBBU?date={date_str}&stockNo={stock_no}"
        try:
            r = requests.get(url)
            r.raise_for_status()
            data = r.json()
            if "data" in data and data["data"]:
                for row in reversed(data["data"]):
                    results.append([row[0], row[1], row[2], row[3]])
                    count += 1
                    if count >= days:
                        break
        except Exception as e:
            pass
        today -= timedelta(days=1)

    headers = ["日期", "殖利率", "本益比", "股價淨值比"]
    print(tabulate(results[:days], headers=headers, tablefmt="grid"))


# ---------- 命令列解析 ----------

parser = argparse.ArgumentParser(description="台灣股市資料爬蟲工具")
parser.add_argument("-i", action="store_true", help="近期大盤資訊")
parser.add_argument("-p", "--price", type=str, help="個股的近期股價資料，輸入股票代碼")
parser.add_argument("-v", "--value", type=str, help="個股日殖利率、本益比及股價淨值比，輸入股票代碼")
parser.add_argument("--days", type=int, default=10, help="顯示資料天數，預設為10")

args = parser.parse_args()

if args.i:
    index_info(days=args.days)
elif args.price:
    stock_price(args.price, days=args.days)
elif args.value:
    stock_value(args.value, days=args.days)
else:
    parser.print_help()


































