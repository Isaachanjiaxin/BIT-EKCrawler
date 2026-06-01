import time
import uiautomation as auto
import pyautogui as ATgui
import cv2
import numpy as np
import ctypes
import pyperclip as pc

class Crawler():
    def __init__(self):
        self.BUTTONSETTING = {
        "微信":"./ICON/WeChat_icon.png",
        "小程序图标":"./ICON/xiaochengxu_icon.png",
        "第二课堂图标":"./ICON/target_FULL.png",
        "第二课堂内部图标":"./ICON/dierketang1.png",
        "确定":"./ICON/SurenceButton.png",
        "退出":"./ICON/exitButton.png",
        "返回":"./ICON/backButton.png",
        "报名":"./ICON/wybm.png",
        "理想信念":"./ICON/lxxn.png",
        "科学素养":"./ICON/kxsy.png",
        "社会贡献":"./ICON/shgx.png",
        "团队协作":"./ICON/tdxz.png",
        "文化互鉴":"./ICON/whhj.png",
        "健康生活":"./ICON/jksh.png",
        "项目":"./ICON/ProjectPositioner.png", # 可点击项专设书签 不要删除
        }
        self.TIPS = {
        "人数已满":"./TIP/AccommodationFullTip.png",
        "条件不符":"./TIP/SituationTip.png",
        "已经报名":"./TIP/AlreadyParticipateIn.png",
        }
    def FindOutFromScreen(self, target_img:str)->tuple[int,int]:
        """
        从屏幕中查找目标图片
        :param target_img: 目标图片
        :return: 目标图片的中心坐标
        """
        photo = ATgui.screenshot()
        screen = cv2.cvtColor(np.array(photo), cv2.COLOR_RGB2BGR)
        target = cv2.imread(target_img)
        h, w = target.shape[:2]
        _, _, _, max_loc = cv2.minMaxLoc(cv2.matchTemplate(screen, target, cv2.TM_CCOEFF_NORMED))
        target_pos_x = max_loc[0] + w // 2 
        target_pos_y = max_loc[1] + h // 2
        return target_pos_x, target_pos_y

    def FindIfPNGExists(self, PNG:str, threshold:float=0.85)->bool:
        """
        检查元素是否存在
        :param PNG: 元素图片
        :param threshold: 匹配阈值
        :return: 是否存在
        """
        photo = ATgui.screenshot()
        screen = cv2.cvtColor(np.array(photo), cv2.COLOR_RGB2BGR)
        target = cv2.imread(PNG)
        h, w = target.shape[:2]
        _, max_val, _, max_loc = cv2.minMaxLoc(cv2.matchTemplate(screen, target, cv2.TM_CCOEFF_NORMED))
        return max_val >= threshold

    # 等待元素存在,返回元素的中心坐标
    def WaitUntilPNGExists(self, PNG:str, timeout:float=2.0):
        """
        等待元素存在
        :param PNG: 元素图片
        :param timeout: 超时时间
        :return: 元素的中心坐标
        """
        counter = 0
        max_counter = timeout // 0.2
        while True:
            counter += 1
            if counter > max_counter:
                return None
            time.sleep(0.2)
            if self.FindIfPNGExists(PNG) == True:
                return self.FindOutFromScreen(PNG)

    # 等待一些元素之一存在,返回第一个找到的元素在列表中的下标
    def WaitUntilPNGsExists(self, PNGs:list[str], timeout:float=2.0):
        """
        等待一些元素之一存在
        :param PNGs: 元素图片列表
        :param timeout: 超时时间    
        :return: 元素在列表中的下标
        """
        counter = 0
        max_counter = timeout // 0.2
        while True:
            counter += 1
            if counter > max_counter:
                return None
            time.sleep(0.2)
            for i in range(len(PNGs)):
                if self.FindIfPNGExists(PNGs[i]) == True:
                    return i
    
    def find_all_elements(self, template_path, threshold=0.8):
        screen = cv2.cvtColor(np.array(ATgui.screenshot()), cv2.COLOR_RGB2GRAY)
        template = cv2.imread(template_path, 0) # 0 代表灰度读取
        if template is None: return [] # 防止模板路径错误导致崩溃
        h, w = template.shape
        res = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
        # 提取所有达标点的坐标和置信度
        loc = np.where(res >= threshold)
        if len(loc[0]) == 0: return [] # 【关键防御】如果没有找到任何点，直接返回空列表
        # 组装成 boxes 格式 (x, y, w, h)
        boxes = np.column_stack((loc[1], loc[0], np.full(len(loc[0]), w), np.full(len(loc[0]), h)))
        scores = res[res >= threshold]
        # 使用 NMS 算法去重
        indices = cv2.dnn.NMSBoxes(boxes.tolist(), scores.tolist(), threshold, 0.1)
        # 返回去重后的中心坐标
        return [(boxes[i][0] + w//2, boxes[i][1] + h//2) for i in indices.flatten()]
        
    def type_Chinese(self, text:str):
        pc.copy(text)
        ATgui.hotkey('ctrl', 'v')
        ATgui.press('enter')

    def click_position(self, pos:tuple, delay:float=0.1):
        ctypes.windll.user32.SetCursorPos(int(pos[0]), int(pos[1]))
        ATgui.click()
        time.sleep(delay)

    def click_element(self, PNG:str, delay:float=0.1):
        target_pos_x, target_pos_y = self.WaitUntilPNGExists(PNG)
        self.click_position((target_pos_x, target_pos_y), delay)

    def open_WeChat(self):
        time.sleep(0.5)
        wechat_window = auto.WindowControl(searchDepth=1, Name="微信")
        if wechat_window.Exists():
            wechat_window.SetActive()
            return True
        else:
            target_pos_x, target_pos_y = self.FindOutFromScreen(self.BUTTONSETTING["微信"])
            ctypes.windll.user32.SetCursorPos(target_pos_x, target_pos_y)
            ATgui.click()
            return True
