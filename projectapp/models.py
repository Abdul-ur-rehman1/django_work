from django.db import models

#make your model here
class blog(models.Model):
    heading =models.CharField(max_length=20)
    thumbnail =models.ImageField()
    body =models.CharField()
    authour_name = models.CharField()
    date = models.IntegerField()


class test(models.Model):
    username = models.CharField(max_length=30, unique=True)
    email = models.CharField(max_length=50, unique=True)
    message = models.TextField(null=True, blank=True)

class user(models.Model):
    username = models.CharField(max_length=20, unique=True)
    f_name = models.CharField(max_length=39, null=True, blank=True)
    l_name = models.CharField(max_length=39, null=True, blank=True)
    email = models.CharField(max_length=40, unique=True)
    phone_no = models.IntegerField()

    def __str__(self):
        return self.username

class newblog(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    is_published = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(user, on_delete=models.CASCADE, related_name='bloguser')

    def __str__(self):
        return self.title
    


class bloogs(models.Model):
    title=models.CharField(max_length=50)
    thumbnail =models.ImageField(upload_to='mynewpics')
    body = models.TextField()
    authour =models.ForeignKey(user, on_delete=models.CASCADE,related_name='justname')
    createdat = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

    

