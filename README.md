<div align="center">

# 🔍 V LIVE 댓글 탐색기 (vlive-comment-explorer)
**Python · Selenium · BeautifulSoup4 · PyQt5 기반 V LIVE 영상 댓글 수집 · 검색 도구**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-1F2937?style=flat-square)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41CD52?style=flat-square&logo=qt&logoColor=white)

<p><strong>📅 <code>2019.02.19</code></strong></p>

</div>

---

## 📸 실행 화면

| URL 연결 초기 화면 | 댓글 수집 · 키워드 검색 (분할 뷰) |
| :---: | :---: |
| ![URL 연결 초기 화면](screenshots/main.png) | ![댓글 수집 · 키워드 검색](screenshots/search.png) |

---

## 📌 프로젝트 소개

특정 영상 페이지에 달린 수천~수만 건의 댓글을 자동으로 수집한 뒤, 원하는 키워드나 특정 작성자의 댓글만 빠르게 필터링해 텍스트 리포트로 추출하는 도구입니다. 콘솔 CLI 버전(`vlive_comment_explorer.py`)을 먼저 구현한 뒤, 진행률 표시바와 분할 리스트 UI를 갖춘 PyQt5 데스크톱 GUI 버전(`vlive_comment_explorer_gui.py`)으로 확장했습니다.

---

## 🛠 기술 스택

| 구분 | 기술 | 사용 목적 |
| :--- | :--- | :--- |
| **Language** | Python 3.x | 댓글 탐색, 문자열 필터링 및 리포트 파일 출력 |
| **Browser Automation** | Selenium (`ChromeOptions`, Headless) | 동적 댓글 더보기 버튼 반복 클릭 및 DOM 제어 |
| **HTML Parsing** | BeautifulSoup4 (`bs4`) | 닉네임 · 본문 · 이모티콘(스티커 URL) · 작성 시각 추출 |
| **GUI (v2)** | PyQt5 (`QListWidget`, `QProgressBar`) | 진행 상황 시각화, 전체/검색 댓글 분할 조회 및 리포트 버튼 UI |

---

## ⚙️ 작동 흐름

1. **Headless Chrome 수집 및 DOM 렌더링 최적화**
   - 영상 URL 접속 후 더보기 영역(`.u_cbox_paginate`)이 사라질 때까지 페이지네이션을 순회하며, 이미 로드된 댓글 `<li>` 노드를 `hide()` 처리해 브라우저 렌더링 부하를 줄입니다.
2. **HTML 파싱 및 전체 저장 (`chat_list.txt`)**
   - `BeautifulSoup4`로 댓글 데이터를 추출해 메모리 리스트로 유지하면서 `chat_list.txt`로 저장합니다.
3. **인메모리 탐색 및 유저별 리포트 추출**
   - 재크롤링 없이 메모리 내 데이터에서 **내용 검색 · 작성자 검색 · 유저별 리포트(`user report_<유저명>~YYYY-M-D-H-M.txt`)** 를 실행합니다.
   - v2 GUI에서는 좌측 전체 댓글 / 우측 검색 결과 `QListWidget`으로 결과를 즉시 비교할 수 있습니다.

---

## 💡 구현 포인트

- **렌더링 부하 완화**: 대량 댓글 로딩 시 이전 노드를 숨김 처리해 장시간 수집 중 브라우저 지연 완화
- **실측 성능 검증**: 실제 영상 기준 댓글 약 1,000건 약 1분, 약 10,000건 약 40~50분 소요 확인 (`설명서.txt` 안내)

---

## 📂 프로젝트 구조

```text
├── vlive_comment_explorer.py       # v1. 콘솔 CLI 버전
├── vlive_comment_explorer_gui.py   # v2. PyQt5 GUI 버전
├── fonts/                          # 메인 타이틀 폰트 (Jua-Regular.ttf)
├── screenshots/                    # 초기 화면 · 댓글 검색 결과 화면 캡처
├── 설명서.txt                       # 사용자 안내서 (UTF-8)
└── README.md
```

---

## 🚀 사용 방법

```bash
pip install selenium beautifulsoup4 PyQt5

# v1 CLI
python vlive_comment_explorer.py

# v2 GUI
python vlive_comment_explorer_gui.py
```

> 📌 **참고**: 대상 플랫폼(V LIVE) 서비스가 종료되어 현재는 아카이브 용도로 보관 중인 프로젝트입니다.
