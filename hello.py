import sys
from datetime import datetime

print("=" * 50)
print("🎉 첫 Python 프로그램 실행 성공!")
print("=" * 50)
print(f"👤 개발자: BULTAN (채봉현)")
print(f"🐍 Python 버전: {sys.version.split()[0]}")
print(f"📁 실행 경로: {sys.executable}")
print(f"⏰ 실행 시각: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 50)

# 간단한 계산도 해봐요
numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
print(f"\n📊 {numbers}의 합 = {total}")
print(f"📊 {numbers}의 평균 = {total / len(numbers)}")

