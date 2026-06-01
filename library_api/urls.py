from rest_framework.routers import DefaultRouter
from .views import BookViewSet, BookByAuthorViewSet

router = DefaultRouter()

router.register(r'books', BookViewSet)
router.register(
    r'books-by-author',
    BookByAuthorViewSet,
    basename='books-by-author'
)

urlpatterns = router.urls