# 作業編號：HW11 | 姓名：阮娥媚 | 學號：請於執行時輸入

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

BUDGET = 100 + S
base_candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]

MAX_SENDS = 3
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0
while i < len(base_candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = base_candidates[i]
    pid = person["id"]
    cost = person["cost"]
    unsub = person["unsubscribed"]
    i += 1
    checked += 1
    if pid in sent_ids:
        print(pid, "重複", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue
    if unsub:
        print(pid, "已退訂", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue
    if cost > remaining:
        print(pid, "預算不足", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue
    remaining -= cost
    sent_ids.append(pid)
    print(pid, "已發送", "剩餘預算:", remaining, "成功人數:", len(sent_ids))

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", len(base_candidates) - checked)

MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0
while i < len(base_candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = base_candidates[i]
    pid = person["id"]
    cost = person["cost"]
    unsub = person["unsubscribed"]
    i += 1
    checked += 1
    if pid in sent_ids:
        print(pid, "重複", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue
    if unsub:
        print(pid, "已退訂", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue
    if cost > remaining:
        print(pid, "預算不足", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue
    remaining -= cost
    sent_ids.append(pid)
    print(pid, "已發送", "剩餘預算:", remaining, "成功人數:", len(sent_ids))

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", len(base_candidates) - checked)