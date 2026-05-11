import random

# おみくじの結果リストを作成
fortunes = ["大吉", "中吉", "小吉", "凶", "大凶"]

# ランダムに1つ選んで表示
result = random.choice(fortunes)
print("今日の運勢は... " + result + " です！")
