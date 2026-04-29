import os
import csv
from matplotlib import lines

from cnsenti import Sentiment

def get_emotion_level(text):
     #     情感分析和情绪程度分析
     #     返回：字典结果和情绪等级文字
     senti = Sentiment()
     result = senti.sentiment_count(text)
     pos_rate = result['pos'] / result['words']  # 积极词比率
     neg_rate = result['neg'] / result['words']  # 消极词比率
     total_words = result['words']
     #
     # 情绪程度判断
     if pos_rate > 0 and neg_rate == 0:
         if pos_rate >= (1 / 4):
             level = '强正面情绪'
         elif pos_rate >= (1 / 8):
             level = '正面情绪'
         else:
             level = '轻微正面情绪'
     elif pos_rate == 0 and neg_rate > 0:
         if neg_rate >= (1 / 4):
             level = '强负面情绪'
         elif neg_rate >= (1 / 8):
             level = '负面情绪'
         else:
             level = '轻微负面情绪'
     elif pos_rate > 0 and neg_rate > 0:
         if pos_rate / neg_rate >= 2 or pos_rate / neg_rate <= 1 / 2:
             level = '情绪复杂'
     else:
         level = '中性情绪'

     return level, pos_rate, neg_rate, total_words


# if __name__ == '__main__':    #这里是仅单段文本情感识别的主函数
#      get_emotion_level
#      print('======中文评论情感分析工具（带有情绪程度分级）======')
#      text = input('请输入要分析的句子：')
#      level, pos_num, neg_num, total_words = get_emotion_level(text)
#      print('\n===分析结果===')
#      print('积极词比例：', pos_num)
#      print('消极词比例：', neg_num)
#      print('总词数：', total_words)
#      print('情绪程度判定：', level)




def batch_analyze_from_txt(txt_path: str, csv_save_path: str = 'result.csv') -> None:
    #批量读取txt文件中的文本，逐行分析情绪并保存到csv
    #txt_path: 待分析文本的txt文件路径（一行一条评论）
    #csv_save_path: 结果保存的csv文件路径
#获取桌面路径
    desktop = os.path.join(os.path.expanduser('~'), 'Desktop')
    csv_save_path = os.path.join(desktop, csv_save_path)
# 读取txt文件
    with open(txt_path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
       # levels = [] #情绪统计列表，为了画饼图
    #写入csv文件夹
        with open(csv_save_path, 'w', newline = '', encoding='utf-8-sig') as csvfile:
            writer = csv.writer(csvfile)
        #写表头
            writer.writerow(['文本', '情绪等级', '积极词占比', '消极词占比', '总词数'])
            for text in lines:
            #调用写好的情绪分析函数
                level, pos_rate, neg_rate, total_words = get_emotion_level(text)
            #写入一行数据
                writer.writerow([text, level, f'{pos_rate:.2f}', f'{neg_rate:.2f}', total_words])
               # levels.append(level) #收集情绪等级
            #draw_pie(levels)
    print(f"批量分析完成，结果已保存到{csv_save_path}")

from datetime import datetime
def write_log(text, level, pos_rate, neg_rate):  #使用日志记录
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_str = f"[{now}]  文本:{text}  |  情绪: {level}  |  积极率: {pos_rate}  |  消极率: {neg_rate}  \n"
#选择桌面路径把文件保存到桌面上
    desktop = os.path.join(os.path.expanduser('~'), 'Desktop')
    log_save_path = os.path.join(desktop, 'analysis_log.txt')
    with open(log_save_path, 'a', encoding='utf-8-sig') as f:
        f.write(log_str)
    print('完成日志记录')


def single_sentiment_analysis() -> None:
    #单句分析交互函数
    print('======单句情感分析======')
    text = input('请输入要分析的句子：')
    level, pos_rate, neg_rate, total_words = get_emotion_level(text)
    print('\n===分析结果===')
    print(f'文本:{text}')
    print(f'情绪等级:{level}')
    print(f'积极词占比:{pos_rate:.2%}')
    print(f'消极词占比:{neg_rate:.2%}')
    print(f'总词数：:{total_words}')
    write_log(text, level, pos_rate, neg_rate)


def main():
    #命令行交互主菜单
    print("======中文情感分析工具======")
    print("1，单句情感分析")
    print("2，批量分析TXT文件并导出CSV")
    print("0，退出程序")

    while True:
        choice = input('请选择功能（1/2/0）:').strip()
        if choice == '1':
            single_sentiment_analysis()
        elif choice == '0':
            print("程序退出")
            break
        elif choice == '2':
            txt_path = input("请输入待分析TXT文件的路径（如comment.txt）：").strip()
            csv_path = input("请输入结果保存的CSV文件路径（默认result.csv）:").strip()
            if not csv_path or not os.path.exists(csv_path):
                csv_path = 'result.csv'
            batch_analyze_from_txt(txt_path, csv_path)
        else:
            print("请输入正确的数字")

if __name__ == '__main__':
    main()








