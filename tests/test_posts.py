import unittest
from datetime import datetime

from app import create_app, db
from app.posts.models import Post


class PostsTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app("testing")
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()
        self.client = self.app.test_client()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_create_post(self):
        response = self.client.post(
            "/post/create",
            data={
                "title": "Test post",
                "content": "Some content",
                "enabled": "y",
                "publish_date": datetime.utcnow().strftime("%Y-%m-%dT%H:%M"),
                "category": "news",
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Post added successfully", response.data)
        self.assertEqual(Post.query.count(), 1)

    def test_list_posts(self):
        p = Post(title="Post A", content="AAA")
        db.session.add(p)
        db.session.commit()

        response = self.client.get("/post/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Post A", response.data)

    def test_detail_post(self):
        p = Post(title="Detail", content="Full text")
        db.session.add(p)
        db.session.commit()

        response = self.client.get(f"/post/{p.id}")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Detail", response.data)
        self.assertIn(b"Full text", response.data)

    def test_update_post(self):
        p = Post(title="Old", content="Old text")
        db.session.add(p)
        db.session.commit()

        response = self.client.post(
            f"/post/{p.id}/update",
            data={
                "title": "New",
                "content": "New text",
                "enabled": "y",
                "publish_date": datetime.utcnow().strftime("%Y-%m-%dT%H:%M"),
                "category": "tech",
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        updated = db.get_or_404(Post, p.id)
        self.assertEqual(updated.title, "New")
        self.assertEqual(updated.category, "tech")

    def test_delete_post(self):
        p = Post(title="Delete me", content="bye")
        db.session.add(p)
        db.session.commit()

        response = self.client.post(
            f"/post/{p.id}/delete",
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Post.query.count(), 0)


if __name__ == "__main__":
    unittest.main()
