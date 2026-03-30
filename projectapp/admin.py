from django.contrib import admin
from .models import blog, user, newblog, bloogs,test

# Import your models
admin.site.register(blog)
admin.site.register(user)
admin.site.register(newblog)
admin.site.register(bloogs)
admin.site.register(test)