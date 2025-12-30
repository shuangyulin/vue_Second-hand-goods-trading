#coding:utf-8
__author__ = "ila"
from django.db import models

from .model import BaseModel

from datetime import datetime



class yonghu(BaseModel):
    __doc__ = u'''yonghu'''
    __tablename__ = 'yonghu'

    __loginUser__='zhanghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='zhanghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yonghuxingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户姓名',db_column='yonghuxingming')
    nianling=models.CharField ( max_length=255,null=False, unique=False, verbose_name='年龄',db_column='nianling')
    zhanghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='账号',db_column='zhanghao')
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码',db_column='mima')
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像',db_column='touxiang')
    mobile=models.CharField ( max_length=255, null=True,unique=True, verbose_name='手机号',db_column='mobile')
    money=models.FloatField   (  null=True, unique=False,default='0', verbose_name='余额',db_column='money')
    '''
    yonghuxingming=VARCHAR
    nianling=VARCHAR
    zhanghao=VARCHAR
    mima=VARCHAR
    touxiang=Text
    mobile=VARCHAR
    money=Float
    '''
    class Meta:
        db_table = 'yonghu'
        verbose_name = verbose_name_plural = '用户'
class yonghushangpin(BaseModel):
    __doc__ = u'''yonghushangpin'''
    __tablename__ = 'yonghushangpin'



    __authTables__={'zhanghao':'yonghu',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    wupinbianhao=models.CharField ( max_length=255, null=True,unique=True, verbose_name='物品编号',db_column='wupinbianhao')
    wupinmingcheng=models.CharField ( max_length=255, null=True,unique=True, verbose_name='物品名称',db_column='wupinmingcheng')
    wupintupian=models.TextField   (  null=True, unique=False, verbose_name='物品图片',db_column='wupintupian')
    shangpinleixing=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品类型',db_column='shangpinleixing')
    wupinmiaoshu=models.TextField   (  null=True, unique=False, verbose_name='物品描述',db_column='wupinmiaoshu')
    storeupNumber=models.IntegerField  (  null=True, unique=False, verbose_name='收藏数',db_column='storeup_number')
    jiage=models.FloatField   (  null=True, unique=False, verbose_name='价格',db_column='jiage')
    sfsh=models.CharField ( max_length=255, null=True, unique=False, verbose_name='是否审核',db_column='sfsh')
    shhf=models.TextField   (  null=True, unique=False, verbose_name='回复内容',db_column='shhf')
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号',db_column='zhanghao')
    yonghuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户姓名',db_column='yonghuxingming')
    fabushijian=models.DateTimeField  (  null=True, unique=False, verbose_name='发布时间',db_column='fabushijian')
    '''
    wupinbianhao=VARCHAR
    wupinmingcheng=VARCHAR
    wupintupian=Text
    shangpinleixing=VARCHAR
    wupinmiaoshu=Text
    storeupNumber=Integer
    jiage=Float
    sfsh=VARCHAR
    shhf=Text
    zhanghao=VARCHAR
    yonghuxingming=VARCHAR
    fabushijian=DateTime
    '''
    class Meta:
        db_table = 'yonghushangpin'
        verbose_name = verbose_name_plural = '用户商品'
class config(BaseModel):
    __doc__ = u'''config'''
    __tablename__ = 'config'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称',db_column='name')
    value=models.TextField   (  null=True, unique=False, verbose_name='值',db_column='value')
    url=models.TextField   (  null=True, unique=False, verbose_name='链接',db_column='url')
    '''
    name=VARCHAR
    value=Text
    url=Text
    '''
    class Meta:
        db_table = 'config'
        verbose_name = verbose_name_plural = '轮播图'
class menu(BaseModel):
    __doc__ = u'''menu'''
    __tablename__ = 'menu'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    menujson=models.TextField   ( null=False, unique=False, verbose_name='菜单',db_column='menujson')
    '''
    menujson=Text
    '''
    class Meta:
        db_table = 'menu'
        verbose_name = verbose_name_plural = '菜单'
class users(BaseModel):
    __doc__ = u'''users'''
    __tablename__ = 'users'



    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='username'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    username=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户名',db_column='username')
    password=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码',db_column='password')
    role=models.CharField ( max_length=255, null=True, unique=False,default='管理员', verbose_name='角色',db_column='role')
    '''
    username=VARCHAR
    password=VARCHAR
    role=VARCHAR
    '''
    class Meta:
        db_table = 'users'
        verbose_name = verbose_name_plural = '管理员'
class news(BaseModel):
    __doc__ = u'''news'''
    __tablename__ = 'news'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255,null=False, unique=False, verbose_name='标题',db_column='title')
    introduction=models.TextField   (  null=True, unique=False, verbose_name='简介',db_column='introduction')
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片',db_column='picture')
    content=models.TextField   ( null=False, unique=False, verbose_name='内容',db_column='content')
    '''
    title=VARCHAR
    introduction=Text
    picture=Text
    content=Text
    '''
    class Meta:
        db_table = 'news'
        verbose_name = verbose_name_plural = '校园资讯'
class ershoushangpin(BaseModel):
    __doc__ = u'''ershoushangpin'''
    __tablename__ = 'ershoushangpin'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='是'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    wupinbianhao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='物品编号',db_column='wupinbianhao')
    wupinmingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='物品名称',db_column='wupinmingcheng')
    wupintupian=models.TextField   (  null=True, unique=False, verbose_name='物品图片',db_column='wupintupian')
    shangpinleixing=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品类型',db_column='shangpinleixing')
    wupinmiaoshu=models.TextField   (  null=True, unique=False, verbose_name='物品描述',db_column='wupinmiaoshu')
    storeupNumber=models.IntegerField  (  null=True, unique=False, verbose_name='收藏数',db_column='storeup_number')
    clicktime=models.DateTimeField  (auto_now=True,  null=True, unique=False, verbose_name='最近点击时间',db_column='clicktime')
    price=models.FloatField   (  null=True, unique=False,default='0', verbose_name='价格',db_column='price')
    '''
    wupinbianhao=VARCHAR
    wupinmingcheng=VARCHAR
    wupintupian=Text
    shangpinleixing=VARCHAR
    wupinmiaoshu=Text
    storeupNumber=Integer
    clicktime=DateTime
    price=Float
    '''
    class Meta:
        db_table = 'ershoushangpin'
        verbose_name = verbose_name_plural = '二手商品'
class storeup(BaseModel):
    __doc__ = u'''storeup'''
    __tablename__ = 'storeup'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    refid=models.BigIntegerField  (  null=True, unique=False, verbose_name='refid',db_column='refid')
    tablename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='表名',db_column='tablename')
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称',db_column='name')
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片',db_column='picture')
    type=models.CharField ( max_length=255, null=True, unique=False,default='1', verbose_name='类型(1:收藏,21:赞,22:踩,31:竞拍参与,41:关注)',db_column='type')
    inteltype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='推荐类型',db_column='inteltype')
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注',db_column='remark')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id',db_column='userid')
    '''
    refid=BigInteger
    tablename=VARCHAR
    name=VARCHAR
    picture=Text
    type=VARCHAR
    inteltype=VARCHAR
    remark=VARCHAR
    userid=BigInteger
    '''
    class Meta:
        db_table = 'storeup'
        verbose_name = verbose_name_plural = '我的收藏'
class shangpinleixing(BaseModel):
    __doc__ = u'''shangpinleixing'''
    __tablename__ = 'shangpinleixing'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    shangpinleixing=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品类型',db_column='shangpinleixing')
    '''
    shangpinleixing=VARCHAR
    '''
    class Meta:
        db_table = 'shangpinleixing'
        verbose_name = verbose_name_plural = '商品类型'
class cart(BaseModel):
    __doc__ = u'''cart'''
    __tablename__ = 'cart'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    tablename=models.CharField ( max_length=255, null=True, unique=False,default='shangpin', verbose_name='商品表名',db_column='tablename')
    goodid=models.BigIntegerField  ( null=False, unique=False, verbose_name='商品id',db_column='goodid')
    goodname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品名称',db_column='goodname')
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片',db_column='picture')
    buynumber=models.IntegerField  (  null=True, unique=False, verbose_name='购买数量',db_column='buynumber')
    price=models.FloatField   (  null=True, unique=False, verbose_name='单价',db_column='price')
    discountprice=models.FloatField   (  null=True, unique=False, verbose_name='折扣价',db_column='discountprice')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id',db_column='userid')
    goodtype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品类型',db_column='goodtype')
    '''
    tablename=VARCHAR
    goodid=BigInteger
    goodname=VARCHAR
    picture=Text
    buynumber=Integer
    price=Float
    discountprice=Float
    userid=BigInteger
    goodtype=VARCHAR
    '''
    class Meta:
        db_table = 'cart'
        verbose_name = verbose_name_plural = '购物车'
class address(BaseModel):
    __doc__ = u'''address'''
    __tablename__ = 'address'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    address=models.CharField ( max_length=255,null=False, unique=False, verbose_name='地址',db_column='address')
    name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='收货人',db_column='name')
    phone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='电话',db_column='phone')
    isdefault=models.CharField ( max_length=255, null=True, unique=False,default='否', verbose_name='是否默认地址',db_column='isdefault')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id',db_column='userid')
    '''
    address=VARCHAR
    name=VARCHAR
    phone=VARCHAR
    isdefault=VARCHAR
    userid=BigInteger
    '''
    class Meta:
        db_table = 'address'
        verbose_name = verbose_name_plural = '地址'
class orders(BaseModel):
    __doc__ = u'''orders'''
    __tablename__ = 'orders'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    orderid=models.CharField ( max_length=255,null=False,unique=True, verbose_name='订单编号',db_column='orderid')
    tablename=models.CharField ( max_length=255, null=True, unique=False,default='shangpin', verbose_name='商品表名',db_column='tablename')
    goodid=models.BigIntegerField  ( null=False, unique=False, verbose_name='商品id',db_column='goodid')
    goodname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品名称',db_column='goodname')
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片',db_column='picture')
    buynumber=models.IntegerField  (  null=True, unique=False, verbose_name='购买数量',db_column='buynumber')
    price=models.FloatField   (  null=True, unique=False, verbose_name='单价',db_column='price')
    discountprice=models.FloatField   (  null=True, unique=False, verbose_name='折扣价',db_column='discountprice')
    total=models.FloatField   (  null=True, unique=False, verbose_name='总价',db_column='total')
    discounttotal=models.FloatField   (  null=True, unique=False, verbose_name='折扣总价格',db_column='discounttotal')
    type=models.CharField ( max_length=255, null=True, unique=False, verbose_name='支付类型',db_column='type')
    status=models.CharField ( max_length=255, null=True, unique=False, verbose_name='订单状态',db_column='status')
    address=models.CharField ( max_length=255, null=True, unique=False, verbose_name='地址',db_column='address')
    tel=models.CharField ( max_length=255, null=True, unique=False, verbose_name='电话',db_column='tel')
    consignee=models.CharField ( max_length=255, null=True, unique=False, verbose_name='收货人',db_column='consignee')
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注',db_column='remark')
    logistics=models.TextField   (  null=True, unique=False, verbose_name='物流',db_column='logistics')
    role=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户角色',db_column='role')
    addtime=models.DateTimeField  (  null=True, unique=False, verbose_name='创建时间',db_column='addtime')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id',db_column='userid')
    goodtype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品类型',db_column='goodtype')
    '''
    orderid=VARCHAR
    tablename=VARCHAR
    goodid=BigInteger
    goodname=VARCHAR
    picture=Text
    buynumber=Integer
    price=Float
    discountprice=Float
    total=Float
    discounttotal=Float
    type=VARCHAR
    status=VARCHAR
    address=VARCHAR
    tel=VARCHAR
    consignee=VARCHAR
    remark=VARCHAR
    logistics=Text
    role=VARCHAR
    addtime=DateTime
    userid=BigInteger
    goodtype=VARCHAR
    '''
    class Meta:
        db_table = 'orders'
        verbose_name = verbose_name_plural = '商品订单'
class forum(BaseModel):
    __doc__ = u'''forum'''
    __tablename__ = 'forum'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255, null=True, unique=False, verbose_name='帖子标题',db_column='title')
    content=models.TextField   ( null=False, unique=False, verbose_name='帖子内容',db_column='content')
    parentid=models.BigIntegerField  (  null=True, unique=False, verbose_name='父节点id',db_column='parentid')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id',db_column='userid')
    username=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户名',db_column='username')
    avatarurl=models.TextField   (  null=True, unique=False, verbose_name='头像',db_column='avatarurl')
    isdone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='状态',db_column='isdone')
    isTop=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='是否置顶',db_column='is_top')
    topTime=models.DateTimeField  (  null=True, unique=False, verbose_name='置顶时间',db_column='top_time')
    '''
    title=VARCHAR
    content=Text
    parentid=BigInteger
    userid=BigInteger
    username=VARCHAR
    avatarurl=Text
    isdone=VARCHAR
    isTop=Integer
    topTime=DateTime
    '''
    class Meta:
        db_table = 'forum'
        verbose_name = verbose_name_plural = '论坛交流'
class system_notice(BaseModel):
    __doc__ = u'''system_notice'''
    __tablename__ = 'systemnotice'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    content=models.TextField   (  null=True, unique=False, verbose_name='公告内容',db_column='content')
    '''
    content=Text
    '''
    class Meta:
        db_table = 'system_notice'
        verbose_name = verbose_name_plural = '系统公告'
class smsregistercode(BaseModel):
    __doc__ = u'''smsregistercode'''
    __tablename__ = 'smsregistercode'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    mobile=models.CharField ( max_length=255,null=False, unique=False, verbose_name='手机',db_column='mobile')
    role=models.CharField ( max_length=255,null=False, unique=False, verbose_name='角色',db_column='role')
    code=models.CharField ( max_length=255,null=False, unique=False, verbose_name='验证码',db_column='code')
    '''
    mobile=VARCHAR
    role=VARCHAR
    code=VARCHAR
    '''
    class Meta:
        db_table = 'smsregistercode'
        verbose_name = verbose_name_plural = '短信验证码'
