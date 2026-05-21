"""
CampusRepair-Agent 规则版 Demo

说明：
1. 这是一个不依赖外部大模型 API 的简单演示版本；
2. 通过关键词规则完成故障分类、优先级判断、缺失字段检测和工单生成；
3. 后续可以把 parse_repair_request 函数替换为大模型调用，实现更强的自然语言理解能力。

运行方式：
python agent_demo.py
"""

import json
import re
from datetime import datetime


CATEGORY_RULES = {
    "水电类": ["水龙头", "厕所", "下水道", "水管", "漏水", "滴水", "堵塞"],
    "电气安全类": ["电灯", "灯坏", "插座", "电闸", "漏电", "冒烟", "火花", "焦味", "不亮"],
    "门锁类": ["门锁", "钥匙", "门打不开", "锁坏", "进不去"],
    "家具类": ["桌子", "椅子", "床", "柜子", "松动", "晃"],
    "网络类": ["网络", "WiFi", "wifi", "网线", "路由器", "网很卡", "断网"],
    "空调类": ["空调", "制冷", "制热", "遥控器"]
}

WORKER_MAP = {
    "水电类": "水电维修人员",
    "电气安全类": "电工/安全维修人员",
    "门锁类": "门锁维修人员",
    "家具类": "木工/家具维修人员",
    "网络类": "网络运维人员",
    "空调类": "空调维修人员",
    "其他类": "后勤管理员"
}

HIGH_PRIORITY_WORDS = [
    "漏电", "冒烟", "火花", "焦味", "爆裂", "严重漏水", "进不去", "打不开", "安全"
]

MEDIUM_PRIORITY_WORDS = [
    "一直", "无法使用", "不亮", "断网", "堵塞", "影响", "坏了", "滴水", "漏水"
]


def extract_location(text: str) -> str:
    """
    尝试抽取楼栋和寝室号。
    示例：3号楼512、2号楼306、5栋218
    """
    patterns = [
        r"\d+\s*号楼\s*\d+",
        r"\d+\s*栋\s*\d+",
        r"\d+\s*号楼\s*\d+\s*寝室",
        r"\d+\s*栋\s*\d+\s*寝室",
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return re.sub(r"\s+", "", match.group())
    return ""


def extract_contact(text: str) -> str:
    """
    抽取中国大陆 11 位手机号。
    """
    match = re.search(r"1[3-9]\d{9}", text)
    return match.group() if match else ""


def classify_category(text: str) -> str:
    """
    根据关键词判断故障类别。
    """
    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if keyword in text:
                return category
    return "其他类"


def judge_priority(text: str) -> str:
    """
    判断工单优先级。
    """
    for word in HIGH_PRIORITY_WORDS:
        if word in text:
            return "高"

    for word in MEDIUM_PRIORITY_WORDS:
        if word in text:
            return "中"

    return "低"


def get_missing_fields(location: str, contact: str) -> list:
    """
    判断缺失字段。
    """
    missing = []
    if not location:
        missing.append("楼栋和寝室号")
    if not contact:
        missing.append("联系方式")
    return missing


def generate_ticket_id() -> str:
    """
    生成简单工单编号。
    """
    return "CR-" + datetime.now().strftime("%Y%m%d-%H%M%S")


def parse_repair_request(text: str) -> dict:
    """
    解析报修文本并生成结果。
    """
    location = extract_location(text)
    contact = extract_contact(text)
    category = classify_category(text)
    priority = judge_priority(text)
    missing_fields = get_missing_fields(location, contact)

    result = {
        "ticket_id": generate_ticket_id(),
        "location": location if location else None,
        "category": category,
        "priority": priority,
        "description": text,
        "contact": contact if contact else None,
        "suggested_worker": WORKER_MAP.get(category, "后勤管理员"),
        "missing_fields": missing_fields,
    }

    if missing_fields:
        result["status"] = "信息待补充"
        result["question"] = "当前还缺少{}，请补充后我再帮你生成维修工单。".format("、".join(missing_fields))
    else:
        result["status"] = "待派单"

    if priority == "高":
        result["safety_notice"] = "该问题可能存在安全风险，请尽快联系宿管或后勤人员，并避免继续使用相关设施。"

    return result


def main():
    print("CampusRepair-Agent 校园宿舍报修智能 Agent Demo")
    print("请输入报修内容，输入 q 退出。")
    print("-" * 50)

    while True:
        user_input = input("\n报修内容：").strip()
        if user_input.lower() in ["q", "quit", "exit"]:
            print("已退出 Demo。")
            break

        if not user_input:
            print("请输入有效的报修内容。")
            continue

        result = parse_repair_request(user_input)
        print("\nAgent 输出：")
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
