from django.db import models
from django.contrib.auth.models import User


class CodeSubmission(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    language = models.CharField(max_length=50)
    code = models.TextField()
    explanation = models.TextField(blank=True, null=True)
    debugging = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username