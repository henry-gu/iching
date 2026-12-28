import re
import json

# 读取 iching.html 文件
with open('iching.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 找到六十四卦数据部分
start_marker = "const hexagramData = {"
end_marker = "};"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker, start_idx)

if start_idx != -1 and end_idx != -1:
    data_content = content[start_idx:end_idx+len(end_marker)]

    # 使用正则表达式找到所有卦象数据块
    hexagram_blocks = re.findall(r'\'[䷀-䷿]\':\s*\{(.*?)\}(?=,\s*\'[䷀-䷿]\'|};)', data_content, re.DOTALL)

    # 对每个卦象检查fortune, wealth, household, health字段
    for i, block in enumerate(hexagram_blocks):
        # 检查fortune字段
        fortune_match = re.search(r'"fortune":\s*"([^"]*)"', block)
        if fortune_match:
            fortune_text = fortune_match.group(1)
            if len(fortune_text) < 30:
                print(f"Short fortune [{i+1}]: '{fortune_text}' (length: {len(fortune_text)})")

        # 检查wealth字段
        wealth_match = re.search(r'"wealth":\s*"([^"]*)"', block)
        if wealth_match:
            wealth_text = wealth_match.group(1)
            if len(wealth_text) < 30:
                print(f"Short wealth [{i+1}]: '{wealth_text}' (length: {len(wealth_text)})")

        # 检查household字段
        household_match = re.search(r'"household":\s*"([^"]*)"', block)
        if household_match:
            household_text = household_match.group(1)
            if len(household_text) < 30:
                print(f"Short household [{i+1}]: '{household_text}' (length: {len(household_text)})")

        # 检查health字段
        health_match = re.search(r'"health":\s*"([^"]*)"', block)
        if health_match:
            health_text = health_match.group(1)
            if len(health_text) < 30:
                print(f"Short health [{i+1}]: '{health_text}' (length: {len(health_text)})")