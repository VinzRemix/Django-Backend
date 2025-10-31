from email.policy import default
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.utils import timezone
from django.conf import settings

from django_tenants.models import TenantMixin, DomainMixin

import json

# from .functions import get_default_project






# Tenant model
# class Client(TenantMixin):
#     name = models.CharField(max_length=100)
#     paid_until = models.DateTimeField(null=True)
#     on_trial = models.BooleanField(default=True)
#     date_created = models.DateTimeField(null=True)

#     # default true, schema will be automatically created and synced when it is saved
#     auto_create_schema = True

class Project(TenantMixin):
    projectID = models.CharField(max_length=100, unique=True)
    info = models.TextField(null=True, blank=True)

    # default true, schema will be automatically created and synced when it is saved
    auto_create_schema = True

    def __str__(self):
        return self.projectID
    
    def natural_key(self):
        return self.projectID

class Domain(DomainMixin):
    pass






# Create your models here.

class ProjectDetail(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    company = models.CharField(max_length=60, null=True, blank=True)
    lines = models.TextField(null=True, blank=True)
    assets = models.TextField(null=True, blank=True)
    country = models.CharField(max_length=20, null=True, blank=True)
    state = models.CharField(max_length=20, null=True, blank=True)
    city = models.CharField(max_length=20, null=True, blank=True)
    postcode = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return self.company



class ProjectSubscription(models.Model):
    project = models.OneToOneField(Project, on_delete=models.CASCADE, null=True, blank=True)
    price = models.CharField(max_length=30, null=True, blank=True)
    date_created = models.DateTimeField()
    last_updated = models.DateTimeField()
    last_paid = models.DateTimeField(null=True)
    date_expired = models.DateTimeField(null=True)
    is_active = models.BooleanField(default=False)
    remark = models.CharField(max_length=100, null=True, blank=True)

    
    def __str__(self):
        return self.project.projectID
    


class App(models.Model):
    appID = models.CharField(max_length=100, unique=True)
    projects = models.ManyToManyField(Project)
    terms_of_service_url = models.CharField(max_length=200, null=True, blank=True)
    privacy_policy_url = models.CharField(max_length=200, null=True, blank=True)
    technical_support_phone = models.CharField(max_length=100, null=True, blank=True)
    min_version_name = models.CharField(max_length=50, default="1.0.0")
    min_version_code = models.CharField(max_length=50, default="1")

    def __str__(self):
        return self.appID
    
    def natural_key(self):
        return self.appID



class AppSubscription(models.Model):
    app = models.OneToOneField(App, on_delete=models.CASCADE, null=True, blank=True)
    price = models.CharField(max_length=30, null=True, blank=True)
    date_created = models.DateTimeField()
    last_updated = models.DateTimeField()
    last_paid = models.DateTimeField(null=True)
    date_expired = models.DateTimeField(null=True)
    is_active = models.BooleanField(default=False)
    remark = models.CharField(max_length=100, null=True, blank=True)

    
    def __str__(self):
        return self.app.appID



class MyAccountManager(BaseUserManager):
    def create_user(self, username, name, password, extra_fields):
        # print(extra_fields)
        if not username:
            raise ValueError["User must have a username"]
        if not password:
            raise ValueError["User must have a password"]
    
        appIDs = None
        if 'appIDs' in extra_fields:
            appIDs = extra_fields.get('appIDs')
            app_qs = App.objects.filter(appID__in = appIDs)
            removed_parameter = extra_fields.pop('appIDs', None)

        projectIDs = None
        if 'projectIDs' in extra_fields:
            projectIDs = extra_fields.get('projectIDs')
            project_qs = Project.objects.filter(projectID__in = projectIDs)
            removed_parameter = extra_fields.pop('projectIDs', None)
            
        user = self.model(
            username = username,
            name = name,
            **extra_fields
        )

        user.set_password(password)
        user.save(using=self._db)

        if appIDs != None:
            if app_qs.exists():
                user.apps.add(*app_qs)

        if projectIDs != None:
            if project_qs.exists():
                user.projects.add(*project_qs)

        return user

    def create_superuser(self, username, password, name):
        user = self.create_user(
            username = username,
            password = password,
            name = name,
            extra_fields = {}
        )
        user.is_superuser = True
        user.is_admin = True
        user.is_staff = True
        user.is_active = True

        user.save(using=self._db)
        return user



class Account(AbstractBaseUser):
    username = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100, null=True)
    phone = models.CharField(max_length=50, null=True)
    profile_picture = models.ImageField(blank=True, null=True, upload_to="profile_picture")
    date_joined = models.DateTimeField(default=timezone.now)
    last_login = models.DateTimeField(default=timezone.now)
    # projectID = models.CharField(max_length=100, null=True)
    apps = models.ManyToManyField(App)
    projects = models.ManyToManyField(Project)
    departments = models.TextField(default="[]")
    # Location = models.CharField(default="",max_length=300, null=True)
    # GeoLocation = models.CharField(default="",max_length=40, null=True)
    # LastLocationLog = models.DateTimeField(null=True, blank=True)

    is_superuser = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['name',]

    objects = MyAccountManager()

    def __str__(self):
        return self.username

    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, app_label):
        return True
    
    def natural_key(self):
        return self.username


    def list(self):
        # departments = []
        # if self.departments is not None:
        #     try:
        #         departments = self.departments
        #         departments = departments.replace("'", '"')
        #         departments = json.loads(departments)
        #     except:
        #         pass

        return {
            "username":self.username, "name":self.name, 
            "email":self.email, "phone":self.phone,
            "profile_picture":self.profile_picture.url[len(settings.MEDIA_URL):] if self.profile_picture else None,
            # "projectID":self.projectID,
            "date_joined":self.date_joined, "last_login":self.last_login,
            "is_superuser":self.is_superuser, "is_admin":self.is_admin, 
            "is_staff":self.is_staff, "is_active":self.is_active,
            "apps":[app.natural_key() for app in self.apps.all()],
            "projects":[project.natural_key() for project in self.projects.all()],
            # "departments":departments,
            "departments":self.departments,
        }
    
    





class VersionLog(models.Model):
    app = models.ForeignKey(App, on_delete=models.CASCADE)
    version_name = models.CharField(max_length=100, default="1.0.0")
    version_code = models.CharField(max_length=100, default="1")
    release_notes = models.TextField(null=True, blank=True)
    date_released = models.DateTimeField(null=True)

    def __str__(self):
        return self.version_name