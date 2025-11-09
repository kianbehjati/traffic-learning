from django.test import TestCase,Client
from .models import Article

# Create your tests here.
class ArticleTestCase(TestCase):
    def setUp(self):
        Article.objects.create(
            title="Test Article",
            image="test_image.jpg",
            views=0,
            content="This is a test article content."
        )
        
        Article.objects.create(
            title="Another Article",
            image="another_image.jpg",
            views=5,
            content="This is another test article content."
        )

    def test_article_creation(self):
        article1 = Article.objects.get(title="Test Article")
        self.assertEqual(article1.title, "Test Article")
        self.assertEqual(article1.views, 0)
        self.assertEqual(article1.content, "This is a test article content.")

        article2 = Article.objects.get(title="Another Article")
        self.assertEqual(article2.title, "Another Article")
        self.assertEqual(article2.views, 0) # views should be reset to 0 on creation
        self.assertEqual(article2.content, "This is another test article content.")

    def test_article_views(self):
        article = Article.objects.first()
        self.assertEqual(article.views, 0)
        c = Client()
        c.get(f'/article/{article.id}/')
        article.refresh_from_db()
        self.assertEqual(article.views, 1)
        c.get(f'/article/{article.id}/')
        article.refresh_from_db()
        self.assertEqual(article.views, 1) # Views should not increase on refresh