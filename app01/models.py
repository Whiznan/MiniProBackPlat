from django.db import models

# Create your models here.
#### 开启广告页的表模型

class Welcome(models.Model):
    img = models.ImageField(upload_to='welcome', default='/welcome/slash.png')
    order = models.IntegerField()

    create_time = models.DateTimeField(auto_now=True)
    is_delete = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = '欢迎表'
    def __str__(self):
        return str(self.img)

##轮播图
class Banners(models.Model):
    img = models.ImageField(upload_to='banner', default='banner1.png', verbose_name='图片')
    order = models.IntegerField(verbose_name='顺序')

    create_time = models.DateTimeField(auto_now=True, verbose_name='创建时间')
    is_delete = models.BooleanField(default=False, verbose_name='是否删除')

    class Meta:
        verbose_name_plural = '轮播图'
    def __str__(self):
        return str(self.img)

class Notice(models.Model):
    title = models.CharField(verbose_name='公告标题', max_length=64)
    content = models.TextField(verbose_name='公告内容')
    create_time = models.DateTimeField(auto_now=True, verbose_name='创建时间')
    img = models.ImageField(upload_to='notice', default='notice.png', verbose_name='公告图片')

    class Meta:
        verbose_name_plural = '公告表'
    def __str__(self):
        return self.title


class Category(models.Model):
    name = models.CharField(max_length=32, verbose_name='分类名称')
    code = models.CharField(max_length=32, unique=True, verbose_name='标识码')
    order = models.IntegerField(default=0, verbose_name='排序')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name_plural = '分类表'
    def __str__(self):
        return self.name


class Post(models.Model):
    STATUS_CHOICES = (
        ('draft', '草稿'),
        ('review', '审核中'),
        ('published', '已发布'),
        ('rejected', '已拒绝'),
    )
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, verbose_name='发布者')
    title = models.CharField(max_length=128, verbose_name='标题')
    description = models.TextField(verbose_name='描述')
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, verbose_name='分类'
    )
    location = models.CharField(max_length=128, blank=True, verbose_name='位置信息')
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='draft', verbose_name='状态')
    view_count = models.IntegerField(default=0, verbose_name='浏览量')
    like_count = models.IntegerField(default=0, verbose_name='点赞量')
    share_count = models.IntegerField(default=0, verbose_name='分享量')
    favorite_count = models.IntegerField(default=0, verbose_name='收藏量')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='发布时间')
    update_time = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    is_delete = models.BooleanField(default=False, verbose_name='软删除')

    class Meta:
        verbose_name_plural = '发布表'
        ordering = ['-create_time']
    def __str__(self):
        return self.title


class PostImage(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='images', verbose_name='所属发布')
    image = models.ImageField(upload_to='posts/', verbose_name='图片文件')
    order = models.IntegerField(default=0, verbose_name='排序')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='上传时间')

    class Meta:
        verbose_name_plural = '发布图片表'
        ordering = ['order']
    def __str__(self):
        return f'{self.post.title} - 图片{self.order}'