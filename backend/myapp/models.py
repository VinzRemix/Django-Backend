from django.db import models

from project.models import *
from project.functions import get_upload_path


# Create your models here.

class PathAccessibility(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    path_prefix = models.CharField(max_length=200, null=True, blank=True)
    accounts = models.ManyToManyField(Account, blank=True)

    def __str__(self):
        return self.path_prefix
    
    
# class LogData(models.Model):
#     project = models.ForeignKey(Project, on_delete=models.CASCADE)
#     line = models.CharField(max_length=50, null=True, blank=True)
#     parameter = models.CharField(max_length=150, null=True)
#     info = models.TextField(null=True, blank=True)
#     value = models.TextField(null=True, blank=True)
#     unit = models.CharField(max_length=20, null=True)
#     date_created = models.DateTimeField(null=True)
#     last_updated = models.DateTimeField(null=True)

#     def __str__(self):
#         return self.parameter


class SubLogData_Future(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_01(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_02(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_03(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_04(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_05(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_06(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_07(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_08(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_09(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_10(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_11(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_12(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    

class SubLogData_Past(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    unit = models.CharField(max_length=20, null=True)

    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)

    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)

    is_deleted = models.BooleanField(default=False)
    date_deleted = models.DateTimeField(null=True)

    def __str__(self):
        return self.parameter
    
    



class RealtimeData(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    parameter = models.CharField(max_length=150, null=True)
    line = models.CharField(max_length=50, null=True, blank=True)
    asset = models.CharField(max_length=150, null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    value = models.TextField(default="0.00")
    file = models.FileField(blank=True, null=True, upload_to=get_upload_path)
    set_value = models.CharField(max_length=30, default="0.00")
    unit = models.CharField(max_length=20, null=True)
    date_created = models.DateTimeField(null=True)
    last_updated = models.DateTimeField(null=True)      # when new realtime parameter is written
    last_changed = models.DateTimeField(null=True)      # when new realtime parameter with different value is written

    threshold_mode = models.CharField(max_length=50, default="auto")
    high_threshold = models.CharField(max_length=30, default="0.00")
    low_threshold = models.CharField(max_length=30, default="0.00")
    high_threshold_margin = models.CharField(max_length=10, default="0.05")     # 0.05 = 5%
    low_threshold_margin = models.CharField(max_length=10, default="0.05")      # 0.05 = 5%
    high_threshold_active = models.BooleanField(default=False)
    low_threshold_active = models.BooleanField(default=False)

    logging_rate = models.FloatField(default=1800)
    last_logged = models.DateTimeField(null=True)

    notification_rate = models.FloatField(default=300)
    last_notified = models.DateTimeField(blank=True, null=True)
    daily_threshold_alert_log_count = models.FloatField(default=0)
    daily_threshold_alert_log_limit = models.FloatField(default=50)

    is_value_logged = models.BooleanField(default=True)
    is_set_value_logged = models.BooleanField(default=False)    # is_value_logged has higher priority
    is_state_change_logged = models.BooleanField(default=False)
    is_threshold_alert_logged = models.BooleanField(default=False)

    force_logging_schedule = models.CharField(max_length=100, default="0,30 * * * *", help_text="Crontab schedule for force logging (default: 0,30 * * * *).")      # Work only if is_value_logged = True
    auto_logging_schedule = models.CharField(max_length=100, default="0 0 * * *", help_text="Crontab schedule for auto logging (default: 0 0 * * *).")              # Work only if is_value_logged = True

    reset_active = models.BooleanField(default=False)
    reset_value = models.TextField(default="0.00")
    auto_reset_schedule = models.CharField(max_length=100, default="0 0 1 * *", help_text="Crontab schedule for auto logging (default: 0 0 1 * *).")                # Work only if reset_active = True
    

    def __str__(self):
        return self.parameter


class ThresholdAnalysisSetting(models.Model):
    realtime_data = models.OneToOneField(RealtimeData, on_delete=models.CASCADE, null=True, blank=True)
    tat_setpoint = models.CharField(max_length=10, default="0.5")   # 0.5 = 50%
    lsat_setpoint = models.CharField(max_length=10, default="300")  # 300 seconds, in seconds
    # min_runnning_time = models.FloatField(default=0.5)  # 0.5 hours, in hours
    # max_searching_period = models.FloatField(default=30)  # 30 days, in days
    # searching_sensitivity = models.FloatField(default=7)  # 7 days, in days

    def __str__(self):
        return self.realtime_data.parameter



class File(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    line = models.CharField(max_length=50, null=True, blank=True)
    filename = models.CharField(max_length=100, null=True)
    filetype = models.CharField(max_length=50, null=True, blank=True)
    file = models.FileField(blank=False, null=False, upload_to=get_upload_path)
    remark = models.CharField(max_length=20, null=True, blank=True)
    content_date = models.DateTimeField(null=True, blank=True)
    timestamp = models.DateTimeField()
    


