# -*- coding: utf-8 -*-
__author__  = 'kimtfl03@naver.com'

from PyQt5 import QtCore, QtGui, QtWidgets
from selenium import webdriver
from bs4 import BeautifulSoup as bs
import sys, os
import time
from datetime import datetime
import urllib.request as req

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        self.is_start_connect = False

        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1000, 560)
        MainWindow.setWindowTitle(_translate("MainWindow", "V LIVE 댓글 탐색기 v1.0.1"))
        MainWindow.setMaximumSize(1000, 560)
        MainWindow.setStyleSheet("""
            QMainWindow, QWidget#centralwidget {
                background-color: #f6f8fa;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QLabel {
                color: #1e293b;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QLineEdit {
                background-color: #ffffff;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 0 10px;
                font-size: 10pt;
            }
            QPushButton {
                background-color: #ffffff;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                font-size: 9.5pt;
            }
            QPushButton:hover {
                background-color: #f1f5f9;
            }
            QListWidget {
                background-color: #ffffff;
                border: 1px solid #d0d7de;
                border-radius: 8px;
                padding: 6px;
                font-size: 10pt;
            }
            QListWidget::item {
                padding: 4px 6px;
            }
        """)

        self.driver = None

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.notice_label = QtWidgets.QLabel(self.centralwidget)
        self.notice_label.setGeometry(QtCore.QRect(600, 62, 340, 32))
        font = QtGui.QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.notice_label.setFont(font)
        self.notice_label.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.notice_label.setObjectName("notice_label")
        self.notice_label.setText(_translate("MainWindow", "NOTICE"))

        self.label5 = QtWidgets.QLabel(self.centralwidget)
        self.label5.setGeometry(QtCore.QRect(600, 102, 340, 276))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label5.setFont(font)
        self.label5.setStyleSheet("background-color: #ffffff; border: 1px solid #d8dee4; border-radius: 10px; padding: 18px; color: #334155;")
        self.label5.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label5.setObjectName("label5")
        self.label5.setWordWrap(True)
        self.label5.setTextInteractionFlags(QtCore.Qt.TextSelectableByMouse)

        self.notice_req = req
        self.notice_html =self.notice_req.urlopen('http://blog.daum.net/_blog/BlogTypeMain.do?blogid=0qXYs&admin=')
        self.notice_soup = bs(self.notice_html, 'html.parser')
        self.notice_string = self.notice_soup.select_one('#source_5 > div > div')

        if not self.notice_string == None:
            self.notice_string = self.notice_string.text.strip()
        else:
            self.notice_string = '...'
        self.notice_string=self.notice_string.split('\\n')
        self.notice_string='\n'.join(self.notice_string)
        self.label5.setText(_translate("MainWindow", self.notice_string))
        
        self.get_url = QtWidgets.QLineEdit(self.centralwidget)
        self.get_url.setGeometry(QtCore.QRect(122, 444, 696, 38))
        self.get_url.setObjectName("get_url")

        self.connect_btn = QtWidgets.QPushButton(self.centralwidget)
        self.connect_btn.setGeometry(QtCore.QRect(830, 444, 110, 38))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(True)
        self.connect_btn.setFont(font)
        self.connect_btn.setStyleSheet("background-color: #2563eb; color: #ffffff; border: 1px solid #1d4ed8; border-radius: 8px;")
        self.connect_btn.setObjectName("connect_btn")
        self.connect_btn.setText(_translate("MainWindow", "연 결"))
        self.connect_btn.clicked.connect(self.connect_btn_clicked)

        self.label6 = QtWidgets.QLabel(self.centralwidget)
        self.label6.setGeometry(QtCore.QRect(60, 444, 58, 38))
        font = QtGui.QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.label6.setFont(font)
        self.label6.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.label6.setObjectName("label6")
        self.label6.setText(_translate("MainWindow", "URL:"))

        self.progressBar = QtWidgets.QProgressBar(self.centralwidget)
        self.progressBar.setGeometry(QtCore.QRect(240, 414, 520, 18))
        self.progressBar.setMaximum(100)
        self.progressBar.setProperty("value", 0)
        self.progressBar.setObjectName("progressBar")
        self.progressBar.hide()

        self.start_state_label = QtWidgets.QLabel(self.centralwidget)
        self.start_state_label.setGeometry(QtCore.QRect(60, 392, 880, 26))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.start_state_label.setFont(font)
        self.start_state_label.setStyleSheet("color: #64748b;")
        self.start_state_label.setAlignment(QtCore.Qt.AlignCenter)
        self.start_state_label.setObjectName("start_state_label")
        self.start_state_label.setText(_translate("MainWindow", "연결할 V LIVE 영상 링크를 아래에 입력해 주세요"))

        self.start_main_img = QtWidgets.QLabel(self.centralwidget)
        self.start_main_img.setGeometry(QtCore.QRect(60, 102, 500, 276))
        self.start_main_img.setObjectName("start_main_img")
        self.start_main_img.hide()

        self.start_title_label = QtWidgets.QLabel(self.centralwidget)
        self.start_title_label.setGeometry(QtCore.QRect(60, 190, 500, 80))
        font_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Jua-Regular.ttf")
        title_family = "Malgun Gothic"
        if os.path.exists(font_path):
            font_id = QtGui.QFontDatabase.addApplicationFont(font_path)
            families = QtGui.QFontDatabase.applicationFontFamilies(font_id)
            if families:
                title_family = families[0]
        title_font = QtGui.QFont(title_family, 28)
        self.start_title_label.setFont(title_font)
        self.start_title_label.setAlignment(QtCore.Qt.AlignCenter)
        self.start_title_label.setStyleSheet("color: #1e293b;")
        self.start_title_label.setText(_translate("MainWindow", "V LIVE 댓글 탐색기"))

        self.url_helper = QtWidgets.QLabel(self.centralwidget)
        self.url_helper.setGeometry(QtCore.QRect(122, 488, 696, 21))
        self.url_helper.setStyleSheet("color: #64748b; font-size: 9pt;")
        self.url_helper.setAlignment(QtCore.Qt.AlignCenter)
        self.url_helper.setObjectName("url_helper")
        self.url_helper.setText(_translate("MainWindow", "↑ 댓글을 수집할 영상의 URL(링크)를 입력한 뒤 [연 결] 버튼을 누르세요."))


        self.label2 = QtWidgets.QLabel(self.centralwidget)
        self.label2.setGeometry(QtCore.QRect(230, 18, 120, 30))
        self.label2.setText(_translate("MainWindow", "채  팅"))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label2.setFont(font)
        self.label2.setAlignment(QtCore.Qt.AlignCenter)
        self.label2.setObjectName("label2")
        self.label2.hide()

        self.chat_list_wg = QtWidgets.QListWidget(self.centralwidget)
        self.chat_list_wg.setGeometry(QtCore.QRect(40, 56, 490, 404))
        self.chat_list_wg.setObjectName("chat_list_wg")
        font = QtGui.QFont()
        font.setPointSize(10)
        self.chat_list_wg.setFont(font)
        self.chat_list_wg.hide()

        self.search_chat_wg = QtWidgets.QListWidget(self.centralwidget)
        self.search_chat_wg.setGeometry(QtCore.QRect(550, 56, 410, 404))
        self.search_chat_wg.setObjectName("search_chat_wg")
        self.search_chat_wg.hide()

        self.label3 = QtWidgets.QLabel(self.centralwidget)
        self.label3.setGeometry(QtCore.QRect(670, 18, 170, 30))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label3.setFont(font)
        self.label3.setAlignment(QtCore.Qt.AlignCenter)
        self.label3.setObjectName("label3")
        self.label3.setText(_translate("MainWindow", "검 색 결 과"))
        self.label3.hide()

        self.make_txt_btn = QtWidgets.QPushButton(self.centralwidget)
        self.make_txt_btn.setGeometry(QtCore.QRect(410, 18, 120, 30))
        font = QtGui.QFont()
        font.setPointSize(9)
        self.make_txt_btn.setFont(font)
        self.make_txt_btn.setObjectName("make_txt_btn")
        self.make_txt_btn.setText(_translate("MainWindow", "txt 파일 만들기"))
        self.make_txt_btn.clicked.connect(self.make_user_list)
        self.make_txt_btn.hide()

        self.label1 = QtWidgets.QLabel(self.centralwidget)
        self.label1.setGeometry(QtCore.QRect(40, 20, 54, 26))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(True)
        self.label1.setFont(font)
        self.label1.setObjectName("label1")
        self.label1.setText(_translate("MainWindow", "state:"))
        self.label1.hide()

        self.state_label = QtWidgets.QLabel(self.centralwidget)
        self.state_label.setGeometry(QtCore.QRect(96, 20, 140, 26))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.state_label.setFont(font)
        self.state_label.setStyleSheet("color: #2563eb;")
        self.state_label.setObjectName("state_label")
        self.state_label.setText(_translate("MainWindow", "* * *"))
        self.state_label.hide()

        self.label4 = QtWidgets.QLabel(self.centralwidget)
        self.label4.setGeometry(QtCore.QRect(40, 478, 56, 32))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(True)
        self.label4.setFont(font)
        self.label4.setObjectName("label4")
        self.label4.setText(_translate("MainWindow", "검 색:"))
        self.label4.hide()

        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(102, 478, 594, 32))
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit.hide()

        self.search_obj_btn = QtWidgets.QPushButton(self.centralwidget)
        self.search_obj_btn.setGeometry(QtCore.QRect(708, 478, 78, 32))
        self.search_obj_btn.setStyleSheet("background-color: #2563eb; color: #ffffff; border: 1px solid #1d4ed8; border-radius: 6px; font-weight: bold;")
        self.search_obj_btn.setObjectName("search_obj_btn")
        self.search_obj_btn.setText(_translate("MainWindow", "댓글로"))
        self.search_obj_btn.clicked.connect(self.search_chat)
        self.search_obj_btn.hide()

        self.search_user_btn = QtWidgets.QPushButton(self.centralwidget)
        self.search_user_btn.setGeometry(QtCore.QRect(794, 478, 78, 32))
        self.search_user_btn.setObjectName("search_user_btn")
        self.search_user_btn.setText(_translate("MainWindow", "작성자로"))
        self.search_user_btn.clicked.connect(self.search_user)
        self.search_user_btn.hide()

        self.report_user_btn = QtWidgets.QPushButton(self.centralwidget)
        self.report_user_btn.setGeometry(QtCore.QRect(880, 478, 80, 32))
        self.report_user_btn.setObjectName("report_user_btn")
        self.report_user_btn.setText(_translate("MainWindow", "리포트 작성"))
        self.report_user_btn.clicked.connect(self.make_user_report)
        self.report_user_btn.hide()

        MainWindow.setCentralWidget(self.centralwidget)

        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1000, 21))
        self.menubar.setObjectName("menubar")
        self.MenuBar = QtWidgets.QMenu(self.menubar)
        self.MenuBar.setObjectName("MenuBar")
        self.MenuBar.setTitle(_translate("MainWindow", "MENU"))
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        app.aboutToQuit.connect(self.closeEvent)

        
#--------------------------------------------------------------------------------------------------------------------------

    def connect_btn_clicked(self):
        if not self.is_start_connect:
            self.is_start_connect = True
            self.video_url = self.get_url.text()

            options = webdriver.ChromeOptions()
            options.add_argument('-headless')
            options.add_argument('window-size=1920x1080')
            options.add_argument("--disable-gpu")
            options.add_argument('–no-sandbox')
            options.add_argument("--log-level=3")

            available_req = req
            available_html =available_req.urlopen('http://blog.daum.net/_blog/BlogTypeView.do?blogid=0qXYs&articleno=4&admin=')
            available_soup = bs(available_html, 'html.parser')
            
            state_string = available_soup.select_one('#source_4 > div > div')
            
            if not state_string == None:
                state_string = state_string.text.strip()
            else:
                self.start_state_label.setText('error...')
                time.sleep(1)
                MainWindow.close()

            if 'OK' in state_string:
                upload_state = 0
                self.nowtime = datetime.now()

                self.driver = webdriver.Chrome('chromedriver_win32/chromedriver.exe',options=options)
                self.driver.implicitly_wait(4)

                self.start_state_label.setText('사이트 연동중...')
                QtWidgets.QApplication.processEvents()
                self.driver.get(self.video_url)

                button_available = self.driver.find_element_by_css_selector('#cbox_module > div > div.u_cbox_content_wrap > div.u_cbox_paginate')

                self.start_state_label.setText('채팅 리스트 로딩중....')
                QtWidgets.QApplication.processEvents()

                next_botton = self.driver.find_element_by_xpath('//*[@id="cbox_module"]/div/div[4]/div[1]/a')
                self.chat_all_count = self.driver.find_element_by_xpath('//*[@id="cbox_module"]/div/div[1]/span').text
                self.chat_all_count = int(self.chat_all_count.replace(',', ''))
                self.progressBar.setMaximum(self.chat_all_count)

                self.progressBar.show()
                QtWidgets.QApplication.processEvents()
                
                while not button_available.get_attribute('style') == 'display: none;':
                    next_botton.click()
                    upload_state += 15
                    self.progressBar.setProperty("value", upload_state)
                    QtWidgets.QApplication.processEvents()
                    time.sleep(0.05)

                self.start_state_label.setText('채팅 리스트 다운중...')
                QtWidgets.QApplication.processEvents()

                html = self.driver.page_source
                soup = bs(html, 'html.parser')
                self.video_title = soup.select('#content > div.vlive_section > div > div.vlive_cont > div.vlive_area > div.vlive_info > strong')[0].text.strip()

                user_plus = soup.select('#cbox_module > div > div.u_cbox_content_wrap > ul > li.u_cbox_comment')
                self.user_list = []

                self.start_state_label.setText('채팅 가져오는중....')
                QtWidgets.QApplication.processEvents()
                count = 1
                for n in user_plus:
                    user_imformation = {}

                    detailed_soup = bs(str(n), 'html.parser')

                    user_name = detailed_soup.select_one('div.u_cbox_comment_box.u_cbox_type_profile > div > div.u_cbox_info > span.u_cbox_info_main > span > span > span > span')
                    user_imformation['name'] = user_name.text.strip()
                    
                    user_message = detailed_soup.select_one('div.u_cbox_comment_box.u_cbox_type_profile > div > div.u_cbox_text_wrap > span')
                    if not user_message == None:
                        user_imformation['message'] = user_message.text.strip()
                    else:
                        user_imformation['message'] = '없음'
                          
                    user_sticker = detailed_soup.select_one('div.u_cbox_comment_box.u_cbox_type_profile > div > div.u_cbox_text_wrap > span.u_cbox_sticker_wrap > a > img')
                    if not user_sticker == None:
                        user_imformation['sticker'] = user_sticker['src']
                    else:
                        user_imformation['sticker'] = '없음'
                    
                    user_time = detailed_soup.select_one('div.u_cbox_comment_box.u_cbox_type_profile > div > div.u_cbox_info_base > span.u_cbox_date')
                    user_imformation['time'] = user_time.text.strip()
                    user_imformation['detail_time'] = user_time['data-value'][:-5]

                    user_imformation['chat_count'] = str(count) 

                    self.user_list.append(user_imformation)
                    count += 1

                self.driver.quit()

                self.notice_label.hide()
                self.label5.hide()
                self.get_url.hide()
                self.connect_btn.hide()
                self.label6.hide()
                self.start_state_label.hide()
                self.start_main_img.hide()
                self.start_title_label.hide()
                self.url_helper.hide()
                self.progressBar.hide()

                self.label2.show()
                self.chat_list_wg.show()
                self.search_chat_wg.show()
                self.label3.show()
                self.make_txt_btn.show()
                self.label1.show()
                self.state_label.show()
                self.label4.show()
                self.lineEdit.show()
                self.search_obj_btn.show()
                self.search_user_btn.show()
                self.report_user_btn.show()

                self.chat_list_wg.addItem('Now: %s-%s-%s-%s-%s\n' % ( self.nowtime.year, self.nowtime.month, self.nowtime.day,self.nowtime.hour,self.nowtime.minute))
                self.chat_list_wg.addItem('제목:%s\n'%(self.video_title))
                self.chat_list_wg.addItem('채팅수:%s'%(str(self.chat_all_count)))
                for OL in self.user_list:
                    self.chat_list_wg.addItem('%s.닉네임:%s\n 챗내용:%s\n 이모티콘:%s\n 작성 시간:%s\n 자세한 작성 시각:%s'%(OL['chat_count'],OL['name'],OL['message'],OL['sticker'],OL['time'],OL['detail_time']))

            else:
                self.start_state_label.setText('금    지')

    def closeEvent(self):
        if not self.driver == None:
            self.driver.quit()

    def make_user_list(self):
        self.state_label.setText('텍스트 생성중')
        QtWidgets.QApplication.processEvents()
        with open("chat_list.txt", "w", encoding='UTF-8') as f:
            f.write('')
            f.write('Now: %s-%s-%s-%s-%s\n' % ( self.nowtime.year, self.nowtime.month, self.nowtime.day, self.nowtime.hour, self.nowtime.minute))
            f.write('제목:%s\n'%(self.video_title))
            f.write(str(self.chat_all_count)+'\n')
            for ul in self.user_list:
                f.write('\n-------------------------------------------------------------------------------------------------------\n')
                f.write('%s.닉네임:%s\n'%(ul['chat_count'],ul['name'])) 
                f.write('챗 내용:%s\n'%(ul['message']))
                f.write('이모티콘:%s\n'%(ul['sticker']))
                f.write('작성 시간:%s\n'%(ul['time']))
                f.write('자세한 작성 시각:%s'%(ul['detail_time']))
        self.state_label.setText('완료')

    def search_chat(self):
        self.search_chat_result = []
        user_chat_search = self.lineEdit.text()

        for UIL in self.user_list:
            if user_chat_search in UIL['message']:
                self.search_chat_result.append(UIL)

        self.lineEdit.clear()
        self.search_chat_wg.clear()
        for SCR in self.search_chat_result:
            self.search_chat_wg.addItem('%s.닉네임:%s\n 챗내용:%s\n 이모티콘:%s\n 작성 시간:%s\n 자세한 작성 시각:%s'%(SCR['chat_count'],SCR['name'],SCR['message'],SCR['sticker'],SCR['time'],SCR['detail_time']))

    def search_user(self):
        self.search_user_result = []
        user_user_search = self.lineEdit.text()

        for UIL in self.user_list:
            if user_user_search in UIL['name']:
                self.search_user_result.append(UIL)

        self.lineEdit.clear()
        self.search_chat_wg.clear()
        for SUR in self.search_user_result:
            self.search_chat_wg.addItem('%s.닉네임:%s\n 챗내용:%s\n 이모티콘:%s\n 작성 시간:%s\n 자세한 작성 시각:%s'%(SUR['chat_count'],SUR['name'],SUR['message'],SUR['sticker'],SUR['time'],SUR['detail_time']))

    def make_user_report(self):
        self.nowtime = datetime.now()

        specific_user_chat_list = []
        report_user_name = self.lineEdit.text()
        report_user_list = []

        self.lineEdit.clear()
        for SUCL in self.user_list:
            if report_user_name in SUCL['name']:
                if SUCL['name'] not in report_user_list:
                    report_user_list.append(SUCL['name'])

        self.state_label.setText('리포트 작성중')
        QtWidgets.QApplication.processEvents()
        
        for UN in report_user_list:
            user_chat_list = []
            with open('user report~%s-%s-%s-%s-%s.txt' % (str(self.nowtime.year), str(self.nowtime.month), str(self.nowtime.day),str(self.nowtime.hour),str(self.nowtime.minute)), "w", encoding='utf-8') as f:
                f.write('video title: %s\n' % (self.video_title))
                f.write('video URL: %s\n' % (self.video_url))
                f.write('user name: %s\n\n' % (UN))

                for UIL in self.user_list:
                    if UIL['name'] == UN:
                        user_chat_list.append(UIL)
                for UCL in user_chat_list:
                    f.write('/////////////////////////////////////////////////////////////////////////////////////////////////////////\n')
                    f.write('chat number: %s\n'% (UCL['chat_count']))
                    f.write('time: %s\n'% (UCL['detail_time']))
                    f.write('message: %s\n'% (UCL['message']))
                    f.write('sticker: %s\n'% (UCL['sticker']))
            self.state_label.setText('완료')

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
