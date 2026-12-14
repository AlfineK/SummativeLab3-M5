from datetime import date, timedelta

from app import app
from config import db
from models import Post, User
from schemas import PostSchema, UserSchema


SEED_RECORDS = [
    (
        "wanjiku_mwangi",
        "wanjiku.mwangi@example.com",
        "Nairobi commute win",
        "Caught the express matatu before the traffic built up. Made it to the office with time for coffee for once.",
    ),
    (
        "brian_otieno",
        "brian.otieno@example.com",
        "Weekend plans in Mombasa",
        "Finally booked a long weekend by the coast. If you have a favourite spot for fresh seafood in Nyali, send recommendations.",
    ),
    (
        "aisha_hassan",
        "aisha.hassan@example.com",
        "Small business, big progress",
        "My online shop shipped its 100th order today. Grateful to everyone who shared a post or placed an order this month.",
    ),
    (
        "kamau_kimani",
        "kamau.kimani@example.com",
        "Learning to build with AI",
        "Spent the evening testing a new AI coding assistant on a side project. Useful for getting unstuck, but reviewing every change still matters.",
    ),
    (
        "faith_njeri",
        "faith.njeri@example.com",
        "A quieter Sunday",
        "Put my phone on silent, made some tea, and got through a few chapters of the book I have been carrying around all month.",
    ),
    (
        "otieno_odhiambo",
        "otieno.odhiambo@example.com",
        "Match day",
        "Watching the match with friends tonight. The group chat has already started arguing about the lineup.",
    ),
    (
        "grace_chebet",
        "grace.chebet@example.com",
        "Rainy-day reminder",
        "The afternoon rain caught me without an umbrella again. Leaving one by the door tonight so tomorrow-me has a better chance.",
    ),
    (
        "kevin_mutua",
        "kevin.mutua@example.com",
        "Remote work reset",
        "Moved my desk closer to the window and started taking a proper lunch break. Small changes, noticeably better workdays.",
    ),
    (
        "miriam_wambui",
        "miriam.wambui@example.com",
        "Market day",
        "Picked up fresh fruit and vegetables at the market this morning. Meal prep is done, so weekday dinners should be much less chaotic.",
    ),
    (
        "daniel_kiptoo",
        "daniel.kiptoo@example.com",
        "First 5K in months",
        "Back on the running trail after a long break. Took it easy, finished the 5K, and already feel glad I showed up.",
    ),
]


def seed_database():
    """Replace seeded application data with 10 users and 10 posts."""
    Post.query.delete(synchronize_session=False)
    User.query.delete(synchronize_session=False)

    users = []
    user_schema = UserSchema()

    for username, email, _, _ in SEED_RECORDS:
        seed_data = user_schema.load(
            {
                "username": username,
                "email": email,
                "password": "Password123",
            }
        )
        user = User(
            username=seed_data["username"],
            email=seed_data["email"],
        )
        user.password_hash = seed_data["password"]
        users.append(user)

    db.session.add_all(users)
    db.session.flush()

    post_schema = PostSchema()
    posts = []

    for number, (user, (_, _, title, content)) in enumerate(
        zip(users, SEED_RECORDS), start=1
    ):
        seed_data = post_schema.load(
            {
                "title": title,
                "content": content,
            }
        )
        posts.append(
            Post(
                title=seed_data["title"],
                content=seed_data["content"],
                created_at=date.today() - timedelta(days=number - 1),
                user_id=user.id,
            )
        )

    db.session.add_all(posts)
    db.session.commit()

    return len(users), len(posts)


if __name__ == "__main__":
    with app.app_context():
        user_count, post_count = seed_database()
        print(f"Seeded {user_count} users and {post_count} posts.")
