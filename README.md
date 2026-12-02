# 우리 카페 메뉴 API

카페 메뉴 CSV(menu.csv)를 읽어서 메뉴 목록과 메뉴 하나를 보여 주는 API입니다.

## 실행 방법 (Docker)

Docker Desktop을 켠 뒤, 터미널에서 세 줄을 차례로 입력합니다.

```
git clone https://github.com/Jamesyun-git/cafe-menu-api-fixed.git
docker build -t cafe-menu-api cafe-menu-api-fixed
docker run --rm -p 8000:8000 cafe-menu-api
```

둘째 줄의 마지막 `cafe-menu-api-fixed`는 clone으로 생긴 폴더 이름입니다. 받은 폴더를 VS Code로 열고 그 안의 터미널에서 실행한다면 `docker build -t cafe-menu-api .`처럼 점( . )으로 써도 됩니다.

브라우저에서 http://127.0.0.1:8000/docs 를 열고 GET /menu → Try it out → Execute를 누릅니다.
끌 때는 터미널에서 Ctrl+C를 누릅니다.

## Docker 없이 실행하기

```
pip install -r requirements.txt
python -m uvicorn main:app
```

macOS는 `python` 대신 `python3`, `pip` 대신 `pip3`일 수 있습니다.

## 주소

| 주소 | 하는 일 |
|---|---|
| GET /menu | 메뉴 목록. `category`(coffee, tea, dessert), `max_price`(0 ~ 100000)로 거를 수 있음 |
| GET /menu/{번호} | 메뉴 하나. 없는 번호면 404 |

## 데이터

- menu.csv: id, name, category, price, calories 다섯 열. UTF-8로 저장
- 직접 만든 예시 데이터이며 개인정보가 없습니다.

## 막혔을 때

- 접속이 안 되면: `docker run`에 `-p 8000:8000`을 붙였는지 확인합니다.
- port 충돌이 나면: 이미 8000번을 쓰는 서버를 끄거나 `-p 8001:8000`으로 실행하고 8001로 접속합니다.
- `docker` 명령을 찾을 수 없다고 나오면: Docker Desktop이 켜져 있는지 확인합니다.
