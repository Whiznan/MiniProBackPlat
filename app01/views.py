from django.shortcuts import render

# Create your views here.
from .models import Welcome, Notice
from django.http import JsonResponse
def welcome(request):
    res=Welcome.objects.all().order_by('-order').first()
    img='http://127.0.0.1:8000/media/' + str(res.img)
    return JsonResponse({'code':100,'msg':'成功','result': img})

## 轮播图接口
from rest_framework.viewsets import GenericViewSet, ModelViewSet
from rest_framework.mixins import ListModelMixin
from rest_framework.pagination import PageNumberPagination
from .models import Banners,Notice, Post, Category
from .serializer import BannersSerializer, NoticeSerializer, PostListSerializer, PostDetailSerializer


class PostPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class BannerView(GenericViewSet, ListModelMixin):
    queryset = Banners.objects.filter(is_delete=False).order_by('order')[:4]
    serializer_class = BannersSerializer

    def list(self, request, *args, **kwargs):
        res=super().list(request, *args, **kwargs)
        notice=Notice.objects.all().order_by('create_time').first()
        serializer=NoticeSerializer(instance=notice)
        return JsonResponse({'code':100,'msg':'成功','banner': res.data,'notice':serializer.data})


class PostViewSet(ModelViewSet):
    queryset = Post.objects.filter(is_delete=False, status='published')
    pagination_class = PostPagination

    def get_serializer_class(self):
        if self.action == 'list':
            return PostListSerializer
        return PostDetailSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        category_code = self.request.query_params.get('category')
        if category_code:
            qs = qs.filter(category__code=category_code)
        return qs.select_related('category', 'user').prefetch_related('images')
