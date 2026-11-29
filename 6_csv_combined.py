import pandas as pd

#将C_list_merge_T.csv和C_list_merge_F.csv合并生成新的csv表格
# 读取第一个 C_list_merge_T.csv文件，,header = None代表表格中无标题行
df1 = pd.read_csv('C_list_merge_T.csv',header = None)
print(df1)
# 读取第二个 C_list_merge_F.csv 文件
df2 = pd.read_csv('C_list_merge_F.csv',header = None)
print(df2)

# 纵向合并两个数据框（DataFrame）
merged_df = pd.concat([df1, df2], ignore_index=True)
# 将合并后的数据框保存到新的 CSV 文件中
merged_df.to_csv('X_data.csv', index=False, header = False)

#按行混淆排列
# 读取本地 CSV 文件
df3 = pd.read_csv('X_data.csv',header = None)
# 打乱数据框的行顺序
shuffled_df3 = df3.sample(frac=1).reset_index(drop=True)
# 将打乱后的数据框保存到新的 CSV 文件中
shuffled_df3.to_csv('X_data.csv', index=False, header = False)
