import time
import EKCrawler
clawer = EKCrawler.Crawler()



    
def search_for_TheSecondClsaaroom():
    clawer.click_element(clawer.BUTTONSETTING["小程序图标"])
    clawer.click_element(clawer.BUTTONSETTING["第二课堂图标"])
    clawer.click_element(clawer.BUTTONSETTING["第二课堂内部图标"])

# 主要操作函数 找出所有可点击项并依次操作抢课
def search_for_Projects():
    clawer.WaitUntilPNGExists(clawer.BUTTONSETTING["项目"],timeout=1.0)
    que = clawer.find_all_elements(clawer.BUTTONSETTING["项目"])
    if len(que): # 访问队列不为空 有可点击项
        for pos_of_item in que:
            clawer.click_position(pos_of_item, delay=0.2)
            checkPNGsList = [clawer.TIPS["已经报名"],clawer.BUTTONSETTING["报名"]]
            index = clawer.WaitUntilPNGsExists(checkPNGsList)
            if index == 0:
                clawer.click_element(clawer.BUTTONSETTING["返回"])
                time.sleep(0.2)
            else:
                clawer.click_element(clawer.BUTTONSETTING["报名"]) # 点击进入报名页面
                checkAfterBaoMingList = [clawer.TIPS["人数已满"],clawer.TIPS["条件不符"]]
                index2 = clawer.WaitUntilPNGsExists(checkAfterBaoMingList)
                if index2 == None: # 报名成功
                    TIP = clawer.TIPS["已经报名"]
                    clawer.WaitUntilPNGExists(TIP) # 显示报名成功的界面
                    clawer.click_element(clawer.BUTTONSETTING["返回"])
                else: # 报名失败
                    if index2 == 0:# 容量已满
                        clawer.click_element(clawer.BUTTONSETTING["确定"])
                        clawer.click_element(clawer.BUTTONSETTING["返回"])
                    else:# 情况不符提示
                        clawer.click_element(clawer.BUTTONSETTING["确定"])
                        clawer.click_element(clawer.BUTTONSETTING["返回"])
        return True
    else: # 访问队列为空 无可点击项
        return False

import cv2
import numpy as np
import pyautogui as ATgui

# 单独识别退出按钮并点击 注意结构不一样，不能与点击目标整合！！！！！！
def exit_TheSecondClsaaroom():
    clawer.WaitUntilPNGExists(clawer.BUTTONSETTING["退出"],timeout=1.0)
    photo = ATgui.screenshot()
    screen = cv2.cvtColor(np.array(photo), cv2.COLOR_RGB2BGR)
    target = cv2.imread(clawer.BUTTONSETTING["退出"])
    h, w = target.shape[:2]
    _, _, _, max_loc = cv2.minMaxLoc(cv2.matchTemplate(screen, target, cv2.TM_CCOEFF_NORMED))
    target_pos_x = max_loc[0] + w*2 // 3 
    target_pos_y = max_loc[1] + h // 2
    clawer.click_position((target_pos_x, target_pos_y), delay=0.2)

def main():
    clawer.open_WeChat() # 打开微信
    time.sleep(0.1)
    search_for_TheSecondClsaaroom() # 查找第二课堂小程序
    time.sleep(0.1)

    clawer.click_element(clawer.BUTTONSETTING["理想信念"])
    search_for_Projects()
    time.sleep(0.2)
    clawer.click_element(clawer.BUTTONSETTING["科学素养"])
    search_for_Projects()
    time.sleep(0.2)
    clawer.click_element(clawer.BUTTONSETTING["社会贡献"])
    search_for_Projects()
    time.sleep(0.2)
    clawer.click_element(clawer.BUTTONSETTING["团队协作"])
    search_for_Projects()
    time.sleep(0.2)
    clawer.click_element(clawer.BUTTONSETTING["文化互鉴"])
    search_for_Projects()
    time.sleep(0.2)
    clawer.click_element(clawer.BUTTONSETTING["健康生活"])
    search_for_Projects()
    time.sleep(0.2)
    exit_TheSecondClsaaroom()
    time.sleep(1)

if __name__ == '__main__':
    while True:
        main()
        time.sleep(600) # 这里每十分钟巡查一次，注意，千万不能修改到极小时间，否则点击频率过高，涉嫌恶意爬取信息
        with open("log.txt", "a") as f:
            f.write(f"{time.ctime()} 重新开始\n")
            f.write(f"{time.ctime()} 当前时间：{time.ctime()}\n")