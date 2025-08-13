import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.font_manager as fm

# バックエンドを設定してグラフィカル表示を無効化
import matplotlib
matplotlib.use('Agg')

# 日本語フォントの設定（Windowsの場合）
try:
    plt.rcParams['font.family'] = 'MS Gothic'
except:
    # フォントが見つからない場合は英語表記にする
    plt.rcParams['font.family'] = 'DejaVu Sans'

# CSVファイルの読み込み
df = pd.read_csv('課題3.csv')

# データの確認
print("データの最初の5行:")
print(df.head())
print("\nデータの基本情報:")
print(df.info())
print("\n所属ごとの参加者数:")
print(df['所属'].value_counts())

# 1. 円グラフ：所属ごとの参加者数
plt.figure(figsize=(10, 8))
dept_counts = df['所属'].value_counts()
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']

plt.pie(dept_counts.values, 
        labels=dept_counts.index, 
        autopct='%1.1f%%',
        startangle=90,
        colors=colors,
        textprops={'fontsize': 12})

plt.title('所属ごとの参加者数の割合', fontsize=16, pad=20)
plt.axis('equal')  # 円を正円にする
plt.tight_layout()
plt.savefig('pie_chart.png', dpi=300, bbox_inches='tight')
plt.close()  # メモリを節約するためにfigureを閉じる

# 2. 棒グラフ：所属ごとの平均スコア
plt.figure(figsize=(12, 8))
avg_scores = df.groupby('所属')['スコア'].mean()

bars = plt.bar(avg_scores.index, avg_scores.values, 
               color=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99'],
               edgecolor='black', linewidth=1)

# 各棒の上に数値を表示
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{height:.1f}',
             ha='center', va='bottom', fontsize=12)

plt.xlabel('所属', fontsize=14)
plt.ylabel('平均スコア', fontsize=14)
plt.title('所属ごとの平均スコア', fontsize=16, pad=20)
plt.ylim(0, 100)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('bar_chart.png', dpi=300, bbox_inches='tight')
plt.close()  # メモリを節約するためにfigureを閉じる

# 3. ヒストグラム：スコアの分布
plt.figure(figsize=(12, 8))
plt.hist(df['スコア'], bins=10, color='skyblue', edgecolor='black', alpha=0.7)

plt.xlabel('スコア', fontsize=14)
plt.ylabel('人数', fontsize=14)
plt.title('参加者のスコア分布', fontsize=16, pad=20)
plt.grid(axis='y', alpha=0.3)

# 統計情報の表示
mean_score = df['スコア'].mean()
median_score = df['スコア'].median()
std_score = df['スコア'].std()

plt.axvline(mean_score, color='red', linestyle='--', linewidth=2, label=f'平均: {mean_score:.1f}')
plt.axvline(median_score, color='green', linestyle='--', linewidth=2, label=f'中央値: {median_score:.1f}')

plt.legend(fontsize=12)
plt.tight_layout()
plt.savefig('histogram.png', dpi=300, bbox_inches='tight')
plt.close()  # メモリを節約するためにfigureを閉じる

# データの詳細統計情報を表示
print("\n=== データの詳細統計情報 ===")
print(f"全体の参加者数: {len(df)}人")
print(f"平均スコア: {mean_score:.2f}")
print(f"中央値: {median_score:.2f}")
print(f"標準偏差: {std_score:.2f}")
print(f"最高スコア: {df['スコア'].max()}")
print(f"最低スコア: {df['スコア'].min()}")

print("\n=== 所属ごとの詳細統計 ===")
dept_stats = df.groupby('所属')['スコア'].agg(['count', 'mean', 'min', 'max', 'std'])
print(dept_stats.round(2))

print("\n画像ファイルが保存されました:")
print("- pie_chart.png (円グラフ)")
print("- bar_chart.png (棒グラフ)")
print("- histogram.png (ヒストグラム)")
