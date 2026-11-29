import pandas as pd



'''
#将C_list_T.csv和C_list_diff_T.csv合并生成新的csv表格
# 读取第一个 C_list_T.csv文件
df1 = pd.read_csv('C_list_T.csv',header = None)
print(df1)
# 读取第二个 C_list_diff_T.csv 文件
df2 = pd.read_csv('C_list_diff_T.csv',header = None)
print(df2)
# 读取第三个 C_list_S_T.csv文件
df3 = pd.read_csv('C_list_S_T.csv',header = None)
print(df3)
# 读取第四个 C_list_diff_S_T.csv 文件
df4 = pd.read_csv('C_list_diff_S_T.csv',header = None)
print(df4)


# 合并四个数据框（DataFrame）
merged_df = pd.concat([df1, df2, df3, df4], axis = 1)
# 将合并后的数据框保存到新的 CSV 文件中
merged_df.to_csv('C_list_merge_T.csv', index=False,header = False)

#对合并后的CSV文件增加一列标签列
df5 = pd.read_csv('C_list_merge_T.csv',header = None)
# 在数据框中增加一列，全部赋值为1
df5[''] = 1
# 将修改后的数据框保存回 CSV 文件
df5.to_csv('C_list_merge_T.csv', index=False,header = False)
'''

#将C_list_F.csv和C_list_diff_F.csv合并生成新的csv表格
# 读取第一个 C_list_F.csv文件
df1 = pd.read_csv('C_list_F.csv',header = None)
print(df1)
# 读取第二个 C_list_diff_F.csv 文件
df2 = pd.read_csv('C_list_diff_F.csv',header = None)
print(df2)
# 读取第三个 C_list_S_F.csv文件
df3 = pd.read_csv('C_list_S_F.csv',header = None)
print(df3)
# 读取第四个 C_list_diff_S_F.csv 文件
df4 = pd.read_csv('C_list_diff_S_F.csv',header = None)
print(df4)

# 合并两个数据框（DataFrame）
merged_df = pd.concat([df1, df2, df3, df4], axis = 1)
# 将合并后的数据框保存到新的 CSV 文件中
merged_df.to_csv('C_list_merge_F.csv', index=False,header = False)

#对合并后的CSV文件增加一列标签列
df5 = pd.read_csv('C_list_merge_F.csv',header = None)
# 在数据框中增加一列，全部赋值为0
df5[''] = 0
# 将修改后的数据框保存回 CSV 文件
df5.to_csv('C_list_merge_F.csv', index=False,header = False)