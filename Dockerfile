# 주방: Python 3.12가 깔린 가벼운 리눅스
FROM python:3.12-slim
WORKDIR /app
# 한글 설정을 상자에 박아 둔다
ENV PYTHONUTF8=1
# 재료: 목록부터 넣고 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# 재료: 나머지(main.py, CSV)
COPY . .
# 조리법: 상자가 열리면 서버를 켠다
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
