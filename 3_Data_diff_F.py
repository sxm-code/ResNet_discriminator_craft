import random
import csv

#固定输入差分
diff = [0xa, 0xa, 0x0, 0xa, 0xa, 0xa, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0xa, 0xa, 0x0, 0x0]

#函数data_genetate()：产生64bit随机明文数据，数据格式为16个半字节数组
def data_genetate():	
	data = []		#将每一个随机数按16个半字节进行存储
	lists = [0x0, 0x1, 0x2, 0x3, 0x4, 0x5, 0x6, 0x7, 0x8, 0x9, 0xa, 0xb, 0xc, 0xd, 0xe, 0xf]	
	for i in range(16):
		item = random.choice(lists)
		data.append(item)
	return data
    
#函数data_list_to_csv()：将列表中元素（每一个明文数据）存储到本地csv表格中
def data_list_to_csv(data_list, filename):
	with open(filename, 'w',newline='') as file:
		writer = csv.writer(file)
		for item in data_list:
			writer.writerow(item)

P_list_F = []			#用于存储负标签随机明文数据，二维列表，列表元素同样为列表形式
P_list_diff_F = []		#用于存储负标签随机明文数据与差分异或值，二维列表，列表元素同样为列表形式
for i in range(0,500000):	
	data = data_genetate()		#每次生成的随机明文
	diff_random = data_genetate()	#每次生成的随机输入差分
	P_list_F.append(data)
	P_diff = []			#用于临时存储明文数据与差分异或值
	for j in range(16):
		P_diff.append(data[j]^diff_random[j])
	P_list_diff_F.append(P_diff)

#print(P_list_F)
#print(P_list_diff_F)

data_list_to_csv(P_list_F,'P_list_F.csv')
data_list_to_csv(P_list_diff_F,'P_list_diff_F.csv')

print(len(P_list_F))