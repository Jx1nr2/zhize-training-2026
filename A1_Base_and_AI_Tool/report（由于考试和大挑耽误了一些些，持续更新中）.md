# 心得体会  
## 网络环境、Ai开发工具、Linux与Git配置遇到的问题及解决办法 
### 1.网络环境的配置  
由于本人在很早之前就安装了Clash Verge并且购买了代理，因此忘记当时配置过程中遇到了哪些问题。。。  

对于Google账号的创建，当时遇到了+86电话号码无法正常使用的问题，后续在询问同学以及上网查找过程中了解到先注册谷歌邮箱再通过谷歌邮箱的方式注册谷歌账号会简单一些；最后通过更换电话卡以及不懈努力下也是成功用+86的手机号成功注册。。。  

关于大模型API Key，当时本人尝试使用的第一个agent是Hermes，需要外接API。当时使用的AIHubMix中转站进行接入，在接入过程中需要自行配置接口，但是一直配置不成功，后续通过接入Deepseek官方API，让Hermes自行解决了这个问题。

### 2.Linux配置  
遇到的问题：找不到VM官方网站的下载入口；Ubuntu版本过多，不知道下载哪一个；下载Ubuntu时下载速度较慢；下载完成后网络配置出现问题、Ubuntu终端访问GitHub时，HTTPS连接被重置。  

解决办法：通过询问AI找到了VM的下载入口以及所需要的Ubuntu版本；安装一个浏览器扩展提升下载速度；网络配置问题通过询问AI成功配置好了网络，并通过AI指示让Ubuntu通过VMware NAT连接 Windows的Clash代理端口，成功解决了问题。  
### 3.AI开发工具配置  
遇到的问题：下载codex时需要手机号，无法通过国内支付的方式充值plus会员  

解决办法：在抖音等平台寻求相关直播的帮助，成功验证了手机号码；在淘宝、咸鱼等购物平台寻找便宜稳定的代充平台，成果充值plus会员（当时寻找到的最低价格是118rmb，后续由于比较稳定一直在那个平台进行续订）  
### 4.Git配置  
这个也比较久远了。。。当时是暑假想做我们找新题目没有做完，在暑假就完成了配置，印象里好像也没出现什么问题，毕竟后续也没怎么使用。。。 

# 学习文档
## Git学习文档  
详情请见 [Git学习文档](Git学习笔记.pdf)  
## Linux学习文档
### 文件基本属性
**常用命令：**
1. chown (change owner) ： 修改所属用户与组。   
> - chown [–R] 所有者 文件名 *将“文件名”的所属用户改为“所有者”*   
> - chown [-R] 所有者:属组名 文件名 *将“文件名”的所属组改为“属组名”*      
2. chmod (change mode) ： 修改用户的权限。*9个属性，owner/group/others 三种身份各有自己的 read/write/execute 权限*  
> - 权限分数对照表：r(可读)：4; w(可写)：2; x(可执行)：1   
> - chmod [-R] xyz 文件或目录 *xyz 就是数字类型的权限属性，为 rwx 属性数值的相加*  
> - chmod u=rwx,g=rx,o=r 文件名  *ugo分别代表用户，组，其他*    
3. ll / ls –l : 显示一个文件的属性以及文件所属的用户和组    
4. chgrp [-R] 属组名 文件名    
> - -R：递归更改文件属组，就是在更改某个目录文件的属组时，如果加上 -R 的参数，那么该目录下的所有文件的属组都会更改。     
### 文件与目录管理
**处理目录常用命令：**  
1. ls(列出目录)  
> - -a ：全部的文件，连同隐藏文件( 开头为 . 的文件) 一起列出来  
> - -d ：仅列出目录本身，而不是列出目录内的文件数据   
> - -l ：长数据串列出，包含文件的属性与权限等等数据  
2. cd [相对路径或绝对路径] (切换目录)   
> - 绝对路径：由根目录 / 写起，例如： /usr/share/doc 这个目录。   
> - 相对路径：不是由 / 写起，例如由 /usr/share/doc 要到 /usr/share/man 底下时，可以写成： cd ../man   
3. pwd [-P] (显示目前所在的目录)  
> - -P ：显示出确实的路径，而非使用链接 (link) 路径。   
4. mkdir [-mp] 目录名称 (创建新目录)   
> - -m ：配置文件的权限  `eg:mkdir -m 711 test2`   
> - -p ：帮助你直接将所需要的目录(包含上一级目录)递归创建起来   `eg:mkdir -p test1/test2/test3/test4`    
5. rmdir [-p] 目录名称 (删除空的目录)   
> -p ：从该目录起，一次删除多级空目录   
6. cp [-adfilprsu] 来源档(source) 目标档(destination)(复制文件或目录)   
> - -a：相当于 -pdr 的意思   
> - -d：若来源档为链接档的属性(link file)，则复制链接档属性而非文件本身  
> - -i：若目标档(destination)已经存在时，在覆盖时会先询问动作的进行  
> - -p：连同文件的属性一起复制过去，而非使用默认属性  
> - -r：递归持续复制，用于目录的复制行为    
7. rm [-fir] 文件或目录(移除文件或目录)   
> - -f ：就是 force 的意思，忽略不存在的文件，不会出现警告信息  
> - -i ：互动模式，在删除前会询问使用者是否动作   
> - -r ：递归删除  
8. mv [-fiu] source destination(移动文件与目录，或修改名称)  
> - -f ：force 强制的意思，如果目标文件已经存在，不会询问而直接覆盖；  
> - -i ：若目标文件 (destination) 已经存在时，就会询问是否覆盖   
> - -u ：若目标文件已经存在，且 source 比较新，才会升级 (update)           
**文件内容查看常用命令：**     
1. cat [-AbEnTv] 由第一行开始显示文件内容    
2. tac 文件内容从最后一行开始显示   
3. nl [-bnw] 文件 显示行号   
4. more 一页一页翻动    
> 程序运行过程中可按的键   
>> - 空白键 (space)：代表向下翻一页；  
>> - Enter：代表向下翻『一行』；  
>> - /字串：代表在这个显示的内容当中，向下搜寻『字串』这个关键字；    
>> - :f：立刻显示出档名以及目前显示的行数；   
>> - q：代表立刻离开 more ，不再显示该文件内容。      
5. less 一页一页翻动   
> 可输入的命令   
>> - 空白键：向下翻动一页；    
>> - [pagedown]：向下翻动一页;    
>> - [pageup]：向上翻动一页；    
>> - /字串：向下搜寻『字串』的功能;     
>> - ?字串：向上搜寻『字串』的功能；     
>> - q：离开 less 这个程序；    
6. head [-n number] 文件: 取出文件前面几行   
> - -n ：后面接数字，代表显示几行的意思(默认显示10行)    
7. tail [-n number] 文件: 取出文件后面几行    
> - -n ：后面接数字，代表显示几行的意思    
### vi/vim的使用(vi/vim 文件名)        
1. 命令模式（Command Mode）   
> - i -- 切换到输入模式，在光标当前位置开始输入文本。       
> - a -- 进入插入模式，在光标下一个位置开始输入文本。   
> - o：在当前行的下方插入一个新行，并进入插入模式。  
> - O -- 在当前行的上方插入一个新行，并进入插入模式。   
> - : -- 切换到底线命令模式，以在最底一行输入命令(按ESC键可随时退出底线命令模式)       
> - :w -- 保存文件   
> - :q -- 退出 Vim 编辑器。   
> - :wq：保存文件并退出 Vim 编辑器。   
> - :q!：强制退出Vim编辑器，不保存修改。      
2. 输入模式: 命令模式下按下 i 就进入了输入模式，使用 Esc 键可以返回到普通模式   
### Linux apt 命令(提供了查找、安装、升级、删除某一个、一组甚至全部软件包的命令)   
### Shell    
1. shell脚本：用vi/vim创建后缀为.sh的文件，在文件中写代码   
- 运行方法1：作为可执行程序   
> *chmod +x ./test.sh  #使脚本具有执行权限*    
> *./test.sh  #执行脚本*   
- 运行方法2：作为解释器参数  
> */bin/sh test.sh*   
2. shell变量  
- 定义变量：有效变量定义要求和其他语言一致  
- 使用变量：使用一个定义过的变量，只要在变量名前面加美元符号即可   
> *eg:echo ${your_name}*  
- 只读变量：使用 **readonly** 命令可以将变量定义为只读变量，只读变量的值不能被改变   
> *eg:readonly myUrl*  
- 删除变量：使用 **unset** 命令可以删除变量。unset 命令不能删除只读变量  
- 变量类型
    - 字符串变量：使用单引号 ' 或双引号 " 来定义字符串   
    - 整数变量：使用 declare 或 typeset 命令来声明整数变量
> *eg:declare -i my_integer=42*    
3. Shell 字符串  
    1. 单引号 `str='this is a string'`  
        - 单引号里的任何字符都会原样输出，单引号字符串中的变量是无效的；  
        - 单引号字符串中不能出现单独一个的单引号（对单引号使用转义符后也不行），但可成对出现，作为字符串拼接使用。
    2. 双引号 `str="Hello, I know you are \"$your_name\"! \n"`   
        - 双引号里可以有变量  
        - 双引号里可以出现转义字符
    3. 拼接字符串(双引号拼接)：`greeting_1="hello, ${your_name} !"`   
    4. 获取字符串长度 `echo ${#string}`   
    5. 提取子字符串 `echo ${string:1:4} #第2个到第4个(包括第四个)`     
    6. 查找子字符串 ``echo `expr index "$string" io` #查找字符 i 或 o 的位置(哪个字母先出现就计算哪个)``     
4. Shell 数组   
    1. 定义数组 **数组名=(值1 值2 ... 值n)** 用括号来表示数组，数组元素用"空格"符号分割开。    
    2. 读取数组：**${数组名[下标]}** (使用 @ 符号可以获取数组中的所有元素)   
    3. 获取数组的长度：与获取字符串长度的方法相同 `length=${#array_name[@]}`   
    4. 关联数组 **declare -A array_name**(键值对)   
        - 初始化：`declare -A site=(["google"]="www.google.com" ["runoob"]="www.runoob.com" ["taobao"]="www.taobao.com")`   
        或  
            ```     
            <declare -A site>   
            <site["google"]="www.google.com">   
            <site["runoob"]="www.runoob.com">   
            <site["taobao"]="www.taobao.com"> 
            ```    
        - 访问：使用指定的键 `array_name["index"]`  
        - 获取数组中的所有元素：使用 @ 或 * 可以获取数组中的所有元素 `echo "数组的元素为: ${my_array[*]}"`   
        - 获取数组的所有键：在数组前加一个感叹号 ! `echo "数组的键为: ${!site[@]}"`   
5. Shell 注释  
    1. 以 # 开头的行   
    2. 多行注释使用Here文档 
    > : <<'COMMENT'   
    > 这是注释的部分。   
    > 可以有多行内容。   
    > COMMENT`   
    3. 使用：命令(: + 空格 + 单引号)   
    > : '   
    > 这是注释的部分。   
    > 可以有多行内容。   
    > '   
6. Shell 基本运算符  
    1. 算术运算符 用**expr**完成表达式求值操作  
        > - +-*/%= == != 等等  
        *eg*:\``expr $a (+,-,\*,/,%) $b`\`; \``a=$b`\`;\``[ $a ==(!=) $b ]`\`(条件表达式要放在方括号之间，并且要有空格：[$a==$b] 是错误的，必须写成 [ $a == $b ])(注意运算部分要用反引号**`**)  
    2. 关系运算符(只支持数字，不支持字符串)  
        - -eq:检测两个数是否相等，相等返回 true `[ $a -eq $b ]`  
        - -ne:检测两个数是否不相等，不相等返回 true `[ $a -ne $b ]`  
        - -gt:检测左边的数是否大于右边的，如果是，则返回 true `[ $a -gt $b ]`  
        - -lt:检测左边的数是否小于右边的，如果是，则返回 true `[ $a -lt $b ]`  
        - -ge:检测左边的数是否大于等于右边的，如果是，则返回 true `[ $a -ge $b ]`  
        - -le:检测左边的数是否小于等于右边的，如果是，则返回 true `[ $a -le $b ]`  
    3. 逻辑运算符  
        - &&/-a:逻辑的 AND `[[ $a -lt 100 && $b -gt 100 ]]`/`[ $a -lt 20 -a $b -gt 100 ]`  
        - ||/-o:逻辑的 OR `[[ $a -lt 100 || $b -gt 100 ]]`/`[ $a -lt 20 -o $b -gt 100 ]`   
        - !:非运算 `[ ! false ]`  
    4. 字符串运算符  
        - =:检测两个字符串是否相等，相等返回 true `[ $a = $b ]`  
        - !=:检测两个字符串是否不相等，不相等返回 true `[ $a != $b ]`  
        - -z:检测字符串长度是否为0，为0返回 true `[ -z $a ]`  
        - -n:检测字符串长度是否不为 0，不为 0 返回 true `[ -n "$a" ]`  
        - $:检测字符串是否不为空，不为空返回 true `[ $a ]`  
    5. 自增和自减操作符(++,--)  
        - let命令 `let num++`/`let num--`  
        - (( )) `((num++))`/`((num--))` (此外,(())可以进行算术比较, *eg:(( a > b ))*)    
7. echo命令: echo [选项] [字符串]  
    - 选项：-n 选项：不换行输出；-e 选项：启用转义字符解释(即引号里面可以正常使用转义字符)    
    - 变量输出：使用 $变量名，用双引号包裹  
8. printf命令  
    - 基本语法：printf "format" args `printf "%s" "hello"`(如果没有 arguments，那么 %s 用NULL代替，%d 用 0 代替)    
    - 格式说明符：%d,%f,%x(十六进制),%s,%.2f,%c,%%(百分号)  
    - 字段宽度：%10s(10字符宽,右对齐) %-10s(10字符宽，左对齐)(任何字符都会被显示在 10 个字符宽的字符内，如果不足则自动以空格填充，超过也会将内容全部显示出来)  
9. Shell流程控制  
    1. if：写成一行：`if [ $(ps -ef | grep -c "ssh") -gt 1 ]; then echo "true"; fi`    
    ```
    if condition
    then
        command1 
        command2
        ...
        commandN 
    fi   
    ```   
    2. if else  
    ```   
    if condition
    then
        command1 
        command2
        ...
        commandN
    else
        command
    fi  
    ```   
    3. if elif else  
    ```  
    if condition1
    then
        command1
    elif condition2 
    then 
        command2
    else
        commandN
    fi   
    ```  
    4. for循环：写成一行:`for var in item1 item2 ... itemN; do command1; command2… done;`  
    ```  
    for var in item1 item2 ... itemN
    do
        command1
        command2
        ...
        commandN
    done  
    ```  
    5. while循环  
    ```  
    while condition #不加condition时是无限循环  
    do
        command
    done  
    ```   
    6. until 循环(until 循环执行一系列命令直至条件为 true 时停止)  
    ```  
    until condition
    do
        command
    done  
    ```  
    7. case ... esac(与switch ... case 语句类似)  
    ```  
    case 值 in
    模式1)
        command1
        command2
        ...
        commandN
        ;; #表示 break
    模式2)
        command1
        command2
        ...
        commandN
        ;;
    esac  
    ```   
    8. break和continue(用法和其他语言一致)  
10. Shell函数  
    - 定义方法 ([]指可选)   
    ```  
    [ function ] funname [()] #可以为function funname() 也可以为funname()  
    {
        action;
        [return int;]
    }  
    ```   
    - 函数参数：通过 $n 的形式来获取参数的值(eg:$1表示第一个参数，$2表示第二个参数...)  
11. Shell输入输出重定向  
    1. 输出重定向  
    `command1 > file1 #执行command1然后将输出的内容存入file1(所有内容都会被替代)`  
    如果要将新内容添加在文件末尾，使用>>操作符  
    2. 输入重定向  
    `command1 < file1 #本来需要从键盘获取输入的命令会转移到文件读取内容`  
    3. dev/null文件：如果希望执行某个命令，但又不希望在屏幕上显示输出结果，那么可以将输出重定向到 /dev/null  
    `$ command > /dev/null`   

### 用uv创建Python虚拟环境  
1. 创建并进入项目文件夹  
```  
mkdir -p ~/python-study  
cd ~/python-study  
```   
2. 创建Python虚拟环境  
`uv venv --python 3.12`  
3. 激活环境   
`source .venv/bin/activate`  
4. 安装需要的软件包并运行代码  
`uv pip install opencv-python`  
使用完后退出：`deactivate`  
5. 以后打开新终端，只需要进入项目并重新激活，不需要重复创建  
```
cd ~/python-study
source .venv/bin/activate  
```  

