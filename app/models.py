from django.db import models

# Create your models here.
class NotificationGroup(models.Model):
    id = models.AutoField(primary_key=True)   # 👈 Primary Key

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
    
    
class EmergencyContact(models.Model):
    id = models.AutoField(primary_key=True)   # 👈 Primary Key

    EVENT_NOTIFICATION_CHOICES = (
        ('ALL', 'All Organizational App Users'),
        ('GROUP', 'Select Notification Groups'),
    )

    STATUS_CHOICES = (
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    country_code = models.CharField(max_length=5, default='+1')
    mobile_number = models.CharField(max_length=15)

    event_notification = models.CharField(
        max_length=10,
        choices=EVENT_NOTIFICATION_CHOICES,
        default='ALL'
    )

    notification_groups = models.ManyToManyField(
        NotificationGroup,
        blank=True
    )

    sos = models.BooleanField(default=False)
    emergency_911 = models.BooleanField(default=False)
    timer = models.BooleanField(default=False)
    safe_walk = models.BooleanField(default=False)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
