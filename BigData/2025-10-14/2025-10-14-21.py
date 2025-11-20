import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['font.size']=12
#折線圖
def lineChart(x,s):
    plt.xlabel('城市名稱')
    plt.ylabel('民調原分比')
    plt.title('各種城市喜好度比較')
    plt.plot(x, s, marker='.')  #marker:標記點
#長條圖
def barChart(x,s):
    plt.xlabel('城市名稱')
    plt.ylabel('民調原分比')
    plt.title('各種城市喜好度比較')
    plt.bar(x, s)
#橫條圖
def barhChart(s,x):
    plt.barh(x, s)
#圓餅圖
def pieChart(s,x): 
    plt.pie(s,labels=x, autopct='%.2f%%') #autopct:顯示百分比
if __name__=="__main__":
#要繪圖的數據
    x = ['第一季', '第二季', '第三季', '第四季']
    s = [13.2, 20.1, 11.9, 14.2]
    #定義子圖
    plt.figure(1, figsize=(8, 6),clear=True) # figsize:圖表大小
    plt.subplots_adjust(left=0.1, right=0.95) # 調整子圖間距
    plt.subplot(2,2,1) # 2行2列的第1個子圖
    pieChart(s,x) # 繪製圓餅圖  
    x = ['程式設計概論', '多媒體概論', '計算機概論', '網路概論']
    s = [3560, 4000, 4356, 1800]
    plt.subplot(2,2,2)   # 2行2列的第2個子圖
    barhChart(s,x)     # 繪製橫條圖
    x = ['新北市', '台北市', '高雄市', '台南市','桃園市','台中市']
    s = [0.2, 0.3, 0.15, 0.23,0.19, 0.27]
    plt.subplot(2,2,3)  # 2行2列的第3個子圖
    lineChart(x,s)  # 繪製折線圖 plot:折線圖
    plt.subplot(2,2,4)
    barChart(x,s) # 繪製長條圖
    plt.show()