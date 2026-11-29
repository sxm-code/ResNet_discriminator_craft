import pandas as pd
import numpy as np
import csv

# 读取CSV文件
df = pd.read_csv('X_data.csv', header=None)  # 假设CSV文件名为original_data.csv，且没有表头

# 初始化一个新的DataFrame来存储结果
# 前256列用于存储转换后的二进制数，每列4位
# 第257列用于存储原表格的第65列数据
result_df = pd.DataFrame(index=df.index, columns=range(257))

# 遍历每一行数据
for index, row in df.iterrows():
    # 对前64列数据进行转换
    print(f"第{index+1}行")
    for i in range(64):
        # 使用numpy的binary_repr函数将十进制数转换为二进制数，并确保长度为4
        binary_str = np.binary_repr(row[i], width=4)
        #print(f"{i}:{row[i]}-{binary_str}")
        # 将二进制字符串的每一位分配到新的DataFrame的相应列中
        for j in range(4):
            result_df.at[index, 4*i + j] = int(binary_str[j])
    # 保留原表格的第65列数据
    result_df.at[index, 256] = row[64]

# 将结果DataFrame保存到新的CSV文件
result_df.to_csv('X_data_bin.csv', header=False, index=False)