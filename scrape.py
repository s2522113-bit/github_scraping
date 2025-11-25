import sqlite3
import time

# DB作成
conn = sqlite3.connect("repositories.db")
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS repositories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    language TEXT,
    stars INTEGER
)
""")
conn.commit()

# サンプルデータ（Googleリポジトリ取得の代わり）
sample_repos = [
    {"name": "perfetto", "language": "C++", "stars": "1234"},
    {"name": "orbax", "language": "Python", "stars": "567"},
    {"name": "angle", "language": "C++", "stars": "890"},
    {"name": "skia", "language": "C++", "stars": "2345"},
    {"name": "kotlin-fhirpath", "language": "Kotlin", "stars": "456"}
]

print("Saving sample repos to DB...")
for repo in sample_repos:
    print(f"📦 {repo['name']} | 💻 {repo['language']} | ⭐ {repo['stars']}")
    cur.execute(
        "INSERT INTO repositories (name, language, stars) VALUES (?, ?, ?)",
        (repo["name"], repo["language"], repo["stars"])
    )
    conn.commit()
    time.sleep(1)  # 課題ルール：リクエスト間隔

# DB確認
print("\n=== 保存したデータ確認 ===\n")
for row in cur.execute("SELECT * FROM repositories"):
    print(row)

conn.close()