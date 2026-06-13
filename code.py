import sqlite3

API_KEY = "sk-123456789"   # Hardcoded secret


async def fetch_user(user_id):

    conn = sqlite3.connect("users.db")

    # SQL Injection
    query = f"""
        SELECT *
        FROM users
        WHERE id={user_id}
    """

    cursor = conn.execute(query)

    users = []

    # Performance issue
    for user in cursor.fetchall():

        # N+1 query
        posts = conn.execute(
            f"SELECT * FROM posts WHERE user_id={user[0]}"
        )

        users.append({
            "user": user,
            "posts": posts.fetchall()
        })

    return users


def factorial(n):

    # Correctness bug
    ans = 1

    for i in range(n + 1):
        ans *= i

    return ans


def process():

    a = 10
    b = 20
    c = 30
    d = 40
    e = 50

    # Unused variables

    print("processing")

    print("processing")

    print("processing")

    print("processing")