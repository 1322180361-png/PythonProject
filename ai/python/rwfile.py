# with open('config.txt','r',encoding='utf-8') as f:
#     content = f.read()
#     print(content)
#
# # 按行读取
# with open('data.txt','r',encoding='utf-8') as f:
#     for line in f:
#         print(line.strip())
#
# # 写入操作
# with open('output.txt','w',encoding='utf-8') as f:
#     f.write('第一行容\n')
#     f.write('第二行容\n')
#
# with open('config.txt','r',encoding='utf-8') as f:
#     for line in f:
#         if 'role' in line:
#             print(line.strip())
#
# # 按块读取
# with open('data.txt','r',encoding='utf-8') as f:
#     while True:
#         chunk = f.read(10)
#         if not chunk:
#             break
#         print(chunk.strip())
import os.path
#
# log_dir ="my_project"
# log_file = "app.log"
# full_path = os.path.join(log_dir,"logs", log_file)
# print(full_path)
#
# cur_dir = os.path.dirname(os.path.abspath(__file__))
# print(cur_dir)
#
# # 列出目录下所有文件
# files = os.listdir(cur_dir)
# print(files)

input_file = "report.txt"
output_file = "oscar.txt"
if not os.path.exists(input_file):
    print(f"文件{input_file}不存在")
else:
    with open(input_file,'r',encoding='utf-8') as f:
        res = []
        for line in f:
            if 'oscar'in line:
                res.append(line)
    if res:
        with open(output_file,'w',encoding='utf-8') as f:
            f.writelines(res)
    else:
        print(f"数据为空")