# CampusRepair-Agent 输入输出示例

## 示例 1：信息完整的水电报修

### 输入

```text
3号楼512厕所水龙头一直滴水，晚上影响睡觉，我电话是13800000000
```

### 输出

```json
{
  "location": "3号楼512",
  "category": "水电类",
  "priority": "中",
  "description": "3号楼512厕所水龙头一直滴水，晚上影响睡觉，我电话是13800000000",
  "contact": "13800000000",
  "suggested_worker": "水电维修人员",
  "missing_fields": [],
  "status": "待派单"
}
```

---

## 示例 2：缺少地点和联系方式

### 输入

```text
我们寝室的灯坏了，晚上完全不亮。
```

### 输出

```json
{
  "category": "电气安全类",
  "priority": "中",
  "description": "我们寝室的灯坏了，晚上完全不亮。",
  "missing_fields": [
    "楼栋和寝室号",
    "联系方式"
  ],
  "question": "当前还缺少楼栋、寝室号和联系方式，请补充后我再帮你生成维修工单。"
}
```

---

## 示例 3：高优先级安全问题

### 输入

```text
2号楼306插座冒火花，有焦味，我电话是13900000000
```

### 输出

```json
{
  "location": "2号楼306",
  "category": "电气安全类",
  "priority": "高",
  "description": "2号楼306插座冒火花，有焦味，我电话是13900000000",
  "contact": "13900000000",
  "suggested_worker": "电工/安全维修人员",
  "missing_fields": [],
  "status": "待派单",
  "safety_notice": "该问题可能存在安全风险，请尽快联系宿管或后勤人员，并避免继续使用该插座。"
}
```

---

## 示例 4：门锁问题

### 输入

```text
5号楼218门锁打不开了，人进不去，电话13700000000
```

### 输出

```json
{
  "location": "5号楼218",
  "category": "门锁类",
  "priority": "高",
  "description": "5号楼218门锁打不开了，人进不去，电话13700000000",
  "contact": "13700000000",
  "suggested_worker": "门锁维修人员",
  "missing_fields": [],
  "status": "待派单"
}
```

---

## 示例 5：家具类低优先级报修

### 输入

```text
7号楼601椅子有点松，坐着会晃，电话13600000000
```

### 输出

```json
{
  "location": "7号楼601",
  "category": "家具类",
  "priority": "低",
  "description": "7号楼601椅子有点松，坐着会晃，电话13600000000",
  "contact": "13600000000",
  "suggested_worker": "木工/家具维修人员",
  "missing_fields": [],
  "status": "待派单"
}
```
