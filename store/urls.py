from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, CategoryListAPIView, CategoryDetailAPIView, SubCategoryListAPIView, SubCategoryDetailAPIView, ProductListAPIView, ProductDetailAPIView, ReviewViewSet, CartViewSet, CartItemViewSet, RegisterView, CustomLoginView, LogoutView)

router = routers.SimpleRouter()
router.register(r'user', UserProfileViewSet)
router.register(r'review', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('category/', CategoryListAPIView.as_view(), name='category-list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('sub_category/', SubCategoryListAPIView.as_view(), name='sub-category_list'),
    path('sub_category/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='sub-category_detail'),
    path('product/', ProductListAPIView.as_view(), name='product-list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('cart/', CartViewSet.as_view({'get': 'list', 'post': 'create'}), name='cart-list'),
    path('cart-items/', CartItemViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('cart-items/<int:pk>/', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'})),
]