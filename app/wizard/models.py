# pyrefly: ignore [missing-import]
from django.db import models
import uuid

class WizardSession(models.Model):
    session_id = models.UUIDField(primary_key=True, default = uuid.uuid4, editable=False)
    has_current_car = models.BooleanField(null = True, blank = True)
    current_car_details = models.JSONField(null = True , blank = True)
    prefernece = models.JSONField(null = True, blank = True)
    current_step = models.IntegerField(default = 1)
    is_saved = models.BooleanField(default = False)
    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"Wizard Session {self.session_id}"
    