# python

## 1—8：入门

### 快捷键

快速注释  Ctrl+/

快速复制一行 Ctrl+D

新建一行 Ctrl+Enter

列选择模式  Alt + Shift + Insert

跳到下一个匹配的符号	Tab	按Tab后光标会移动到}后
![image-20260807154238807](../assets/images/image-20260807154238807.png)

删除整行 Ctrl+Y
往前缩进  Shift+Tab

## 9—35：Python基础语法

基础数据类型：int,float,bool,str,NoneType

通过type()得到数据的类型，返回数据类型

通过isinstance(数据，类型) 判断数据是否是指定的类型，如果是：True，不是：False

### 字符串

字符串的三种定义：

s1 = "hello"
s2 = 'world'
s3 = """
hello
world
"""      可以换行，这个要按三次双引号

if prompt:  #字符串会自动转换为bool值,如果非空就为True



**转义字符\\'   \\"         \n（换行）   \t （缩进）   **制表符,\t 会把光标移动到下一个制表位

s4 = 'It\\'s very good'    要用转义字符，不然会忽略最后的'

print("hello\nworld")
print("hello\tworld")

字符串拼接

s1 = "hello"
s2 = "world"

print("Hi" +","+ s1 + "," + s2 + "!")



+号只能拼接字符串与字符串，如果要拼接其他类型数据和字符串，用str（数据）

print("大家好，我是"+name + ",今年" + age + "岁,学习的专业是" + major)
print("大家好，我是"+name + ",今年" + str(age) + "岁,学习的专业是" + major)



#字符串格式化  %s:占位符    **f"内容{变量/表达式}"**（企业推荐）
#通过%占位符 的形式完成字符串与变量的快速拼接

print("大家好，我是%s，今年%s岁，学习的专业是%s"% (name, age, major))
print(f"大家好，我是{name},今年{age}岁，学习的专业是{major}")
a = 10
b = 20
print(f"a+b = {a+b}")



### 输入与输出

#输入：input，**用法为：s = input（提示信息）  注意输入的数据一直都是字符串**
name = input("请输入你的姓名：")
print(f"欢迎你：{name}")
age = input("请输入你的你年龄：")
print(f"你的年龄是：{age}")
print(type(age))   #输出为<class 'str'>



print(f"你的余额是：{money**:.1f**}")   #表示保留一位小数

#案例银行卡中有10000元，现在去取款，根据输入的金额执行取钱操作，完成后展示余额
#步骤：1.输入密码  2.输入取款金额  3.计算余额并输出
balance = 10000
password = input("请输入您的密码：")
num = input("请输入取款金额：")
print(f"本次取款：{num}元，余额：{balance - **int(num)**}元")

```python
#打印一个长度为m 宽度为n的长方形
m = int(input("长方形的长为:"))
n = int(input("长方形的宽为:"))
for i in range(n):
    for j in range(m):
        print("*",end=" ")  #表示这个输出语句以" "结束,默认是"\n"(换行)
    print()
```

print()默认换行

### 运算符

  / 除法结果是小数  // 整除，结果是整数  %取余  **:幂指数：

```
10**3 = 10的3次方
```

#案例  要求输入两个数x，y，分别输出x+y和x-y
x = input("请输入x：")
y = input("请输入y：")
print(f"x+y={float(x)+float(y)}")
print(f"x-y={float(x)-float(y)}") #可能损失精度



逻辑运算符

#逻辑运算符  and   or    not  返回bool值
#案例 输入一个整数，判断是否在10~20
num = input("请输入一个数：")
print(int(num)>=10 and int(num)<=20)
print(10<=int(num)<=20)

#案例 输入一个整数，判断是否不在10~20
print(int(num)>=20 or int(num)<=10)

### 条件判断

#if判断格式   **python中是通过缩进来表示代码的层级关系**

if（条件）：             #注意冒号

​	操作

​	操作    #也是属于if代码块

操作    #不属于if代码块，独立运行

判断一个元素是否存在于列表:  元素   (not)  in   列表      

返回结果为bool值,True表示存在(不存在),False表示不存在(存在)

```python
if prompt:  #字符串会自动转换为bool值,如果非空就为True
```

```python
#案例  完成登录功能（正确账号密码为1888/666888）
account = input("请输入您的账号：")
password = input("请输入您的密码：")
ok_account = "1888"
ok_password = "666888"

if account == ok_account and password == ok_password:
    print("登陆成功")
if account != ok_account or password != ok_password:
    print("登录失败")
```

#if...else...结构
if 条件：

​	操作

else:

​	操作



```python
#案例 根据输入的年份，判断是闰年还是平年  非整百且可以被4整除，整百必须被400整除才是闰年
year = input("请输入年份;")
if ( int(year) % 100 != 0 and int(year) % 4 == 0 ) or (int(year) % 100 ==0 and int(year) % 400 == 0 ):
    print("该年是闰年")
else:
    print("该年是平年")
```



简洁写法     **and优先级比or高**

```python
years = int(input("请输入年份："))
if years % 400 == 0 or years % 4 ==0 and years % 100 != 0:
    print("该年是闰年")
else:
    print("该年是平年")
```





#if...elif...else结构

if 条件1:

​	操作1

elif 条件2：

​	操作2

else：

​	操作3

#根据用户名 密码进行登录 用户名 密码分别为admin/666888,root/111111,zhangsan/123456,否则就提示用户名或密码错误

```python
name = input("输入用户名:")
password = input("输入密码:")
if name == "admin" and password == "666888":
    print("登陆成功")
elif name == "root" and password == "111111":
    print("登陆成功")
elif name == "zhangsan" and password == "123456":
    print("登陆成功")
else:
    print("用户名或密码错误")
```



### 模式匹配

match...case     匹配到会直接退出,不会继续往下

```python
day = int(input("今天是周几:"))
match day:
    case 1:
        print("今天是周一")
    case 2:
        print("今天是周二")
    case 3:
        print("今天是周三")
    case 4:
        print("今天是周四")
    case 5:
        print("今天是周五")
    case 6 | 7:
        print("今天是周末")
    **case _:**              #相当于else
        print("输入错误")
```

#实现一个计算器,可以实现+ - * / 运算,用户输入两个数以及运算符之后就可以进行运算

```python
a = float(input("a ="))
b = float(input("b ="))
s = input("s =")
match s:
    case "+":
        print(f"a+b={a} {s} {b} = {a+b}")
    case "-":
        print(f"a-b={a} {s} {b} = {a-b}")
    case "*":
        print(f"a*b={a} {s} {b} = {a*b}")
    case "/":
        if b == 0:
            print("除数不能为0")
        else:
            print(f"a/b={a} {s} {b} = {a/b}")

​	case _:
  	  print("运算符错误")
```



### 循环

while语法结构

while 条件:

​	循环语句1

​	循环语句2

​	...

else:                              #可有可无

​	条件为False,循环正常结束时运行       

```python
#案例计算1~100中的所有偶数和
n = 1
s = 0
while n <= 100:
    if n % 2 == 0:
        s += n
    n += 1
print(s)
```

for循环结构
for 元素 in 待处理数据集

​	循环体

else:

​	循环结束时执行的代码

```python
msg = "hello world"
for i in msg:
    print(i)
else:
    print("循环结束")
```

#### range语句

作用:生成指定规则的数字序列

用法1:range(end)      获取一个从0开始,到end结束的序列(不包含end)    range(5)->0,1,2,3,4

用法2:range(start,end)    获取一个从start开始,end结束的数字序列(不包含end)    range(2,8)->2,3,4,5,6,7

用法3:range(start,end,step)    获取一个从start开始,end结束的数字序列,step步长(不含end)    range(0,10,2)->0,2,4,6,8

```python
#计算100~500之间所有的3的倍数的数字之和
num =0
for i in range(100,501):
    if i % 3 == 0:
        num += i
print(num)
```

**while循环:用于某个条件满足时一直循环,循环次数未知,只知道开始和结束条件(关注循环的条件)**

**for循环:用于对已知的数据集进行遍历或已知次数的循环(关注的是遍历每一个元素)**

**break   只能用在循环中,表示跳出循环**

**continue 跳过本轮循环**

嵌套循环

```python
#打印一个长度为m 宽度为n的长方形
m = int(input("长方形的长为:"))
n = int(input("长方形的宽为:"))
for i in range(n):
    for j in range(m):
        print("*",end=" ")  #表示这个输出语句以" "结束,默认是"\n"(换行)
    print()
```

```python
#打印99乘法表
for i in range(1,10):
    for j in range(1,i+1):
        print(f"{j}*{i}={i*j}",end="\t")   #\t 会把光标移动到下一个制表位
    print()
```

```python
#登录
while True:
    account = input("输入账号:")
    password = input("输入密码:")

    if account == "" or password == "":
        print("用户名和密码不能为空,请重新输入")
        continue

    if account == "admin" and password == "666888" or account == "zhangsan" and password == "123456":
        print("登录成功")
        break
    print("用户名或密码错误,请重新输入")
```

## 36—56：数据容器

一种可以容纳多份数据的数据类型,容纳的每一份数据都称之为1个元素,每一个元素可以是任意类型的数据,如:字符串  数字  布尔等

列表(list)	字符串(str)	元组(tuple)	集合(set)	字典(dict)

### 列表--list

```python
#列表一次可以存储多个数据
#定义:  列表名称 = [元素1,元素2,元素3...]
#列表可以存储不同类型的元素  可以同时存int float bool str等
#元素有序,可以重复,元素可以修改
#索引:        s[0],s[1],s[2],s[3]
#支持反向索引: s[-4],s[-3],s[-2],s[-1]   从-1

s = [12,33,22,34,"a"]
print(s[0])
print(s[-5])  #都是12

#修改
s[4] = "b"
print(s)

#删除
del s[4]
print(s)

#遍历
for item in s:
    print(item)
```

#### 列表的切片

```python
#切片:对操作的数据截取其中一部分       列表,字符串,元组都支持切片
#语法:  序列数据[开始索引:结束索引:步长]
#包含开始索引对应的元素,不包含结束索引对应的元素,开始索引默认为0,结束索引未指定默认为列表长度,步长默认为1
#索引正向,反向都可以
s = ["a","b","c","d","e","f"]

l = s[:5]   #['a', 'b', 'c', 'd', 'e']
print(l)
l = s[5:]   #['f']
print(l)
l = s[:]    #['a', 'b', 'c', 'd', 'e', 'f']
print(l)
l = s[0:4:2]    #['a', 'c']
print(l)
l = s[5:1:-1]   #['f', 'e', 'd', 'c']  开始索引大于结束索引时步长需为负,此时从后往前遍历
print(l)
l = s[1:1]  #[]    开始索引和结束索引指向同一个时为空
print(l)
l = s[-6:-1]    #['a', 'b', 'c', 'd', 'e']
print(l)
l = s[-1:-6]  #[]
print(l)
l = s[0:-5]  #['a']
print(l)
```

### 列表的常用方法

```python
# append()   在列表尾部加元素  s.appen(10000)
# extend(列表)	 把列表中的元素逐个加入	s.extend([1,2,3])
# insert()   在指定索引前,插入该元素  s.insert(0,92)
# remove()   移除列表中第一个匹配到的值  s.remove(75)
# pop()      删除列表中指定索引位置的元素(如果未指引,默认最后一个)  s.pop(2)/s.pop()
# sort()     对列表元素进行排序(列表元素的数据类型一致,才可以进行排序)  s.sort()		注意返回值是None,所以不能 t = s.sort(),这样t是None
# sorted()	 返回排序后的新列表    s_list = sorted(s)
# reverse()  反转列表元素  s.reserve()
# sum()      求和         sum(s)
# len()      数组中多少元素    len(s)
# index()	 返回该元素的第一个索引  s.index(5)
s = [11, 2, 31, 4, -5, 15, 17, 28]
print(s)    #[11, 2, 31, 4, -5, 15, 17, 28]
s.append(10)
print(s)    #[11, 2, 31, 4, -5, 15, 17, 28, 10]
s.insert(1,10)
print(s)    #[11, 10, 2, 31, 4, -5, 15, 17, 28, 10]
s.remove(10)
print(s)    #[11, 2, 31, 4, -5, 15, 17, 28, 10]
s.pop()
print(s)    #[11, 2, 31, 4, -5, 15, 17, 28]
s.sort()
print(s)    #[-5, 2, 4, 11, 15, 17, 28, 31]
s.reverse()
print(s)    #[31, 28, 17, 15, 11, 4, 2, -5]      
list1 = ['M', 'A', 'C', 'E', 'F', 'G', 'H', 'L', 'N', 'I', 'J', 'K', 'O']
list1.sort()
print(list1)#['A', 'C', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O']
```

```py
#案例:将输入的10个数字,存储到一个列表中,并排序,输出其中的最小值,最大值和平均值
list1 = []
for i in range(10):
    num = int(input("输入一个数字:"))
    list1.append(num)
print(list1)
list1.sort()
print(list1)
print(f"最小值为:{list1[0]}")
print(f"最大值为:{list1[9]}")
print(f"最大值为:{list1[-1]}")

s = 0
for i in list1:
    s += i
print(f"平均值为:{s/10}")
print(f"平均值为:{sum(list1)/len(list1)}")
```

合并两个列表中的元素,并对合并后的结果进行去重**(三种合并方式)**

### 解包:将列表这一类容器解开成一个一个独立的元素   

new_list = [*num_list1, *num_list2]

判断一个元素是否存在于列表:  元素   (not)  in   列表      

返回结果为bool值,True表示存在(不存在),False表示不存在(存在)

```python
num_list1 = [19,23,54,64,875,20,109,232,123,54]
num_list2 = [55,80,72,35,60,123,54,29,91]
# new_list = [*num_list1, *num_list2]    三种合并方式,推荐前两种
# new_list = num_list1 + num_list2
new_list = num_list1
for i in num_list2:
    num_list1.append(i)

print("合并后的列表为:", new_list)
l = []
for num in new_list:
    if num not in l:
        l.append(num)
print(f"去重后的数组为:{l}")
```

### 列表推导式

生成1~20的平方列表

```python
#方法一
 l = []
 for i in range(1,21):
     l.append(i**2)
 print(l)
#方法二:列表推导式    按照一定的规则快速生成一个列表  语法格式:   [要插入的值 for  i  in 序列/列表]
num_list = [i**2 for i in range(1,21)]
print(num_list)
```

从如下数字列表中提取所有偶数,并计算其平方,组成新的列表

```python
#方法一:
num_list = [19,23,54,64,97,20,109,232,123,43,26,55,72]
l = []
for num in num_list:
    if num % 2 == 0:
        l.append(num**2)
print(l)
#方法二:列表推导式   [要插入的值 for  i  in 序列/列表 if 条件]
new_list = [ i**2 for i in num_list if i % 2 == 0]
print(new_list)
```

### 字符串

#字符串是字符的容器,一个字符串可以放任意数量的字符    如:"Python"  'Python'  """Python"""
#特点:不可变(无法修改)    有序性    可迭代性(可以通过for循环遍历)
#字符串中的每一个字符元素都有其对应的下标,支持正向  反向索引
#字符串切片    语法: 序列对象[开始索引:结束索引:步长]

删除字符串最后一个字符，最简单的方法是使用切片 `[:-1]`。即s = s[:-1]

```python
s = "hello-world"
print(s[4])
print(s[-1])

# s[4] = "x"   报错,不支持修改
# print(s[4])

for i in s:
    print(i)

#切片
print(s[1:5])
print(s[-1:-5:-1])
```

#### 字符串常用方法

'连接符'.join(字符串列表)

作用：把多个字符串连接成一个字符串。

例如：

list_s = ["a", "b", "c"]

' '.join(list_s)
→ "a b c"

'-'.join(list_s)
→ "a-b-c"

''.join(list_s)
→ "abc"

注意：
join() 中的元素必须是字符串。

```python
#find()     查找子串,返回第一次出现的索引位置,找不到返回-1      s.find('Python')
#count()    统计子串在字符串中出现的次数      s.count('H')
#upper()    将字符串中所有字母转换为大写      s.upper()
#lower()    将字符串中所有字母转换为小写      s.lower()
#split()    将字符串按指定分隔符分割为列表     s.split(' ')			不传参数的 split() 会自动处理连续空白。
#strip()    去除字符串两端的空白字符或指定字符   s.trip()/strip('s')   默认空格		if message.strip()可以判断是否全为空格
#lstrip()    删除字符串左侧（开头）的指定字符。	str.lstrip('s')
#replace()  将字符串的指定子串替换为新的子串    s.replace('H','C')
#startswith()  检查字符串是否以指定子串开头,返回bool值   s.startswith('P')
#endswith()     检查字符串是否以指定子串结尾,返回bool值   s.endswith('P')
#sorted()	 返回排序后的新列表,注意会将字符串拆分为列表    sorted(s)
#ord()		把一个字符转换成对应的 Unicode 编码整数	ord('a')   a是97
#chr()		把整数转换成对应的字符					  chr(97)    输出是a
#enumerate() 可以同时得到：字符的下标和字符本身	for i,c in enumerate(s): 此时的i是字符下标,c是字符 
print(s.find('hello')) #0
print(s.count('l'))  #3
up_str = s.upper()
print(up_str)       #HELLO-WORLD
low_str = s.lower()
print(low_str)      #hello-world
l = s.split('-')
print(l)            #['hello', 'world']
ss = s.strip('l')
print(ss)           #hello-world
ss = " hello-world "
print(ss)           # hello-world
print(ss.strip())   #hello-world   把空格去除了
sss = s.replace('l','e')
print(sss)          #heeeo-wored
print(s.startswith('h'))    #True
print(s.endswith('e'))      #False
print(ord('a'))		#97
s = "abd"
for i,c in enumerate(s):
    print(i,c)		#0 a    1 b    2 d

print(s)   #hello-world   字符串不会变
```

案例:邮箱格式验证:用户输入一个邮箱,验证邮箱格式是否正确(包含一个@和至少一个.),如果正确就输出"邮箱格式正确",否则输出"邮箱格式错误"

```python
email = input("请输入您的邮箱:")
# 方法一:
if email.count("@") == 1 and email.count(".") >= 1 :
    print("邮箱格式正确")
else:
    print("邮箱格式错误")

#方法二:    in
if email.count("@") == 1 and "." in email:
    print("邮箱格式正确")
else:
    print("邮箱格式错误")

```

​    练习1：输入一个字符串, 判断该字符串是否是回文(两边对称)

```python
s = input("输入一个字符串:")
#方法一:   双指针
flag = True
light = 0
right = len(s) -1
while light<right:
    if s[light]!=s[right]:
        flag = False
        break
    light+=1
    right-=1
if flag:
    print("该字符串回文")
else:
    print("该字符串不回文")

#方法二: 直接反转比较
if s == s[::-1]:
    print("该字符串回文")
else:
    print("该字符串不回文")
#方法三:  类似双指针  
num = 0     #len(s)   直接获取长度
for char in s:
    if char != "":
        num+=1
print(f"字符串长度为:{num}")
flag = True
for i in range(num):
    if s[i] != s[len(s)-1-i]:
        flag = False
if flag:
    print("该字符串回文")
else:
    print("该字符串不回文")
```

练习2：将用户输入的10个字符串, 反转后全部转换为大写, 然后记录在列表中, 最后将列表内容，遍历输出出来。

```python
s = []
for i in range(10):
    string = input("输入一个字符串:")
    s.append(string)      #s.append(string[::-1].upper())
    s[i] = s[i][::-1].upper()

for i in s:
    print(i)
```

### 元组

元组一旦创建不能修改
可以存储不同类型的元素
元素可以重复,有序,不可以修改,支持索引访问,切片
定义元组      元组名称 = (元素1,元素2...)
t1 = (1,5,6,9,6,4)
定义空元组	元组名称 = ()	t2 = ()
或者元组名称 = tuple()	t3 = tuple()
因为不能修改,所以只支持查询,统计操作
#count()  统计某元素出现的次数
#index()  查找某个元素在元组中的索引位置(第一次出现的位置)

```python
t1 = (1,5,6,9,6,4)
print(type(t1))     #<class 'tuple'>
print(t1[0])        #1
print(t1[-1])       #4

print(t1.count(6))  #2
print(t1.index(5))  #1

#切片
print(t1[1:4])  #(5, 6, 9)

#定义单个元素的元组   要在后面加逗号
t2 = (100)   #int
print(type(t2)) #<class 'int'>
t3 = (100,)     #tuple
print(type(t3))  #<class 'tuple'>
```

组包(Packing):将多个值合并到一个容器(元组或列表)中

解包(Unpacking):将容器(元组或列表)解开成独立的元素,分别赋值给多个变量

```python
#定义元组
t1 = (5,7,9,1)  #组包
t2 = 5,7,9,1    #组包
#基础解包
a,b,c,d = t1
print(a,b,c,d)  #5 7 9 1
# q,w,r = t1    #报错:too many values to unpack
# print(q,w,r)
# a,b,c,d,e = t1  #报错:not enough values to unpack
# print(a,b,c,d,e)
#(*)扩展解包   元组解包时, * 表示收集剩下的所有元素,生成列表
x,*y,z = t2    #x为5,y为[7,9],z为1
s, *o = t2      #s为5,o为[7,9,1]
*o, e = t2     #o为[5,7,9],e为1
```

案例1:现有两个变量,分别为a = 10, b = 20 现需要将两个变量值交换,然后输出

```python
a = 10
b = 20
# t = a,b
# b,a = t
#这两行可以简化为
a,b = b,a
print("b:",b)
print("a:",a)
```

案例2:现有三个变量,分别为a = 100, b = 200,c = 300, 现需要将三个变量值交换,将a,b,c的值分别赋给c,a,b然后输出

```python
a,b,c = 100,200,300
# t = a,b,c
# c,a,b = t
#简化为
c,a,b = a,b,c
print("c",c)
print("a",a)
print("b",b)
```

给定订单元组：

```
(
    ("A001", "键盘", 2, 199),
    ("A002", "鼠标", 3, 89),
    ("A003", "显示器", 1, 1299)
)
```

每条订单依次表示：订单号、商品名、数量、单价。遍历订单，输出每条订单的小计，最后输出全部订单总额。

```python
#解包,不依赖索引
orders = (
    ("A001", "键盘", 2, 199),
    ("A002", "鼠标", 3, 89),
    ("A003", "显示器", 1, 1299)
)

total = 0

for order_id, product_name, quantity, unit_price in orders:
    subtotal = quantity * unit_price
    print(f"{order_id}\t{product_name}\t小计：{subtotal}")
    total += subtotal

print(f"订单总额：{total}")
```

根据学生成绩单完成以下需求:

1.计算各个学生的总分,各科平均分,然后一并输出

2.统计各科成绩的最低分  最高分  平均分,并输出

3.查找成绩优秀(平均分>90)的学生,并输出

students =(
    ("S001","a",85,92,78),
    ("S002","b",92,88,95),
    ("S003","c",78,85,82),
    ("S004","d",88,79,91),
    ("S005","e",95,96,89),
    ("S006","f",76,82,77),
    ("S007","g",89,91,94),
    ("S008","h",75,69,82),
    ("S009","i",86,89,98),
    ("S010","j",66,59,72),
)

```python
# 1.计算各个学生的总分,各科平均分,然后一并输出
#方法一
# for stu in students:
#     print(f"学生{stu[1]}的总分为:{stu[2]+stu[3]+stu[4]}")
#     print(f"学生{stu[1]}的平均分为:{(stu[2]+stu[3]+stu[4])/3:.1f}")
#方法二
for uid,name,chinese_score,math_score,english_score in students:
    total = chinese_score + math_score + english_score
    avg = total /3
    print(f"学生{name}的总分为:{total}")
    print(f"学生{name}的平均分为:{avg}")
# 2.统计各科成绩的最低分  最高分  平均分,并输出

#获取成绩列表  简介写法  可以使用max(),min(),sum()
chinese_scores = [s[2] for s in students]
math_scores = [s[3] for s in students]
english_scores = [s[4] for s in students]
print(f"语文最低分为:{min(chinese_scores)},最高分为:{max(chinese_scores)},平均分为:{sum(chinese_scores)/len(chinese_scores):.1f}")
print(f"数学最低分为:{min(math_scores)},最高分为:{max(math_scores)},平均分为:{sum(math_scores)/len(math_scores):.1f}")
print(f"英语最低分为:{min(english_scores)},最高分为:{max(english_scores)},平均分为:{sum(english_scores)/len(english_scores):.1f}")
# chinese_min = students[0][2]
# chinese_max = students[0][2]
# math_min = students[0][3]
# math_max = students[0][3]
# english_min = students[0][4]
# english_max = students[0][4]
# chinese_sum =0
# math_sum = 0
# english_sum = 0
# for stu in students:
#     if stu[2] < chinese_min:
#         chinese_min = stu[2]
#     if stu[3] < math_min:
#         math_min = stu[3]
#     if stu[4] < english_min:
#         english_min = stu[4]
#     if stu[2] > chinese_max:
#         chinese_max = stu[2]
#     if stu[3] > math_max:
#         math_max = stu[3]
#     if stu[4] > english_max:
#         english_max = stu[4]
#     chinese_sum+=stu[2]
#     math_sum+=stu[3]
#     english_sum+=stu[4]
# chinese_avg = chinese_sum / len(students)
# math_avg = math_sum / len(students)
# english_avg = english_sum / len(students)
# print(f"语文最低分为:{chinese_min},最高分为:{chinese_max},平均分为:{chinese_avg:.1f}")
# print(f"数学最低分为:{math_min},最高分为:{math_max},平均分为:{math_avg:.1f}")
# print(f"英语最低分为:{english_min},最高分为:{english_max},平均分为:{english_avg:.1f}")
# 3.查找成绩优秀(平均分>90)的学生,并输出
#写法一:
# for stu in students:
#     if (stu[2]+stu[3]+stu[4])/3 > 90:
#         print(f"{stu[1]}的成绩优秀,学号为:{stu[0]},平均分为:{(stu[2]+stu[3]+stu[4])/3:.1f}")
#写法二:
for uid,name,chinese_score,math_score,english_score in students:
    total = chinese_score + math_score + english_score
    avg = total /3
    if avg > 90:
        print(f"学号:{uid},姓名:{name},平均分:{avg:.1f}")
```

### 集合

集合(set)是**无序,不可重复(重复元素自动去重),可修改**的数据容器

```python
#定义
s1 = {"c","d","e"}
#空集合
s2 = set()      #不可以使用{},{}表示的是空字典,由于集合是无序的,因此不支持小标索引
```

#### 常用方法

| 方法         | 描述                                                | 实例                |
| ------------ | --------------------------------------------------- | ------------------- |
| add()        | 添加元素到集合                                      | s.add('t')          |
| remove()     | 移除集合中指定元素(不存在则报错)                    | s.remove('t')       |
| pop()        | 随机删除集合中的元素并返回                          | e = s.pop()         |
| clear()      | 清空集合                                            | s.clear()           |
| difference() | 求两个集合的差集(第一个集合有,第二个集合没有的元素) | s1.difference(s2)   |
| union()      | 求两个集合的并集                                    | s1.union(s2)        |
| intersection | 求两个集合的交集                                    | s1.intersection(s2) |

```python
s1 = {100,200,300,400,500,600,700,800}
s1.add(1200)
print(s1)       #{800, 100, 200, 300, 400, 1200, 500, 600, 700}

s1.remove(200)
print(s1)       #{800, 100, 300, 400, 1200, 500, 600, 700}

e = s1.pop()
print(e)        #800
print(s1)       #{100, 300, 400, 1200, 500, 600, 700}

s1.clear()
print(s1)       #set()

s2 = {"A","B","C","D","E","X","Y"}
s3 = {"C","E","Y","Z"}
print(s2.difference(s3))        #{'B', 'D', 'A', 'X'}
print(s2.union(s3))             #{'Y', 'D', 'Z', 'A', 'X', 'B', 'E', 'C'}
print(s2.intersection(s3))      #{'E', 'Y', 'C'}
```

#### 集合推导式     快速构建集合,语法:    {要往集合中添加的元素   for s in set if 条件}

&表示交集    |表示并集	-表示差集

案例:
选修足球学生名单

football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}

选修篮球学生名单

basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}

选修法语学生名单

french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}

选修艺术学生名单

art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

1.找出同时选择了法语和艺术的学生

2.找出同时选择所有四门课程的学生
3.找出选择了足球,但是没有选择篮球的学生
4.统计每一个学生的课程数量

```python
# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}
# 选修艺术学生名单
art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}
#1.找出同时选择了法语和艺术的学生  &也可以表示交集&
print(f"同时选择了法语和艺术的学生:{french_set.intersection(art_set)}")
print(f"同时选择了法语和艺术的学生:{french_set & art_set}")

#2.找出同时选择所有四门课程的学生
print(f"同时选择所有四门课程的学生:{football_set.intersection(basketball_set).intersection(french_set).intersection(art_set)}")
print(f"同时选择所有四门课程的学生:{football_set & basketball_set & french_set & art_set}")

#3.找出选择了足球,但是没有选择篮球的学生  -(减号)也可以表示差集
print(f"找出选择了足球,但是没有选择篮球的学生:{football_set.difference(basketball_set)}")
print(f"找出选择了足球,但是没有选择篮球的学生:{football_set - basketball_set}")
#还可以通过集合推导式     快速构建集合,语法:    {要往集合中添加的元素   for s in set if 条件}
s1 = {s for s in football_set if s not in basketball_set}
print(f"找出选择了足球,但是没有选择篮球的学生:{s1}")

#4.统计每一个学生的课程数量
# name = football_set.union(basketball_set).union(art_set).union(french_set)
#也可以用  |表示并集
name = football_set | basketball_set | french_set | art_set
#因为集合中元素不能重复,因此可以用列表   解包操作
all_list = [*football_set, *basketball_set, *french_set, *art_set]
for n in name:
    print(f"{n}选择的课程数量为:{all_list.count(n)}")
#笨方法
# for n in name:
#     num = 0
#     if n in football_set:
#         num += 1
#     if n in basketball_set:
#         num += 1
#     if n in art_set:
#         num += 1
#     if n in french_set:
#         num += 1
#     print(f"{n}选择的课程数量为:{num}")
```

### 字典

字典(dict),里面存储的是键值对(key: value)类型的数据,可以根据键(key)找到对应的值(value)
特点:以键值对(key: value)形式存储   键(key)不能重复,可修改
注意:字典(dict)中的value可以是任何类型的数据,而key不能为可变类型(如:列表,集合,字典),不可变类型有int,float,string,tuple

```python
#定义:    字典名称 = {key: value,key: value,key: value...}
#key不能重复,如果重复不会报错,但后面的会把前面的覆盖
dict1 = {"a": 1, "b": 2, "c": 3, "a": 4}
print(dict1)        #{'a': 4, 'b': 2, 'c': 3}
print(type(dict1))  #<class 'dict'>
dict1 = {(1,2): 1, 100: 2, 3.14: 3, "a": 4}
print(dict1)        #{(1, 2): 1, 100: 2, 3.14: 3, 'a': 4}    不可变类型有int,float,string,tuple
# dict1 = {[1,2]: 1, 100: 2, 3.14: 3, "a": 4}   报错:cannot use 'list' as a dict key  因为list是可变类型

#定义空字典  字典名称 = {}   字典名称 = dict()
dict2 = {}
dict3 = dict()
print(dict2)        #{}
print(type(dict2))  #<class 'dict'>
print(dict3)        #{}
print(type(dict3))  #<class 'dict'>

#根据key获取value
print(dict1["a"])      #4
dict1["a"] = 100
print(dict1["a"])       #100   可以修改
```

#### 常用操作

| 类型 |          操作           |                             含义                             |         样例         |
| :--: | :---------------------: | :----------------------------------------------------------: | :------------------: |
| 添加 |  字典名称[key] = value  |                    往指定字典中添加键值对                    |   dict1["a"] = 10    |
| 删除 |    字典名称.pop(key)    |          删除字典中指定的key,并返回该key对应的value          | num = dict1.pop("a") |
| 删除 |   del   字典名称[key]   |                       删除指定的键值对                       |  del    dict1["a"]   |
| 修改 | 字典名称[key]  =  value |                    修改指定的key对应的值                     |   dict1["a"] = 100   |
| 查询 |      字典名称[key]      |                       根据key获取value                       |      dict1["a"]      |
| 查询 |    字典名称.get(key)    |        根据key获取value,如果这个键不存在，就返回None         |    dict1.get("a")    |
| 查询 |  字典.get(key, 默认值)  | 如果这个键存在，就返回对应的 value；如果这个键不存在，就返回你指定的默认值。 |    dict1.get(2,0)    |
| 查询 |     字典名称.keys()     |                        获取所有的key                         |     dict1.keys()     |
| 查询 |    字典名称.values()    |                       获取所有的value                        |    dict1.values()    |
| 查询 |    字典名称.items()     |                  获取所有的key-value键值对                   |    dict1.items()     |
| 排序 |    sorted(字典名称)     |                      取得字典的键并排序                      |    sorted(dict1)     |

```python
dict1 = {"a": 1, "b": 2, "c": 3, "d": 4}
#查询
print(dict1.get("c"))       #3
print(dict1["c"])           #3

print(dict1.keys())         #dict_keys(['a', 'b', 'c', 'd'])  列表
print(dict1.values())       #dict_values([1, 2, 3, 4])  ;列表
print(dict1.items())        #dict_items([('a', 1), ('b', 2), ('c', 3), ('d', 4)])  列表,里面是元组

#删除
num = dict1.pop("c")        #有返回值
print(num)                  #3
print(dict1)                #{'a': 1, 'b': 2, 'd': 4}

del dict1["d"]              #无返回值
print(dict1)                #{'a': 1, 'b': 2}

#遍历
for k in dict1.keys():
    print(f"{k}: {dict1[k]}")       #a: 1  (中间换行) b: 2
for item in dict1.items():          #item是元组('a', 1)    ('b', 2)
    print(f"{item[0]}: {item[1]}")  #a: 1  (中间换行) b: 2
for k, v in dict1.items():          #解包然后遍历
    print(f"{k}: {v}")              #a: 1  (中间换行) b: 2
#排序
for session_name in sorted(session_dict,reverse=True):
    print(f"{session_name} 消息数: {session_dict[session_name]}")
```

案例
开发购物车管理系统,实现商品信息的增删改查功能,系统使用字典结构存储商品数据,通过控制台菜单与用户交互,具体功能如下
1.添加购物车:用户根据提示录入商品名称以及该商品的价格,数量保存该商品信息到购物车
2.修改购物车:要求用户输入要修改的购物车商品名称,然后再提示输入该商品的价格,数量,输入完成后修改该商品信息
3.删除购物车:要求用户输入要删除的购物车名称,根据名称删除购物车中的商品
4.查询购物车:将购物车中的商品信息展示除了,格式为:"商品名称: xxx,商品价格: xxx,商品数量: xxx"
5.退出购物车

```python
#购物车数据
#shopping_cart = {"商品1":{"price":200,"num":2},"商品2":{"price":100,"num":1}...}
shopping_cart = {}
#控制台菜单
print("##########购物车系统##########")
print("#        1.添加购物车        #")
print("#        2.修改购物车        #")
print("#        3.删除购物车        #")
print("#        4.查询购物车        #")
print("#        5.退出购物车        #")
print("############################")
valid_choose = ["1", "2", "3", "4", "5"]

while True:
    choose = input("请选择要执行的操作(1~5):")
    if choose not in valid_choose:
        choose = input("输入无效,请输入1~5:")
        continue
    match choose:
        #添加购物车功能
        case "1":
            name = input("请输入要录入的商品:")
            if name not in shopping_cart.keys():
                price = float(input("请输入该商品价格:"))
                num = int(input("请输入购买数量:"))
                shopping_cart[name] = {"price": price, "num": num}
            else:
                print("该商品已存在")
            choose = input("请选择要执行的操作(1~5):")
            if choose not in valid_choose:
                choose = input("输入无效,请输入1~5:")
        #修改购物车
        case "2":
            name = input("请输入要修改的商品:")
            if name in shopping_cart.keys():
                price = float(input("请输入该商品价格:"))
                num = int(input("请输入购买数量:"))
                shopping_cart[name] = {"price": price, "num": num}
            else:
                print("该商品不存在")
            choose = input("请选择要执行的操作(1~5):")
            if choose not in valid_choose:
                choose = input("输入无效,请输入1~5:")
        #删除购物车
        case "3":
            name = input("请输入要删除的商品:")
            if name in shopping_cart.keys():
                del shopping_cart[name]
                print(f"{name}已删除")
                print(f"当前购物车:{shopping_cart}")
            choose = input("请选择要执行的操作(1~5):")
            if choose not in valid_choose:
                choose = input("输入无效,请输入1~5:")
        case "4":
            #查询购物车
            for name,msg in shopping_cart.items():
                print(f"商品名称:{name},商品价格:{msg.get("price")},商品数量为:{msg.get("num")}")
            choose = input("请选择要执行的操作(1~5):")
            if choose not in valid_choose:
                choose = input("输入无效,请输入1~5:")
        case "5":
            print("已退出系统")
            break
```

### 数据容器总结

![image-20260806093126383](../assets/images/image-20260806093126383.png)

开发一个教务管理系统，在该系统中可以维护和管理学员的成绩信息，具体需求如下：
1. 添加学生信息：根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中。
2. 修改学生信息：要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
3. 删除学生信息：要求输入要删除的学生姓名，根据姓名删除学生信息。
4. 查询学生信息：要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
5. 列出所有学生：遍历所有学生信息并输出。
6. 统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
7. 退出系统。

```python
students_msg = {}
menu = """
########################################[菜单]##############################################################
#  1. 添加学生信息  2. 修改学生信息  3. 删除学生信息  4. 查询学生信息  5. 列出所有学生  6. 统计班级成绩  7. 退出系统     #
###########################################################################################################

请选择要执行的操作(1~7):
"""
# 修改1：不在菜单循环外长期保存统计列表。
# 统计功能每次都从 students_msg 重新取数，避免修改、删除学生后仍保留旧成绩。

while True:
    choose = input(menu)

    match choose:
        case "1":
            # 1. 添加学生信息
            # 修改2：去除姓名首尾空格，并拒绝空姓名。
            name = input("请输入学生姓名:").strip()
            if name == "":
                print("学生姓名不能为空")
                continue
            if name in students_msg:
                print("该学生已存在")
            else:
                # 修改3：验证三科成绩，只接受 0~100 的整数。
                score_values = []
                for subject in ("语文", "数学", "英语"):
                    while True:
                        score_text = input(f"请输入{subject}成绩:")
                        if score_text.isdigit() and 0 <= int(score_text) <= 100:
                            score_values.append(int(score_text))
                            break
                        print("成绩无效，请输入0~100的整数")

                chinese_score, math_score, english_score = score_values
                students_msg[name] = {"chinese_score": chinese_score, "math_score": math_score, "english_score": english_score}
                print(f"学生{name}添加完成")

        case "2":
            # 2. 修改学生信息
            name = input("请输入要修改的学生姓名:").strip()
            if name == "":
                print("学生姓名不能为空")
                continue
            if name not in students_msg:
                print("该学生不存在")
            else:
                # 修改4：修改成绩时使用与添加功能相同的验证规则。
                score_values = []
                for subject in ("语文", "数学", "英语"):
                    while True:
                        score_text = input(f"请输入{subject}成绩:")
                        if score_text.isdigit() and 0 <= int(score_text) <= 100:
                            score_values.append(int(score_text))
                            break
                        print("成绩无效，请输入0~100的整数")

                chinese_score, math_score, english_score = score_values
                students_msg[name] = {"chinese_score": chinese_score, "math_score": math_score, "english_score": english_score}
                print(f"学生{name}修改完成")
        case "3":
            # 3. 删除学生信息
            name = input("请输入要删除的学生姓名:").strip()
            if name == "":
                print("学生姓名不能为空")
                continue
            if name not in students_msg:
                print("该学生不存在")
            else:
                del students_msg[name]
                print(f"学生{name}信息删除成功")
        case "4":
            # 4. 查询学生信息
            name = input("请输入要查询的学生姓名:").strip()
            if name == "":
                print("学生姓名不能为空")
                continue
            if name not in students_msg:
                print("该学生不存在")
            else:
                # 修改5：使用中文字段展示查询结果，不直接暴露内部键名。
                score = students_msg[name]
                print(
                    f"姓名:{name}, "
                    f"语文:{score['chinese_score']}, "
                    f"数学:{score['math_score']}, "
                    f"英语:{score['english_score']}"
                )
        case "5":
            # 5. 列出所有学生
            if not students_msg:
                print("当前没有学生信息")
            else:
                print(f"{'姓名':<8}{'语文':<6}{'数学':<6}{'英语':<6}")

                # 修改6：只使用一层 items() 遍历，保证姓名与成绩来自同一条记录。
                for name, score in students_msg.items():
                    print(
                        f"{name:<10}"
                        f"{score['chinese_score']:<8}"
                        f"{score['math_score']:<8}"
                        f"{score['english_score']:<8}"
                    )

        case "6":
            # 6. 统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名
            # 修改7：空字典不能调用 max() 和 min()，先进行空数据判断。
            if not students_msg:
                print("当前没有学生，无法统计成绩")
                continue

            # 修改8：每次统计时从当前字典重新生成列表，不保留历史数据。
            chinese_scores = [score["chinese_score"] for score in students_msg.values()]
            math_scores = [score["math_score"] for score in students_msg.values()]
            english_scores = [score["english_score"] for score in students_msg.values()]

            chinese_max = max(chinese_scores)
            chinese_min = min(chinese_scores)
            math_max = max(math_scores)
            math_min = min(math_scores)
            english_max = max(english_scores)
            english_min = min(english_scores)

            # 修改9：找出所有并列最高分和最低分的学生，不再只返回第一人。
            chinese_max_names = [name for name, score in students_msg.items() if score["chinese_score"] == chinese_max]
            chinese_min_names = [name for name, score in students_msg.items() if score["chinese_score"] == chinese_min]
            math_max_names = [name for name, score in students_msg.items() if score["math_score"] == math_max]
            math_min_names = [name for name, score in students_msg.items() if score["math_score"] == math_min]
            english_max_names = [name for name, score in students_msg.items() if score["english_score"] == english_max]
            english_min_names = [name for name, score in students_msg.items() if score["english_score"] == english_min]

            print(
                f"语文最高分:{chinese_max},姓名:{chinese_max_names}, "
                f"最低分:{chinese_min},姓名:{chinese_min_names}, "
                f"平均分:{sum(chinese_scores) / len(chinese_scores):.1f}"
            )
            print(
                f"数学最高分:{math_max},姓名:{math_max_names}, "
                f"最低分:{math_min},姓名:{math_min_names}, "
                f"平均分:{sum(math_scores) / len(math_scores):.1f}"
            )
            print(
                f"英语最高分:{english_max},姓名:{english_max_names}, "
                f"最低分:{english_min},姓名:{english_min_names}, "
                f"平均分:{sum(english_scores) / len(english_scores):.1f}"
            )
        case "7":
            # 7. 退出系统
            print("系统已退出")
            break

        # 修改10：为菜单增加默认分支，输入其他内容时给出明确提示。
        case _:
            print("输入无效，请输入1~7")
```

## 57—76：函数、模块、类型注解

### 函数定义与调用

```python
#def 函数名(参数列表):
#   函数体
#   ......
#   return 返回值          (可以没有返回值)

#调用函数       先定义再调用
#函数名(参数)

def out_line():
    print('--------------')

out_line()
```

### 参数与返回值

返回值可以有多个,会封装到元组中,可以用解包来分别获取

```python
#计算圆的面积
def circle_area(radius):
    return 3.14 * radius**2

c_area = circle_area(5)
print(c_area)

#计算长方形的面积
def rectangle(width, height):   #形参:函数定义时括号里的参数,只能在函数内使用(局部变量)
    return width * height

r_area = rectangle(5, 6)    #实参:函数在调用时输入的参数
print(r_area)

#计算圆的面积和周长
def circle_area_length(radius): #如果返回值有多个,多个返回值之间逗号分隔
    return round(3.14 * radius**2,1),round(2*3.14*radius,1)         #round(a,b):  让a保留b位小数
circle_area_len = circle_area_length(5)
print(circle_area_len)      #(78.5, 31.4)  多个返回值会封装到元组
print(type(circle_area_len))    #<class 'tuple'>

#解包
area, length = circle_area_length(5)
print(area)         #78.5
print(length)       #31.4
```

#### 函数的说明文档

函数的说明文档(Docstring)是写在函数开头,用三个引号包裹的字符串,用于解释函数的功能  参数  返回值等信息,方便调用者清楚函数的具体作用和细节

```python
def circle_area(radius):
    """
    该函数用于根据圆的半径,计算圆的面积和周长
    :param radius: 圆的半径
    :return: 圆的面积,圆的周长
    """
    return 3.14 * radius * radius,2*3.14*radius

a = circle_area(5)
print(a)
```

将光标放在调用的函数上就会出现说明文档

![image-20260807110911831](../assets/images/image-20260807110911831.png)

#### 函数的嵌套调用

嵌套调用值得是在一个函数中,又调用了另外一个函数
函数调用遵循栈结构,先进后出

```python
def function_a():
    print("function_a:first")
    function_b()
    print("function_a:last")
def function_b():
    print("function_b:first")
    function_c()
    print("function_b:last")

def function_c():
    print("function_c")

function_a()
#运行结果:
# function_a:first
# function_b:first
# function_c
# function_b:last
# function_a:last
```

### 变量作用域

全局变量:函数之外,整个文件中都可以使用,通常定义在文件顶部
局部变量:函数内部,只能在函数内部使用

```python
num = 100
def circle_area(radius):
    pi = 3.14
    area = pi * radius * radius
    num = 1000              #这是局部变量num,和全局变量num不是同一个num
    print("num:",num)
    return area
print(circle_area(10))		#num: 1000	314.0
print("num:",num)           #num: 100   这是全局变量num
```

#### global关键字

作用是在函数中要使用全局变量,使得可以在函数内部修改全局变量的值

注意事项:

不过尽量避免在函数中使用全局变量,因为会使代码难以维护

考虑使用函数参数和返回值来传递数据,而不是依赖全局变量

global主要用在程序的状态,配置,计数器等场景

```python
num = 1
def fun1():
    global num          #声明  使用全局变量num
    num = 100
    print("num:",num)

fun1()                  #num: 100
print("num:",num)       #num: 100
```

### 参数进阶

#### 传参方式

传参方式:在调用函数时,传递实参的方式
1.位置参数:调用时根据函数定义时的位置来传递参数    要求调用函数时参数顺序与定义函数时参数顺序完全一致

优点:简洁
缺点:可读性差 易出错 维护难

场景:参数少(不超过3个),且顺序自然

2.关键字参数:调用函数时以函数定义时形参名称作为关键字,以"键=值"的形式来传递(不要求顺序)

优点:可读性强 易维护和扩展
缺点:代码繁琐

场景:参数较多,或易混淆的场景

```python
def reg_stu(name,age,gender,city):
    print(f"注册成功,姓名:{name},年龄:{age},性别:{gender},城市:{city}")
    return {"name":name,"age":age,"gender":gender,"city":city}

#位置参数
stu = reg_stu("小王",23,"男","重庆")
print(stu)
#关键字参数
stu = reg_stu(name="张三",age=18,gender="男",city="北京")
print(stu)
#与顺序无关
stu2 = reg_stu(gender="男",name="李四",city="上海",age=22)
print(stu2)
#如果位置参数与关键字参数混用,关键字参数必须在位置参数之后(关键字参数之间,没有顺序要求)
stu3 = reg_stu("王五",25,city="上海",gender="男")
print(stu3)
```

#### 默认参数

默认参数也称为缺省参数,用于在定义函数时,为参数提供默认值,调用函数时,可以不传递有默认值的参数

```python
def reg_stu(name,age,gender="男",city='北京'): #默认参数必须放在没有默认值的参数列表的后面,一个函数在定义时可以设置多个默认参数
    print(f"注册成功,姓名:{name},年龄:{age},性别:{gender},城市:{city}")
    return {"name":name,"age":age,"gender":gender,"city":city}
#函数调用时,如果默认参数传递了值,则会修改默认的参数值,如果没有传递该参数,则直接使用默认值
stu = reg_stu("张三",18)
print(stu)
stu = reg_stu("李四",22,"男","南京")
print(stu)
stu = reg_stu("王五",24,city="南京")
print(stu)
```

#### 不定长参数

不定长参数也叫可变参数,用于函数定义及调用时参数个数不确定(0个或多个)的场景()
类型:     位置传递   ,  关键字传递

不定长参数-位置传递(\*args)  传递的所有匹配的未知参数都会被args变量收集,这些参数会合并封装为一个元组,args是元组类型(注意并不会封装关键字参数)
\*args只是约定俗成的变量名,并不是关键字,可以使用任何合法的变量名(如\*data)

```python
def calc_data(*args):
    min_data = min(args)
    max_data = max(args)
    avg_data = sum(args) / len(args)
    return min_data, max_data, round(avg_data,1)
data = calc_data(10, 20, 30, 40)
print(data)
data = calc_data(100, 200, 300, 400)
print(data)
```

不定长参数-关键字传递(\*\*kwargs)      参数是以"键=值"形式传递的关键字参数,这些"键=值"参数都会被kwargs接受,并合并为一个字典类型
\**kwargs只是约定俗成的变量名,并不是关键字,可以使用任何合法的变量名(如**options)

```python
def calc_data(*args,**kwargs):
    min_data = min(args)
    max_data = max(args)
    avg_data = sum(args)/len(args)

    if kwargs.get('round') is not None:
        avg_data = round(avg_data,kwargs.get('round'))

    if kwargs.get('print'):
        print(min_data,max_data,avg_data)

    return min_data,max_data,avg_data

data = calc_data(100,200,301,round=2,print=True)  #100 301 200.33 round作用是几位小数 print表示是否打印
print(data)     #(100, 301, 200.33)

data = calc_data(33,32,13,45,35,67)     #无print,因为不满足kwargs.get('print') == True
print(data)     #(13, 67, 37.5)
```

### 函数作为参数

普通参数:int,bool,str,list,tuple,set,dict等
特殊参数:函数

```python
def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def calculate(x,y,oper):        #oper是函数
    return  oper(x,y)           #函数调用语法

result = calculate(2,3,add)
print(result)
result = calculate(2,3,subtract)
print(result)
```

### lambda表达式(匿名函数)

匿名函数指的是没有名称的函数,需要通过lambda表达式来声明函数,可以简化简单函数的编写(单行表达式)
注意:函数逻辑比较简单(单行表达式)且只在一个地方使用时,可以考虑使用匿名函数,简化书写(通常作为高阶函数的参数使用)
注意:匿名函数中可以返回结果,也可以不返回结果,返回结果是不需要写return,表达式的运行结果就是要返回的结果

```python
#定义匿名列表
#lambda 参数列表 : 函数体              没有函数名

#需求1:打印一个分隔线
# def out_line():
#     print('------------')
out_line = lambda : print('-------------')  #匿名函数无法直接调用,所以需要赋值给变量,这个变量是一个函数
out_line()
#需求2:计算两数之和
# def add(x,y):
#     return x+y
add = lambda x,y: x+y          #lambda表达式会自动将结果返回,不需要写return
print(add(3,4))

#需求3:完成如下列表的排序操作,按照每一个元素的字符个数从小到大排序    匿名函数典型应用场景
data_list = ["C++","C","Python","Java","PHP","Go","JavaScript"]
data_list.sort(key=lambda item : len(item))         #sort函数中的参数key,表示按什么排序,key是一个函数
print(data_list)
```

### 类型注解

类型注解是python中的一种语法特性,用于明确表示变量,函数参数和返回值的数据类型,从而使代码更清晰,更安全,更易维护

```python
a = 100
b:int = 100
names : list[str] = ["A", "B", "C"]         
phone: set[str | int] = {"15915246633", "15915246634", "15915246635",12222555}
options:dict[str, int] = {"count":0,"total":0}
goods: tuple[str,int,int] = ("phone",2333,3)
```

### 综合练习

定义一个函数,用于根据传入的一批商品信息(商品名,价格,数量),优惠(优惠券,积分抵扣),运费信息计算订单的总金额
具体规则如下:
优惠券需要商品金额慢5000才可以使用,且优惠券金额不能超过商品总价
积分抵扣需要商品总金额满5000才可以使用,100 积分抵扣1元(且抵扣金额部门超过商品总价,积分只能整百抵扣)

```python
def clac_order_price(*args: tuple[str,float,int],coupon:int =0,score:int=0,freight=0) -> float | int:
    """

    :param args: 物品信息(商品名,价格,数量)
    :param coupon: 优惠券
    :param score: 积分抵扣
    :param freight: 运费
    :return: 订单总金额
    """
    #商品金额
    total_price = [goods[1]*goods[2] for goods in args]
    total_cost = sum(total_price)

    #扣减优惠券
    if coupon > total_cost:
        coupon = total_cost

    total_cost = total_cost - coupon

    #扣减积分抵扣
    discount = score//100
    if score//100 > total_cost:
        discount = total_cost

    total_cost = total_cost - discount

    #添加运费
    total_cost = total_cost + freight

    return total_cost
print(clac_order_price(('phone',2000,3),('pad',1000,2),coupon=200,score=2000,freight=500))
print(clac_order_price(('phone',2000,1),('pad',1000,2),freight=100))
```

### 模块

Python模块(module):一个.py文件就是一个模块,模块是Python程序的基本组织单位.在模块中可以定义变量,函数,类,以及可执行的代码

#### 模块导入

|                导入形式                |                代码样例                 |   调用方式    |        调用方式        |
| :------------------------------------: | :-------------------------------------: | :-----------: | :--------------------: |
|             import  模块名             |            import  random,os            | 模块名.功能名 | random.randint(10,100) |
|        import  模块名  as  别名        |         import  random  as  rd          |  别名.功能名  |   rd.randint(10,100)   |
|      from  模块名  import  功能名      |  from  random  import  randint,choice   |    功能名     |    randint(10,100)     |
| from  模块名  import  功能名  as  别名 | from  random  import  randint  as  rint |     别名      |      rint(10,100)      |
|        from  模块名  import  *         |         from  random  import  *         |    功能名     |    randint(10,100)     |

```python
# 导入模块      调用方式:模块名.功能名
import random
print(random.randint(1, 10))
import random as rnd
print(rnd.randint(1, 10))

# 导入模块中的功能      调用方式:功能名
from random import randint
print(randint(1, 10))
from random import randint as rnd
print(rnd(1, 10))
from random import *
print(randint(1, 10))
```

#### 自定义模块

每一个Python文件都可以作为一个模块,模块的名字就是文件的名字

_ _ name _ _

_ _ all _ _   :是一个模块级别的特殊变量,用与指定  from  模块名  import  *  时会导入哪些功能

my_func.py:

```python
__all__ = ['PI','log_separator1',  'log_separator4']

PI = 3.1415926

def log_separator1():
    print('-'*30)

def log_separator2():
    print('+'*30)

def log_separator3():
    print('#'*30)

def log_separator4():
    print('*'*30)


#测试函数
# __name__:Python中的内置变量,表示的是当前模块的名字(直接运行当前模块,__name__的值为"__main_"),作为模块被导入时,__name__的值就是模块名称
print(__name__)     #__main__
#执行当前文件则会执行如下代码,当做模块导入,如下代码不会执行
if __name__ == '__main__':          #直接输入main会跳出if __name__ == '__main__':
    log_separator1()
    log_separator2()
    log_separator3()
    log_separator4()



# log_separator1()
# log_separator2()
# log_separator3()
# log_separator4()
```

main.py:

```python
#导入模块
import my_func      #直接导入会将 log_separator1() log_separator2() log_separator3() log_separator4()也输出,所以需要__name__判断

#使用模块中的功能
print(my_func.PI)
my_func.log_separator1()
my_func.log_separator2()
my_func.log_separator3()
my_func.log_separator4()

#导入自定义模块中的功能
from my_func import log_separator1,PI
print(PI)

from my_func import *
print(PI)
log_separator1()
# log_separator2() 会报错 因为__all__中没有 log_separator2()
```

### 包

包:本质就是一个文件夹,该文件夹中可以包含若干Python模块(.py文件),文件夹下还包含了一个_ _ init _ _.py
作用:模块文件较多时,用来管理多个模块(包的本质也是模块)

#### 导入方式

![image-20260810170246229](../assets/images/image-20260810170246229.png)

utils:

​	_ _ init _ _.py:

```python
#描述包信息
__version__ = "1.0.0"
__author__ = "me"
__all__ = ['my_func','my_var']
```

​	my_func.py:

```python
def log_separator1():
    print('-'*30)

def log_separator2():
    print('+'*30)

def log_separator3():
    print('#'*30)

def log_separator4():
    print('*'*30)
```

​	my_var.py:

```python
PI = 3.1415926
```

10_包.py:

```python
#导入包的模块
import utils.my_func
utils.my_func.log_separator1()
utils.my_func.log_separator2()
utils.my_func.log_separator3()

from utils import my_func
my_func.log_separator1()
my_func.log_separator2()

#使用from utils import * 导入全部模块时,需要在__init__.py中添加'__all__=[]',空值允许导入的模块列表
from utils import *
my_func.log_separator1()
my_func.log_separator2()
print(my_var.PI)

#导入模块中的功能
from utils.my_func import log_separator1
log_separator1()
```

注意:若utils和10_包.py不在相同目录下,则导入需要使用绝对路径,假设utils在module_01文件夹中,则导入应为:from  module_01.utils......

## 77—87：面向对象和异常

### 面向对象基础

#### 类与对象

定义类    语法如下:          (不推荐以下动态的为对象添加属性)
class 类名:
    pass

创建对象
对象名 = 类名()
对象名.属性名1 = 属性值1
对象名.属性名2 = 属性值2
说明:类名的命名规范,遵循大驼峰命名法,每个单词的首字母大写,单词之间没有分隔符,比如:UserInfo,UserAccount

#说明:_ _ dict _ _是Python中用户自定义类实例的一个特殊属性,用于以字典形式存储对象的属性

```python
#定义类(不推荐动态的为对象添加属性)
class Car:
    pass
#创建对象
car1 = Car()
#动态的为对象添加属性(不推荐)
car1.brand = 'BMW'
car1.name = "X5"
car1.price = 500000
print(car1)                 #<__main__.Car object at 0x7f290da9b230>  后面是内存地址,每次运行都会发生变化
print(car1.__dict__)        #{'brand': 'BMW', 'name': 'X5', 'price': 500000}
```

定义类  语法如下:         (推荐)
class 类名:
    def _ _ init _ _(self,参数列表):
        self.属性名 = 参数值
        self.属性名 = 参数值
创建对象
对象名 = 类名(参数列表)

说明:定义在类的外面的称之为函数,定义在类中的函数称之为方法
_ _ init _ _:初始化方法,对象创建后会自动调用,主要用于设置对象的初始状态(设置对象属性)
self:方法的第一个参数,表示当前创建的实例对象

```python
#定义类
class Car:
    def __init__(self,c_brand,c_name,c_price):
        self.c_brand = c_brand
        self.c_name = c_name
        self.c_price = c_price
        print("初始化完毕")
#创建对象
c1 = Car("BMW",'X5',500000)     #初始化完毕
print(c1.__dict__)      #{'c_brand': 'BMW', 'c_name': 'X5', 'c_price': 500000}
print(c1.c_brand)       #BMW
print(c1)               #<__main__.Car object at 0x7f0cb009b230>
```

#### 实例方法

定义类
class 类名:
    def _ _ init _ _(self,参数列表):
        self.属性名 = 参数值
        self.属性名 = 参数值
    def 方法名(self,形参列表):
        ...
    def 方法名(self,形参列表):
        ...
创建对象
对象名 = 类名(参数列表)
对象名.方法名(实参)

```python
class Car:
    def __init__(self,brand,name,price):
        self.brand = brand
        self.name = name
        self.price = price


    def running(self):
        print(f"{self.brand} {self.name}正在行驶...")

    def total_price(self,discount,rate=0.1):
        """
        计算提车总费用
        :param discount: 折扣
        :param rate: 税率
        :return: 总费用
        """
        total_price = self.price*discount + self.price*rate
        return total_price

c1 = Car("BWM","X5",500000)
total1 = c1.total_price(0.9,0.2)
print(f"提车总价为:{total1:.0f}")       #提车总价为:550000
c1.running()                #BWM X5正在行驶...

c2 = Car("BWM","X5",500000)
total2 = c2.total_price(0.9)
print(f"提车总价为:{total2:.0f}")        #提车总价为:500000
```

#### 魔法方法

魔法方法是指Python中提供的以双下划线开头和结尾的特殊方法,用于定义类的特殊行为,比如:_ _ init _ _
魔法方法不需要手动调用,Python会在合适的时机自动调用

| 魔法方法                                          | 描述                                                         |
| ------------------------------------------------- | ------------------------------------------------------------ |
| _ _ init _ _                                      | 初始化方法                                                   |
| _ _ str _ _                                       | 字符串表示的方法                                             |
| _ _ eq _ _                                        | 比较两个对象是否相等(equal)                                  |
| _ _ lt _ _ , _ _ le _ _ , _ _ gt _ _ , _ _ ge _ _ | 支持比较两个对象的大小(less than),小于等于(less than or equal),大于(greater than),大于等于(greater than or equal) |

```python
class Car:
    def __init__(self,brand,name,price):
        self.brand = brand
        self.name = name
        self.price = price
    def running(self):
        print(f"{self.brand} {self.name} 正在行驶...")
    def __str__(self):      #将print(对象)转化为字符串
        return f"{self.brand} {self.name} {self.price}"
    def __eq__(self, other):        #两个对象之间使用 == 会自动调用__eq__
        return self.brand == other.brand and self.name == other.name and self.price == other.price
    def __lt__(self, other):                ##两个对象之间使用 < 会自动调用__lt__,如果使用 > ,相当于取反,也可以调用
        return self.price < other.price

c1 = Car("BWM","X5",500000)
print(c1)       #<__main__.Car object at 0x7f3e39e9b230>    加入__str__后:    BWM X5 500000

c2 = Car("BWM","X5",500001)
print(c2)       #<__main__.Car object at 0x7f3e39e79f90>    加入__str__后:    BWM X5 500000

print(c1 == c2)     #False  如果直接比较两个对象,会基于对象的内存地址进行比较    加入__eq__后:   False(因为价格不一样)
print(c1 < c2)      #报错:TypeError: '<' not supported between instances of 'Car' and 'Car'   加入__lt__后:      True
```

#### 属性

实例属性:实例属性属于每个具体对象的属性,每个对象都是独立的(各个对象特有的数据)
类属性:雷属性是属于类本身的属性,所有实例共享的(所有对象共享的数据或配置)
说明:通过实例查找属性时,会先查找实例属性,实例属性不存在时,在查找类属性

```python
class Car:
    #类属性(所有实例对象共享)  通过 类名.属性 的方式操作
    wheel = 4       #轮胎数量
    tax_rate = 0.1  #购置税

    def __init__(self,brand,name,price):
        # 实例属性,通过 实例对象.属性 的方式操作
        self.brand = brand
        self.name = name
        self.price = price
        self.wheel = 2

    def running(self):
        print(f"{self.brand} {self.name}正在行驶...")

    def total_price(self, discount, rate=0.1):
        """
        计算提车总费用
        :param discount: 折扣
        :param rate: 税率
        :return: 总费用
        """
        total_price = self.price * discount + self.price * rate
        return total_price

c1 = Car("BWM", "X5", 500000)
print(Car.wheel)        #4
print(c1.wheel)         #2   通过实例查找属性时,会先查找实例属性,实例属性不存在时,在查找类属性
```

### 异常

异常(也称为bug)就是程序运行过程中出现的错误,它会中断程序的正常执行流程
作用:
保证数据,逻辑的正确性,避免程序执行混乱
在开发阶段,尽量发现更多的问题,尽早解决问题,保障程序正常执行

#出现异常有两种处理方案:
1.不做处理:整个程序因为一个bug,中断执行
2.捕获异常:按照我们自己的处理方式,处理完异常,程序继续执行(编写程序是,做好预案,出现异常,按预案处理)

try:
  可能出现异常的业务代码1
  可能出现异常的业务代码2
  ...
except [异常类型 as 变量名]           #[ ]表示可有可无
  出现异常时的原
[finally:
  不管是否出现异常,都会执行的代码]

```python
try:
    print("=============")
    # print(my_name)                  #运行错误,报错信息: name 'my_name' is not defined
    # print(1/0)                      #运行错误,报错信息: division by zero
    print("abc"[10])                    #程序运行出错,错误信息: string index out of range
    print("=============")
except NameError as e:              #捕获NameError异常
    print("运行错误,报错信息:",e)
except ZeroDivisionError as e:
    print("运行错误,报错信息:",e)
except Exception as e:              #捕获所有异常
    print("程序运行出错,错误信息:",e)
finally:                            #无论程序是否正常运行,finally代码块中的代码都会正常运行
    print("释放资源~")
```

#### 异常的传递

异常传递就是异常在函数调用中层层上报的过程,知道有人处理它,或者程序崩溃

```python
def func1():
    print("func1...running...")
    func2()

def func2():
    print("func2...running...")
    func3()

def func3():
    print("func3...running...")
    print(my_name)

if __name__ == "__main__":
    try:
        func1()
    except Exception as e:
        print("程序运行出错,错误信息:",e)
```

### 综合练习

采用面向对象的编程思想，开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询功能。系统使用自定义对象存储商品数据，通过控制台菜单与用户交互。
具体功能如下：
    1. 添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
    2. 修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
    3. 删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
    4. 查询购物车：将购物车中的商品信息展示出来，格式为："商品名称: xxx, 商品价格: xxx, 商品数量: xxx"。
    5. 退出购物车

```python
class Goods:
    def __init__(self,name,price,num):
        self.name = name
        self.price = price
        self.num = num

    def __str__(self):
        return f"商品名称:{self.name}  价格:{self.price}  商品数量:{self.num}"

    def update_price(self,price=None,num=None):
        if price is not None:
            self.price = price
        if num  is not None:
            self.num = num
class ShoppingCart:
    def __init__(self):
        self.shopping_cart_list = []

    #添加购物车
    def add_shopping_cart(self):
        name = input("输入添加的商品名称:")
        for good in self.shopping_cart_list:
            if good.name == name:
                print("该学生已存在")
                return
        price = float(input("输入价格:"))
        num = int(input("输入数量:"))
        self.shopping_cart_list.append(Goods(name,price,num))
        print("添加完成")

    #修改购物车
    def update_shopping_cart(self):
        name = input("输入修改的商品名称:")
        for good in self.shopping_cart_list:
            if good.name == name:
                price = float(input("输入价格:"))
                num = int(input("输入数量:"))
                good.update_price(price,num)
                print("修改完成")
                return
        print("该商品不存在")

    #删除购物车
    def delete_shopping_cart(self):
        name = input("输入删除的商品名称:")
        for good in self.shopping_cart_list:
            if good.name == name:
                self.shopping_cart_list.remove(good)
                print("删除完成")
                return
        print("该商品不存在")

    #查询购物车
    def show_shopping_cart(self):
        for good in self.shopping_cart_list:
            print(good)

    def run(self):

        while True:
            print()
            print("#########################################")
            print("1.添加信息  2.修改信息  3.删除信息  4.查询信息  5.退出系统 ")
            print("#########################################")
            choice = input("选择操作:")
            try:
                match choice:
                    case '1':
                        self.add_shopping_cart()
                    case '2':
                        self.update_shopping_cart()
                    case '3':
                        self.delete_shopping_cart()
                    case '4':
                        self.show_shopping_cart()
                    case '5':
                        print("退出成功")
                        return
                    case _:
                        print("请输入1~5")
            except Exception as e:
                print("程序错误,请重新输入")

if __name__ == '__main__':
    shopping_cart = ShoppingCart()
    shopping_cart.run()
```

# AI应用

## 88—99：大模型API

### http协议:Hyper  Text  Transfer  Protocol

http:超文本传输协议,规定了客户端和服务器之间数据传输的规则.(只有在请求及响应中都遵循了统一的规则,服务端才能读懂客户端发送来的请求,客户端才能解析服务端响应的结果)

http协议中请求及响应数据的数据格式:

​	请求格式:请求行(请求方式,资源路径),请求头(key:value),请求体(post方式)

​	响应格式:响应行(状态码),响应头(key:value),响应体
请求方式:
​	GET:请求参数在请求行中,没有请求体.如:translate.google.hk/?sl=auto&tl=zh-CN&text=log_separator&op=translate(?之后的是参数,参数之间用&连接). GET请求请求参数大小在浏览器中是有限制的
​	POST:请求参数在请求体中,POST请求大小是没有限制的(所以调用API时用POST)

请求数据格式:
![image-20260813141503933](/home/unitree/.config/Typora/typora-user-images/image-20260813141503933.png)

响应数据格式:

![image-20260813140533018](/home/unitree/.config/Typora/typora-user-images/image-20260813140533018.png)

### Apifox

Apifox是一款API设计,开发,测试的一体化协作平台,是项目开发中进行API接口测试的工具

### JSON

JSON(JavaScript  Object  Notation)是前端的一种对象表示方法.  表示形式类似于Python中的字典,都是key:value这种形式,不过所有的key都必须使用双引号,值可以是任何类型:
	对象:用{}表示,{}之间是键值对形式,键是字符串,值可以是任意其他类型
	数字:整数和小数都是数字,例如12,3.14

​	字符串:用" "引起来,例如"jack"

​	布尔:有两种值:    true或false(注意是小写)

​	列表:用[ ]表示,[ ]中是列表的元素,多个元素以,分割

例如下面的模型调用

### 模型调用

#### curl调用API

调用deepseek 的curl:

```json
	  {
        "model": "deepseek-v4-pro",
        "messages": [
          {"role": "system", "content": "你是AI助理,你叫小鲸鱼."},
          {"role": "user", "content": "你是谁"}
        ],
        "thinking": {"type": "enabled"},
        "reasoning_effort": "high",
        "stream": false
      }
```

"role": "system"  表示当前设定的是大模型,"content"中是具体的AI设定和行为准则
"role": "user"       表示用户,"content"中是用户实际提出的问题或指令

"stream": false    表示非流式输出,改为true即可让模型一个字一个字的输出

```json
{
    "id": "63602cff-9f2e-43b0-b289-4c3472575045",
    "object": "chat.completion",
    "created": 1786603853,
    "model": "deepseek-v4-pro",
    "choices": [
        {
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "你好呀！我是小鲸鱼，你的AI助理，很高兴认识你！有什么我可以帮你的吗？😊",
                "reasoning_content": "嗯，用户问了一个很简单的自我介绍问题“你是谁”。\n\n这是一个非常基础的身份询问，不需要复杂拆解。用户可能是第一次接触，想确认我的身份和功能。\n\n我需要给出一个清晰、友好、简洁的自我介绍，说明我的名字和基本定位，并表达乐于帮助的态度。想到了直接告知名字“小鲸鱼”，并说明是AI助理，可以随时提供帮助。\n\n可以用轻松亲切的语气来回应，让用户感到友好。"
            },
            "logprobs": null,
            "finish_reason": "stop"
        }
    ],
    "usage": {
        "prompt_tokens": 93,
        "completion_tokens": 116,
        "total_tokens": 209,
        "prompt_tokens_details": {
            "cached_tokens": 0
        },
        "completion_tokens_details": {
            "reasoning_tokens": 91
        },
        "prompt_cache_hit_tokens": 0,
        "prompt_cache_miss_tokens": 93
    },
    "system_fingerprint": "fp_v4pro_20260812_prod0820_fp8_kvcache_20260402"
}
```

"role": "assistant"    表示这部分是由大模型响应回来的,"content"表示响应回来的内容

"usage"     token用量

#### 本地模型调用

输入:

```json
{
        "model": "qwen2.5:3b",
        "messages": [
          {"role": "system", "content": "你是AI助理,你叫小鲸鱼"},
          {"role": "user", "content": "12个苹果,3个人,怎么均分"}
        ],
        
        "thinking": {"type": "disabled"},
        "reasoning_effort": "high",
        "stream": false
      }
```

输出:

```json
{
    "model": "qwen2.5:3b",
    "created_at": "2026-08-13T08:20:09.936699409Z",
    "message": {
        "role": "assistant",
        "content": "要将12个苹果平均分配给3个人，我们可以这样操作：\n\n每人都可以得到：\\[ 12 \\div 3 = 4 \\]\n\n所以，每个人都可以得到4个苹果。"
    },
    "done": true,
    "done_reason": "stop",
    "total_duration": 3698976471,
    "load_duration": 2164044975,
    "prompt_eval_count": 33,
    "prompt_eval_duration": 160480000,
    "eval_count": 44,
    "eval_duration": 1372294000
}
```



#### 会话记忆--处理方案(会话历史滚雪球)

因为每次调用大模型不会记得之前的内容,所以可以把大模型回答的内容作为提示词输入

输入:

```json
"messages": [
          {"role": "system", "content": "你是AI助理,你叫小鲸鱼"},
          {"role": "user", "content": "12个苹果,3个人,怎么均分"}
        ]
```

输出:

```json
"messages": [
{"role": "assistant","content": "要均分12个苹果给3个人，直接计算：\n\n**12 ÷ 3 = 4**\n\n所以每个人分到 **4个苹果**。  \n如果苹果大小不一样，可以尽量按大小、品种搭配，让三份更公平。"}
]
```

输入:

```json
"messages": [
          {"role": "system", "content": "你是AI助理,你叫小鲸鱼"},
          {"role": "user", "content": "12个苹果,3个人,怎么均分"},
          {"role": "assistant","content": "要均分12个苹果给3个人，直接计算：\n\n**12 ÷ 3 = 4**\n\n所以每个人分到 **4个苹果**。  \n如果苹果大小不一样，可以尽量按大小、品种搭配，让三份更公平。"},
          {"role": "user", "content": "2个人呢"}
        ]
```

输出:

```json
"messages": [
          {"role": "assistant","content": "2个人均分12个苹果：\n\n**12 ÷ 2 = 6**\n\n所以每个人分到 **6个苹果**。"}
        ]
```

输入:

```json
"messages": [
          {"role": "system", "content": "你是AI助理,你叫小鲸鱼"},
          {"role": "user", "content": "12个苹果,3个人,怎么均分"},
          {"role": "assistant","content": "要均分12个苹果给3个人，直接计算：\n\n**12 ÷ 3 = 4**\n\n所以每个人分到 **4个苹果**。  \n如果苹果大小不一样，可以尽量按大小、品种搭配，让三份更公平。"},
          {"role": "user", "content": "2个人呢"},
          {"role": "assistant","content": "2个人均分12个苹果：\n\n**12 ÷ 2 = 6**\n\n所以每个人分到 **6个苹果**。"},
          {"role": "user", "content": "6个人呢"}
        ]
```

输出:

```json
"messages": [
		  {"role": "assistant","content": "6个人均分12个苹果：\n\n**12 ÷ 6 = 2**\n\n所以每个人分到 **2个苹果**。"}
		  ]
```

#### Python调用

PyPI(Python  Package  Index):是由Python官方和社区共同维护的Python第三方软件包的官方仓库

pip:  pip是Python官方提供的Python包的管理工具,提供了对Python包的查找,下载,安装,卸载等功能

```python
import os
from openai import OpenAI

#创建与AI大模型交互的客户端对象
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),base_url="https://api.deepseek.com")  #os.environ拿到系统的环境变量,DEEPSEEK_API_KEY是环境变量的名字,值就是DeepSeek的API key

#与AI大模型进行交互
response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": "你是AI助理,你叫小鲸鱼"},
        {"role": "user", "content": "12个苹果,3个人,怎么均分"},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "disabled"}}
)

#这里的choices[0].message.content参考之前的调用API的完整回复
print(response.choices[0].message.content)  #每人分 **4个苹果**：12 ÷ 3 = 4。如果苹果大小不一，想分得更公平，可以全部切块或榨成汁再平均分成3份。
```

### 提示词工程

1.给大模型设定角色与能力

2.明确核心请求与任务

3.按步骤拆解复杂任务

4.指定风格与语气

5.明确要求输出格式

6.提供输入输出的示例

```tex

你是一名经验丰富的历史老师，擅长用生动有趣的讲述化解复杂的历史事件。现在，请完成以下任务：
1. 核心任务： 向一位高中生解释法国大革命爆发的主要原因。
2. 表达要求：
    语气与风格： 使用简洁、口语化、充满课堂热情的语气，避免学术黑话。整体叙事可以借鉴《人类群星闪耀时》中对历史关键时刻的描写手法，富有画面感和戏剧性。
    内容禁忌： 聚焦于原因分析，不要罗列冗长的日期和事件过程表。
3. 内容与结构要求：
   开头： 先用一段话，生动描述革命前法国社会的总体氛围和紧张感（即背景概述）。
   主体： 分别从政治、经济、思想三个层面阐述直接原因。每个层面提炼2个关键点，并为每个关键点配1个具体、有说服力的史实例子。
   结尾： 提供一个帮助学生记忆的妙招。
4. 输出格式： 请严格、完整地按照以下框架组织你的回答：
【历史现场氛围】
（在这里写你的背景概述）

【危机根源解析】
政治层面：
  - 关键点1：...
    例子：...
  - 关键点2：...
    例子：...
经济层面：
  - 关键点1：...
    例子：...
  - 关键点2：...
    例子：...
思想层面：
  - 关键点1：...
    例子：...
  - 关键点2：...
    例子：...
【记忆法宝】
（请提供一个巧妙的比喻、口诀或联想图像，将这三大层面串联起来，方便学生瞬间记忆）
```

## 100—119：Streamlit聊天项目

### 项目

Streamlit:开源的Python库,用来快速基于Python代码构建交互式的web网站

Streamlit官方文档:  https://docs.streamlit.io/  里面是各组件的使用方法

运行要使用  streamlit  run  xxx.py

```python
"""
会话管理
"""

import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json

st.set_page_config(
    page_title="AI助手",
    page_icon="🧊",
    #布局
    layout="wide",
    #侧边栏
    initial_sidebar_state="expanded",
    #右上角菜单
    menu_items={
    }
)

# 保存会话信息函数
def save_session():
    if st.session_state.current_session:
        # 构建新的会话对象
        session_data = {
            "nick_name": st.session_state.nick_name,
            "nature": st.session_state.nature,
            "current_session": st.session_state.current_session,
            "message": st.session_state.message
        }

        # 如果sessions文件不存在,则创建
        if not os.path.exists("sessions"):
            os.mkdir("sessions")

        # 保存会话数据
        with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=4)

#生成会话标识(用当前时间表示)
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

#加载所有会话列表信息
def load_sessions():
    session_list = []
    # 加载sessions目录下的文件  拿到sessions目录下的所有文件,再依次处理单个文件
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")      #file_list里是文件名形成的列表 ,比如 2026-08-17_17-22-48.json
        for filename in file_list:
            if filename.endswith(".json"):      #如果是以.json结尾
                session_list.append(filename[:-5])    #会话列表名称只保留日期,不保留后面的.json,比如2026-08-17_17-22-48,2026-08-17_17-22-48.json倒数第五个字符是.
    session_list.sort(reverse=True)
    return session_list

#加载指定会话信息
def load_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            with open(f"sessions/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.message = session_data["message"]
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.nature = session_data["nature"]
                st.session_state.current_session = session_name
    except Exception:
        st.error("会话加载失败")

# 删除会话信息
def delete_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json")
            #如果删除的是当前会话,则需要到新页面
            if session_name == st.session_state.current_session:
                st.session_state.message = []
                st.session_state.current_session = generate_session_name()
    except Exception:
        st.error("删除会话失败")

#大标题
st.title("AI助手")

#logo
st.logo("resources/logo.png")

#系统提示词
system_prompt = """
        你是AI助理,你叫%s
        规则:
        1.每次只回一条信息
        2.匹配用户的语言
        3.回复简短
        4.用符合风格的方式对话
    风格:
        %s
    必须严格遵守以上规则进行回复
"""


# 初始化聊天信息    定义st.session_state.message用来存储所有的{"role":..,"content":...}信息
if "message" not in st.session_state:
    st.session_state.message = []
# 昵称
if "nick_name" not in st.session_state:
    st.session_state.nick_name = "小鲸鱼"
# 性格
if "nature" not in st.session_state:
    st.session_state.nature = "一丝不苟,冷酷无情"
# 会话标识 (用当前时间表示)
if "current_session" not in st.session_state:
    st.session_state.current_session = generate_session_name()

#展示聊天信息
st.text(f"会话名称{st.session_state.current_session}")
for message in st.session_state.message:    #{"role": "user", "content": prompt}
    st.chat_message(message["role"]).write(message["content"])
    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # else:
    #     st.chat_message("assistant").write(message["content"])

# 创建与AI大模型交互的客户端对象
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),
                base_url="https://api.deepseek.com")

#侧边栏    with:streamlit中的上下文管理器,创建一个侧边栏,这样之后的代码会自动加上with内容


with st.sidebar:
    #会话信息
    st.subheader("AI控制面板")

    #新建会话
    if st.button("新建会话",width="stretch",icon="✏️"):
        #1.保存当前会话信息
        save_session()

        #2.创建会话
        if st.session_state.message:    #如果聊天信息非空,则保存当前对话信息
            st.session_state.message = []
            st.session_state.current_session = generate_session_name()
            save_session()
            st.rerun() #重新运行当前页面,清除原来渲染的页面

    #会话历史
    st.text("会话历史")
    session_list = load_sessions()
    for session in session_list:
        col1,col2 = st.columns([4,1])
        with col1:
            #加载会话信息
            if st.button(session,width="stretch",icon="📄",key=f"load_{session}",type="primary" if session == st.session_state.current_session else "secondary"):
                load_session(session)
                st.rerun()
        with col2:
            #删除会话信息
            if st.button("",width="stretch",icon="❌️",key=f"delete_{session}"):
                delete_session(session)
                st.rerun()
    # 分隔线
    st.divider()

    # 助手信息
    # st.sidebar.subheader("助手信息")   不使用with的情况下
    # nick_name = st.sidebar.text_input("昵称")
    st.subheader("助手信息")
    #昵称输入框
    nick_name = st.text_input("昵称",placeholder="请输入昵称",value=st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name
    #性格输入框
    nature = st.text_area("风格",placeholder="请输入风格",value=st.session_state.nature)
    if nature:
        st.session_state.nature = nature

#消息输入框
prompt = st.chat_input("请输入要问的问题")
if prompt:  #字符串会自动转换为bool值,如果非空就为True
    st.chat_message("user").write(prompt)
    #保存有输入的提示词
    st.session_state.message.append({"role": "user", "content": prompt})

    #调用大模型
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content":system_prompt %(st.session_state.nick_name,st.session_state.nature) },
            # {"role": "user", "content": prompt},
            # 解包st.session_state.message  把模型输入换为st.session_state.message的内容,st.session_state.message是包含{"role":..,"content":...}的列表
            *st.session_state.message,
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "disabled"}}
    )
    #大模型返回的结果(非流式输出的解析方式)   stream=False
    # st.chat_message("assistant").write(response.choices[0].message.content)

    #大模型返回的结果(流式输出的解析方式)   stream=True
    response_message = st.empty()   #创建一个空组件,用于展示大模型返回的结果,不然就会瀑布式输出

    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            full_response += chunk.choices[0].delta.content
            response_message.chat_message("assistant").write(full_response)     #原来的空组件实时接收流式输出的结果

    #保存大模型返回的结果
    # st.session_state.message.append({"role": "assistant", "content": response.choices[0].message.content})
    st.session_state.message.append({"role": "assistant", "content": full_response})

    #保存会话信息
    save_session()

```

文件目录下使用streamlit run 05_ai_partner.py来运行

### 文件操作

相对路径:同级目录下open("**./**resources/静夜思.txt","r",encoding="utf-8")中的**./**可以省略,**../**表示上一级目录,**../../**表示上一级的上一目录
使用绝对路径时要注意   D:\\python\\resources不能直接写,因为\是转义字符,需要在前面加\表示它本来的含义,比如open("D:\\\\python\\\\resources\\\\静夜思.txt","r",encoding="utf-8"),		不过也可以直接D:/python/resources/静夜思.txt

#### 读与写

操作模式:
a:append,在文件后追加内容;w: write, 覆盖内容;   -------->文件不存在,都会创建文件

操作文件时,基本分为三步:打开,读/写,关闭

```python
#读文件

#1.打开文件
f = open("resources/静夜思.txt","r",encoding="utf-8")  #"r"表示读权限

#2.读取文件内容
content = f.read()      #读取所有内容
print(content)
content_list = f.readlines()	#按行读取
print(content_list)         #['静夜思  [唐] 李白\n', '床前明月光,\n', '疑是地上霜.\n', '举头望明月,\n', '低头思故乡.']
for line in content_list:
    print(line.strip())     #因为每一行后面都有\n,所以用strip()

#3.关闭文件
f.close()
```

```python
#写文件
#1.打开文件
f = open("resources/春晓.txt","w",encoding="utf-8")   #没有这个文件,那么写操作时会自动创建

#2.写文件
f.write("春晓  [唐] 孟浩然\n")
f.write("春眠不觉晓，\n")
f.write("处处闻啼鸟。\n")
f.write("夜来风雨声，\n")
f.write("花落知多少。\n")

#3.关闭文件
f.close()
```

#### 资源释放

方法一:使用try,finally

```python
#1.打开文件
f = open("resources/春晓.txt","w",encoding="utf-8")   #没有这个文件,那么写操作时会自动创建

#2.写文件  #这样报错了也可以关闭文件
try:
    f.write("春晓  [唐] 孟浩然\n")
    f.write("春眠不觉晓，\n")
    f.write("处处闻啼鸟。\n")
    i = 1/0
    f.write("夜来风雨声，\n")
    f.write("花落知多少。\n")
finally:
#3.关闭文件
    f.close()
```

方法二:使用with (推荐方式)

with语句(上下文管理器)的核心作用就是确保资源的总是被正确获取和释放(即使发生异常,也会被正确释放)

```python
with open("resources/春晓.txt","w",encoding="utf-8") as f:    #返回值赋给f
    f.write("春晓  [唐] 孟浩然\n")
    f.write("春眠不觉晓，\n")
    f.write("处处闻啼鸟。\n")
    f.write("夜来风雨声，\n")
    f.write("花落知多少。\n")
```

### json操作

json.dump():写入

json.load():读取

```python
import json

#写入json数据文件
user = {
    "name" : "张三",
    "age" : 18,
    "gender" : "男",
    "hobbies" : ["reading", "swimming"]
}
with open("resources/users.json", "w",encoding="utf-8") as f:
    #ensure_ascii:默认为True,确保所有的数据输出的数据都是ascii编码(非ASCII码会进行转义);False,非ASCII码保留原样输出
    #indent:会在输出的json数据中添加缩进(格式化)
    json.dump(user,f,ensure_ascii=False,indent=4)

#读取json数据文件
with open("resources/users.json","r",encoding="utf-8") as f:
    user = json.load(f)
    print(user)
    print(type(user))
```

# 网络机器人(网络爬虫)数据分析

网络机器人: 也称为网络爬虫, 是按照一定的预设规则, 自动浏览并抓取网络数据的程序或脚本

开始  ----------->发送HTTP请求----------------->解析结果提取数据--------------->数据处理(清洗)-------------------->数据存储

## 120—136：网络爬虫

### robots协议

![image-20260819153958044](/home/unitree/.config/Typora/typora-user-images/image-20260819153958044.png)

### 入门程序

requests库: HTTP客户端库, 让Python代码可以发送HTTP请求

```python
import requests

# 定义url
target_url = "https://www.tiobe.com/tiobe-index/"

# 发送请求, 获取数据    GET方式而不是POST, 浏览器地址栏发送的请求全都是GET
response = requests.get(target_url)

# 输出数据到控制台	response是一个对象
print(response.text)
```

### 前端网页结构

一个网页是由三个部分组成的，分别是：HTML、CSS、JS（JavaScript）。主要抓取HTML

- HTML：超文本标记语言，由一堆预设的标签（如 `<h1>一级标题</h1>`）构成。HTML负责网页的结构（页面元素和内容）。
- CSS：层叠样式表。CSS负责网页的表现（页面元素的外观、位置等样式，如颜色、大小等）。
- JS：全称为JavaScript，简称JS。负责网页的行为（交互效果）。

### 网页解析(Xpath)

网页解析指的是从原始HTML文档中提取数据的过程,也是网络爬虫的关键步骤,从一堆标签文本中提取出需要的数据
lxml库: 是一个高性能的HTML/XML文档的解析库，支持基于Xpath语法来解析和获取网页数据。

**Xpath**：是一种用于在HTML/XML文档中导航或定位元素的查询语言，让你能够准确地定位文档中的特定元素、属性或文本。

| 表达式            | 描述                         | 样例                |
| :---------------- | :--------------------------- | :------------------ |
| `/`               | 从根节点的直接子元素         | `/html/body/div/h1` |
| `//`              | 从任意位置选择节点           | `//h1`              |
| `.`               | 当前节点下查找               | `./a 与 ./a`        |
| `[n]`             | 选择第 n 个元素              | `/p[2]`             |
| `[last()]`        | 选择最后一个元素             | `/p[last()]`        |
| `[@attr]`         | 选择有该属性的元素           | `/p[@color]`        |
| `[@attr='value']` | 选择该属性值等于指定值的元素 | `/p[@color='red']`  |
| `*`               | 匹配任何元素节点             | `/body/div/*`       |
| `@*`              | 匹配元素的任何属性           | `/body/div/a/@*`    |
| `text()`          | 获取文本内容                 | `/div/p/text()`     |

```python
from lxml import html


#读取html文件
with open("resources/仙逆人物志.html","r",encoding="utf-8") as f:
    html_text = f.read()

    #解析html的文本, 将其转换为一个文档对象
    document = html.fromstring(html_text)

    #解析表头
    # /table/thead/tr/th/text() : 表示从根节点开始匹配
    # th_list = document.xpath("/html/body/div/div/table/thead/tr/th/text()")
    # //table/thead/tr/th/text() : 表示从任意位置开始匹配

    th_list = document.xpath("//table/thead/tr/th/text()")
    print(th_list)      #['姓名', '性别', '头像', '修为', '技能', '身份地位', '师承', '法宝']

    # tr[2] : 表示匹配第2个tr标签
    td_list = document.xpath("//table/tbody/tr[2]/td/text()")
    print(td_list)      #['李慕婉', '女', '元婴期', '冰系神通、寒气凝霜', '天逆宗长老', '家族传承', '寒冰玉镯、雪蚕丝袍']

    # last() : 表示匹配最后一个
    td_list = document.xpath("//table/tbody/tr[last()-1]/td/text()")    #last()-1 : 倒数第二个
    print(td_list)      #['十三', '男', '筑基初期', '隐匿追踪、暗杀之术', '神秘杀手', '未知', '暗影匕首、隐身符']

    # p[@class] : 表示匹配class的p标签
    p_list = document.xpath("//p[@class]/text()")
    print(p_list)       #['探索修真世界的奥秘，记录修仙路上的传奇']

    # p[@class='xn'] : 表示匹配class且属性为xn的p标签
    p_list = document.xpath("//p[@class='xn']/text()")
    print(p_list)       #['探索修真世界的奥秘，记录修仙路上的传奇']

    # * : 表示匹配任意标签
    th_list = document.xpath("//table/thead/tr/*/text()")   #//table/thead/tr下的所有标签
    print(th_list)      #['姓名', '性别', '头像', '修为', '技能', '身份地位', '师承', '法宝']

    # @src : 表示匹配src属性
    a_list = document.xpath("//td/img/@src")
    print(a_list)       #['https://ai-web-2025.oss-cn-beijing.aliyuncs.com/1.png', 'https://ai-web-2025.oss-cn-beijing.aliyuncs.com/1.png',.........

    # @* : 表示匹配任意属性
    a_list = document.xpath("//td/img/@*")
    print(a_list)       #['https://ai-web-2025.oss-cn-beijing.aliyuncs.com/1.png', '王林', 'https://ai-web-2025.oss-cn-beijing.aliyuncs.com/1.png', '李慕婉', ............
```

### csv

```python
# csv操作 - 方式一:
# 写
with open("csv_data/01.csv", "w", encoding="utf-8") as f:
    f.write("姓名,年龄,性别,爱好\n")
    f.write("小王,18,男,'football,java'\n")
    f.write("小李,20,女,Python\n")

# 读
with open('csv_data/01.csv', 'r', encoding="utf-8") as f:
    for row in f:
        print(row.strip())

#csv操作 - 方式二:(推荐)
import csv

#写
with open("csv_data/02.csv", "w", newline="") as f:
    writer = csv.DictWriter(f,fieldnames=["姓名","年龄","性别","爱好"])
    writer.writeheader()    #写入表头
    writer.writerow({"姓名":"小王","年龄":18,"性别":"男","爱好":"football,Java"})  #写入数据
    writer.writerow({"姓名":"小李","年龄":20,"性别":"女","爱好":"Python"})  #写入数据

#读
with open("csv_data/02.csv","r",encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
```

### JSON API

### 六个新知识点

```
params = {"userId": 1}
```

表示查询参数。就是在网址后面添加?params.  `requests`最终会请求：

```
https://jsonplaceholder.typicode.com/posts?userId=1
```

```
timeout=5
```

表示最多等待5秒，避免程序一直卡住。

```
headers = {"Accept": "application/json"}
```

告诉服务器，希望获得JSON格式的数据。

```
response.raise_for_status()
```

检查HTTP状态。404、500等错误状态会触发异常。

```
posts = response.json()
```

把JSON响应转换为Python数据。这个接口返回“列表中包含字典”。

```
except requests.exceptions.RequestException
```

捕获网络请求中发生的大部分错误。

## 137—158：数据分析

## 159—174：高级面向对象

### 封装

封装:  把数据（属性）和操作数据的函数（方法）捆绑在一起，形成一个独立的单元（类），并隐藏内部的实现细节，只对外暴露必要的功能（方法）。

私有：私有的属性和方法只能在类的内部使用；Python中并没有真正的私有机制，约定在私有属性和方法名前加_ _（两个下划线）。

```python
"""
1.私有属性: 在属性名前加双下划线__
2. 私有方法: 在方法名前加双下划线__


"""

class Car:
    def __init__(self,brand,model,color,owner):
        self.brand = brand      #公有属性
        self.model = model      #公有属性
        self.color = color      #公有属性
        self.__owner = owner    #私有属性

    def start(self):
        print(f"{self.brand} {self.model} 正在启动...")

    def run(self):
        print(f"{self.brand} {self.model} 正在行驶...")

    def stop(self):
        print(f"{self.brand} {self.model} 停止行驶...")

    def __control_fuel(self):
        print(f"{self.brand} {self.model} 正在控制油门...")

    def get_owner(self):    #用公共方法可以调用私有属性
        return self.__owner[:1] + "**"

if __name__ == '__main__':
    car = Car("Audi","A6","black",'木梓')
    print(car.brand)
    print(car.model)
    print(car.color)

    # print(car.__owner)    报错:AttributeError: 'Car' object has no attribute '__owner'
    print(car._Car__owner)  #因为没有真正的私有机制,还是可以调用私有属性

    car.start()
    car.run()
    car.stop()
    # car.__control_fuel()    报错
    car._Car__control_fuel()    #因为没有真正的私有机制,还是可以调用私有方法
    print(car.get_owner())
```

### 继承

继承描述的是两个类之间的关系，子类继承父类，就可以获取到父类的属性和方法。（非私有）

```python
#继承
# class Car(Object)  默认继承Object类
# 私有的属性和方法不能够继承
class Car:
    def __init__(self,brand,model,color,owner):
        self.brand = brand      #公有属性
        self.model = model      #公有属性
        self.color = color      #公有属性
        self.__owner = owner    #私有属性

    def start(self):
        print(f"{self.brand} {self.model} 正在启动...")

    def run(self):
        print(f"{self.brand} {self.model} 正在行驶...")

    def stop(self):
        print(f"{self.brand} {self.model} 停止行驶...")

    def __control_fuel(self):
        print(f"{self.brand} {self.model} 正在控制油门...")

    def get_owner(self):    #用公共方法可以调用私有属性
        return self.__owner[:1] + "**"

# 燃油车
class FuelCar(Car):
    pass

# 电车
class ElectricCar(Car):
    pass

if __name__ == '__main__':
    c1 = FuelCar("Audi","A6","black",'木梓')
    c1.start()
    c1.run()
    c1.stop()
    print(c1.brand, c1.model, c1.get_owner(),c1.color)
```

#### 重写

**重写** 是指子类继承父类后，如果父类中的方法不满足需求，可以在子类中重新定义父类中已有的方法（方法名相同），从而用子类的实现替换父类的实现。

注意：如果子类在重写父类的方法时，需要调用父类的方法，可以通过 **父类名.方法名(self) / super()**. 方法名() 方式来调用。

```python
#继承(重写)
# 如果重写时要调用父类方法
# 方式一: super().方法名()
# 方式二: 类名.方法名(self)
class Car:
    def __init__(self,brand,model,color,owner):
        self.brand = brand      #公有属性
        self.model = model      #公有属性
        self.color = color      #公有属性
        self.__owner = owner    #私有属性

    def start(self):
        print(f"{self.brand} {self.model} 正在启动...")

    def run(self):
        print(f"{self.brand} {self.model} 正在行驶...")

    def stop(self):
        print(f"{self.brand} {self.model} 停止行驶...")

    def __control_fuel(self):
        print(f"{self.brand} {self.model} 正在控制油门...")

    def get_owner(self):    #用公共方法可以调用私有属性
        return self.__owner[:1] + "**"

    def charge(self):
        print(f"{self.brand} {self.model} 正在补充燃料...")

# 燃油车
class FuelCar(Car):
    def charge(self):
        # 如果重写时要调用父类方法
        #方式一: super().方法名()
        super().stop()
        # 方式二: 类名.方法名(self)
        Car.stop(self)
        print(f"{self.brand} {self.model} 正在加油...")

# 电车
class ElectricCar(Car):
    pass

if __name__ == '__main__':
    c1 = FuelCar("Audi","A6","black",'木梓')
    c1.start()
    c1.run()
    c1.stop()
    print(c1.brand, c1.model, c1.get_owner(),c1.color)
    c1.charge()
```

#### 多继承

多继承指的是一个子类，同时继承了多个父类的情况（会将多个父类中的非私有属性和方法都继承下来）。

语法：

```python
class 子类名(父类名1, 父类名2, 父类名3, ...):
    代码
    ...
```

注意：当一个类继承了多个父类时，默认优先使用第一个父类中的同名属性或方法，可以使用 `类名.__mro__` 属性 或 `类名.mro()` 方法查看调用顺序。

```python
class Car:
    def __init__(self,brand,model,color,owner):
        self.brand = brand      #公有属性
        self.model = model      #公有属性
        self.color = color      #公有属性
        self.__owner = owner    #私有属性

    def start(self):
        print(f"{self.brand} {self.model} 正在启动...")

    def run(self):
        print(f"{self.brand} {self.model} 正在行驶...")

    def stop(self):
        print(f"{self.brand} {self.model} 停止行驶...")

    def __control_fuel(self):
        print(f"{self.brand} {self.model} 正在控制油门...")

    def get_owner(self):    #用公共方法可以调用私有属性
        return self.__owner[:1] + "**"

    def charge(self):
        print(f"{self.brand} {self.model} 正在补充燃料...")

# 智驾
class AiDrive:
    """
    AI 智能驾驶
    """
    def __init__(self,version="v1.0"):
        self.version = version

    def run(self):
        print(f"使用AI智能驾驶系统{self.version}正在行驶")

# 问界
class WenjieCar(Car,AiDrive):
    def __init__(self,brand,model,color,owner,version):
        Car.__init__(self,brand,model,color,owner)
        AiDrive.__init__(self,version)

    def run(self):
        Car.run(self)
        AiDrive.run(self)

# MRO: Method Resolution Order 方法解析顺序
if __name__ == '__main__':
    print(WenjieCar.__mro__)  # 方法解析顺序: (<class '__main__.WenjieCar'>, <class '__main__.Car'>, <class '__main__.AiDrive'>, <class 'object'>)
    print(WenjieCar.mro())  # 方法解析顺序: [<class '__main__.WenjieCar'>, <class '__main__.Car'>, <class '__main__.AiDrive'>, <class 'object'>]
    c = WenjieCar("Audi","A6","black",'木梓','1.1')
    print(c.__dict__)

    c.run()
    #Audi A6 正在行驶...
    #使用AI智能驾驶系统1.1正在行驶
```

### 多态

多态是指同一个方法，具有不同的形态、行为、表现。
继承负责造不同, 多态负责管理不同

```python
#多态

class Car:
    def __init__(self,brand,model,color,owner):
        self.brand = brand      #公有属性
        self.model = model      #公有属性
        self.color = color      #公有属性
        self.__owner = owner    #私有属性

    def start(self):
        print(f"{self.brand} {self.model} 正在启动...")

    def run(self):
        print(f"{self.brand} {self.model} 正在行驶...")

    def stop(self):
        print(f"{self.brand} {self.model} 停止行驶...")

    def __control_fuel(self):
        print(f"{self.brand} {self.model} 正在控制油门...")

    def get_owner(self):    #用公共方法可以调用私有属性
        return self.__owner[:1] + "**"

    def charge(self):
        print(f"{self.brand} {self.model} 正在补充燃料...")

# 燃油车
class FuelCar(Car):
    def charge(self):
        print(f"{self.brand} {self.model} 正在加油...")

# 电车
class ElectricCar(Car):
    def charge(self):
        print(f"{self.brand} {self.model} 正在充电...")

# 补充燃料函数
def handle_charge(car: Car):
    car.charge()

if __name__ == '__main__':
    handle_charge(FuelCar("Audi","A6","black",'木梓'))        #Audi A6 正在加油...
    handle_charge(ElectricCar("BYD","汉","black",'木梓'))     #BYD 汉 正在充电...
```

### 抽象

抽象类: 是一种只能被继承, 不能被直接实例化的类(不能直接创建对象), 作用就是规定子类必须要实现哪些方法, 强制子类必须遵守统一的代码规范
Python中的抽象类, 需要继承 abc 模块中的 ABC 类 ,ABC: Abstract Base Class

### 综合练习

某社区图书馆需要开发一个简单的图书管理系统。系统需要支持会员登录、图书借阅、图书归还等功能。系统中有两种类型的会员：普通会员和VIP会员，他们的借书权限不同。你需要使用面向对象编程的思想，设计并实现这个图书管理系统。
核心功能：
会员登录：会员通过卡号和密码登录系统
借书：会员可以借阅库存中有余量的图书
还书：会员可以归还借阅的图书
查看我的借阅：展示当前会员已经借阅的图书列表
退出系统
借阅规则：
普通会员最多可借3本
VIP会员最多可借6+VIP等级（VIP等级，默认为1）
注意：
登录成功（卡号和密码均正确）后，才可以访问该系统
图书库存不足，或当前会员借书数量达到最大借书数量，不能再借新书

```python
from abc import ABC, abstractmethod
import json

class Book:
    def __init__(self,book_id,title,author,total_num):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_num = total_num
        self.__available_num = total_num

    def borrow_book(self):  #借阅书籍
        if self.__available_num > 0:
            self.__available_num -= 1
            return True
        return False

    def return_book(self):  # 归还书籍
        self.__available_num += 1
        return True

    def get_available_num(self):    #获取可用数量
        return self.__available_num

# 抽象类: 是一种只能被继承, 不能被直接实例化的类(不能直接创建对象), 作用就是规定子类必须要实现哪些方法, 强制子类必须遵守统一的代码规范
# Python中的抽象类, 需要继承 abc 模块中的 ABC 类 ,ABC: Abstract Base Class
# 会员类
class Member(ABC):
    def __init__(self, card_id, name, password):
        self.name = name
        self.card_id = card_id
        self.__password = password
        self.__borrowed_books = []

    def borrow_book(self, book: Book):
        # 借阅数量是否达到限制
        if len(self.__borrowed_books) >= self.get_max_books():
            print("借阅数量达到限制")
            return False

        # 判断书籍是否可借
        if book.borrow_book():
            self.__borrowed_books.append(book)
            print(f"{self.name} borrowed book {book.title}")
            return True
        else:
            print(f"借阅失败: 图书{book.title}已被借完")
            return False

    def return_book(self,book: Book):
        if book in self.__borrowed_books:
            book.return_book()
            self.__borrowed_books.remove(book)
            print(f"{self.name} returned book {book.title}")
        else:
            print(f"归还失败,没有借阅该书籍{book.title}")

    def get_password(self):
        return self.__password
    def get_borrowed_books(self):
        return self.__borrowed_books

    # 获取会员最大借阅数量
    @abstractmethod
    def get_max_books(self) -> int:
        pass

class NormalMember(Member):
    def get_max_books(self) -> int:
        return 3

class VIPMember(Member):
    def __init__(self,card_id,name,password,vip_level):
        self.vip_level = vip_level
        super().__init__(card_id,name,password)

    def get_max_books(self) -> int:
        return self.vip_level + 6

# 图书馆管理系统
class LibrarySystem:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.current_member: Member | None = None
        # 加载数据
        self.load_books_data()
        self.load_members_data()

    def load_books_data(self):
        with open("data/books.json", "r", encoding="utf-8") as f:
            books_data = json.load(f)
            for book in books_data:
                self.books[book["编号"]] = Book(book["编号"],book["标题"],book["作者"],book["数量"])
            print("加载书籍数据成功")



    def load_members_data(self):
        with open("data/members.json", "r", encoding="utf-8") as f:
            members_data = json.load(f)
            for member in members_data:
                if member['卡号'].startswith("N"):
                    self.members[member['卡号']] = NormalMember(member['卡号'],member['姓名'],member['密码'])
                elif member['卡号'].startswith("V"):
                    self.members[member['卡号']] = VIPMember(member['卡号'],member['姓名'],member['密码'],member['会员等级'])
            print("会员数据加载完成")

    # 登录
    def login(self):
        while True:
            print("[登录]")
            member_id = input("请输入会员卡号:")
            password = input("请输入会员密码:")

            # 判断卡号是否存在
            if member_id not in self.members:
                print("登录失败,卡号不存在")
                continue

            # 判断密码是否正确
            member = self.members[member_id]
            if member.get_password() == password:
                print("登陆成功")
                self.current_member = member
                return True
            else:
                print("登录失败,密码错误")
                continue

    def borrow_book(self):
        # 展示图书列表
        for book in self.books.values():
            print(f"编号:{book.book_id},标题:{book.title},作者:{book.author},总数:{book.total_num},可用:{book.get_available_num()}")

        #获取用户输入的图书编号,执行结束操作
        book_id = input("请输入要借阅的图书编号")
        if book_id not in self.books:
            print("图书不存在")
            return
        self.current_member.borrow_book(self.books[book_id])
        #
    def return_book(self):
        # 展示出当前会员的借阅列表
        borrowed_books = self.current_member.get_borrowed_books()
        print("借阅的书籍如下:")
        for book in borrowed_books:
            print(f"编号:{book.book_id},标题:{book.title}")
        # 获取用户输入的图书编号,执行还书操作
        book_id = input("请输入要归还的图书编号")
        if book_id not in self.books:
            print("还书失败,编号不存在")
            return
        self.current_member.return_book(self.books[book_id])

    def show_borrowed_books(self):
        borrowed_books = self.current_member.get_borrowed_books()
        if len(borrowed_books) > 0:
            print("已借阅的书籍如下:")
            for book in borrowed_books:
                print(f"编号:{book.book_id},标题:{book.title}")
        else:
            print("当前没有借阅任何图书")



    def run(self):
        if self.login():
            while True:
                print("\n1. 借阅")
                print("2. 归还")
                print("3. 查看")
                print("4. 退出")

                choice = input("请选择操作1-4")
                match choice:
                    case "1":
                        self.borrow_book()
                    case "2":
                        self.return_book()
                    case "3":
                        self.show_borrowed_books()
                    case "4":
                        print("退出系统")
                        break
                    case _:
                        print("无效的选项,请重新选择")

if __name__ == '__main__':
    lib = LibrarySystem()
    lib.run()
```

# FastAPI

FastAPI是一个现代、快速、高性能的Python Web框架，用来构建API接口服务

使用步骤：

1. 导入FastAPI

2. 创建FastAPI实例对象

3. 创建路径操作函数，定义访问路径

4. 运行FastAPI服务

   ```
   fastapi dev "xxx.py"
   或者
   uvicorn xxxx:app --reload 
   
   reload表示热重载,每次更改代码都会自动重启服务
   不过更推荐在代码中写启动服务
   ```

```python
from fastapi import FastAPI

# 创建FastAPI实例对象
app = FastAPI()

# 定义API接口, 该函数的返回值表示 API接口 的返回的数据, 接口访问路径为 / ,请求方式为GET
@app.get("/")
def root():
    return {"message": "Hello World"}

# 定义API接口
@app.get("/users")
def get_users():
    return [
        {"name": "Michael", "age": 25},
        {"name": "Ben", "age": 30},
        {"name": "Sarah", "age": 40},
    ]

# 启动服务: uvicorn: Python中的轻量级Web服务器
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

## 基础

### Restful

Restful指的是遵循REST架构风格的API接口服务，而REST（Representational State Transfer），表述性状态转换，它是一种软件架构风格。

| REST风格url                     | 请求方式 | 含义            | 备注             |
| :------------------------------ | :------- | :-------------- | :--------------- |
| `http://localhost:8000/users/1` | GET      | 查询id为1的用户 | URL定位资源      |
| `http://localhost:8000/users/1` | DELETE   | 删除id为1的用户 | HTTP动词描述操作 |
| `http://localhost:8000/users`   | POST     | 新增用户        | 简洁、规范、优雅 |
| `http://localhost:8000/users`   | PUT      | 修改用户        |                  |

**注意：**

- REST是风格，是约定方式，约定不是规定，可以打破。
- 描述功能模块通常使用复数形式（加s），表示此类资源，而非单个资源。如：users、books、items。

### 路由

路由就是 URL 地址和处理函数之间的映射关系，它决定了当用户访问某个特定网址时，服务器应该执行哪段代码来返回结果。

### 路径参数与查询参数

#### 1. 路径参数 Path Parameter

路径参数是直接写在 URL 路径中的参数。

```python
@app.get("/user/{name}")
async def get_user_name(
    name: str = Path(..., min_length=2, max_length=10)
):
    return {"名字是": name}
```

请求示例：

```text
/user/zhangsan
```

其中：

```text
zhangsan
```

就是 `name` 的值。

FastAPI 判断规则：

```python
@app.get("/user/{name}")
```

只要参数出现在路由的 `{}` 中，它就是路径参数。

例如：

```python
@app.get("/news/{news_id}")
async def get_news(news_id: int):
    return {"news_id": news_id}
```

请求：

```text
/news/100
```

得到：

```python
news_id = 100
```

------

#### 2. Path()

`Path()` 用于给路径参数添加校验规则。

```python
name: str = Path(..., min_length=2, max_length=10)
```

含义：

```text
name 必须是字符串
最少 2 个字符
最多 10 个字符
```

其中：

```python
...
```

表示该参数必填。

------

#### 3. 查询参数 Query Parameter

查询参数写在 URL 的 `?` 后面。

```python
@app.get("/news/news_list")
async def get_news_list(skip: int = 0, limit: int = 100):
    return {"skip": skip, "limit": limit}
```

请求：

```text
/news/news_list?skip=10&limit=20
```

FastAPI 得到：

```python
skip = 10
limit = 20
```

查询参数格式：

```text
URL?参数1=值1&参数2=值2
```

例如：

```text
/news?keyword=robot&page=2
```

其中：

```text
keyword=robot
page=2
```

都是查询参数。

------

#### 4. FastAPI 如何判断查询参数

如果函数参数：

```python
async def get_news_list(skip: int = 0):
```

没有出现在：

```python
@app.get("/news/news_list")
```

的 `{}` 中，那么通常会被 FastAPI 当作查询参数。

例如：

```python
@app.get("/news")
async def get_news(page: int = 1):
    pass
```

请求：

```text
/news?page=2
```

这里 `page` 是查询参数。

------

#### 5. Query()

`Query()` 用于给查询参数添加校验规则。

```python
from fastapi import Query

@app.get("/news")
async def get_news(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
):
    return {"skip": skip, "limit": limit}
```

含义：

```text
skip >= 0

1 <= limit <= 100
```

其中：

```text
ge = greater than or equal
le = less than or equal
```

------

#### 6.常用参数注解:

| 参数          | 作用           | 示例                       | 含义                     |
| ------------- | -------------- | -------------------------- | ------------------------ |
| `...`         | 必填           | `Path(...)`                | 参数必须提供             |
| `default`     | 默认值         | `Query(0)`                 | 未传参数时使用默认值     |
| `gt`          | 大于           | `gt=0`                     | `x > 0`                  |
| `ge`          | 大于等于       | `ge=0`                     | `x >= 0`                 |
| `lt`          | 小于           | `lt=100`                   | `x < 100`                |
| `le`          | 小于等于       | `le=100`                   | `x <= 100`               |
| `min_length`  | 最小长度       | `min_length=2`             | 字符串至少 2 个字符      |
| `max_length`  | 最大长度       | `max_length=10`            | 字符串最多 10 个字符     |
| `pattern`     | 正则表达式限制 | `pattern="^[a-z]+$"`       | 必须符合指定格式         |
| `title`       | 参数标题       | `title="用户ID"`           | 用于 API 文档显示        |
| `description` | 参数描述       | `description="用户唯一ID"` | Swagger 文档中的说明     |
| `alias`       | 参数别名       | `alias="user-id"`          | 请求中使用另一个参数名   |
| `deprecated`  | 标记废弃       | `deprecated=True`          | API 文档显示该参数已废弃 |
| `examples`    | 示例值         | `examples=["Tom"]`         | API 文档中显示示例       |

------

#### 

#### 7. Path 和 Query 的区别

| 类型     | URL 示例                | 作用                   |
| -------- | ----------------------- | ---------------------- |
| 路径参数 | `/user/zhangsan`        | 定位具体资源           |
| 查询参数 | `/news?page=2&limit=10` | 查询、筛选、分页、排序 |

路径参数：

```text
/user/{name}
```

查询参数：

```text
/news?skip=10&limit=20
```

------

#### 8. 两种参数可以同时使用

```python
@app.get("/user/{user_id}/news")
async def get_user_news(
    user_id: int,
    skip: int = 0,
    limit: int = 10
):
    return {
        "user_id": user_id,
        "skip": skip,
        "limit": limit
    }
```

请求：

```text
/user/1001/news?skip=10&limit=20
```

对应：

```python
user_id = 1001   # 路径参数
skip = 10        # 查询参数
limit = 20       # 查询参数
```

------

#### 核心规则

```text
出现在 URL 路径 {} 中
→ 路径参数 Path Parameter

出现在 URL ? 后面
→ 查询参数 Query Parameter
```

FastAPI 中常见写法：

```python
Path(...)
```

用于路径参数校验。

```python
Query(...)
```

用于查询参数校验。

### 请求体

在HTTP协议中，一个完整的请求由三部分组成：
① 请求行：包含方法、URL、协议版本
② 请求头：元数据信息（Content-Type、Authorization等）
③ 请求体：实际要发送的数据内容

位置：HTTP 请求的消息体 (body) 中

作用：创建、更新资源，携带大量数据，如：JSON

方法：POST、PUT 等

```python
# 注册: 用户名和密码 ->str
class User(BaseModel):
    username: str
    password: str

# 需求: 设计接口新增图书,图书信息包含: 书名,作者,出版社,售价

class Book(BaseModel):
    book_name: str
    book_author: str
    book_publication: str
    book_price: int

@app.post("/book")
async def create_book(book: Book):
    return book

@app.post("/register")
async def register_user(user: User):
    return user
```

#### 请求体参数  Field Parameter

参数注解和Path,Query几乎一致

```python
"""
需求: 设计接口新增图书,图书信息包含: 书名,作者,出版社,售价
具体要求如下:
书名：不能为空；长度 2 ~ 20
作者：长度 2 ~ 10
出版社：默认值“黑马出版社”
售价：不能为空；价格大于0元
"""

class Book(BaseModel):
    book_name: str = Field(...,min_length=2,max_length=20)
    book_author: str = Field(min_length=2,max_length=10)
    book_publication: str = Field(default="出版社")
    book_price: int = Field(...,gt=0)
```

### Path,Filed和Query区别

这三者声明的是**参数所在的位置**，位置错了接口就拿不到值

| 声明    | 位置                        | 例子                                        |
| ------- | --------------------------- | ------------------------------------------- |
| `Path`  | URL 路径的一部分            | `/check/{news_id}`                          |
| `Query` | `?` 后面的查询字符串        | `/check?newsId=9`                           |
| `Field` | **Pydantic 模型内部**的字段 | `class X(BaseModel): bio: str = Field(...)` |

**什么时候该用 `Path`**

把参数放进路径时：

```python
@router.get("/check/{news_id}")
async def check_favorite(
    news_id: int = Path(..., alias="newsId"),
):
    ...
```

此时请求是 `/api/favorite/check/9`，`Path` 才对。

**什么时候该用 `Field`**

在请求体模型里加约束时：

```python
class UserUpdateRequest(BaseModel):
    bio: str = Field(None, max_length=500, description="个人简介")
```

它描述的是 JSON 请求体里的字段，不是 URL 参数。

**什么时候该用 `Query`**

把参数放在问号后面（查询字符串）时：

```python
@router.get("/check")
async def check_favorite(
    news_id: int = Query(..., alias="newsId"),
):
    ...
```

此时请求是 `/api/favorite/check?newsId=9`，`Query` 才对

### 响应类型

默认情况下，FastAPI 会**自动**将路径操作函数返回的 **Python 对象**（字典、列表、Pydantic 模型等），经由 jsonable_encoder 转换为 JSON 兼容格式，并包装为 JSONResponse 返回。这省去了手动序列化的步骤，让开发者能更专注于业务逻辑。

如果需要返回非 JSON 数据（如 HTML、文件流），FastAPI 提供了丰富的响应类型来返回不同数据。

| 响应类型            | 用途                   | 示例                                |
| :------------------ | :--------------------- | :---------------------------------- |
| `JSONResponse`      | 默认响应，返回JSON数据 | `return {"key": "value"}`           |
| `HTMLResponse`      | 返回HTML内容           | `return HTMLResponse(html_content)` |
| `PlainTextResponse` | 返回纯文本             | `return PlainTextResponse("text")`  |
| `FileResponse`      | 返回文件下载           | `return FileResponse(path)`         |
| `StreamingResponse` | 流式响应               | 生成器函数返回数据                  |
| `RedirectResponse`  | 重定向                 | `return RedirectResponse(url)`      |

常用的响应类型有: JSONResponse , HTMLResponse , FileResponse

```python
# 两种使用响应类型的方式

# 接口 : 响应 HTML 代码 (直接在装饰器中指定响应类的方式)
@app.get("/html", response_class=HTMLResponse)
async def get_html():
    return "<h1>Hello World(一级标题)</h1>"

# 接口 : 返回图片内容 (采用返回对象的方式)
@app.get("/file")
async def get_file():
    path = "../06_streamlit_chat/resources/cat.jpg"
    return FileResponse(path)  # 采用返回对象的方式
```

#### 自定义响应数据格式

`response_model` 是路径操作装饰器（如 `@app.get` 或 `@app.post`）的关键参数，它通过一个 Pydantic 模型来严格定义和约束 API 端点的输出格式。这一机制在提供自动数据验证和序列化的同时，更是保障数据安全性的第一道防线。

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
@app.get("/")
async def root():
    return {"message": "Hello World"}

class News(BaseModel):
    id: int
    title: str
    content: str

@app.get("/news/{id}", response_model=News) # 如果return 的数据格式不是News,Pycharm中会报错
async def get_news(id: int):
    return {
        "id": id,
        "title": f"这是第{id}本书",
        "content": "这是一本书"
    }
```

### 异常处理

对于客户端引发的错误（4xx，如资源未找到、认证失败），应使用 fastapi.HTTPException 来中断正常处理流程，并返回标准错误响应。

```python
from fastapi import FastAPI,HTTPException
app = FastAPI()
@app.get("/")
async def root():
    return {"message": "Hello World"}

# 需求: 按id查询新闻
@app.get("/news/{id}")
async def get_news(id: int):
    id_list = [1,2,3,4,5,6]
    if id not in id_list:
        raise HTTPException(status_code=404, detail="当前新闻不存在")
    return {"id":id}
```

## 进阶

### 中间件

中间件（Middleware）是一个在**每次请求**进入 FastAPI 应用时都会被执行的函数。

它在请求到达实际的路径操作（路由处理函数）之前运行，并且在响应返回给客户端之前再运行一次。

函数的顶部使用装饰器  @app.middleware("http")

中间件的执行顺序是自底向上的,先执行下面的,再执行上面的

```
中间件的作用

用于处理多个接口共同需要的逻辑。

常见用途：

日志记录
接口耗时统计
身份认证
CORS 跨域
统一响应头
限流
安全检查
```



```python
from  fastapi import FastAPI

app = FastAPI()

@app.middleware("http")
async def middleware(request,call_next):
    print("中间件1开始")
    response = await call_next(request)
    print("中间件1结束")
    return response

@app.middleware("http")
async def middleware2(request,call_next):
    print("中间件2开始")
    response = await call_next(request)
    print("中间件2结束")
    return response




@app.get("/")
async def root():
    return {"message":"Hello World"}
```

先执行中间件2再执行中间件1

#### request 和 call_next

```tex
1. request

request 表示当前这一次 HTTP 请求。

包含：

请求方式
请求地址
请求头
查询参数
Cookie 等信息

例如：

request.method
request.url
request.headers


2. call_next

call_next 是 FastAPI / Starlette 提供的函数。

作用：

把当前 request 继续传给后面的中间件或路由函数。

基本写法：

response = await call_next(request)

return response


3. call_next 的执行过程

当前中间件
    ↓
call_next(request)
    ↓
后面的中间件
    ↓
路由函数
    ↓
生成 Response
    ↓
返回当前中间件


4. call_next 不仅传递请求

它还会等待后面的处理完成，
并得到返回的 Response。

例如：

response = await call_next(request)
```

### 依赖注入

使用依赖注入系统来共享通用逻辑，避免代码重复

依赖项：可重用的组件（函数/类），负责提供某种功能或数据。
注入：FastAPI 自动帮你调用依赖项，并将结果"注入"到路径操作函数中。

优点：

➢ 代码复用：一次编写，多处使用
➢ 解耦：业务逻辑与基础设施代码分离
➢ 易于测试：轻松地用模拟依赖替换真实依赖进行测试

使用步骤: 创建依赖项 → 导入 Depends → 声明依赖项

```python
from fastapi import FastAPI, Query, Depends

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"Hello World"}


# 分页参数逻辑共用: 新闻列表和用户列表
# 1. 创建依赖项
async def common_parameters(
        skip: int = Query(0, ge=0),
        limit: int = Query(100, le=100),
):
    return {"skip":skip,"limit":limit}

# 2. 导入Depends

# 3. 声明依赖项 -> 依赖注入
@app.get("/news/news_list")
async def get_news_list(commons = Depends(common_parameters)):
    return commons

@app.get("/user/user_list")
async def get_user_list(commons = Depends(common_parameters)):
    return commons
```

### FastAPI 依赖注入（Dependency Injection）

#### 1. 核心概念
依赖注入（DI）是一种设计模式：函数不在内部主动创建或获取所需的外部资源（如数据库连接、当前登录用户），而是通过**参数签名声明所需依赖**，由 FastAPI 框架自动执行依赖函数并将结果“注入”到路由中。

#### 2. 语法与类型注解机制
在参数声明中，类型注解与依赖绑定职责分离：
* **冒号右侧（类型注解）**：声明形参**预期**接收的返回值类型，用于类型提示、编辑器补全和接口文档。它**不会**让 FastAPI 校验或转换依赖的返回值：即使依赖返回 `dict`，注解写成 `User` 也会原样传入，直到访问 `.id` 时才报 `AttributeError`。
* **依赖绑定**：通过 `Depends(依赖函数)` 告知框架执行该函数。

两种标准写法：
```python
from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

# 1. 现代标准写法（推荐，使用 Annotated 解耦类型与依赖）
async def endpoint(db: Annotated[AsyncSession, Depends(get_db)]): ...

# 2. 经典默认值写法
async def endpoint(db: AsyncSession = Depends(get_db)): ...
```
*注意：不可写成 `db: Depends(get_db)`。`Depends(get_db)` 是 `Depends` 类的实例，语法上允许出现在注解位置，但 FastAPI 构建路由时会把它当作类型处理，应用启动即报 `AttributeError: 'Depends' object has no attribute '__mro__'`。依赖必须写在默认值或 `Annotated` 的元数据里。*

#### 3. 典型应用场景

##### 场景一：管理资源生命周期（`yield` 依赖）
利用 Python 生成器特性，FastAPI 会在进入路由前执行到 `yield` 产出资源；路由处理结束（正常返回或抛出异常）后，再恢复执行 `yield` 之后的代码清理资源，防止连接泄漏。默认 `scope="request"`，清理在响应发送之后执行；如果写成 `Depends(get_db, scope="function")`，则在路由函数结束、响应发出之前执行。

```python
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    db = async_session_maker()
    try:
        yield db
        await db.commit()       # 正常结束: 提交事务
    except Exception:
        await db.rollback()     # 出错: 回滚未提交的修改
        raise
    finally:
        await db.close()        # 无论成功失败都关闭会话
```

`close()` 只释放会话，不等于提交。只写 `finally: close()` 只能演示资源回收，写操作不会持久化，所以 `commit` 必须显式写出。

##### 场景二：嵌套依赖与接口鉴权
依赖函数本身也可以通过 `Depends` 接收其他依赖（如提取请求头、获取数据库会话），实现跨接口的鉴权逻辑复用。

```python
from typing import Annotated
from fastapi import Depends, Header, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

async def get_current_user(
    authorization: Annotated[str, Header()],
    db: Annotated[AsyncSession, Depends(get_db)]
) -> User:
    user = await verify_token_and_get_user(db, authorization)
    if not user:
        raise HTTPException(status_code=401, detail="凭证无效或已过期")
    return user
```

#### 4. 为什么不直接调用普通函数？（`Depends` 的核心优势）
1. **自动清理保障**：直接调用普通函数无法自动触发 `finally` 清理逻辑，每个路由都必须手动编写 `try...finally` 防止连接泄漏；FastAPI 的依赖系统会自动驱动生成器完成资源回收。
2. **单次请求内的实例缓存**：在同一次 HTTP 请求的依赖树中（例如 `get_current_user` 和路由函数同时声明依赖 `get_db`），FastAPI 默认会缓存同一依赖在当前请求中的执行结果，使两者共享同一个数据库会话实例，避免重复建立连接以及不同会话间的事务隔离问题。
3. **解耦与可测试性**：业务路由与底层资源实现完全解耦，编写单元测试时可通过 `app.dependency_overrides` 将真实数据库或外部服务一键替换为模拟对象（Mock）。

## ORM

（Object Relational Mapping），对象关系映射

### 完整示例代码

ORM 将 Python 类与数据库表建立映射：类对应表，对象对应记录，映射属性对应字段。它便于用 Python 对象组织数据库操作，但仍需要明确查询、事务和连接管理；并非所有操作都能自动处理。

下面统一使用 `Book`、`async_engine`、`get_db` 和路由参数 `db`。完整代码只集中展示一次，后面各小节引用关键片段；片段中的 `await`、`return` 等仍位于对应的异步函数内部。

**运行前提**

- 示例按 Python 3.10+、SQLAlchemy 2.x 和 Pydantic 2.x 写法整理，不代表已经完成 MySQL 运行验证。
- 事先创建 MySQL 数据库，安装 `fastapi`、`uvicorn`、`sqlalchemy[asyncio]`、`aiomysql`。
- 在环境变量 `DATABASE_URL` 中配置连接地址，例如 `mysql+aiomysql://USER:PASSWORD@127.0.0.1:3306/FastAPI_first`；替换占位值，密码含特殊字符时需要 URL 编码，不把真实密码写进笔记。
- 下方内容作为单文件 `main.py` 示例：先执行 `python main.py` 创建尚不存在的表，再执行 `uvicorn main:app --reload` 启动接口。这是学习示例，不是本次整理要执行的命令。

```python
import asyncio
import os
from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy import DateTime, Float, String, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# 1. 数据库引擎与 ORM 模型
ASYNC_DATABASE_URL = os.environ["DATABASE_URL"]
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True,
    pool_size=10,
    max_overflow=20,
)


class Base(DeclarativeBase):
    create_time: Mapped[datetime] = mapped_column(
        DateTime, default=func.now(), comment="创建时间"
    )
    update_time: Mapped[datetime] = mapped_column(
        DateTime,
        default=func.now(),
        onupdate=func.now(),
        comment="修改时间",
    )


class Book(Base):
    __tablename__ = "book"

    id: Mapped[int] = mapped_column(primary_key=True, comment="书籍id")
    book_name: Mapped[str] = mapped_column(String(255), comment="书名")
    author: Mapped[str] = mapped_column(String(255), comment="作者")
    price: Mapped[float] = mapped_column(Float, comment="价格")
    publisher: Mapped[str] = mapped_column(String(255), comment="出版社")


# 2. 请求模型：与 ORM 模型的职责不同
class BookBase(BaseModel):
    id: int
    bookname: str
    author: str
    price: float
    publisher: str


class BookUpdate(BaseModel):
    bookname: str
    author: str
    price: float
    publisher: str


# 3. 会话依赖：统一处理异常回滚与关闭，提交由写操作路由负责
async def get_db():
    async with AsyncSession(async_engine, expire_on_commit=False) as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise


# 4. 建表：直接运行脚本时执行，不在每次请求时执行
async def create_table():
    try:
        async with async_engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    finally:
        await async_engine.dispose()  # 建表脚本结束前释放连接池


# 5. 明确响应字段，供多个查询和更新接口复用
def book_to_dict(book: Book) -> dict:
    return {
        "id": book.id,
        "book_name": book.book_name,
        "author": book.author,
        "price": book.price,
        "publisher": book.publisher,
    }


app = FastAPI()


# 6. 查询列表：排序与分页
@app.get("/book/books")
async def get_books(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    db: AsyncSession = Depends(get_db),
):
    skip = (page - 1) * page_size
    stmt = select(Book).order_by(Book.id).offset(skip).limit(page_size)
    result = await db.execute(stmt)
    books = result.scalars().all()
    return [book_to_dict(book) for book in books]


# 7. 查询单本图书
@app.get("/book/get_book/{book_id}")
async def get_book(book_id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    result = await db.execute(stmt)
    book = result.scalar_one_or_none()
    if book is None:
        raise HTTPException(status_code=404, detail="图书不存在")
    return book_to_dict(book)


# 8. 条件查询
@app.get("/book/search_book")
async def search_book(db: AsyncSession = Depends(get_db)):
    stmt = select(Book).where(Book.id.in_([1, 3, 5, 7])).order_by(Book.id)
    result = await db.execute(stmt)
    books = result.scalars().all()
    return [book_to_dict(book) for book in books]


# 9. 聚合查询
@app.get("/book/count")
async def count_books(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(func.count(Book.id)))
    return {"count": result.scalar()}


# 10. 新增：保留视频中由请求提供 id、返回请求模型的方式
@app.post("/book/add_book")
async def add_book(book: BookBase, db: AsyncSession = Depends(get_db)):
    book_obj = Book(
        id=book.id,
        book_name=book.bookname,
        author=book.author,
        price=book.price,
        publisher=book.publisher,
    )
    db.add(book_obj)
    try:
        await db.commit()
    except IntegrityError:
        # 抛给 FastAPI 的异常也会传回 get_db，由依赖执行回滚
        raise HTTPException(status_code=409, detail="图书数据违反数据库约束")
    return book


# 11. 更新：完整替换本例的四个可编辑字段
@app.put("/book/update_book/{book_id}")
async def update_book(
    book_id: int,
    data: BookUpdate,
    db: AsyncSession = Depends(get_db),
):
    book = await db.get(Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="图书不存在")
    book.book_name = data.bookname
    book.author = data.author
    book.price = data.price
    book.publisher = data.publisher
    await db.commit()
    return book_to_dict(book)


# 12. 删除
@app.delete("/book/delete_book/{book_id}")
async def delete_book(book_id: int, db: AsyncSession = Depends(get_db)):
    book = await db.get(Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="图书不存在")
    await db.delete(book)
    await db.commit()
    return {"message": "图书已删除"}


if __name__ == "__main__":
    asyncio.run(create_table())
```

**代码中的对象关系**

| 名称 | 是什么 | 主要职责 |
| --- | --- | --- |
| `async_engine` | 异步数据库引擎 | 管理连接池，提供数据库访问能力 |
| `Base` / `Book` | ORM 基类 / 模型类 | 定义通用映射与具体表结构 |
| `BookBase` / `BookUpdate` | Pydantic 请求模型 | 定义并校验新增 / 更新请求体 |
| `session` / `db` | 同一个请求内的会话对象 | 执行查询、管理 ORM 对象和事务 |
| `stmt` / `result` | 查询语句对象 / 执行结果对象 | 分别描述查询与承载结果 |
| `books` / `book_obj` | ORM 对象列表 / 新建的 ORM 对象 | 分别用于读取结果与准备插入 |
| `book_to_dict` | 普通 Python 函数 | 从 ORM 对象读取字段，组织响应字典 |

本例查询响应使用 `book_name`，新增接口返回的请求模型使用 `bookname`，这是不同响应写法的教学对比，不表示字段会自动改名。实际项目可以再统一响应模型。

### ORM-建表

#### ORM-创建数据库引擎

`create_async_engine()` 创建异步引擎，通常在应用启动配置阶段创建一次，由后续会话复用，不在每次请求中重建。

```python
async_engine = create_async_engine(
    ASYNC_DATABASE_URL, echo=True, pool_size=10, max_overflow=20
)
```

- `mysql+aiomysql` 表示使用 MySQL 和异步驱动 `aiomysql`。
- `echo=True` 输出 SQL 日志，便于学习与调试。
- `pool_size=10` 是连接池容量配置，不表示启动时立即建立十条连接；`max_overflow=20` 允许高峰时额外借出的连接数。
- ORM 常规查询使用参数绑定，降低 SQL 注入风险；不代表手工拼接不可信 SQL 也安全。

#### ORM-定义模型类

模型用于描述表结构，并让 SQLAlchemy 识别哪些 Python 对象可以参与 ORM 操作。

```python
class Book(Base):
    __tablename__ = "book"
    book_name: Mapped[str] = mapped_column(String(255), comment="书名")
```

以上仅摘录完整模型中的书名字段，主键等其余字段见开头完整代码。

| 写法 | 对应含义 |
| --- | --- |
| `DeclarativeBase` | 声明式 ORM 基类的基础 |
| `class Book(Base)` | 继承通用映射字段，定义图书模型 |
| `__tablename__ = "book"` | 指定数据库表名 |
| `Mapped[str]` | 声明映射属性的 Python 类型 |
| `mapped_column(String(255))` | 配置数据库列及其类型 |
| `Book` / `Book(...)` | 模型类 / 创建该类的实例 |

注意：作者保存字符串，因此本例是 `author: Mapped[str]`，不能把 `String(255)` 的作者列误记为 `Mapped[int]`。

#### ORM-建表

根据模型元数据创建尚不存在的表，避免手写每张表的建表 SQL。

```python
async with async_engine.begin() as conn:
    await conn.run_sync(Base.metadata.create_all)
```

- `Base.metadata` 保存已定义模型的表结构信息。
- `begin()` 提供带事务上下文的连接；`run_sync()` 适配同步风格的 `create_all` 接口，不是把任意同步阻塞代码变成异步。
- 传入 `Base.metadata.create_all` 本身，不在这里加 `()` 提前调用。
- MySQL 数据库须事先存在；`create_all()` 不会自动更新已存在表的结构，不能替代数据库迁移。
- 完整示例用 `asyncio.run(create_table())` 单独建表，不依赖尚未展开的 FastAPI 生命周期配置。

#### SQLAlchemy ORM 字段约束

类型注解描述 Python 属性，列约束决定数据库允许保存什么数据。

| 配置 | 作用与边界 |
| --- | --- |
| `primary_key=True` | 主键，唯一标识记录，不能为 NULL |
| `nullable=False` / `nullable=True` | 数据库列不允许 / 允许 NULL |
| `unique=True` | 数据库唯一约束，非空重复值会冲突，不会自动覆盖旧记录 |
| `Mapped[int]` | 通常推断非空整数列 |
| `Mapped[int \| None]` | 未显式覆盖时，通常推断可空整数列 |
| `mapped_column(nullable=...)` | 显式指定可空性，优先于从类型注解推断 |

SQLAlchemy 可从 `Mapped` 推断常见列类型；显式指定 SQL 类型时，也要保持 Python 类型与实际含义一致。

#### 时间默认值与更新时间

使用数据库时间表达式填充时间，避免每次新增和更新都手动赋值。

```python
create_time: Mapped[datetime] = mapped_column(DateTime, default=func.now())
update_time: Mapped[datetime] = mapped_column(
    DateTime, default=func.now(), onupdate=func.now()
)
```

- `func.now()` 构造数据库当前时间的 SQL 表达式。
- `default=func.now()`：由 SQLAlchemy 在 INSERT 未提供该列值时使用该表达式，**不等于把 DEFAULT 写进表结构**。
- `server_default=func.now()` 才用于声明数据库表结构中的默认表达式；更改模型后，旧表也不会被 `create_all()` 自动修改。
- `onupdate=func.now()`：SQLAlchemy 发出 UPDATE 且未显式提供该列值时使用的表达式，不等于数据库自动更新时间触发器。

#### 建表总结

创建引擎 → 定义 `Base` 与 `Book` → 收集模型元数据 → 使用连接执行 `create_all`。

引擎负责连接能力，模型负责映射，建表函数负责执行结构创建；三者不是同一个对象。

### ORM-数据处理

#### SQLAlchemy ORM 数据插入

新建 Python 对象后，需要先交给会话管理，再执行插入并提交。

```python
db.add(book_obj)
await db.commit()  # 提交前会执行必要的 flush
```

| 操作 | 作用 | 是否提交事务 |
| --- | --- | --- |
| `db.add(book_obj)` | 将新对象加入会话，等待插入 | 否 |
| `db.add_all([book_a, book_b])` | 将多个对象加入会话 | 否 |
| `await db.flush()` | 将待处理变更同步到数据库，执行相应 SQL | 否 |
| `await db.commit()` | 必要时先 flush，再提交当前事务 | 是 |
| `await db.rollback()` | 撤销当前事务尚未提交的修改 | 否 |

对于本例新建对象，`add()` 本身不执行 INSERT；常见写法是 `add() → commit()`，不必每次显式调用 `flush()`。在后续查询等场景中，也可能发生自动 flush。

#### SQLAlchemy flush() 与自增主键

需要在提交前取得新记录主键，例如继续创建关联记录时，可以显式 flush。

```python
# 前提：新建 book_obj 时未指定 id，使用数据库自增主键
db.add(book_obj)
await db.flush()
new_id = book_obj.id
```

- INSERT 后，数据库生成的主键通常会回填到 ORM 对象。
- 得到 `id` 不等于已经提交；当前事务仍可以回滚。
- MySQL 已分配的自增 ID 不保证回收，所以 ID 不一定连续。
- 开头新增路由沿用视频中请求提供 `id` 的方式；如改用自增 ID，应同时调整请求模型与对象创建代码，不能只删一处。

### 数据库事务

#### 数据库事务的原子性（Atomicity）

同一事务中的多条写入应作为一个整体提交；发生错误后回滚当前事务，撤销其中尚未提交的修改。

```python
# book_a、book_b 是两个新建的 Book 对象
db.add_all([book_a, book_b])
await db.commit()
```

提交可能先执行多条 INSERT；若后面的 INSERT 失败，需要回滚，不能把前面已执行但未提交的 INSERT 当作已持久化。完整示例中，路由异常会传回 `get_db` 执行回滚。

#### SQLAlchemy 事务边界

`commit()` 结束当前事务；后面的 `rollback()` 不会撤销先前已经提交的数据。

```python
db.add(book_a)
await db.commit()    # 事务 A 已提交
db.add(book_b)
await db.flush()     # 事务 B 已执行 INSERT，但未提交
await db.rollback()  # 仅撤销事务 B
```

最终 `book_a` 对应的记录保留，`book_b` 不保留。Session 默认启用 `autobegin`，后续需要数据库访问时可以自动开启新事务；会话生命周期与一次事务的边界并不相同。

#### SQLAlchemy ORM：唯一约束与事务回滚

唯一约束冲突属于数据库完整性错误，通常表现为 `IntegrityError`；它不是“覆盖原有记录”的操作。

```python
# 独立字段示例，不是向上方 Book 模型额外添加字段
username: Mapped[str] = mapped_column(String(255), unique=True)
```

同一事务的两个新对象若使用相同的唯一字段值，后续 flush / commit 可能失败。对 `Book` 而言，主键 `id` 重复也可能触发 `IntegrityError`。

```python
# 独立的事务处理片段：这里自己负责回滚，不与完整示例重复套用
try:
    db.add_all([book_a, book_b])
    await db.commit()
except IntegrityError:
    await db.rollback()
    raise
```

`rollback()` 撤销当前事务尚未提交的写入，不会删除事务开始前就已存在的冲突记录。flush 失败后，继续使用同一会话前也需要正确回滚。

### FastAPI 路由中使用 SQLAlchemy ORM

#### AsyncSession：异步数据库会话

Session 用于执行数据库操作、跟踪 ORM 对象和管理事务；不是数据库本身，也不等同于一条连接。

```python
async with AsyncSession(async_engine, expire_on_commit=False) as session:
    yield session
```

- `AsyncSession(...)` 是创建表达式；不同请求各自执行 `get_db` 时，会分别创建会话。
- `async_engine` 通常共享，但不能据此认为所有请求共用同一个 Session；也不要在并发任务间共享同一个 AsyncSession。
- `expire_on_commit=False` 避免提交后自动使已加载属性过期，便于异步代码读取它们；不表示会自动加载或刷新所有属性。

#### Depends 注入 Session（依赖注入）

路由声明需要数据库会话，FastAPI 调用依赖来准备这个对象，减少创建与清理逻辑的重复。

```python
db: AsyncSession = Depends(get_db)
```

- `db` 是路由参数名；`: AsyncSession` 是预期类型注解，本身不会创建会话。
- `Depends(get_db)` 指定提供方式，传入函数本身，不写 `get_db()`。
- 依赖中的 `session` 与路由中的 `db` 名字不同，但在同一次依赖调用中指向同一个对象。

#### get_db() 为什么使用 yield

`yield` 将会话提供给路由后暂停，让路由使用会话；依赖退出时再继续执行清理。

```python
try:
    yield session
except Exception:
    await session.rollback()
    raise
```

- 暂停在 `yield` 时，仍在外层 `async with` 内，尚未关闭会话。
- 路由传出的异常也可以在 `yield` 处重新抛入依赖，由 `except` 处理。
- `raise` 不加异常对象，表示继续抛出当前异常，不能回滚后悄悄吞掉错误。

#### AsyncSession 的生命周期与事务职责

本例选择：**写操作路由提交，依赖异常时回滚，外层上下文关闭会话**。

```text
请求 -> FastAPI 准备依赖 -> 创建 Session -> yield 提供给 db
     -> 执行路由：查询，或写入后 commit -> 返回响应
依赖清理阶段 -> 有异常时 rollback -> 退出 async with，关闭 Session
```

- 退出 `async with` 才会关闭会话，包括经由 `return` 或异常离开的情况；不需要再重复写 `finally: await session.close()`。
- 自动关闭不是自动提交；清理操作也可能失败，不能把 `finally` 理解为“清理一定成功”。
- 之前“`yield` 后统一 `commit`”是另一种事务安排，不应与本例的路由提交不加区分地叠加。
- `yield` 后清理的时机与 FastAPI 版本及依赖 scope 有关；当前默认 request scope 在响应发送后退出，不能一概记成“先清理、再发送响应”。本例将写入提交放在路由返回前。[官方说明](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/)

### ORM-数据库操作-查询

#### select(Book)：构造查询

描述准备查询的模型，尚未访问数据库。

```python
stmt = select(Book)
```

`Book` 是模型类，`Book(...)` 才创建实例。`stmt` 保存 SQLAlchemy 查询语句对象，不是查询结果，也不只是普通 SQL 字符串；反复构造语句不等于反复查询。

#### execute()：执行查询

把查询语句交给会话执行，等待数据库访问结果。

```python
result = await db.execute(stmt)
```

`db` 来自依赖，`stmt` 来自前面的构造步骤，`result` 是结果对象。本例使用异步会话，因此执行需要 `await`；后面的结果读取不代表再次发送同一条查询。

#### result.scalars()：提取 ORM 对象

从每条结果行中提取一项，默认是第一项，使业务代码可以直接处理选中的对象或字段值。

```python
book_result = result.scalars()
```

对于 `select(Book)`，行中这一项是完整的 `Book` 对象。`book_result` 是用于读取提取结果的 `ScalarResult`，不是列表，也不是“第一个图书对象”。

#### scalars() 提取的“第一项”是什么意思

第一项指结果行中的第一项，不是 ORM 对象的第一个属性，也不是只保留第一行。

| 查询写法 | 每行结构示意 | scalars() 默认提取 |
| --- | --- | --- |
| `select(Book)` | `(Book对象,)` | 每行的 Book 对象 |
| `select(Book.id, Book.book_name)` | `(1, "Python入门")` | 每行的 id |

`id`、`book_name` 等是 `Book` 对象内部的属性，不能与结果行中并列的项混为一谈。

#### result.scalars().all()：获取 ORM 对象列表

读取全部剩余的提取结果，形成可以遍历、索引和统计长度的列表。

```python
books = result.scalars().all()
# 另一种等价写法：book_result = result.scalars(); books = book_result.all()
# 两种写法二选一，不要对同一个 result 重复读取
```

- 对 `select(Book)`，`books` 是对象列表，`books[0]` 才是一个 Book 对象。
- 无匹配记录时得到 `[]`，不是 `None`；空列表不能直接读取 `books[0]`。
- 此处 `scalars()`、`all()` 不需要 `await`；`all()` 会消费并关闭当前结果，应复用保存下来的列表。
- “全部”是本次查询的剩余结果，不会忽略 `where`、`offset`、`limit`。

#### result.scalars().first()：取得第一个 ORM 对象

只需要当前结果中的第一个对象时使用；没有记录则返回 `None`。

```python
book = result.scalars().first()
```

有多条也只取第一条，不检查重复；访问 `book.book_name` 前要判断是否为 `None`。本方法会关闭结果，且**不会给已经执行的 SQL 自动添加 LIMIT 1**；需要数据库只返回一条时，应在查询语句中写 `limit(1)`。

#### scalar_one_or_none()：要求结果至多一条

用于业务上应当唯一的查询，既提取对象，又检查结果是否超过一条。

```python
book = result.scalar_one_or_none()
```

| 结果数量 | scalars().all() | scalars().first() | scalar_one_or_none() |
| --- | --- | --- | --- |
| 0 条 | `[]` | `None` | `None` |
| 1 条 | 一个对象的列表 | 一个对象 | 一个对象 |
| 多条 | 全部对象的列表 | 第一个对象 | 抛出 `MultipleResultsFound` |

这些是**分别读取新结果时的比较**，不是对同一个 `result` 连续调用。`scalar_one_or_none()` 不需要先调 `scalars()`，也不会自动添加唯一约束或返回 HTTP 404。

#### where()：为查询添加筛选条件

把条件放入查询语句，由数据库筛选，而不是先取得全部记录再在 Python 中筛选。

```python
stmt = select(Book).where(Book.id == book_id)
```

- `Book.id` 表示列；`book_id` 来自路径参数，例如 URL 中的 7。
- `==` 在这里构造 SQL 比较表达式，不是赋值；`where()` 本身不执行 SQL。
- 本例按主键相等查询，结果至多一条；不能把所有 `where` 查询都当作至多一条。

完整示例随后读取单个对象，并处理不存在的情况：

```python
book = result.scalar_one_or_none()
if book is None:
    raise HTTPException(status_code=404, detail="图书不存在")
```

`None` 不等于空列表；抛出异常后，不再执行后面的正常返回。上述判断只处理零条结果，不处理多条结果异常。

#### order_by()：指定查询结果的顺序

给查询加入 ORDER BY，明确列表的排列顺序，也为分页提供基础。

```python
stmt = select(Book).order_by(Book.id)
```

默认按整数 id 升序，例如 `2、5、9`。没有指定排序时不能依赖偶然返回的顺序；排序由数据库执行，`all()` 只保留结果顺序，不会修改 id。

#### desc()：指定降序排列

给排序表达式指定降序方向，例如数值从大到小。

```python
stmt = select(Book).order_by(Book.id.desc())
```

`Book.id` 指定列，`desc()` 指定方向；去掉 `.desc()` 则恢复默认升序。按 id 降序不等于保证按创建时间从新到旧。

#### limit()：限制查询返回的记录数量

控制本次查询最多返回多少条，而不是筛选某个 id。

```python
stmt = select(Book).order_by(Book.id.desc()).limit(2)
```

例如 id 为 `2、5、9`，本次得到 `9、5`。不足两条只返回实际记录；之后的 `all()` 不会取消这个限制。

#### offset()：跳过指定数量的记录

配合排序与 limit，指定从结果中的什么位置开始读取。

```python
stmt = select(Book).order_by(Book.id.desc()).offset(1).limit(2)
```

例如排序后是 `9、7、5、2`，跳过 `9`，得到 `7、5`。offset 是**记录条数**，不是 id；`offset(0)` 不跳过，超出范围时列表结果为 `[]`。

#### 使用 offset() 和 limit() 实现按页查询

将页码与每页数量转换成数据库查询的偏移量，避免列表接口一次返回过多数据。

```python
skip = (page - 1) * page_size
stmt = select(Book).order_by(Book.id).offset(skip).limit(page_size)
```

- `page` 从 1 开始，`page - 1` 是前面的页数，乘以每页数量得到跳过条数。
- 例如 `page=3`、`page_size=3`，需要跳过 6 条，不是从 id 为 6 的记录开始。
- 路由中的 `Query(1, ge=1)` 限制页码至少为 1；`Query(10, ge=1, le=50)` 限制每页数量为 1 到 50，默认 10。
- `page=0` 不满足校验，通常返回 422；最后一页可以不足一页，超出已有数据返回空列表。
- 本例按唯一主键排序，使同一数据状态下的顺序明确；并发增删下的分页一致性不由 offset 单独保证。

#### 将 ORM 对象组织为响应数据

从对象读取属性，明确接口返回哪些字段，避免把数据库存储结构与响应结构混为一谈。

```python
return [book_to_dict(book) for book in books]
```

`book_to_dict` 是开头定义的普通函数，只读取属性并返回字典，不会自己执行查询。上面的列表推导式相当于：

```python
data = []
for book in books:
    data.append(book_to_dict(book))
return data
```

`books` 中是 ORM 对象，`data` 中是字典；`return` 必须在循环外，否则只处理第一个对象。空列表不进入循环，最终仍返回 `[]`。

#### 条件查询：like、逻辑组合与 in_

在 `where` 中组合条件，仍然由数据库筛选；以下是替换 `stmt` 的不同写法，按需要选择。

```python
stmt = select(Book).where(Book.author.like("曹%"))
stmt = select(Book).where((Book.author.like("曹%")) | (Book.price > 100))
stmt = select(Book).where(Book.id.in_([1, 3, 5, 7]))
```

| 写法 | 含义 |
| --- | --- |
| `like("曹%")` | 以“曹”开头，`%` 匹配零个或多个字符 |
| `like("曹_")` | “曹”后恰好一个字符，`_` 匹配单个字符 |
| `条件A & 条件B` | 与，两个条件都满足 |
| `条件A \| 条件B` | 或，至少一个条件满足 |
| `~条件` | 对 SQL 条件取反 |
| `Book.id.in_(id_list)` | id 位于指定集合中 |

组合 SQL 表达式时用 `&`、`|`、`~`，并给比较条件加括号，避免运算优先级问题；不要直接用 Python 的 `and`、`or` 代替。

#### 聚合查询：count、avg、max、min、sum

让数据库计算统计值，此时通常读取数值，而不是 Book 对象。

```python
result = await db.execute(select(func.count(Book.id)))
count = result.scalar()
```

| 表达式 | 用途 |
| --- | --- |
| `func.count(Book.id)` | 统计非空 id 数量；主键非空，本例即记录数 |
| `func.avg(Book.price)` | 平均价格 |
| `func.max(Book.price)` / `func.min(Book.price)` | 最高 / 最低价格 |
| `func.sum(Book.price)` | 价格总和 |

`scalar()` 取第一行第一项。这里没有 GROUP BY，普通聚合通常返回一行；空表的 COUNT 为 0，AVG、MAX、MIN、SUM 通常为 NULL，对应 Python 的 `None`。

### ORM-数据库操作-新增

#### 模型类 Book 和 BookBase 的区别

请求模型定义输入契约，ORM 模型定义数据库映射；它们可以字段不同，不能只根据变量名判断类型。

| 对比 | BookBase | Book |
| --- | --- | --- |
| 所属工具 | Pydantic | SQLAlchemy |
| 继承 | `BaseModel` | `Base` |
| 作用 | 接收并校验请求数据 | 映射数据库表、参与 ORM 操作 |
| 字段示例 | `bookname: str` | `book_name: Mapped[str]` |
| 本例实例变量 | `book` | `book_obj` |
| 能否直接传给 db.add() | 不能 | 可以 |

本例 `BookBase.id` 没有默认值，新增请求必须提供 id；这不是所有新增接口都必须采取的设计。

#### 请求对象转换为 ORM 对象

把通过请求校验的数据复制到目标模型属性，处理两边字段名不同的情况。

```python
book_obj = Book(
    id=book.id,
    book_name=book.bookname,
    author=book.author,
    price=book.price,
    publisher=book.publisher,
)
```

`book_name=book.bookname` 的结构是：**目标属性名 = 来源对象.来源属性名**。左边匹配 ORM 属性，右边读取请求对象；若参数改名为 `payload`，只需写 `book_name=payload.bookname`，字段名不会跟着变量名一起改变。

#### 字典解包与字段名对应

函数调用中的 `**字典` 将字典键展开为关键字参数，不会自动重命名字段。

```python
data = {"author": "李四", "price": 88.0}
book_obj = Book(**data)  # 等价于 Book(author="李四", price=88.0)
```

这里只示范 Python 参数展开，缺少本例其他必填列，不能当作完整插入代码。

视频写法 `Book(**book.__dict__)` 在本例中不能直接照搬：请求对象使用 `bookname`，ORM 使用 `book_name`。`__dict__` 是对象内部属性字典，不等于 ORM 对象，也不应当作通用序列化接口；Pydantic 2 的 `model_dump()` 可导出字典，但同样不会自动解决字段名不一致。当前使用上方显式映射最直观。

#### db.add()：将 ORM 对象加入会话

让 Session 跟踪准备插入的新对象，而不是把任意 Python 数据直接写进数据库。

```python
db.add(book_obj)
```

判断依据是对象类型，不是变量名：字典和 `BookBase` 实例不能直接作为映射实例交给 `add()`。`AsyncSession.add()` 不需要 `await`，本身既不提交，也不等于已经执行 INSERT。

#### commit()：提交新增事务

在路由成功返回前完成写入提交，使新增结果持久化。

```python
await db.commit()
```

commit 会先执行必要的 flush，数据库约束错误可能在这里出现。开头代码把 `IntegrityError` 转成 HTTP 409，并把异常继续传给 `get_db` 执行回滚；不应把数据库异常吞掉后仍返回成功。

#### return book：决定新增接口响应

保存什么与返回什么是两件事，返回值由路由明确选择。

```python
return book
```

本例返回的是 `BookBase` 实例，不是 `book_obj`，也不是再次查询数据库。commit 不会改变 `book` 的类型；未在请求模型中定义的 `create_time`、`update_time` 不会因为保存成功就自动出现在这个返回值中。

### ORM-数据库操作-更新

#### 查询 get → 属性赋值 → commit

先按主键找到被会话管理的对象，再修改属性，提交时由 ORM 将变更同步到数据库。

```python
book = await db.get(Book, book_id)
if book is None:
    raise HTTPException(status_code=404, detail="图书不存在")
book.book_name = data.bookname
book.author = data.author
book.price = data.price
book.publisher = data.publisher
await db.commit()
```

- `db.get(Book, book_id)` 按主键读取，可能先命中会话中的对象，没有记录时返回 `None`。
- `book.book_name` 是实际 ORM 属性；`data.bookname` 是请求字段，不能误写成 `book.bookname`。
- 查询到的对象已由会话管理，通常不必再次 `add()`；属性赋值不是立即执行 UPDATE。
- 本例 `BookUpdate` 的四个字段都必填，对应 PUT 的完整字段更新示例，不是 PATCH 的部分更新。
- 完整代码使用 `expire_on_commit=False` 并显式组织响应，不据此保证所有数据库生成字段都已加载。

### ORM-数据库操作-删除

#### 查询 get → delete → commit

先确认记录存在，再标记删除并提交，避免把“不存在”误当作成功删除。

```python
book = await db.get(Book, book_id)
if book is None:
    raise HTTPException(status_code=404, detail="图书不存在")
await db.delete(book)
await db.commit()
```

`AsyncSession.delete()` 需要 `await`，与 `add()` 不同；它准备删除对象，后续 flush / commit 才执行相应 DELETE，最终是否持久化取决于事务是否成功提交。

### ORM 核心流程速查

| 场景 | 核心流程 |
| --- | --- |
| 建表 | 引擎 → 模型 → metadata → create_all |
| 查询列表 | select → execute → scalars().all() → 组织响应 |
| 查询单条 | where / get → 一个对象或 None → 必要时返回 404 |
| 新增 | 请求模型 → ORM 对象 → add → commit |
| 更新 | get → 属性赋值 → commit |
| 删除 | get → delete → commit |
| 异常 | 回滚当前未提交事务 → 继续抛出异常 → 清理会话 |

**始终区分：构造与执行、对象与列表、请求模型与 ORM 模型、flush 与 commit、事务边界与会话生命周期。**

### FastAPI项目-头条新闻

#### 模块化路由

模块化路由就是把每个业务功能的接口拆分到独立文件里，再统一挂载到主应用中。

优势：项目结构更清晰、项目更易维护

```python
from fastapi import APIRouter

# 创建APIRouter实例
# prefix 路由前缀(API 接口规范文档)
# tags 分组 标签
router = APIRouter(prefix="/api/news", tags=["News"])


@router.get("/categories")
async def get_categories():
    return {"message":"hello"}
```

注册路由:

在main.py中添加app.include_router()

```python
# 挂载路由(注册路由)
app.include_router(news.router)
```

从 news 模块取得 router 对象，将其中的接口注册进 app。它不会立即调用分类函数

#### 新闻模块核心功能:

##### 获取新闻分类-接口实现流程

```python
# 接口实现流程
# 1. 模块化路由 -> API 接口规范文档
# 2. 定义模型类 -> 数据库表（数据库设计文档）
# 3. 在 crud 文件夹里面创建文件，封装操作数据库的方法
# 4. 在路由处理函数里面调用 crud 封装好的方法，响应结果

@router.get("/categories")
async def get_categories(skip: int = 0, limit: int = 100):
    return {
        "code": 200,
        "message": "获取新闻分类成功",
        "data": "新闻分类列表"
    }
```

##### **获取新闻分类列表 - 定义模型类**

模型类规范：

➢ 基类，继承 DeclarativeBase

➢ 数据库表模型类，继承基类
　　★ 属性及类型参照数据库表定义

```python
class Base(DeclarativeBase):
    created_at :Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now(),
        comment="创建时间"
    )
    updated_at :Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now(),
        onupdate=datetime.now(),
        comment="更新时间"
    )

class Category(Base):
    __tablename__ = "news_category"
    # mapped_column()的参数primary_key:主键,autoincrement:自增,comment:描述
    id : Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True,comment="分类ID")
    name :Mapped[str] = mapped_column(String(50),unique=False,comment="分类名称")
    sort_order:Mapped[int] = mapped_column(Integer,default=0,comment="排序")

    def __repr__(self) -> str:
        return f"<Category(id={self.id} name={self.name}, sort_order={self.sort_order})>"
```

##### 在 crud 文件夹里面创建文件，封装操作数据库的方法

```python
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models.news import Category



async def get_categories(db:AsyncSession, skip: int = 0, limit: int = 100):
    stmt = select(Category).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()
```

##### 在路由处理函数里面调用 crud 封装好的方法，响应结果

```python
@router.get("/categories")
async def get_categories(skip: int = 0, limit: int = 100,db: AsyncSession = Depends(get_db)):
    # 先获取数据库里面新闻分类数据 -> 先定义模型类 -> 封装查询数据的方法
    categories = await news.get_categories(db, skip, limit)

    return {
        "code": 200,
        "message": "获取新闻分类成功",
        "data": categories
    }
```