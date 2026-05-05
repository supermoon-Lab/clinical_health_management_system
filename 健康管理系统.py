import json
import os
from datetime import datetime
FILE = 'clinical_data.json'
clinical_data = {
    "user_info": {"stature": 0.0},
    "records": []
}
def save_data():
    with open(FILE, 'w', encoding='utf-8') as f:
        json.dump(clinical_data, f, ensure_ascii=False, indent=4)
def load_data():
    global clinical_data
    if os.path.exists(FILE):
        try:
            with open(FILE, 'r', encoding='utf-8') as f:
                clinical_data = json.load(f)
        except:
            print("文件异常，已重置。")
    else:
        save_data()
def add_health_record():
    print("\n--- 录入今日数据 ---")
    if clinical_data["user_info"]["stature"] == 0:
        print("请先在 [1. 设置] 中输入身高")
        return

    try:
        sleep_hours = float(input("睡眠时长 (小时): "))
        weight = float(input("体重 (kg): "))
        systolic = int(input("收缩压 (高压): "))
        diastolic = int(input("舒张压 (低压): "))
        if systolic <= 0 or diastolic <= 0:
            print("错误：血压和体重必须为正数。")
            return

        
        new_record = {
            "clinical_date": datetime.now().strftime("%Y-%m-%d"),
            "weight": weight,
            "systolic": systolic,
            "diastolic": diastolic,
            "sleep_hours": sleep_hours
        }
        clinical_data["records"].append(new_record)
        save_data()
        print("数据添加成功！")
        
        

    except ValueError:
        print("输入数据类型错误，请输入数字。")
def manage_settings():
    try:
        h = float(input(f"请输入身高 (当前: {clinical_data['user_info']['stature']}m): "))
        clinical_data["user_info"]["stature"] = h
        save_data()
        print("设置成功！")
    except ValueError:
        print("请输入有效数字。")
        
def analyze_health():
    records = clinical_data.get("records", [])
    if not records:
        print("暂无数据可供分析。")
        return
    latest = records[-1]
    
    stature = clinical_data["user_info"]["stature"]
    if stature == 0:
        print("请先在设置中完善身高信息")
        return
    bmi = latest['weight'] / (stature ** 2)
    print(f"\n--- 健康分析与医学建议 ---")
    print(f"您的BMI指数为: {bmi:.2f}")
    if bmi < 18.5:
        print("偏瘦，建议适当增加营养摄入\n")
    elif 18.5 <= bmi < 24.0:
        print("正常 ，请保持当前良好状态\n")
    elif 24.0 <= bmi < 28.0:
        print("超重，建议控制饮食，加强锻炼\n")
    else:
        print("肥胖，需警惕代谢类疾病风险\n")
    sys = latest['systolic']
    dia = latest['diastolic']
    print(f"您的血压为: {sys}/{dia} mmHg")
    
    if sys < 120 and dia < 80:
        print("正常血压")
        print("保持健康的生活方式，定期监测血压。")
    elif (120 <= sys <= 139) or (80 <= dia <= 89):
        print("正常高值")
        print("属于高血压前期，建议限盐、减重、规律作息，6个月内复查。")
    elif (140 <= sys <= 159) or (90 <= dia <= 99):
        print("1级高血压 (轻度)")
        print("建议改善生活方式，若持续偏高请咨询心内科医生。")
    elif (160 <= sys <= 179) or (100 <= dia <= 109):
        print("2级高血压 (中度)")
        print("心血管风险增高，建议尽快就医并考虑药物干预。")
    else:
        print("3级高血压 (重度)")
        print("极高危！若血压持续在此范围，请立即前往医院诊治！")
    print(f"\n您的睡眠时长为: {latest['sleep_hours']} 小时")
    if latest['sleep_hours'] >= 7:
        print("睡眠质量良好，有助于身体机能恢复。")
    else:
        print("睡眠不足，长期将影响免疫与心血管系统。")
def main_menu():
    load_data()
    while True:
        print("\n" + "="*30)
        print(" 健康管理系统   ")
        print("="*30)
        print("1. 设置个人信息 (身高)")
        print("2. 录入今日数据")
        print("3. 查看健康分析")
        print("4. 退出")
        print("-"*30)
        
        choice = input("请选择: ")
        if choice == '1':
            manage_settings()   
        elif choice == '2':
            add_health_record()
        elif choice == '3':
            analyze_health()
        elif choice == '4':
            print("已退出系统")
            break
if __name__ == "__main__":
    main_menu()
