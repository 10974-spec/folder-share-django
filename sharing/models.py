from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class SharedItem(models.Model):
    ITEM_TYPES = (
        ('file', 'File'),
        ('folder', 'Folder'),
    )
    
    name = models.CharField(max_length=255)
    item_type = models.CharField(max_length=10, choices=ITEM_TYPES)
    file = models.FileField(upload_to='shared_files/', blank=True, null=True)
    folder_path = models.CharField(max_length=500, blank=True, null=True)
    shared_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shared_items')
    shared_with = models.ManyToManyField(User, related_name='received_items', blank=True)
    is_public = models.BooleanField(default=False)
    shared_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-shared_at']
    
    def __str__(self):
        return f"{self.name} ({self.item_type})"