"""우리 카페 메뉴 API (완성판)

menu.csv를 읽어서 메뉴 목록과 메뉴 하나를 보여 주는 API입니다.
고장판과 달라진 점
  - CSV를 main.py와 같은 폴더에서 찾는다 (내 PC에만 있는 고정 경로를 쓰지 않음)
  - CSV를 UTF-8로 읽는다고 코드에 적어 둔다 (PYTHONUTF8 설정에 기대지 않음)
  - 서버가 켜질 때가 아니라 요청이 올 때 읽는다 (CSV를 고쳐도 다시 켤 필요 없음)
"""
import csv
from pathlib import Path

from babel.numbers import format_currency
from fastapi import FastAPI, HTTPException, Query

# main.py와 같은 폴더의 menu.csv
CSV_PATH = Path(__file__).parent / "menu.csv"

app = FastAPI(title="우리 카페 메뉴 API")


def load_menu():
    rows = []
    # utf-8-sig: 엑셀에서 'CSV UTF-8'로 저장한 파일도 깨지지 않게
    with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            try:
                row["id"] = int(row["id"])
                row["price"] = int(row["price"])
            except (ValueError, TypeError, KeyError):
                continue  # 번호나 가격이 비어 있는 행은 건너뛴다
            # 가격을 '₩3,000'처럼 보기 좋게
            row["price_text"] = format_currency(row["price"], "KRW", locale="ko_KR")
            rows.append(row)
    return rows


@app.get("/menu", summary="메뉴 목록 조회")
def get_menu(
    category: str | None = Query(None, description="종류 (예: coffee, tea, dessert)"),
    max_price: int = Query(100000, ge=0, le=100000, description="최대 가격"),
):
    rows = load_menu()
    if category:
        rows = [r for r in rows if r["category"] == category]
    rows = [r for r in rows if r["price"] <= max_price]
    return {"count": len(rows), "items": rows}


@app.get("/menu/{item_id}", summary="메뉴 하나 조회")
def get_item(item_id: int):
    for r in load_menu():
        if r["id"] == item_id:
            return r
    raise HTTPException(status_code=404, detail="해당 메뉴가 없습니다")
