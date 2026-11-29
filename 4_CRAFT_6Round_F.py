import random
import csv

#模块一：CRAFT算法加密函数
S = [0xc, 0xa, 0xd, 0x3, 0xe, 0xb, 0xf, 0x7, 0x8, 0x9, 0x1, 0x5, 0x0, 0x2, 0x4, 0x6]
P = [0xf, 0xc, 0xd, 0xe, 0xa, 0x9, 0x8, 0xb, 0x6, 0x5, 0x4, 0x7, 0x1, 0x2, 0x3, 0x0]
Q = [0xc, 0xa, 0xf, 0x5, 0xe, 0x8, 0x9, 0x2, 0xb, 0x3, 0x7, 0x4, 0x6, 0x0, 0x1, 0xd]

RC3= [0x1, 0x4, 0x2, 0x5, 0x6, 0x7, 0x3, 0x1, 0x4, 0x2, 0x5, 0x6, 0x7, 0x3, 0x1, 0x4,
      0x2, 0x5, 0x6, 0x7, 0x3, 0x1, 0x4, 0x2, 0x5, 0x6, 0x7, 0x3, 0x1, 0x4, 0x2, 0x5]

RC4 = [0x1, 0x8, 0x4, 0x2, 0x9, 0xc, 0x6, 0xb, 0x5, 0xa, 0xd, 0xe, 0xf, 0x7, 0x3, 0x1,
       0x8, 0x4, 0x2, 0x9, 0xc, 0x6, 0xb, 0x5, 0xa, 0xd, 0xe, 0xf, 0x7, 0x3, 0x1, 0x8]

#加解密标志
dec = False ; # encryption : False , decryption : True

Tweak = [0x5, 0x4, 0xc, 0xd, 0x9, 0x4, 0xf, 0xf, 0xd, 0x0, 0x6, 0x7, 0x0, 0xa, 0x5, 0x8]

'''
#密钥为128bit,2组16个半字节数组
Key = [[0x2, 0x7, 0xa, 0x6, 0x7, 0x8, 0x1, 0xa, 0x4, 0x3, 0xf, 0x3, 0x6, 0x4, 0xb, 0xc] ,
       [0x9, 0x1, 0x6, 0x7, 0x0, 0x8, 0xd, 0x5, 0xf, 0xb, 0xb, 0x5, 0xa, 0xe, 0xf, 0xe]]

#Stt为明文
Stt = [0x5, 0x7, 0x3, 0x4, 0xf, 0x0, 0x0, 0x6, 0xd, 0x8, 0xd, 0x8, 0x8, 0xa, 0x3, 0xe]
'''


TK = [[0]*16 for _ in range(4)]

def Initialize_key():
    for i in range(16):
        TK[0][i] = Key[0][i] ^ Tweak[i]
        TK[1][i] = Key[1][i] ^ Tweak[i]
        TK[2][i] = Key[0][i] ^ Tweak[Q[i]]
        TK[3][i] = Key[1][i] ^ Tweak[Q[i]]

    if(dec):
        for j in range(4):
            for i in range(4):
                TK[j][i] ^= (TK[j][i + 8 ] ^ TK[j][i + 12])
                TK[j][i+4] ^= TK[j][i+12];
#MixColumn
def Round(r):
    for i in range(4):
        Stt[i] ^= (Stt[i + 8 ] ^ Stt[i + 12])
        Stt[i + 4] ^= Stt[i + 12]
  
    ind = r
    if(dec):
        ind = 31- r

    #AddConstant
    Stt[4] ^= RC4[ind]
    Stt[5] ^= RC3[ind]

    #AddTweakey
    for i in range(16):
        Stt[i] ^= TK[ind % 4][i]

    if(r != 31):
        Temp = [0] * 16

        #Permutation
        for i in range(16):
            Temp[P[i]] = Stt[i]
            Stt_S[i] = Stt[P[i]] #中间获取S盒变换前数据

        #SBox
        for i in range(16):
            Stt[i] = S[Temp[i]]

    #Stt_hex =[hex(x)[2:] for x in Stt]
    ##print(f"第{r+1}轮: {Stt_hex}")

#模块二：函数data_genetate()，产生64bit随机密钥，数据格式为16个半字节数组
def data_genetate():    
    data = []       #将每一个随机数按16个半字节进行存储
    lists = [0x0, 0x1, 0x2, 0x3, 0x4, 0x5, 0x6, 0x7, 0x8, 0x9, 0xa, 0xb, 0xc, 0xd, 0xe, 0xf]    
    for i in range(16):
        item = random.choice(lists)
        data.append(item)
    return data
    
#模块三：函数data_list_to_csv()：将列表中元素（每一个明文数据）存储到本地csv表格中
def data_list_to_csv(data_list, filename):
    with open(filename, mode ='w',newline='') as file:
        writer = csv.writer(file)
        for item in data_list:
            writer.writerow(item)

#模块四：从本地csv表格中逐行读取数据
def read_csv_data(filename):
    data = []
    with open(filename, mode ='r', encoding = 'utf-8') as file:
        csv_reader = csv.reader(file)
        #逐行读取数据
        for row in csv_reader:
            #将指定列的数据转换为整型
            for col in range(len(row)):
                row[col] = int(row[col])
            data.append(row)
    return data

#CRAFT算法6轮迭代加密
C_list_F = []           #用于存储负标签密文数据，列表元素同样为列表形式
C_list_S_F = []         #用于存储负标签密文经S盒变换前的数据，列表元素同样为列表形式
C_list_diff_F = []      #用于存储副标签随机输入差分异或密文数据，列表元素同样为列表形式
C_list_diff_S_F = []     #用于存储副标签随机输入差分异或密文经S盒变换前的数据，列表元素同样为列表形式

#从本地csv表格中逐行读取明文数据,data_P为二维列表，即二维张量
data_P_F = read_csv_data("P_list_F.csv")
data_P_diff_F = read_csv_data("P_list_diff_F.csv")     
#for i in range(len(data_P)):
for i in range(0,500000):         
    #随机生成每次加密的密钥,密钥长度为128bit,所以用两次data_genetate()   
    Key = []        
    Key.append(data_genetate()) 
    Key.append(data_genetate()) 
    #初始化加密密钥
    Initialize_key()
    print(f'第{i+1}组加密过程')

    #先加密data_P_F
    Stt = data_P_F[i]
    Stt_S = [0]*16
    #6轮迭代加密处理，密文结果为Stt
    for r in range(6):
        Round(r)
    #print(Stt)
    #print(Stt_S)
    C_list_F.append(Stt)
    C_list_S_F.append(Stt_S)

    #再加密data_P_diff_F
    Stt = data_P_diff_F[i]
    Stt_S = [0]*16
    #6轮迭代加密处理，密文结果为Stt
    for r in range(6):
        Round(r)
    #print(Stt)
    #print(Stt_S)
    C_list_diff_F.append(Stt)
    C_list_diff_S_F.append(Stt_S)

#将加密后的密文存储到本地csv表格中 
data_list_to_csv(C_list_F,'C_list_F.csv') 
data_list_to_csv(C_list_S_F,'C_list_S_F.csv') 
data_list_to_csv(C_list_diff_F,'C_list_diff_F.csv')  
data_list_to_csv(C_list_diff_S_F,'C_list_diff_S_F.csv')  