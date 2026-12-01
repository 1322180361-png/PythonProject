import re

s = "我的电话是19111002311，邮箱是1322180361@qq.com"

# 查处所有数字
nums = re.findall(r"\d+", s)
print(nums)

# 提取邮箱
#[\w.+-]+ 逐一解读
    #[]字符集，匹配其中任意一个字符
    #\w 匹配任何单词字符 字母、数字、下划线
    #.+-就是字面上面的:+:
    # + 中括号外的+ 是量词 表示匹配前面的字符集一次或多次
email = re.findall(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", s)
print(email)

# 替换：隐藏手机号码中间四位
# 正则：前3位，中间4位，最后4位
hidden_text = re.sub(r'(\d{3})\d{4}(\d{4})', r'\1****\2', s)
print(hidden_text)