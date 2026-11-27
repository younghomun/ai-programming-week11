from pathlib import Path

import pandas as pd


def 정제(df):
	정제된_df = df.copy()

	# 점수가 비어 있는 행을 삭제한다.
	정제된_df = 정제된_df.dropna(subset=["점수"])
	print(len(정제된_df))

	# 모든 열의 값이 같은 중복 행을 삭제한다.
	정제된_df = 정제된_df.drop_duplicates()
	print(len(정제된_df))

	# 반과 과목의 앞뒤 공백을 제거한다.
	정제된_df["반"] = 정제된_df["반"].str.strip()
	정제된_df["과목"] = 정제된_df["과목"].str.strip()
	print(len(정제된_df))

	# 점수가 0 이상 100 이하인 행만 남긴다.
	정제된_df = 정제된_df[정제된_df["점수"].between(0, 100)]
	print(len(정제된_df))

	return 정제된_df


csv_경로 = Path(__file__).with_name("scores_2026.csv")
df = pd.read_csv(csv_경로)

print(df.shape)
print(df["점수"].isna().sum())
print(df.duplicated().sum())
print(df["반"].unique())
print(df["과목"].unique())
print(df["점수"].describe())

df = 정제(df)
print(sorted(df["반"].unique()))
print(sorted(df["과목"].unique()))

정제된_df = df.copy()
df = 정제된_df[정제된_df["과목"] == "수학"]
print(len(df))

print(정제된_df.groupby("반")["점수"].mean())
print(정제된_df.groupby(["과목", "반"])["점수"].mean())

반별_통계 = 정제된_df.groupby("반")["점수"].agg(
	["count", "mean", "median", "max"]
).rename(columns={
	"count": "개수",
	"mean": "평균",
	"median": "중앙값",
	"max": "최댓값",
}).round(2)
print(반별_통계)

